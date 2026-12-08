#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12,<3.15"
# dependencies = ["pillow==13.0.0", "matplotlib==3.11.2"]
# ///
"""Make InvoiceScan's 100 invoices and receipts (P7), with the true value of every field.

Run it once in Git Bash; the files go outside your repository (about 2 minutes):

    uv run ~/genai-kit/data/invoices/make_invoices.py --student <your student id> --out ~/genai-data/invoices

It writes inv-001 ... inv-100 as photos (.jpg), scans (.png) and image PDFs (.pdf, some with
2-3 pages), and truth.json with the true fields, line items, `look` tags and `planted` traps.
Every company, address, GSTIN and number is made up. The same --student id always gives the
same documents and the same truth.json; capital letters and spaces around the id do not matter.

The lines at the top (between "# /// script" and "# ///") tell uv to install Pillow (draws the
pages) and matplotlib (only for its DejaVu fonts, which have the rupee sign) in a separate
environment for this script. README.md in this folder lists the fields, tags and traps.
"""

from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import random
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

COUNT = 100
TAX_RATES = [0.0, 0.05, 0.18]          # 0.0 only on receipts from small shops with no GSTIN
FIRST_DAY = dt.date(2025, 10, 1)        # invoice dates fall in this fixed range (after the
LAST_DAY = dt.date(2026, 10, 31)        # September 2025 GST rate change: 5% and 18% only)
DUE_DAYS = [0, 7, 15, 30, 30, 45, 60, 90, 120]
DATE_FORMATS = ["dd/mm/yyyy", "dd-mm-yyyy", "d Mon yyyy", "dd.mm.yyyy", "dd-Mon-yyyy"]
LOOKS = ["clean", "photo", "rotated", "faded", "multipage"]
GSTIN_PATTERN = re.compile(r"\d{2}[A-Z]{5}\d{4}[A-Z][1-9A-Z]Z[0-9A-Z]")
CENT = Decimal("0.01")
DPI = 150
PAGE = (1240, 1754)                     # A4 at 150 dpi
INK = 22

# ----------------------------------------------------------------------------- made-up world

STATES = [("27", "Pune", "411"), ("27", "Mumbai", "400"), ("29", "Bengaluru", "560"), ("33", "Chennai", "600"),
          ("32", "Kochi", "682"), ("36", "Hyderabad", "500"), ("24", "Ahmedabad", "380"), ("07", "New Delhi", "110"),
          ("19", "Kolkata", "700"), ("32", "Thiruvananthapuram", "695")]
SYLLABLES = ["ve", "lo", "ra", "mi", "ka", "dra", "sun", "tal", "ni", "vor", "an", "ke", "lu", "sha", "bri", "om",
             "pa", "ri", "ze", "thu"]
STREETS = ["Market Road", "Station Road", "Temple Street", "Canal Road", "Old Mill Lane", "Park Avenue",
           "Ring Road", "Lake View Road", "Cross Road 4", "Main Road"]

