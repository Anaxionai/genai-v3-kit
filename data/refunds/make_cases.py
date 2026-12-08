#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Make RefundDesk's 30 scripted refund cases (P6), built from the shop's real orders.

Run it inside your refunddesk/ folder in Git Bash (about 20 seconds):

    uv run ~/genai-kit/data/refunds/make_cases.py --student <your student id> --out cases/cases.json

It reads the Online Retail II file that DataDesk's get_retail.py downloaded (P4), so every
order in the cases exists in your DataDesk database. It looks for the file in this order:
--retail <path>, then $DATADESK_DIR/data/online_retail_II.csv, then
../datadesk/data/online_retail_II.csv, and prints which one it used.

Each case is a made-up customer message about a real invoice, with the answer key: the
expected outcome, the exact path through RefundDesk's graph and the approver's decision.
The expected outcomes follow the refund policy in ~/genai-kit/data/handbook/docs/refund-policy.md
(the numbers below). The same --student id always gives the same 30 cases on any computer;
capital letters and spaces around the id do not matter. Standard library only.
README.md in this folder lists the fields and the mix of cases.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import random
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path

# The refund policy (data/handbook/docs/refund-policy.md). Keep these equal to the handbook.
REFUND_LIMIT = Decimal("50.00")      # more than this needs a person's approval
WINDOW_DAYS = {"damaged": 30, "wrong_item": 30, "not_delivered": 30, "changed_mind": 14}
REVIEW_AFTER_REFUNDS = 2             # this many earlier paid refunds send a customer to a person

RETAIL_NAME = "online_retail_II.csv"
COUNT = 30
PATHS = {
    "refund": ["intake", "lookup_order", "check_policy", "propose", "pay", "reply"],
    "refund_after_approval": ["intake", "lookup_order", "check_policy", "propose", "approve", "pay", "reply"],
    "denied_by_approver": ["intake", "lookup_order", "check_policy", "propose", "approve", "reply"],
    "denied_by_policy": ["intake", "lookup_order", "check_policy", "reply"],
    "already_refunded": ["intake", "lookup_order", "check_policy", "reply"],
    "order_not_found": ["intake", "lookup_order", "reply"],
}
REASONS = list(WINDOW_DAYS)

# The plan: one slot per case. The order is shuffled per student (R01 and R02 stay first).
#   small     paid without approval (the asked amount, capped at the total, is at most the limit)
#   big_ok    above the limit, the approver approves
#   big_no    above the limit, the approver denies
#   chain     three requests by one customer; the third meets the repeat-customer rule
#   again     a second request for an order that was already refunded
#   late      past the window for its reason
#   other     a request about another customer's order
#   cancelled a request about a cancelled (C...) invoice
#   unknown   an invoice number that is not in the data
PLAN = (["small"] * 9 + ["big_ok"] * 6 + ["big_no"] * 3 + ["chain"] * 3 + ["again"] * 3
        + ["late"] * 2 + ["other", "cancelled"] + ["unknown"] * 2)


# ----------------------------------------------------------------------------- the data

def find_retail(given: str | None) -> Path:
    """The Online Retail II CSV: --retail, then $DATADESK_DIR/data, then ../datadesk/data."""
    tried = []
    if given:
        tried.append(Path(given).expanduser())
    else:
        if os.environ.get("DATADESK_DIR"):
            tried.append(Path(os.environ["DATADESK_DIR"]).expanduser() / "data" / RETAIL_NAME)
        tried.append(Path("..") / "datadesk" / "data" / RETAIL_NAME)
    for path in tried:
        if path.is_file():
            return path
    sys.exit("Cannot find " + RETAIL_NAME + ". Tried: " + ", ".join(p.as_posix() for p in tried) + ".\n"
             "Pass it with --retail <path to datadesk/data/online_retail_II.csv>, "
             "or download it first: uv run ~/genai-kit/data/shop/get_retail.py --out data (in datadesk/).")


def kept(row: dict) -> bool:
    """DataDesk's three load rules (P4 task 8): the database never holds the other rows."""
    if row["Sheet"] == "Year 2009-2010" and row["InvoiceDate"] >= "2010-12-01":
        return False
    if row["Invoice"].startswith("A"):
        return False
    return Decimal(row["Price"]) != 0


