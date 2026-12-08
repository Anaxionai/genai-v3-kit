# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""make_spam.py: make 1,000 synthetic text messages labelled spam or ham (not spam).

    uv run python ~/genai-kit/data/spam/make_spam.py --student <your student id> --out data/messages.json
    uv run python make_spam.py --self-test

Writes a JSON list of {"id": "M0001", "text": ..., "label": "spam" | "ham"}.
The same --student id always gives the same messages. Every message is made up:
no real names, numbers, links or companies. See README.md in this folder.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path

SPAM_SHARE = 0.30
HARD_SHARE = 0.10  # ham that sounds like spam and spam that sounds like ham

FIRST = ["Sam", "Alex", "Jordan", "Robin", "Kim", "Max", "Charlie", "Taylor", "Jamie", "Casey", "Drew", "Morgan"]
PLACES = ["the cafe", "the station", "the library", "the gym", "the park", "the office", "the market", "college"]
TIMES = ["6", "7", "half 7", "8", "noon", "5:30", "9:15", "4", "1"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
ITEMS = ["milk", "bread", "eggs", "rice", "the charger", "my keys", "the umbrella", "your jacket", "the notes"]
SHOPS = ["MegaDeals", "PrizeHub", "LuckyBox", "QuickCash", "SuperSaver", "TopRewards", "WinZone"]
LINKS = ["bit-prize.example/claim", "win-now.example", "claim-gift.example/x", "cash-fast.example/apply",
         "secure-verify.example/login", "parcel-fee.example/pay", "deal-zone.example/vip"]
AMOUNTS = ["₹5,000", "₹10,000", "₹25,000", "₹50,000", "₹1,00,000", "₹2,50,000"]


def pick(rng: random.Random, options):
    return options[rng.randrange(len(options))]


def slots(rng: random.Random) -> dict[str, str]:
    return {
        "name": pick(rng, FIRST), "place": pick(rng, PLACES), "time": pick(rng, TIMES), "day": pick(rng, DAYS),
        "item": pick(rng, ITEMS), "shop": pick(rng, SHOPS), "link": pick(rng, LINKS), "amount": pick(rng, AMOUNTS),
        "code": f"{rng.randrange(1000, 9999)}", "pct": pick(rng, ["50", "60", "70", "80", "90"]),
        "n": str(rng.randrange(2, 9)), "hrs": str(rng.randrange(2, 48)),
    }


HAM = [
    ["Hey {name}, are we still meeting at {place} at {time}?", "Running {n} minutes late, sorry!",
     "See you at {place} at {time}.", "Can you grab {item} on your way home?",
     "I left {item} at {place}, can you check?", "Thanks for yesterday, it was great to catch up."],
    ["Mum says dinner is at {time} on {day}.", "Did you finish the assignment for {day}?",
     "The meeting moved to {day} at {time}.", "Happy birthday {name}! Have a lovely day.",
     "Call me when you get this.", "I'm at {place}, where are you?"],
    ["Can you send me the notes from {day}'s class?", "Your table at {place} is booked for {time}.",
     "Reminder: dentist on {day} at {time}.", "The bus is late again, I'll be there by {time}.",
     "Good luck with the interview on {day}!", "Did you lock the door this morning?"],
    ["Ok, sounds good.", "Sure, see you {day}.", "Haha yes, that was so funny.", "On my way.",
     "Can we talk later? In a meeting.", "Let me know when you're home safe."],
    ["Can you send me the money for the tickets?", "I'll pay you back on {day}.", "What's your new number?",
     "Send me your address and I'll post {item}.", "The code for the door is {code}.",
     "Did your card work at {place}?", "My phone broke, this is my new number.", "Can you lend me some money for lunch?"],
]
HAM_TAIL = ["", "", "", " Thanks!", " x", " :)", " See you."]

SPAM = [
    ["CONGRATULATIONS! You have WON {amount}! Claim now at {link}", "You are our lucky winner! Reply WIN to claim your {amount} prize.",
     "FREE entry to win {amount} cash. Text WIN to {code} now!", "Winner! Your number was selected for a {amount} reward. Claim at {link}"],
    ["Get a loan of {amount} in {hrs} hours, no documents! Apply: {link}", "Pre-approved credit of {amount}. Click {link} to accept today.",
     "Earn {amount} a week from home! Limited spots, sign up at {link}", "Instant cash {amount}, low interest. Reply YES now."],
    ["{shop}: {pct}% OFF everything today only! Shop at {link}", "Exclusive offer: buy 1 get 1 FREE at {shop}! Hurry {link}",
     "Last chance! {pct}% discount ends at midnight. {link}", "{shop} VIP sale: FREE gift with every order. Visit {link}"],
    ["URGENT: your account will be blocked. Verify at {link}", "Your KYC has expired. Update now at {link} or lose access.",
     "Security alert: unusual login. Confirm your details at {link}", "Your card is suspended. Call now to reactivate, code {code}."],
]
SPAM_TAIL = ["", "", " T&Cs apply.", " Reply STOP to opt out.", " Offer ends soon!", " Act now!!"]

# Hard cases: ham that uses sales words, and spam written like a normal message.
# Each is built from two parts, so the hard messages vary as much as the easy ones.
HARD_HAM_SALES = [
    "Are you free on {day}?", "We won the match {n}-1!!", "They made an offer on the flat!",
    "The cafe has free cake for regulars today.", "Congratulations on the new job {name}!",
    "Urgent: can you pick up {item}?", "My card got blocked, can you pay for {item}?",
    "I won {amount} in the office quiz haha.", "The gym has a free trial week, want to come?",
    "Got a {pct}% off voucher for the cinema, coming?", "Click the link in the group chat for the photos.",
    "Prize-giving at college is on {day} at {time}.", "Claim your seat early, the hall fills up.",
    "Last chance to say yes to the trip!", "Call me now, it's about {day}.",
    "Free parking at {place} after {time} today.", "Did you win the raffle at {place}?",
    "The shop near {place} has a sale, everything half price.", "Cash only at {place}, bring some.",
    "Your reward for helping me move: dinner on {day}!",
]
FORWARD_FRAMES = ["lol look what I got:", "Is this real?", "Got this weird text:", "Mum forwarded me this:",
                  "Don't click it if you get this one:", "Ignore this if you get it:", "Haha my brother got this:",
                  "Who sends these?"]
HARD_SPAM_OPENERS = ["Hi {name},", "Hey, it's me.", "Hello dear,", "Good morning!", "Hi, sorry to bother you.",
                     "Hello, how are you?", "Hey {name}!", ""]
HARD_SPAM_ASKS = [
    "my phone broke and this is my new number, can you send some money until {day}?",
    "I sent you a code by mistake, can you send it back to me?",
    "I have a part-time job for you, {hrs} hours a week from home, message me back.",
    "I lost my phone, please message this number, I need help with a payment.",
    "your electricity will be cut tonight at {time}, call the officer on {code}.",
    "we tried to reach you about your order, reply with your full name and address.",
    "I am new in the city and would like to be friends, are you on other apps?",
    "your parcel is waiting, a small fee is needed before delivery on {day}.",
    "your refund is ready, just confirm your card number to get it.",
    "long time no see, I have an investment idea that doubled my savings.",
    "your account needs one more check, tell me the number on the back of your card.",
    "can you buy two gift cards for me today? I will pay you back {day}.",
    "you were chosen for a short survey and a gift, send your address.",
    "I am stuck abroad and my bank is closed, can you lend me some money?",
]


def make_messages(student: str, count: int = 1000) -> list[dict[str, str]]:
    rng = random.Random(f"genai-v3-spam|{student}")
    n_spam = round(count * SPAM_SHARE * rng.uniform(0.93, 1.07))
    n_hard = round(count * HARD_SHARE)
    n_hard_spam = n_hard // 2
    n_hard_ham = n_hard - n_hard_spam
    plan = (["hard_spam"] * n_hard_spam + ["spam"] * (n_spam - n_hard_spam)
            + ["hard_ham"] * n_hard_ham + ["ham"] * (count - n_spam - n_hard_ham))
    rng.shuffle(plan)
    seen: set[str] = set()
    out = []
    for i, kind in enumerate(plan):
        for _ in range(50):
            s = slots(rng)
            if kind == "ham":
                parts = rng.sample(pick(rng, HAM), rng.choice([1, 1, 2]))
                text = " ".join(parts).format(**s) + pick(rng, HAM_TAIL)
                if rng.random() < 0.3:
                    text = text.lower()
            elif kind == "spam":
                text = pick(rng, pick(rng, SPAM)).format(**s) + pick(rng, SPAM_TAIL)
            elif kind == "hard_ham" and rng.random() < 0.5:  # a friend quoting a spam message
                text = f'{pick(rng, FORWARD_FRAMES)} "{pick(rng, pick(rng, SPAM)).format(**s)}"'
            elif kind == "hard_ham":  # sales words in a normal message
                parts = [pick(rng, HARD_HAM_SALES), pick(rng, pick(rng, HAM))]
                rng.shuffle(parts)
                text = " ".join(parts).format(**s) + pick(rng, HAM_TAIL)
            else:
                opener, ask = pick(rng, HARD_SPAM_OPENERS), pick(rng, HARD_SPAM_ASKS)
                if not opener or opener[-1] in ".!?":
                    ask = ask[0].upper() + ask[1:]
                text = " ".join(x for x in (opener, ask) if x).format(**s)
            if text not in seen:
                break
        seen.add(text)
        out.append({"id": f"M{i + 1:04d}", "text": text, "label": "spam" if "spam" in kind else "ham"})
    return out


def self_test() -> None:
    a, b, c = make_messages("s1"), make_messages("s1"), make_messages("s2")
    assert a == b and a != c
    for msgs in (a, c):
        assert len(msgs) == 1000
        share = sum(m["label"] == "spam" for m in msgs) / 1000
        assert 0.26 <= share <= 0.34, share
        assert len({m["text"] for m in msgs}) >= 990
        assert all("@" not in m["text"] for m in msgs)
    print("self-test passed: 1,000 messages, about 30% spam, deterministic")


def main() -> int:
    parser = argparse.ArgumentParser(description="Make 1,000 synthetic messages labelled spam or ham.")
    parser.add_argument("--student", help="your student id; the same id always gives the same messages")
    parser.add_argument("--out", default="data/messages.json", help="output JSON file (default: data/messages.json)")
    parser.add_argument("--csv", action="store_true", help="write CSV (id,text,label) instead of JSON")
    parser.add_argument("--count", type=int, default=1000, help="how many messages (default: 1000)")
    parser.add_argument("--self-test", action="store_true", help="check the generator and exit")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    if not args.student:
        parser.error("--student is required (use your student id)")
    msgs = make_messages(args.student, args.count)
    out = Path(args.out).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    if args.csv:
        with out.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "text", "label"], lineterminator="\n")
            writer.writeheader()
            writer.writerows(msgs)
    else:
        out.write_text(json.dumps(msgs, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    counts = Counter(m["label"] for m in msgs)
    print(f"Wrote {len(msgs)} messages to {out}")
    print(f"spam: {counts['spam']}  ham: {counts['ham']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