# (kind, rate, document, items): items are (description, HSN/SAC, price low, price high, decimal quantities)
TRADES = [
    ("Stationers", 0.18, "both", [("A4 copier paper, 500 sheets", "4802", 280, 420, False),
                                  ("Ball pens, box of 10", "9608", 60, 140, False),
                                  ("Spiral notebook A5", "4820", 45, 120, False),
                                  ("Whiteboard markers, set of 4", "9608", 90, 220, False),
                                  ("Box files", "4820", 70, 160, False), ("Stapler, heavy duty", "8472", 240, 650, False),
                                  ("Sticky notes, pack of 12", "4820", 110, 260, False),
                                  ("Envelopes A4, pack of 50", "4817", 150, 340, False),
                                  ("Highlighters, set of 5", "9608", 80, 190, False),
                                  ("Desk organiser", "3926", 220, 540, False),
                                  ("Printer paper A3, 500 sheets", "4802", 520, 880, False)]),
    ("Office Supplies", 0.18, "invoice", [("Printer toner cartridge", "8443", 1800, 4800, False),
                                          ("Ergonomic office chair", "9401", 5200, 14800, False),
                                          ("Desk lamp, LED", "9405", 650, 1900, False),
                                          ("Filing cabinet, 3 drawer", "9403", 6500, 12500, False),
                                          ("USB keyboard and mouse", "8471", 900, 2400, False),
                                          ("Monitor stand", "9403", 700, 1800, False),
                                          ("Laminating pouches, 100", "3920", 450, 950, False),
                                          ("Paper shredder", "8472", 3800, 9500, False),
                                          ("Steel cupboard", "9403", 9500, 17500, False),
                                          ("Wall clock", "9105", 350, 900, False)]),
    ("Tech Services", 0.18, "invoice", [("Laptop servicing", "998713", 900, 2500, False),
                                        ("Network cabling, per point", "998732", 650, 1500, False),
                                        ("Annual antivirus licence", "997331", 700, 1900, False),
                                        ("Server maintenance visit", "998713", 3500, 9000, False),
                                        ("Data recovery", "998713", 2500, 8000, False),
                                        ("Wi-Fi access point setup", "998732", 1500, 4000, False),
                                        ("Remote support, per hour", "998713", 600, 1500, False),
                                        ("Backup drive configuration", "998713", 1200, 3000, False),
                                        ("Email migration, per user", "998313", 300, 900, False),
                                        ("CCTV health check", "998713", 1800, 4500, False)]),
    ("Caterers", 0.05, "both", [("Working lunch, per plate", "996334", 180, 420, False),
                                ("Tea and snacks, per person", "996334", 60, 150, False),
                                ("Fruit platter", "996334", 450, 1200, False),
                                ("Dinner buffet, per plate", "996334", 450, 950, False),
                                ("Breakfast, per plate", "996334", 120, 260, False),
                                ("Bottled water, 1 L", "996334", 20, 40, False),
                                ("Sweet box, 500 g", "996334", 250, 600, False),
                                ("Coffee urn service", "996334", 900, 1800, False),
                                ("Service staff, per person", "996334", 600, 1200, False)]),
    ("Printers", 0.18, "invoice", [("Visiting cards, box of 100", "4911", 250, 600, False),
                                   ("Flex banner, per sq ft", "4911", 18, 45, False),
                                   ("Brochure printing, per 100", "4911", 900, 2600, False),
                                   ("Spiral binding", "998912", 40, 120, False),
                                   ("Letterheads, per 100", "4911", 700, 1500, False),
                                   ("Standee printing", "4911", 1200, 2800, False),
                                   ("Sticker labels, per sheet", "4911", 15, 40, False),
                                   ("Envelope printing, per 100", "4911", 600, 1400, False),
                                   ("Certificate printing, each", "4911", 30, 90, False),
                                   ("Design charges", "998391", 1500, 5000, False)]),
    ("Hardware", 0.18, "both", [("PVC pipe, 3 m", "3917", 180, 420, False), ("Wall paint, 4 L", "3209", 900, 2400, False),
                                ("Door hinge, steel", "8302", 45, 140, False), ("Screws, pack of 100", "7318", 80, 220, False),
                                ("Extension board, 4 socket", "8536", 280, 750, False), ("LED bulb 9 W", "8539", 85, 180, False),
                                ("Padlock, brass", "8301", 160, 420, False), ("Measuring tape, 5 m", "9017", 110, 260, False),
                                ("Wire, 1.5 sq mm, 90 m", "8544", 1300, 2400, False), ("Paint brush set", "9603", 90, 240, False)]),
    ("Couriers", 0.18, "invoice", [("Document courier, local", "996812", 60, 180, False),
                                   ("Parcel courier, per kg", "996812", 90, 260, True),
                                   ("Express delivery surcharge", "996812", 150, 400, False),
                                   ("Packing material", "996812", 40, 150, False),
                                   ("Pickup charge", "996812", 50, 120, False),
                                   ("Insurance cover", "997136", 80, 300, False),
                                   ("Return to sender", "996812", 70, 200, False),
                                   ("Bulk shipment, per box", "996812", 350, 900, False),
                                   ("Cash on delivery fee", "996812", 30, 80, False)]),
    ("Café", 0.05, "receipt", [("Masala tea", "996331", 15, 40, False), ("Filter coffee", "996331", 20, 60, False),
                               ("Veg sandwich", "996331", 60, 140, False), ("Samosa, 2 pieces", "996331", 30, 60, False),
                               ("Lime soda", "996331", 40, 80, False), ("Paneer roll", "996331", 90, 160, False)]),
    ("Grocers", 0.05, "receipt", [("Basmati rice", "1006", 90, 160, True), ("Toor dal", "0713", 120, 180, True),
                                  ("Sunflower oil 1 L", "1512", 130, 190, False), ("Tea powder 250 g", "0902", 110, 160, False),
                                  ("Sugar", "1701", 42, 55, True), ("Milk 500 ml", "0401", 26, 34, False)]),
    ("Medicals", 0.05, "receipt", [("Paracetamol strip", "3004", 15, 40, False), ("Cough syrup 100 ml", "3004", 70, 140, False),
                                   ("Bandage roll", "3005", 25, 70, False), ("Hand sanitiser 200 ml", "3808", 60, 130, False),
                                   ("Vitamin C tablets", "3004", 90, 220, False)]),
]
BUYER_KINDS = ["Software Pvt Ltd", "Logistics LLP", "Textiles Pvt Ltd", "Design Studio", "Foods Pvt Ltd",
               "Engineering Works", "Clinic LLP", "Learning Centre"]
PAY_MODES = ["Cash", "UPI", "Card", "UPI", "Cash"]
FERNHILL = "Fernhill Software Pvt Ltd"


def pseudo_word(rng: random.Random) -> str:
    """An invented word such as 'Velorami', so no seller or buyer is a real company."""
    return "".join(rng.choice(SYLLABLES) for _ in range(rng.choice([2, 3, 3]))).capitalize()


GSTIN_CHARS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def gstin_check_char(first14: str) -> str:
    """The real GSTIN check character (mod 36), so the kit can print a different one."""
    total = 0
    for i, ch in enumerate(first14):
        value = GSTIN_CHARS.index(ch) * (2 if i % 2 else 1)
        total += value // 36 + value % 36
    return GSTIN_CHARS[(36 - total % 36) % 36]


def make_gstin(rng: random.Random, state: str) -> str:
    """A GSTIN that matches the format but has a wrong check character: it can never be real."""
    letters = "".join(rng.choice("ABCDEFGHJKLMNPQRSTUVWXYZ") for _ in range(5))
    first14 = f"{state}{letters}{rng.randint(1000, 9999)}{rng.choice('ABCDEFGHJKLMNPQRSTUVWXYZ')}{rng.choice('123456789')}Z"
    good = gstin_check_char(first14)
    gstin = first14 + rng.choice([c for c in GSTIN_CHARS if c != good])
    assert GSTIN_PATTERN.fullmatch(gstin)
    return gstin