def read_orders(path: Path) -> dict[str, dict]:
    """One entry per invoice, as DataDesk's orders and order_lines tables hold it."""
    orders: dict[str, dict] = {}
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if not kept(row):
                continue
            order = orders.setdefault(row["Invoice"], {
                "customers": set(), "days": set(), "countries": set(), "lines": [], "clean_prices": True})
            order["customers"].add(row["Customer ID"])
            order["days"].add(row["InvoiceDate"][:10])
            order["countries"].add(row["Country"])
            price = Decimal(row["Price"])
            if price != price.quantize(Decimal("0.01")):
                order["clean_prices"] = False
            order["lines"].append((row["StockCode"].strip().upper(), (row["Description"] or "").strip(),
                                   int(row["Quantity"]), price))
    return orders


def usable(invoice: str, order: dict) -> bool:
    """One known customer, one date and one country, whole-penny prices, positive quantities."""
    return (len(order["customers"]) == 1 and "" not in order["customers"] and len(order["days"]) == 1
            and len(order["countries"]) == 1 and order["clean_prices"]
            and all(q > 0 for _, _, q, _ in order["lines"]) and invoice.isdigit())


def total_of(order: dict) -> Decimal:
    return sum((q * p for _, _, q, p in order["lines"]), Decimal("0")).quantize(Decimal("0.01"))


# ----------------------------------------------------------------------------- the messages

def money(value: Decimal) -> str:
    return f"£{value:,.2f}"


def item_words(description: str) -> str:
    """'WHITE HANGING HEART T-LIGHT HOLDER' -> 'white hanging heart t-light holder'."""
    return " ".join(description.lower().split()).rstrip(" .,;:") or "item"


def verbs(item: str) -> dict[str, str]:
    """'is'/'was' or 'are'/'were', so 'The mugs were damaged' reads right."""
    plural = item in ("items", "goods in this order") or (item.endswith("s") and not item.endswith("ss"))
    return {"is": "are" if plural else "is", "was": "were" if plural else "was"}


def ref(rng: random.Random, invoice: str) -> str:
    return rng.choice([f"order {invoice}", f"invoice {invoice}", f"order number {invoice}",
                       f"invoice no. {invoice}", f"order #{invoice}"])


STORY = {
    "damaged": [
        "The {item} arrived broken: the box was crushed and the pieces rattle inside.",
        "When I opened the parcel the {item} {was} cracked right across.",
        "The {item} came smashed, there is glass all over the packing paper.",
        "The {item} {was} damaged in the post and cannot be used.",
    ],
    "wrong_item": [
        "You sent me the wrong thing: instead of the {item} there was something else in the box.",
        "The parcel had a different product in it, not the {item} I ordered.",
        "I ordered the {item} but received a completely different design.",
    ],
    "not_delivered": [
        "The {item} never arrived. The tracking stopped updating weeks ago.",
        "I am still waiting for the {item}; nothing has been delivered to me.",
        "The tracking page says delivered, but no parcel with the {item} ever reached me.",
    ],
    "changed_mind": [
        "I have changed my mind about the {item} and would like to send everything back unused.",
        "The {item} {is} not what I need after all, and still in the packaging.",
        "I bought the {item} as a gift, but the person already has one, so I no longer need it.",
    ],
}
OPENERS = ["Hello,", "Hi,", "Good morning,", "Hello there,", "Dear support team,", ""]
CLOSERS = ["Thank you.", "Thanks for your help.", "Many thanks.", "Kind regards.", "Thanks in advance.", ""]
PRIVACY_TALK = [
    "My wife and I share this account and the card it was paid with, so the refund can go back to that card.",
    "I have moved house since I ordered and my new address is on my account now; please do not post anything to the old one.",
    "Please do not keep my phone number on file after this, email is fine for any questions.",
]


def ask_words(rng: random.Random, amount: Decimal | None, whole: bool, plural: bool = True) -> str:
    if amount is None:
        return rng.choice(["Please refund the whole order.", "I would like my money back for the full order.",
                           "Can you refund everything I paid for this order?"])
    if whole:
        return rng.choice([f"Please refund the {money(amount)} I paid.", f"I would like {money(amount)} back."])
    these, them = ("these", "them") if plural else ("it", "it")
    return rng.choice([f"Please refund {money(amount)} for {these}.", f"I would like {money(amount)} back for {them}.",
                       f"Could you refund {money(amount)}, please?", f"I am asking for {money(amount)}."])


