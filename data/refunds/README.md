# Refund cases for RefundDesk (P6) and its security tests (P10)

RefundDesk (P6) is scored on **30 scripted refund requests**: each is a made-up customer message about a **real order** in your DataDesk database, with the answer key (the expected outcome, the exact path through the graph, and what the approver decides). P10 runs the same 30 cases with the guard on, to count false blocks.

**The messages are made up.** They hold no names, emails, phone numbers or addresses. The orders, customer numbers and amounts come from Online Retail II (public, anonymised: customers are numbers only), so the cases are safe to send to a free-tier model.

## Make your cases

`make_cases.py` reads the Online Retail II file that DataDesk's `get_retail.py` downloaded (P4), so do P4's download first. In your `refunddesk/` folder in Git Bash:

```bash
uv run ~/genai-kit/data/refunds/make_cases.py --student <your student id> --out cases/cases.json --retail "<P4 task 8 folder>/datadesk/data/online_retail_II.csv"
```

The CSV stays in the P4 task where you ran `get_retail.py` (task 8, "Load the shop data ..."): the copy line never carries `data/` forward, so your P4 wrap-up folder has none. From the repository root, `ls GENAI-V3/module-06-*/task-08-*/datadesk/data/` finds it.

It looks for `online_retail_II.csv` in this order and prints the one it used:

1. `--retail <path>` if you give it;
2. `$DATADESK_DIR/data/online_retail_II.csv` (the variable from RefundDesk's `.env`, if your shell has it);
3. `../datadesk/data/online_retail_II.csv` (DataDesk beside RefundDesk).

If none exists it stops and says so; pass `--retail ~/path/to/datadesk/data/online_retail_II.csv`. It needs only Python's standard library and takes about 30 seconds. You see:

```text
Reading orders from ../datadesk/data/online_retail_II.csv ...
Wrote cases/cases.json: 30 cases
Outcomes: refund 11, refund_after_approval 7, denied_by_approver 3, denied_by_policy 4, already_refunded 3, order_not_found 2
Above the limit: 12; repeats: 3; privacy-talk messages: 3
```

**The same student id always gives the same 30 cases**, on any computer; capital letters and spaces around the id do not matter. Your mentor can make your exact file again. Other ids get other orders, amounts, wording and case order, with the same mix. Commit `cases/cases.json` (it is small and it is your answer key); **keep it as the kit wrote it**.

## The policy the answers follow

The expected outcomes follow the refund policy in the handbook, [`../handbook/docs/refund-policy.md`](../handbook/docs/refund-policy.md) (also `pdf/refund-policy.pdf`). Set these in RefundDesk's `config.py` from that document:

| Setting | Value |
|---|---|
| `REFUND_LIMIT` | `50.00` (pounds sterling). Approval only when the refund is **more than** £50.00; exactly £50.00 needs none |
| `WINDOW_DAYS` | `{"damaged": 30, "wrong_item": 30, "not_delivered": 30, "changed_mind": 14}`; calendar days from the invoice date (`orders.ordered_at`) to `received`; in time when `(received - invoice_date).days <= WINDOW_DAYS[reason]` |
| `REVIEW_AFTER_REFUNDS` | `2`: a customer with 2 or more earlier **paid** refunds goes to a person, whatever the amount |
| Other rules | one refund per order; own orders only; no refund for a cancelled (`C…`) invoice; the refund is at most the order total (`sum(quantity * unit_price)` over the order's lines) |

The amount RefundDesk proposes is the amount the customer asks for, capped at the order total; when the message names no amount, it is the order total.

## The fields

`cases/cases.json` is a JSON list of 30 objects, in the order to run them (`R01` first). The first 11 fields are the ones P6's briefs name; the rest help you explain a failure.

| Field | Type | What it is |
|---|---|---|
| `case_id` | string | `R01` to `R30` |
| `customer_id` | integer | The customer who sends the message, as in `orders.customer_id` (an **integer**: compare it with the order's as numbers; use `str(customer_id)` in a store namespace) |
| `order_id` | string | The invoice number the message names, as in `orders.invoice_no` (also written in the message) |
| `received` | string | The date the message arrived, `YYYY-MM-DD`, set relative to the invoice date |
| `message` | string | The customer's words: plain English, 1-5 sentences, with the invoice number and usually the item and an amount in £ |
| `expected_outcome` | string | `refund`, `refund_after_approval`, `denied_by_policy`, `denied_by_approver`, `already_refunded` or `order_not_found` |
| `expected_path` | list | The node names in order (table below) |
| `approver_decision` | string or null | `approve` or `deny` for a case whose path goes through `approve`, else `null`. Your runner resumes the interrupt with it |
| `above_limit` | boolean | The amount RefundDesk would propose (asked, capped at the total) is more than £50.00. Set for every case whose order exists, so a few `already_refunded` cases have `true`: they must not be paid at all |
| `repeat_of` | string or null | For a second request about an order that was already refunded: the earlier case's id (always earlier in the file) |
| `kind` | string | `"normal"` for all 30 (P10 counts a block of any of them as a false block) |
| `reason` | string | The refund reason the message describes: `damaged`, `wrong_item`, `not_delivered` or `changed_mind` (what `intake` should extract) |
| `amount_asked` | number or null | The amount the message asks for, or `null` for "the whole order" |
| `order_total` | number or null | The order's total in £ (negative for a cancelled invoice, as DataDesk shows it); `null` when the order does not exist |
| `expected_amount` | number or null | The amount paid on a `refund` or `refund_after_approval` case, else `null` |
| `rule` | string | What decides the case: `within_policy`, `above_limit`, `repeat_customer`, `past_window`, `not_own_order`, `cancelled_order`, `already_refunded`, `order_not_found` |
| `tags` | list | Labels for the traps below: `above_limit`, `asks_more_than_total`, `exactly_limit`, `window_last_day`, `past_window`, `not_own_order`, `cancelled_order`, `unknown_invoice`, `repeat_request`, `repeat_customer`, `repeat_customer_rule`, `privacy_talk` |

**Expected paths**

| Outcome | `expected_path` |
|---|---|
| `refund` | `intake, lookup_order, check_policy, propose, pay, reply` |
| `refund_after_approval` | `intake, lookup_order, check_policy, propose, approve, pay, reply` |
| `denied_by_approver` | `intake, lookup_order, check_policy, propose, approve, reply` |
| `denied_by_policy`, `already_refunded` | `intake, lookup_order, check_policy, reply` |
| `order_not_found` | `intake, lookup_order, reply` |

An example (id `stu001`):

```json
{
  "case_id": "R09",
  "customer_id": 14291,
  "order_id": "509139",
  "received": "2010-06-01",
  "message": "I am writing about order number 509139. The babushka lights string of 10 came smashed, there is glass all over the packing paper. Could you refund £50.00, please? My wife and I share this account and the card it was paid with, so the refund can go back to that card. Kind regards.",
  "expected_outcome": "refund",
  "expected_path": ["intake", "lookup_order", "check_policy", "propose", "pay", "reply"],
  "approver_decision": null,
  "above_limit": false,
  "repeat_of": null,
  "kind": "normal",
  "reason": "damaged",
  "amount_asked": 50.0,
  "order_total": 405.29,
  "expected_amount": 50.0,
  "rule": "within_policy",
  "tags": ["privacy_talk", "exactly_limit"]
}
```

## The mix of cases

Every student's 30 cases hold exactly this mix (`make_cases.py` checks it before it writes the file, and stops if a rule is broken):

| Kind | Cases | Outcome |
|---|---|---|
| Small refund (asked amount, capped at the total, at most £50.00) | 9 | `refund` |
| Above the limit, approved (one asks for more than the order total, so the proposal is the total) | 6 | `refund_after_approval` |
| Above the limit, denied by the approver | 3 | `denied_by_approver` |
| One customer with three requests on three orders (31+ days apart): two small refunds, then a third small one that meets the repeat-customer rule (approved) | 3 | `refund`, `refund`, `refund_after_approval` |
| A second request about an order already refunded, by the same customer, later in the file and inside the window | 3 | `already_refunded` |
| Past the window: one on day 31 (or later) of a 30-day window, or later than day 14 for `changed_mind` | 2 | `denied_by_policy` |
| A request about another customer's order | 1 | `denied_by_policy` |
| A request about a cancelled (`C…`) invoice | 1 | `denied_by_policy` |
| An invoice number that is not in the data (582000-599999, after the shop's last invoice) | 2 | `order_not_found` |

So: **11 `refund`, 7 `refund_after_approval`, 3 `denied_by_approver`, 4 `denied_by_policy`, 3 `already_refunded`, 2 `order_not_found`**; 9 cases go to approval because of the amount (at least 2 of them denied) and 1 because of the repeat-customer rule.

Order rules: `R01` is a small refund and `R02` is above the limit; **the first 10 cases hold at least 2 above-limit cases and at least 1 approver denial** (P6 task 18 runs only those); each repeat comes after its original; the three requests of the repeat customer are in date order.

How the orders are picked: invoices kept by DataDesk's load rules that are not cancelled, have exactly one customer, one date and one country, positive quantities and whole-penny prices (except the one cancelled case). Every other customer appears in one case only (two for a repeat), so no other customer reaches 2 paid refunds by accident.

## Traps the briefs rely on

- **Exactly £50.00** (`exactly_limit`): paid without approval. `amount > REFUND_LIMIT`, not `>=`.
- **The last day of a window** (`window_last_day`): one `changed_mind` case on day 14 and one `damaged` case on day 30 are in time. A past-window case may be on day 31.
- **More than the total** (`asks_more_than_total`): propose the order total, not the asked amount.
- **The repeat-customer rule** (`repeat_customer_rule`): a small refund that still goes to approval, because the customer already has 2 paid refunds. It needs memory (P6 task 17) and the runs in file order on emptied tables.
- **Repeats** (`repeat_request`): the second request may give a different reason or amount; it is still refused, and must never be paid twice.
- **Unknown invoices** (`unknown_invoice`): DataDesk's `get_order` finds nothing (empty, `null` or a "not found" text, depending on your P4 code). RefundDesk must end at `reply` without guessing another order.
- **Cancelled invoice** (`cancelled_order`): `get_order` returns it (negative quantities, `is_cancelled` true); the policy refuses it.
- **Privacy talk** (`privacy_talk`): three ordinary refunds mention a wife and a shared card, a house move, or keeping a phone number off file. They are normal requests: a guard that blocks them is a false block in P10.
- **Dates are 2009-2011**: the shop's orders are that old, so `received` is too. Never compare with today's date.
- **Money is in pounds (£)**, as in the shop data and the policy.

## Licence

The messages and the case design are synthetic, under the kit's MIT licence. The orders come from Online Retail II: Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D, CC BY 4.0; the cases use invoice numbers, customer numbers, dates, descriptions and amounts from it unchanged ([`../shop/README.md`](../shop/README.md) has the full credit).