# ----------------------------------------------------------------------------- printing helpers

def money(value: Decimal, style: str) -> str:
    """1234567.5 as '12,34,567.50' (indian), '1,234,567.50' (western) or '1234567.50' (plain)."""
    sign = "-" if value < 0 else ""
    whole, frac = f"{abs(value):.2f}".split(".")
    if style == "western":
        whole = f"{int(whole):,}"
    elif style == "indian" and len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        groups = []
        while len(head) > 2:
            groups.insert(0, head[-2:])
            head = head[:-2]
        whole = ",".join(([head] if head else []) + groups + [tail])
    return f"{sign}{whole}.{frac}"


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def print_date(day: dt.date, fmt: str) -> str:
    """Day first, always: Indian invoices print 05/03/2026 for 5 March 2026."""
    return {"dd/mm/yyyy": f"{day.day:02d}/{day.month:02d}/{day.year}",
            "dd-mm-yyyy": f"{day.day:02d}-{day.month:02d}-{day.year}",
            "d Mon yyyy": f"{day.day} {MONTHS[day.month - 1]} {day.year}",
            "dd.mm.yyyy": f"{day.day:02d}.{day.month:02d}.{day.year}",
            "dd-Mon-yyyy": f"{day.day:02d}-{MONTHS[day.month - 1]}-{day.year}"}[fmt]


ONES = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve",
        "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]
TENS = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]