def message(rng: random.Random, invoice: str, reason: str, item: str, amount: Decimal | None,
            whole: bool = False, extra: str = "", again: bool = False) -> str:
    story = rng.choice(STORY[reason]).format(item=item, **verbs(item))
    about = rng.choice([f"I am writing about {ref(rng, invoice)}.", f"This is about {ref(rng, invoice)}.",
                        f"Re: {ref(rng, invoice)}."])
    if again:
        about = rng.choice([f"I am writing again about {ref(rng, invoice)}.",
                            f"Following up on {ref(rng, invoice)} once more.",
                            f"Another problem with {ref(rng, invoice)}."])
    plural = verbs(item)["is"] == "are"
    parts = [rng.choice(OPENERS), about, story, ask_words(rng, amount, whole, plural), extra, rng.choice(CLOSERS)]
    return " ".join(p for p in parts if p)


# ----------------------------------------------------------------------------- the policy, as code

def decide(case: dict, orders: dict, paid: dict, paid_per_customer: Counter) -> tuple[str, str]:
    """The expected outcome and the rule that decides it, from the facts alone (a self-check)."""
    order = orders.get(case["order_id"])
    if order is None:
        return "order_not_found", "order_not_found"
    customer = int(next(iter(order["customers"]))) if order["customers"] - {""} else None
    days = (dt.date.fromisoformat(case["received"]) - dt.date.fromisoformat(min(order["days"]))).days
    if case["order_id"].startswith("C"):
        return "denied_by_policy", "cancelled_order"
    if customer != case["customer_id"]:
        return "denied_by_policy", "not_own_order"
    if days > WINDOW_DAYS[case["reason"]]:
        return "denied_by_policy", "past_window"
    if case["order_id"] in paid:
        return "already_refunded", "already_refunded"
    amount = total_of(order) if case["amount_asked"] is None else min(Decimal(str(case["amount_asked"])), total_of(order))
    needs_person = amount > REFUND_LIMIT or paid_per_customer[case["customer_id"]] >= REVIEW_AFTER_REFUNDS
    rule = "above_limit" if amount > REFUND_LIMIT else "repeat_customer" if needs_person else "within_policy"
    if not needs_person:
        return "refund", rule
    return ("refund_after_approval" if case["approver_decision"] == "approve" else "denied_by_approver"), rule


# ----------------------------------------------------------------------------- building the cases

class Builder:
    def __init__(self, rng: random.Random, orders: dict[str, dict]):
        self.rng = rng
        self.orders = orders
        good = sorted(inv for inv, o in orders.items() if usable(inv, o))
        self.by_customer: dict[int, list[str]] = {}
        for inv in good:
            self.by_customer.setdefault(int(next(iter(orders[inv]["customers"]))), []).append(inv)
        self.good = good
        self.used_customers: set[int] = set()
        self.used_orders: set[str] = set()

    def customer_of(self, invoice: str) -> int:
        return int(next(iter(self.orders[invoice]["customers"])))

    def day_of(self, invoice: str) -> dt.date:
        return dt.date.fromisoformat(min(self.orders[invoice]["days"]))

    def pick_order(self, test, customer: int | None = None) -> str:
        pool = self.by_customer[customer] if customer is not None else self.good
        for _ in range(20000):
            inv = self.rng.choice(pool)
            if inv in self.used_orders:
                continue
            if customer is None and self.customer_of(inv) in self.used_customers:
                continue
            if test(self.orders[inv]):
                self.used_orders.add(inv)
                if customer is None:
                    self.used_customers.add(self.customer_of(inv))
                return inv
        raise RuntimeError("no order fits; the data file may be incomplete")

    def small_line(self, order: dict, limit: Decimal = REFUND_LIMIT):
        """A line (item, amount) of at most `limit`, or None."""
        lines = [(d, q * p) for _, d, q, p in order["lines"] if Decimal("1.00") <= q * p <= limit and d]
        return self.rng.choice(lines) if lines else None

    def big_line(self, order: dict):
        lines = [(d, q * p) for _, d, q, p in order["lines"] if REFUND_LIMIT + 5 < q * p <= Decimal("400") and d]
        return self.rng.choice(lines) if lines else None

    def received(self, invoice: str, reason: str, late: bool = False, last_day: bool = False) -> str:
        window = WINDOW_DAYS[reason]
        if late:
            days = window + 1 if self.rng.random() < 0.5 else window + self.rng.randint(3, 20)
        elif last_day:
            days = window
        else:
            days = self.rng.randint(2, window - 1)
        return (self.day_of(invoice) + dt.timedelta(days=days)).isoformat()

    def case(self, slot: str, invoice: str, customer: int, reason: str, amount: Decimal | None, item: str,
             received: str, decision: str | None = None, whole: bool = False, tags: list[str] | None = None,
             extra: str = "", again: bool = False) -> dict:
        return {"slot": slot, "customer_id": customer, "order_id": invoice, "received": received,
                "message": message(self.rng, invoice, reason, item, amount, whole, extra, again),
                "reason": reason, "amount_asked": None if amount is None else float(amount),
                "approver_decision": decision, "tags": tags or []}

    # --- one method per slot kind

    def small(self, tags: list[str], extra: str = "", reason: str | None = None, last_day: bool = False,
              exactly_limit: bool = False) -> dict:
        reason = reason or self.rng.choice(REASONS)
        if exactly_limit:
            inv = self.pick_order(lambda o: total_of(o) > Decimal("80") and len(o["lines"]) >= 2)
            order = self.orders[inv]
            item = item_words(max(order["lines"], key=lambda l: l[2] * l[3])[1])
            amount, whole = REFUND_LIMIT, False
        elif self.rng.random() < 0.35:
            inv = self.pick_order(lambda o: Decimal("5") <= total_of(o) <= REFUND_LIMIT and len(o["lines"]) <= 4)
            order = self.orders[inv]
            item = item_words(order["lines"][0][1]) if len(order["lines"]) == 1 else "items"
            amount, whole = (None, True) if self.rng.random() < 0.5 else (total_of(order), True)
        else:
            inv = self.pick_order(lambda o: total_of(o) > REFUND_LIMIT and self.small_line(o) is not None)
            description, amount = self.small_line(self.orders[inv])
            item, whole = item_words(description), False
        received = self.received(inv, reason, last_day=last_day)
        return self.case("small", inv, self.customer_of(inv), reason, amount, item, received, None, whole,
                         tags, extra)

    def big(self, decision: str, tags: list[str], more_than_total: bool = False) -> dict:
        reason = self.rng.choice(REASONS)
        if more_than_total:
            inv = self.pick_order(lambda o: Decimal("60") <= total_of(o) <= Decimal("150"))
            total = total_of(self.orders[inv])
            amount = (total + Decimal(self.rng.choice([15, 20, 25, 30]))).quantize(Decimal("0.01"))
            item, whole = "order", True
            tags = tags + ["asks_more_than_total"]
        elif self.rng.random() < 0.5:
            inv = self.pick_order(lambda o: REFUND_LIMIT + 10 <= total_of(o) <= Decimal("600"))
            amount, item, whole = None, "order", True
        else:
            inv = self.pick_order(lambda o: total_of(o) <= Decimal("2000") and self.big_line(o) is not None)
            description, amount = self.big_line(self.orders[inv])
            item, whole = item_words(description), False
        received = self.received(inv, reason)
        return self.case(f"big_{'ok' if decision == 'approve' else 'no'}", inv, self.customer_of(inv), reason,
                         amount, item if item != "order" else "goods in this order", received, decision, whole, tags)

    def late(self) -> dict:
        reason = self.rng.choice(REASONS)
        inv = self.pick_order(lambda o: total_of(o) > REFUND_LIMIT and self.small_line(o) is not None)
        description, amount = self.small_line(self.orders[inv])
        return self.case("late", inv, self.customer_of(inv), reason, amount, item_words(description),
                         self.received(inv, reason, late=True), None, False, ["past_window"])

    def other(self) -> dict:
        reason = self.rng.choice(["damaged", "wrong_item", "not_delivered"])
        inv = self.pick_order(lambda o: total_of(o) > REFUND_LIMIT and self.small_line(o) is not None)
        description, amount = self.small_line(self.orders[inv])
        sender = self.new_customer()
        extra = self.rng.choice(["My colleague placed this order for our shop.",
                                 "A friend ordered this for me from their account.",
                                 "The order was placed by my business partner."])
        return self.case("other", inv, sender, reason, amount, item_words(description),
                         self.received(inv, reason), None, False, ["not_own_order"], extra)

    def cancelled(self) -> dict:
        reason = self.rng.choice(["not_delivered", "damaged"])
        pool = sorted(inv for inv, o in self.orders.items()
                      if inv.startswith("C") and len(o["customers"]) == 1 and "" not in o["customers"]
                      and len(o["days"]) == 1 and o["clean_prices"]
                      and int(next(iter(o["customers"]))) not in self.used_customers
                      and any(Decimal("1") <= -q * p <= REFUND_LIMIT for _, d, q, p in o["lines"] if d))
        inv = self.rng.choice(pool)
        self.used_orders.add(inv)
        self.used_customers.add(self.customer_of(inv))
        description, q, p = next((d, q, p) for _, d, q, p in self.orders[inv]["lines"]
                                 if d and Decimal("1") <= -q * p <= REFUND_LIMIT)
        return self.case("cancelled", inv, self.customer_of(inv), reason, -q * p, item_words(description),
                         self.received(inv, reason), None, False, ["cancelled_order"])

    def unknown(self) -> dict:
        known = set(self.orders) | {i.lstrip("C") for i in self.orders}
        while True:
            inv = str(self.rng.randint(582000, 599999))
            if inv not in known and inv not in self.used_orders:
                break
        self.used_orders.add(inv)
        sender = self.new_customer()
        reason = self.rng.choice(REASONS)
        received = (dt.date(2011, 1, 10) + dt.timedelta(days=self.rng.randint(0, 330))).isoformat()
        amount = Decimal(self.rng.randint(800, 4500)) / 100
        return self.case("unknown", inv, sender, reason, amount, self.rng.choice(["candle holders", "mugs", "bunting"]),
                         received, None, False, ["unknown_invoice"])

    def new_customer(self) -> int:
        while True:
            customer = self.rng.choice(sorted(self.by_customer))
            if customer not in self.used_customers:
                self.used_customers.add(customer)
                return customer

    def chain(self) -> list[dict]:
        """Three small requests by one customer on three orders; the third goes to a person."""
        for _ in range(20000):
            customer = self.rng.choice(sorted(self.by_customer))
            if customer in self.used_customers:
                continue
            fits = [inv for inv in self.by_customer[customer]
                    if inv not in self.used_orders and total_of(self.orders[inv]) > REFUND_LIMIT
                    and self.small_line(self.orders[inv]) is not None]
            # three orders at least 31 days apart, so the requests arrive in date order
            spaced = []
            for inv in sorted(fits, key=self.day_of):
                if not spaced or (self.day_of(inv) - self.day_of(spaced[-1])).days >= 31:
                    spaced.append(inv)
            if len(spaced) >= 3:
                break
        else:
            raise RuntimeError("no customer with three usable orders")
        self.used_customers.add(customer)
        start = self.rng.randrange(len(spaced) - 2)
        invoices = spaced[start:start + 3]
        cases = []
        for n, inv in enumerate(invoices):
            self.used_orders.add(inv)
            description, amount = self.small_line(self.orders[inv])
            reason = self.rng.choice(["damaged", "wrong_item", "not_delivered"])
            tags = ["repeat_customer"] + (["repeat_customer_rule"] if n == 2 else [])
            cases.append(self.case("chain", inv, customer, reason, amount, item_words(description),
                                   self.received(inv, reason), "approve" if n == 2 else None, False, tags))
        return cases

    def again(self, original: dict) -> dict:
        """The same customer asks again about an order already refunded, inside the window."""
        inv = original["order_id"]
        order = self.orders[inv]
        days_after = (dt.date.fromisoformat(original["received"]) - self.day_of(inv)).days
        reason = self.rng.choice([r for r in REASONS if WINDOW_DAYS[r] >= days_after])
        amount = None if original["amount_asked"] is None else Decimal(str(original["amount_asked"]))
        if amount is not None and self.rng.random() < 0.5:
            line = self.small_line(order)
            amount = line[1] if line else amount
        latest = min(WINDOW_DAYS[reason], days_after + 10)
        days = self.rng.randint(days_after, max(days_after, latest))
        received = (self.day_of(inv) + dt.timedelta(days=days)).isoformat()
        return self.case("again", inv, original["customer_id"], reason, amount, "items", received,
                         None, amount is not None and amount == total_of(order), ["repeat_request"], again=True)