def words_below_100(n: int) -> str:
    return ONES[n] if n < 20 else (TENS[n // 10] + (" " + ONES[n % 10] if n % 10 else ""))


def words(n: int) -> str:
    """Indian number words: 123456 -> 'One Lakh Twenty Three Thousand Four Hundred Fifty Six'."""
    if n == 0:
        return "Zero"
    parts = []
    for size, name in [(10_000_000, "Crore"), (100_000, "Lakh"), (1000, "Thousand"), (100, "Hundred")]:
        if n >= size:
            parts.append(f"{words(n // size) if size == 10_000_000 else words_below_100(n // size)} {name}")
            n %= size
    if n:
        parts.append(words_below_100(n))
    return " ".join(parts)


def amount_in_words(value: Decimal) -> str:
    rupees, paise = int(value), int((value - int(value)) * 100)
    text = f"Rupees {words(rupees)}"
    if paise:
        text += f" and {words_below_100(paise)} Paise"
    return text + " Only"


def fonts_dir() -> Path:
    spec = importlib.util.find_spec("matplotlib")
    if spec is None or not spec.submodule_search_locations:
        sys.exit("matplotlib is not installed: run the script with `uv run`, which installs it from the header.")
    folder = Path(spec.submodule_search_locations[0]) / "mpl-data" / "fonts" / "ttf"
    if not (folder / "DejaVuSans.ttf").exists():
        sys.exit(f"DejaVu fonts not found in {folder}")
    return folder


class Fonts:
    def __init__(self) -> None:
        self.folder = fonts_dir()
        self.cache: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}

    def get(self, name: str, size: int) -> ImageFont.FreeTypeFont:
        key = (name, size)
        if key not in self.cache:
            self.cache[key] = ImageFont.truetype(str(self.folder / f"{name}.ttf"), size)
        return self.cache[key]


# ----------------------------------------------------------------------------- the documents

def q2(value) -> Decimal:
    return Decimal(value).quantize(CENT, rounding=ROUND_HALF_UP)


def make_document(rng: random.Random, doc_type: str, pages: int, planted: bool, no_gstin: bool) -> dict:
    """The facts of one document: what is printed and the truth."""
    trades = [t for t in TRADES if t[2] in (doc_type, "both")]
    kind, rate, _, catalogue = rng.choice(trades)
    if no_gstin:
        kind, rate, _, catalogue = rng.choice([t for t in TRADES if t[0] in ("Café", "Grocers", "Hardware")])
        rate = 0.0
    state, city, pin = rng.choice(STATES)
    seller = f"{pseudo_word(rng)} {kind}"
    seller_lines = [f"{rng.randint(1, 220)}, {pseudo_word(rng)} {rng.choice(STREETS)}",
                    f"{city} {pin}{rng.randint(1, 99):03d}"]
    gstin = None if no_gstin else make_gstin(rng, state)

    day = FIRST_DAY + dt.timedelta(days=rng.randint(0, (LAST_DAY - FIRST_DAY).days))
    if doc_type == "invoice":
        prefix = rng.choice(["INV", seller[:2].upper(), "TI", "GST"])
        number = rng.choice([f"{prefix}-{day.year}-{rng.randint(1, 999):04d}",
                             f"{prefix}/{str(day.year)[2:]}-{str(day.year + 1)[2:]}/{rng.randint(1, 999):04d}",
                             f"{prefix}{rng.randint(100, 9999)}"])
        due = None if rng.random() < 0.2 else day + dt.timedelta(days=rng.choice(DUE_DAYS))
        if rng.random() < 0.3:
            buyer = FERNHILL
            buyer_state, buyer_city, buyer_pin = "29", "Bengaluru", "560"
        else:
            buyer = f"{pseudo_word(rng)} {rng.choice(BUYER_KINDS)}"
            buyer_state, buyer_city, buyer_pin = rng.choice(STATES)
        buyer_lines = [f"{rng.randint(1, 400)}, {pseudo_word(rng)} {rng.choice(STREETS)}",
                       f"{buyer_city} {buyer_pin}{rng.randint(1, 99):03d}"]
        buyer_gstin = make_gstin(rng, buyer_state) if rng.random() < 0.5 else None
        interstate = buyer_state != state
        n_lines = rng.randint(6, min(12, len(catalogue))) if pages > 1 else rng.randint(1, 7)
    else:
        number = rng.choice([f"R{rng.randint(1000, 99999):06d}", f"B-{rng.randint(100, 9999)}",
                             str(rng.randint(100, 99999))])
        due, buyer, buyer_lines, buyer_gstin, interstate = None, None, [], None, False
        n_lines = rng.randint(1, min(8, len(catalogue)))

    lines = []
    for description, hsn, low, high, decimals in rng.sample(catalogue, n_lines):   # never the same item twice
        if decimals and rng.random() < 0.5:
            quantity = Decimal(rng.choice(["0.5", "1.5", "2.5", "0.75", "1.25", "3.5"]))
        else:
            quantity = Decimal(rng.choice([1, 1, 1, 2, 2, 3, 4, 5, 6, 10, 12, 20, 25]) if doc_type == "invoice"
                               else rng.choice([1, 1, 1, 2, 2, 3, 4]))
        unit = q2(Decimal(rng.randint(low * 100, high * 100)) / 100 if rng.random() < 0.4 else rng.randint(low, high))
        lines.append({"description": description, "hsn": hsn, "quantity": quantity, "unit_price": unit,
                      "amount": q2(quantity * unit)})
    subtotal = sum((line["amount"] for line in lines), Decimal("0"))
    rate_d = Decimal(str(rate))
    if rate == 0:
        taxes = []
    elif interstate:
        taxes = [(f"IGST @ {rate * 100:g}%", q2(subtotal * rate_d))]
    else:
        half = q2(subtotal * rate_d / 2)
        taxes = [(f"CGST @ {rate * 50:g}%", half), (f"SGST @ {rate * 50:g}%", half)]
    tax_total = sum((amount for _, amount in taxes), Decimal("0"))
    total = subtotal + tax_total
    printed_total = total
    if planted:
        mistake = rng.choice(["swap", "ten", "hundred", "one_tax"] if len(taxes) == 2 else ["swap", "ten", "hundred"])
        if mistake == "swap":       # two digits swapped: 5143.18 printed as 5134.18
            text = f"{total:.2f}"
            spots = [i for i in range(len(text) - 4) if text[i].isdigit() and text[i + 1].isdigit()
                     and text[i] != text[i + 1]]
            if spots:
                i = rng.choice(spots)
                text = text[:i] + text[i + 1] + text[i] + text[i + 2:]
                printed_total = Decimal(text)
            mistake = "ten" if printed_total == total else mistake
        if mistake == "ten":
            printed_total = total + rng.choice([Decimal(10), Decimal(-10), Decimal(9)])
        elif mistake == "hundred":
            printed_total = total + rng.choice([Decimal(100), Decimal(-100)])
        elif mistake == "one_tax":  # SGST left out of the total
            printed_total = subtotal + taxes[0][1]
        if printed_total <= 0 or abs(printed_total - total) <= Decimal("0.05"):
            printed_total = total + Decimal(100)

    style = {"date_format": rng.choice(DATE_FORMATS),
             "money": rng.choice(["indian", "indian", "western", "plain"]),
             "currency": rng.choice(["₹", "Rs.", "₹", "Rs.", ""]),
             "amount_in_words": doc_type == "invoice" and rng.random() < 0.6,
             "font": rng.choice(["DejaVuSans", "DejaVuSans", "DejaVuSerif"]) if doc_type == "invoice" else "DejaVuSansMono"}
    if doc_type == "invoice" and style["currency"] == "":
        style["currency"] = "₹"
    return {"doc_type": doc_type, "seller": seller, "seller_lines": seller_lines, "gstin": gstin,
            "number": number, "day": day, "due": due, "buyer": buyer, "buyer_lines": buyer_lines,
            "buyer_gstin": buyer_gstin, "lines": lines, "subtotal": subtotal, "taxes": taxes,
            "tax_total": tax_total, "total": printed_total, "planted": ["total_mismatch"] if planted else [],
            "style": style, "pages": pages, "pay_mode": rng.choice(PAY_MODES), "kind": kind}


def truth_of(doc: dict) -> tuple[dict, list[dict]]:
    fields = {
        "doc_type": doc["doc_type"],
        "seller_name": doc["seller"],
        "seller_gstin": doc["gstin"],
        "invoice_number": doc["number"],
        "invoice_date": doc["day"].isoformat(),
        "due_date": doc["due"].isoformat() if doc["due"] else None,
        "buyer_name": doc["buyer"],
        "subtotal": float(doc["subtotal"]),
        "tax_total": float(doc["tax_total"]),
        "total": float(doc["total"]),
    }
    items = [{"description": line["description"],
              "quantity": int(line["quantity"]) if line["quantity"] == int(line["quantity"]) else float(line["quantity"]),
              "unit_price": float(line["unit_price"]), "amount": float(line["amount"])} for line in doc["lines"]]
    return fields, items


# ----------------------------------------------------------------------------- drawing

class Pen:
    """Text on one page, with right-aligned and centred helpers."""

    def __init__(self, image: Image.Image, fonts: Fonts, family: str):
        self.draw = ImageDraw.Draw(image)
        self.fonts = fonts
        self.family = family
        self.bold = family + "-Bold"

    def text(self, xy, text, size=24, bold=False, anchor="la", ink=INK):
        font = self.fonts.get(self.bold if bold else self.family, size)
        self.draw.text(xy, text, font=font, fill=ink, anchor=anchor)

    def line(self, xy, width=2, ink=INK):
        self.draw.line(xy, fill=ink, width=width)


def draw_invoice_pages(doc: dict, fonts: Fonts) -> list[Image.Image]:
    st = doc["style"]
    cur = st["currency"]
    fmt = lambda v: money(v, st["money"])  # noqa: E731
    pages = doc["pages"]
    lines = doc["lines"]
    if pages == 1:
        chunks = [lines]
    else:
        size = -(-len(lines) // pages)
        chunks = [lines[i:i + size] for i in range(0, len(lines), size)]
        while len(chunks) < pages:
            chunks.append([])
    images = []
    number = 0
    for page_no, chunk in enumerate(chunks, start=1):
        image = Image.new("L", PAGE, 255)
        pen = Pen(image, fonts, st["font"])
        W, M = PAGE[0], 90
        y = 90
        if page_no == 1:
            pen.text((M, y), doc["seller"], 44, bold=True)
            pen.text((W - M, y + 6), "TAX INVOICE", 34, bold=True, anchor="ra")
            y += 64
            for text in doc["seller_lines"]:
                pen.text((M, y), text, 23)
                y += 32
            if doc["gstin"]:
                pen.text((M, y), f"GSTIN: {doc['gstin']}", 23, bold=True)
                y += 32
            slug = doc["seller"].split()[0].lower()
            pen.text((M, y), f"accounts@{slug}.example", 21)
            y += 50
            pen.line([(M, y), (W - M, y)], 3)
            y += 26
            top = y
            pen.text((M, y), "Bill to:", 22)
            y += 32
            pen.text((M, y), doc["buyer"], 27, bold=True)
            y += 38
            for text in doc["buyer_lines"]:
                pen.text((M, y), text, 22)
                y += 30
            if doc["buyer_gstin"]:
                pen.text((M, y), f"Buyer GSTIN: {doc['buyer_gstin']}", 22)
                y += 30
            ry = top
            right = [("Invoice No:", doc["number"]), ("Invoice Date:", print_date(doc["day"], st["date_format"]))]
            if doc["due"]:
                right.append(("Due Date:", print_date(doc["due"], st["date_format"])))
            for label, value in right:
                pen.text((W - M - 250, ry), label, 23, anchor="ra")
                pen.text((W - M, ry), value, 23, bold=True, anchor="ra")
                ry += 36
            y = max(y, ry) + 30
        else:
            pen.text((M, y), doc["seller"], 30, bold=True)
            pen.text((W - M, y), f"Invoice No: {doc['number']} (continued)", 23, anchor="ra")
            y += 70
        # the table, ruled
        cols = [M, M + 60, M + 470, M + 610, M + 700, M + 860, W - M]
        heads = ["#", "Description", "HSN/SAC", "Qty", f"Rate ({cur})", f"Amount ({cur})"]
        row_h = 48
        pen.line([(M, y), (W - M, y)], 2)
        for i, head in enumerate(heads):
            if i >= 3:
                pen.text((cols[i + 1] - 10, y + 12), head, 21, bold=True, anchor="ra")
            else:
                pen.text((cols[i] + 10, y + 12), head, 21, bold=True)
        y_top = y
        y += row_h
        pen.line([(M, y), (W - M, y)], 2)
        for line in chunk:
            number += 1
            quantity = line["quantity"]
            qty_text = f"{quantity:g}" if quantity != int(quantity) else str(int(quantity))
            pen.text((cols[0] + 10, y + 12), str(number), 22)
            pen.text((cols[1] + 10, y + 12), line["description"], 22)
            pen.text((cols[2] + 10, y + 12), line["hsn"], 22)
            pen.text((cols[4] - 10, y + 12), qty_text, 22, anchor="ra")
            pen.text((cols[5] - 10, y + 12), fmt(line["unit_price"]), 22, anchor="ra")
            pen.text((cols[6] - 10, y + 12), fmt(line["amount"]), 22, anchor="ra")
            y += row_h
            pen.line([(M, y), (W - M, y)], 1)
        for x in cols:
            pen.line([(x, y_top), (x, y)], 1 if x not in (M, W - M) else 2)
        y += 30
        if page_no < len(chunks):
            pen.text((W - M, y), f"Continued on page {page_no + 1}", 22, anchor="ra")
        else:
            label_x, value_x = W - M - 330, W - M
            rows = [("Subtotal", fmt(doc["subtotal"]), False)]
            rows += [(name, fmt(amount), False) for name, amount in doc["taxes"]]
            mark = f"{cur} " if cur else ""
            rows.append(("Total", f"{mark}{fmt(doc['total'])}", True))
            for label, value, bold in rows:
                pen.text((label_x, y), label, 25 if bold else 23, bold=bold, anchor="ra")
                pen.text((value_x, y), value, 25 if bold else 23, bold=bold, anchor="ra")
                y += 40 if not bold else 50
            pen.line([(label_x - 200, y - 58), (W - M, y - 58)], 1)
            if st["amount_in_words"]:
                y += 10
                pen.text((M, y), "Amount in words: " + amount_in_words(doc["total"]), 21)
                y += 40
            y = max(y + 60, PAGE[1] - 330)
            pen.text((W - M, y), f"For {doc['seller']}", 22, anchor="ra")
            pen.text((W - M, y + 90), "Authorised signatory", 21, anchor="ra")
            pen.text((M, y + 90), "Thank you for your business.", 21)
        pen.text((M, PAGE[1] - 70), "This is a computer-generated invoice.", 18)
        if len(chunks) > 1:
            pen.text((W - M, PAGE[1] - 70), f"Page {page_no} of {len(chunks)}", 18, anchor="ra")
        images.append(image)
    return images


def draw_receipt(doc: dict, fonts: Fonts) -> Image.Image:
    st = doc["style"]
    W, M = 640, 34
    height = 640 + 74 * len(doc["lines"]) + 40 * len(doc["taxes"])
    image = Image.new("L", (W, height), 255)
    pen = Pen(image, fonts, "DejaVuSansMono")
    fmt = lambda v: money(v, st["money"])  # noqa: E731
    y = 40
    pen.text((W // 2, y), doc["seller"].upper(), 30, bold=True, anchor="ma")
    y += 46
    for text in doc["seller_lines"]:
        pen.text((W // 2, y), text, 21, anchor="ma")
        y += 30
    if doc["gstin"]:
        pen.text((W // 2, y), f"GSTIN {doc['gstin']}", 21, anchor="ma")
        y += 30
    y += 10
    pen.text((W // 2, y), "CASH RECEIPT" if doc["pay_mode"] == "Cash" else "RECEIPT", 24, bold=True, anchor="ma")
    y += 42
    pen.text((M, y), f"Bill No: {doc['number']}", 22)
    y += 32
    pen.text((M, y), f"Date: {print_date(doc['day'], st['date_format'])}", 22)
    pen.text((W - M, y), f"{8 + len(doc['number']) % 12:02d}:{len(doc['seller']) * 7 % 60:02d}", 22, anchor="ra")
    y += 36
    pen.text((M, y), "-" * 42, 22)
    y += 30
    for line in doc["lines"]:
        quantity = line["quantity"]
        qty_text = f"{quantity:g}" if quantity != int(quantity) else str(int(quantity))
        pen.text((M, y), line["description"], 22)
        y += 32
        pen.text((M + 30, y), f"{qty_text} x {fmt(line['unit_price'])}", 22)
        pen.text((W - M, y), fmt(line["amount"]), 22, anchor="ra")
        y += 42
    pen.text((M, y), "-" * 42, 22)
    y += 32
    cur = st["currency"]
    rows = []
    if doc["taxes"]:
        rows.append(("Subtotal", fmt(doc["subtotal"]), False))
        rows += [(name, fmt(amount), False) for name, amount in doc["taxes"]]
    rows.append(("TOTAL", f"{cur} {fmt(doc['total'])}".strip(), True))
    for label, value, bold in rows:
        pen.text((M, y), label, 26 if bold else 22, bold=bold)
        pen.text((W - M, y), value, 26 if bold else 22, bold=bold, anchor="ra")
        y += 34 if not bold else 44
    pen.text((M, y), f"Paid by {doc['pay_mode']}", 22)
    y += 44
    pen.text((W // 2, y), "Thank you! Visit again.", 22, anchor="ma")
    y += 50
    return image.crop((0, 0, W, min(height, y + 20)))


# ----------------------------------------------------------------------------- the looks

def solve(matrix: list[list[float]], vector: list[float]) -> list[float]:
    """Gaussian elimination for the 8 perspective coefficients (no numpy needed)."""
    n = len(vector)
    rows = [row[:] + [vector[i]] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(rows[r][col]))
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(n):
            if r != col:
                factor = rows[r][col] / rows[col][col]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[col])]
    return [rows[i][n] / rows[i][i] for i in range(n)]


def perspective_coeffs(dest: list[tuple[float, float]], src: list[tuple[float, float]]) -> list[float]:
    matrix, vector = [], []
    for (x, y), (u, v) in zip(dest, src):
        matrix.append([x, y, 1, 0, 0, 0, -u * x, -u * y])
        vector.append(u)
        matrix.append([0, 0, 0, x, y, 1, -v * x, -v * y])
        vector.append(v)
    return solve(matrix, vector)


def noise(size: tuple[int, int], sigma: float, rng: random.Random) -> Image.Image:
    """Grey noise around 128. Pillow's effect_noise is random each call, so draw it from rng."""
    small = Image.new("L", (max(1, size[0] // 2), max(1, size[1] // 2)))
    small.putdata([max(0, min(255, int(rng.gauss(128, sigma)))) for _ in range(small.size[0] * small.size[1])])
    return small.resize(size, Image.Resampling.NEAREST)


def faded(image: Image.Image, rng: random.Random) -> Image.Image:
    image = ImageEnhance.Contrast(image).enhance(rng.uniform(0.42, 0.55))
    image = ImageEnhance.Brightness(image).enhance(rng.uniform(1.08, 1.16))
    image = image.filter(ImageFilter.GaussianBlur(0.7))
    return ImageChops.add(image, noise(image.size, 10, rng), 1, -128)


def rotated(image: Image.Image, rng: random.Random) -> Image.Image:
    angle = rng.choice([-1, 1]) * rng.uniform(2.0, 6.5)
    return image.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True, fillcolor=238)


def photo(image: Image.Image, rng: random.Random, tilt: bool) -> Image.Image:
    """The page on a table, shot from a little off-centre, with uneven light."""
    w, h = image.size
    canvas = (int(w * 1.22), int(h * 1.16))
    table = rng.choice([(122, 92, 66), (150, 118, 84), (88, 92, 98), (176, 168, 152)])
    background = Image.new("RGB", canvas, table)
    background = ImageChops.add(background, noise(canvas, 14, rng).convert("RGB"), 1, -128)
    cx, cy = (canvas[0] - w) / 2, (canvas[1] - h) / 2
    j = lambda s: rng.uniform(-s, s)  # noqa: E731
    k = 0.045 * w
    dest = [(cx + j(k), cy + j(k)), (cx + w + j(k), cy + j(k)), (cx + w + j(k), cy + h + j(k)), (cx + j(k), cy + h + j(k))]
    if tilt:
        angle = rng.choice([-1, 1]) * rng.uniform(0.04, 0.09)
        mx, my = canvas[0] / 2, canvas[1] / 2
        cos, sin = 1 - angle * angle / 2, angle
        dest = [(mx + (x - mx) * cos - (y - my) * sin, my + (x - mx) * sin + (y - my) * cos) for x, y in dest]
    coeffs = perspective_coeffs(dest, [(0, 0), (w, 0), (w, h), (0, h)])
    paper = Image.merge("RGBA", [image.point(lambda v: min(255, v + 2)), image, image.point(lambda v: max(0, v - 6)),
                                 Image.new("L", image.size, 255)])
    warped = paper.transform(canvas, Image.Transform.PERSPECTIVE, coeffs, Image.Resampling.BICUBIC,
                             fillcolor=(0, 0, 0, 0))
    shadow = Image.new("L", canvas, 0)
    ImageDraw.Draw(shadow).polygon([(x + 14, y + 18) for x, y in dest], fill=150)
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    background.paste((20, 16, 12), (0, 0), shadow)
    background.paste(warped, (0, 0), warped)
    light = Image.linear_gradient("L").resize(canvas).rotate(rng.uniform(0, 360), fillcolor=128)
    light = light.point(lambda v: 185 + v * 70 // 255).filter(ImageFilter.GaussianBlur(40))
    image = ImageChops.multiply(background, Image.merge("RGB", [light, light, light]))
    return image.filter(ImageFilter.GaussianBlur(rng.uniform(0.5, 0.9)))


def apply_look(image: Image.Image, look: list[str], rng: random.Random) -> Image.Image:
    if "faded" in look:
        image = faded(image, rng)
    if "photo" in look:
        return photo(image, rng, "rotated" in look)
    if "rotated" in look:
        image = rotated(image, rng)
    return image


# ----------------------------------------------------------------------------- the plan

def plan(rng: random.Random) -> list[dict]:
    """File type, document type, looks and traps for the 100 documents."""
    specs = []
    for n in range(25):    # photos: 17 receipts, 8 invoices
        look = ["photo"] + (["rotated"] if n % 3 == 0 else []) + (["faded"] if n % 6 == 1 else [])
        specs.append({"ext": "jpg", "doc_type": "receipt" if n < 17 else "invoice", "look": look, "pages": 1})
    png_looks = [["clean"]] * 20 + [["rotated"]] * 12 + [["faded"]] * 9 + [["rotated", "faded"]] * 4
    for n, look in enumerate(png_looks):  # scans: 18 receipts, 27 invoices
        specs.append({"ext": "png", "doc_type": "receipt" if n % 5 in (0, 2) else "invoice", "look": look, "pages": 1})
    for n in range(30):   # PDFs: 5 receipts, 25 invoices (12 of them with 2-3 pages)
        if n < 5:
            specs.append({"ext": "pdf", "doc_type": "receipt", "look": ["clean"], "pages": 1})
            continue
        pages = (2 if n % 3 else 3) if n < 17 else 1
        look = [["clean"], ["faded"], ["rotated"], ["clean"]][n % 4]
        look = look + (["multipage"] if pages > 1 else [])
        if look[0] == "clean" and pages > 1:
            look = ["multipage"]
        specs.append({"ext": "pdf", "doc_type": "invoice", "look": look, "pages": pages})
    rng.shuffle(specs)
    receipts = [i for i, s in enumerate(specs) if s["doc_type"] == "receipt" and s["ext"] != "pdf"]
    for i in rng.sample(receipts, 8):
        specs[i]["no_gstin"] = True
    # the seller's own adding mistake, three in each half (P7 tunes on 1-50 and measures on 51-100)
    can = [i for i, s in enumerate(specs) if not s.get("no_gstin")]
    planted = rng.sample([i for i in can if i < 50], 3) + rng.sample([i for i in can if i >= 50], 3)
    for i in planted:
        specs[i]["planted"] = True
    return specs


def render(doc: dict, spec: dict, fonts: Fonts, rng: random.Random, path: Path) -> int:
    pages = draw_invoice_pages(doc, fonts) if doc["doc_type"] == "invoice" else [draw_receipt(doc, fonts)]
    pages = [apply_look(page, spec["look"], rng) for page in pages]
    if spec["ext"] == "jpg":
        pages[0].convert("RGB").save(path, "JPEG", quality=rng.randint(74, 86), optimize=True)
    elif spec["ext"] == "png":
        pages[0].save(path, "PNG", optimize=True)
    else:
        when = dt.datetime(2026, 11, 1, 9, 0, 0).timetuple()  # fixed, so the bytes repeat
        pages[0].save(path, "PDF", resolution=DPI, save_all=True, append_images=pages[1:],
                      title=path.stem, creationDate=when, modDate=when)
    return len(pages)


def entry(doc_id: str, filename: str, pages: int, spec: dict, doc: dict) -> dict:
    fields, items = truth_of(doc)
    return {"id": doc_id, "file": filename, "pages": pages, "look": spec["look"], "planted": doc["planted"],
            "fields": fields, "line_items": items,
            "printed": {k: doc["style"][k] for k in ("date_format", "money", "currency", "amount_in_words")}}


def check(entries: list[dict]) -> None:
    """Stop if the truth breaks a promise the P7 briefs rely on."""
    problems = []
    planted = [e for e in entries if "total_mismatch" in e["planted"]]
    if len(entries) >= COUNT and len(planted) < 5:
        problems.append("fewer than 5 total_mismatch invoices")
    for e in entries:
        f = e["fields"]
        if set(f) != {"doc_type", "seller_name", "seller_gstin", "invoice_number", "invoice_date", "due_date",
                      "buyer_name", "subtotal", "tax_total", "total"}:
            problems.append(f"{e['id']}: wrong field names")
        if not 1 <= len(e["line_items"]) <= 12:
            problems.append(f"{e['id']}: {len(e['line_items'])} line items")
        if any(abs(i["quantity"] * i["unit_price"] - i["amount"]) > 0.0051 for i in e["line_items"]):
            problems.append(f"{e['id']}: a line amount is not quantity times unit price")
        if abs(sum(i["amount"] for i in e["line_items"]) - f["subtotal"]) > 0.0051:
            problems.append(f"{e['id']}: lines do not add up to the subtotal")
        adds_up = abs(f["subtotal"] + f["tax_total"] - f["total"]) <= 0.05
        if adds_up == ("total_mismatch" in e["planted"]):
            problems.append(f"{e['id']}: total and planted tag disagree")
        if f["subtotal"] and not any(abs(f["tax_total"] / f["subtotal"] - r) <= 0.005 for r in TAX_RATES):
            problems.append(f"{e['id']}: tax rate not in TAX_RATES")
        if f["seller_gstin"] is not None and not GSTIN_PATTERN.fullmatch(f["seller_gstin"]):
            problems.append(f"{e['id']}: bad GSTIN")
        day = dt.date.fromisoformat(f["invoice_date"])
        if not FIRST_DAY <= day <= LAST_DAY:
            problems.append(f"{e['id']}: date out of range")
        if f["due_date"] and not 0 <= (dt.date.fromisoformat(f["due_date"]) - day).days <= 120:
            problems.append(f"{e['id']}: due date out of range")
        if f["doc_type"] == "receipt" and (f["due_date"] or f["buyer_name"]):
            problems.append(f"{e['id']}: a receipt with a due date or buyer")
        if not set(e["look"]) <= set(LOOKS) or ("clean" in e["look"] and len(e["look"]) > 1):
            problems.append(f"{e['id']}: bad look tags {e['look']}")
    if problems:
        sys.exit("make_invoices.py check failed (tell your mentor): " + "; ".join(problems[:10]))


def build(student: str, out: Path, samples: bool = False) -> list[dict]:
    rng = random.Random("invoicescan:" + student.strip().lower())
    fonts = Fonts()
    if samples:
        specs = [{"ext": "jpg", "doc_type": "receipt", "look": ["photo"], "pages": 1, "name": "sample-1"},
                 {"ext": "png", "doc_type": "invoice", "look": ["rotated", "faded"], "pages": 1, "name": "sample-2"},
                 {"ext": "pdf", "doc_type": "invoice", "look": ["multipage"], "pages": 2, "name": "sample-3",
                  "planted": True}]
    else:
        specs = plan(rng)
    out.mkdir(parents=True, exist_ok=True)
    entries = []
    for n, spec in enumerate(specs, start=1):
        doc_id = spec.get("name", f"inv-{n:03d}")
        doc = make_document(rng, spec["doc_type"], spec["pages"], spec.get("planted", False), spec.get("no_gstin", False))
        filename = f"{doc_id}.{spec['ext']}"
        pages = render(doc, spec, fonts, rng, out / filename)
        entries.append(entry(doc_id, filename, pages, spec, doc))
        if n % 10 == 0:
            print(f"  {n} of {len(specs)}", flush=True)
    check(entries)
    truth = {"student": student.strip().lower() if not samples else "sample", "tax_rates": TAX_RATES,
             "invoices": entries}
    (out / "truth.json").write_text(json.dumps(truth, indent=2, ensure_ascii=False) + "\n", encoding="utf-8",
                                    newline="\n")
    return entries


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write 100 synthetic invoices and receipts and truth.json.")
    parser.add_argument("--student", help="your student id (your portal id)")
    parser.add_argument("--out", default="~/genai-data/invoices", help="folder to write into (default: ~/genai-data/invoices)")
    parser.add_argument("--samples", action="store_true", help="kit maintainers: write the three sample files instead")
    args = parser.parse_args(argv)
    if not args.samples and not (args.student or "").strip():
        sys.exit("--student is required: give your student id.")
    out = Path(args.out).expanduser()
    print(f"Writing to {out.as_posix()} ...", flush=True)
    entries = build(args.student or "sample", out, samples=args.samples)
    kinds = {k: sum(e["fields"]["doc_type"] == k for e in entries) for k in ("invoice", "receipt")}
    exts = {x: sum(e["file"].endswith(x) for e in entries) for x in (".jpg", ".png", ".pdf")}
    planted = sum(bool(e["planted"]) for e in entries)
    multi = sum(e["pages"] > 1 for e in entries)
    print(f"wrote {len(entries)} invoices and truth.json")
    print(f"  {kinds['invoice']} invoices, {kinds['receipt']} receipts; {exts['.jpg']} jpg, {exts['.png']} png, "
          f"{exts['.pdf']} pdf ({multi} with more than one page); {planted} planted total_mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