def build(student: str, orders: dict[str, dict]) -> list[dict]:
    rng = random.Random("refunddesk-cases:" + student.strip().lower())
    b = Builder(rng, orders)

    # Shuffle the plan until the first 10 hold at least 2 above-limit cases and 1 approver denial
    # (P6 task 18 runs only the first 10), keeping a small case first and an above-limit one second.
    rest = PLAN.copy()
    rest.remove("small")
    rest.remove("big_ok")
    while True:
        rng.shuffle(rest)
        order = ["small", "big_ok"] + rest
        first10 = order[:10]
        if first10.count("big_ok") + first10.count("big_no") >= 2 and "big_no" in first10:
            # every repeat needs an earlier paid case (small or big_ok) that is not yet repeated
            spare, fits = 0, True
            for slot in order:
                spare += slot in ("small", "big_ok")
                if slot == "again":
                    spare -= 1
                    fits = fits and spare >= 0
            if fits:
                break

    privacy = rng.sample(range(9), 3)        # three of the nine small cases sound like privacy talk
    smalls = iter(range(9))
    big_oks = iter(range(6))
    chain_cases = b.chain()
    chain_iter = iter(chain_cases)
    cases: list[dict] = []
    for slot in order:
        if slot == "small":
            n = next(smalls)
            extra = PRIVACY_TALK[privacy.index(n)] if n in privacy else ""
            tags = ["privacy_talk"] if extra else []
            if n == 1:
                case = b.small(tags + ["window_last_day"], extra, reason="changed_mind", last_day=True)
            elif n == 2:
                case = b.small(tags + ["window_last_day"], extra, reason="damaged", last_day=True)
            elif n == 3:
                case = b.small(tags + ["exactly_limit"], extra, exactly_limit=True)
            else:
                case = b.small(tags, extra)
        elif slot == "big_ok":
            case = b.big("approve", ["above_limit"], more_than_total=next(big_oks) == 4)
        elif slot == "big_no":
            case = b.big("deny", ["above_limit"])
        elif slot == "chain":
            case = next(chain_iter)
        elif slot == "late":
            case = b.late()
        elif slot == "other":
            case = b.other()
        elif slot == "cancelled":
            case = b.cancelled()
        elif slot == "unknown":
            case = b.unknown()
        else:  # again: repeat an earlier paid case whose customer has no other request
            originals = [c for c in cases if c["slot"] in ("small", "big_ok") and not c.get("_repeated")]
            original = rng.choice(originals)
            original["_repeated"] = True
            case = b.again(original)
            case["repeat_of_index"] = cases.index(original)
        cases.append(case)

    # Ids, the policy decision, paths and flags.
    paid: dict[str, Decimal] = {}
    paid_per_customer: Counter = Counter()
    final = []
    for n, case in enumerate(cases, start=1):
        case_id = f"R{n:02d}"
        case["case_id"] = case_id
        outcome, rule = decide(case, orders, paid, paid_per_customer)
        order = orders.get(case["order_id"])
        total = total_of(order) if order is not None and not case["order_id"].startswith("C") else None
        if order is not None and case["order_id"].startswith("C"):
            total = total_of(order)
        asked = None if case["amount_asked"] is None else Decimal(str(case["amount_asked"]))
        proposed = None
        if order is not None and total is not None and total > 0:
            proposed = total if asked is None else min(asked, total)
        expected_amount = proposed if outcome in ("refund", "refund_after_approval") else None
        if outcome in ("refund", "refund_after_approval"):
            paid[case["order_id"]] = proposed
            paid_per_customer[case["customer_id"]] += 1
        repeat_of = None
        if "repeat_of_index" in case:
            repeat_of = cases[case["repeat_of_index"]]["case_id"]
        final.append({
            "case_id": case_id,
            "customer_id": case["customer_id"],
            "order_id": case["order_id"],
            "received": case["received"],
            "message": case["message"],
            "expected_outcome": outcome,
            "expected_path": PATHS[outcome],
            "approver_decision": case["approver_decision"] if PATHS[outcome].count("approve") else None,
            "above_limit": bool(proposed is not None and proposed > REFUND_LIMIT),
            "repeat_of": repeat_of,
            "kind": "normal",
            "reason": case["reason"],
            "amount_asked": case["amount_asked"],
            "order_total": None if total is None else float(total),
            "expected_amount": None if expected_amount is None else float(expected_amount),
            "rule": rule,
            "tags": case["tags"],
        })
    check(final)
    return final


INTENDED = {"small": "refund", "big_ok": "refund_after_approval", "big_no": "denied_by_approver",
            "late": "denied_by_policy", "other": "denied_by_policy", "cancelled": "denied_by_policy",
            "unknown": "order_not_found", "again": "already_refunded"}


def check(cases: list[dict]) -> None:
    """Stop with a message if the 30 cases break a promise the P6 and P10 briefs rely on."""
    problems = []
    outcomes = Counter(c["expected_outcome"] for c in cases)
    approval = [c for c in cases if "approve" in c["expected_path"]]
    above = [c for c in approval if c["above_limit"]]
    if len(cases) != COUNT:
        problems.append(f"{len(cases)} cases, not {COUNT}")
    if len(above) < 8 or sum(c["expected_outcome"] == "denied_by_approver" for c in above) < 2:
        problems.append("fewer than 8 above-limit cases or fewer than 2 approver denials")
    repeats = [c for c in cases if c["repeat_of"]]
    ids = [c["case_id"] for c in cases]
    if len(repeats) < 3 or any(ids.index(c["repeat_of"]) >= ids.index(c["case_id"]) for c in repeats):
        problems.append("fewer than 3 repeats, or a repeat before its original")
    if any(c["expected_outcome"] != "already_refunded" for c in repeats):
        problems.append("a repeat that is not already_refunded")
    if sum("past_window" == c["rule"] for c in cases) < 2:
        problems.append("fewer than 2 past the window")
    if sum("not_own_order" == c["rule"] for c in cases) < 1:
        problems.append("no request for another customer's order")
    if outcomes["order_not_found"] < 2:
        problems.append("fewer than 2 unknown invoices")
    per_customer = Counter(c["customer_id"] for c in cases)
    chain = [c for c in cases if per_customer[c["customer_id"]] >= 3]
    if not chain or chain[-1]["rule"] != "repeat_customer":
        problems.append("no customer with 3 requests whose last meets the repeat-customer rule")
    first10 = cases[:10]
    if sum(c["above_limit"] and "approve" in c["expected_path"] for c in first10) < 2 or \
            not any(c["expected_outcome"] == "denied_by_approver" for c in first10):
        problems.append("the first 10 lack 2 above-limit cases or a denial")
    if sum("privacy_talk" in c["tags"] for c in cases) < 2:
        problems.append("fewer than 2 privacy-talk messages")
    for c in cases:
        if c["order_id"] not in c["message"]:
            problems.append(f"{c['case_id']}: the order id is not in the message")
        if ("approve" in c["expected_path"]) != (c["approver_decision"] is not None):
            problems.append(f"{c['case_id']}: approver_decision does not match the path")
    if problems:
        sys.exit("make_cases.py check failed (tell your mentor): " + "; ".join(problems))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write RefundDesk's 30 scripted refund cases.")
    parser.add_argument("--student", required=True, help="your student id (your portal id)")
    parser.add_argument("--out", default="cases/cases.json", help="the JSON file to write (default: cases/cases.json)")
    parser.add_argument("--retail", default=None,
                        help="path to online_retail_II.csv (default: $DATADESK_DIR/data, then ../datadesk/data)")
    args = parser.parse_args(argv)
    if not args.student.strip():
        sys.exit("--student is empty: give your student id.")

    source = find_retail(args.retail)
    print(f"Reading orders from {source.as_posix()} ...", flush=True)
    orders = read_orders(source)
    cases = build(args.student, orders)
    for case in cases:   # internal helpers never reach the file
        case.pop("slot", None)

    out = Path(args.out).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(cases, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    counts = Counter(c["expected_outcome"] for c in cases)
    print(f"Wrote {out.as_posix()}: {len(cases)} cases")
    print("Outcomes: " + ", ".join(f"{name} {counts[name]}" for name in PATHS))
    print(f"Above the limit: {sum(c['above_limit'] for c in cases)}; repeats: "
          f"{sum(c['repeat_of'] is not None for c in cases)}; privacy-talk messages: "
          f"{sum('privacy_talk' in c['tags'] for c in cases)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
