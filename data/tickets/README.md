# Support tickets for TicketSort

**Every ticket is made up.** There are no names, email addresses, phone numbers or street addresses in them, so you may send them to a free-tier model.

`make_tickets.py` makes synthetic support tickets for an online shop, each with its true labels: a category from a fixed list of 8, an urgency (low, medium or high) and a reference one-line summary.

- **Test tickets (P1):** 200 tickets, ids `T0001` to `T0200`. TicketSort asks a model to label every ticket, then scores the model against these true labels.
- **Train tickets (P9):** new tickets for fine-tuning a small model, ids `R0001` onwards. None of them repeats or nearly repeats one of your 200 test tickets (see "Train tickets" below).

## Make your tickets

In Git Bash, inside your `ticketsort/` folder:

```bash
uv run ~/genai-kit/data/tickets/make_tickets.py --student <your student id> --out data/tickets.csv
```

It creates the `data/` folder if needed, writes the 200 test tickets and prints the count per category and per urgency. **The same student id always gives the same 200 tickets**, so your mentor can make your exact file again. Another student's id gives different products, order numbers, wording and counts.

For P9's fine-tuning data:

```bash
uv run ~/genai-kit/data/tickets/make_tickets.py --student <your student id> --count 1500 --batch train --out data/train_raw.csv
```

- `--out` takes a path relative to the folder you are in (or an absolute one) and creates its folder.
- `--count 20` makes a smaller test file for quick checks.
- `--self-test` checks the generator and exits.
- `sample.csv` is 20 tickets from the id `sample`, to look at before you run anything.

The generator uses only Python's standard library. `data/` is in your `.gitignore`: never commit the tickets, make them again with the command.

## The columns

The first five columns are the ones TicketSort uses: the ticket's **id**, its **text**, and the three **true labels**.

| Column | What it holds |
|---|---|
| `id` | The ticket id: `T0001` to `T0200` for the test batch, `R0001` to `R1500` for the train batch. Join your predictions to the true labels by this id, never by row order |
| `text` | The ticket as the customer wrote it. Email and web-form tickets start with `Subject: <subject> \|` and then the message; chat tickets are the message only, often in lower case. Some have typing mistakes, as real tickets do |
| `category` | **True category**: one of the 8 categories below |
| `urgency` | **True urgency**: `low`, `medium` or `high` |
| `summary` | **Reference summary**: one sentence, written to the rules below |
| `channel` | `email`, `web_form` or `chat` |
| `created_at` | When the ticket arrived, `YYYY-MM-DD HH:MM`: test tickets during the week of 2 November 2026, train tickets during the week of 5 October 2026 |
| `order_id` | The order number if the ticket mentions one, otherwise empty |
| `alt_category` | For ambiguous tickets only: the second category a careful person could defend. Empty for the rest |

**Send the model only `text`.** The `category`, `urgency`, `summary` and `alt_category` columns are the answers: a prompt that contains them is cheating, and your evaluation would mean nothing. Never edit the file by hand; make it again with the command above if you need a fresh copy.

## The 8 categories

| Category | Use it when the customer… |
|---|---|
| `delivery` | asks where an order is: late, lost, tracking not moving, marked delivered but not received, part of the order missing in transit |
| `damaged_or_wrong` | received an item that is damaged, broken, unsafe, the wrong item, colour or size, or missing a part |
| `return` | wants to send back or swap an item that is not damaged (does not fit, changed their mind), or has a problem with a return pickup |
| `refund` | asks about money back: when it comes, how much, a refund that has not arrived |
| `payment` | has a problem paying or was charged wrongly: declined card, charged twice, paid with no order, discount code |
| `account` | has a problem with their account: sign-in, password reset, a possible break-in, changing the email, deleting the account, saved cards |
| `order_change` | wants to change or cancel an order that has not shipped yet, or move its delivery |
| `product_question` | asks about a product: size, fit, use, care, stock, warranty, compatibility |

### The labelling guide (how the true labels were chosen)

When a ticket touches two categories, the true label follows these rules, in this order:

1. **Money taken wrongly** (charged twice, charged for a cancelled order) is `payment`, even if they ask for the money back.
2. **Damaged, wrong or incomplete items** are `damaged_or_wrong`, even if the customer only asks to send the item back or for their money back.
3. **An order that has not arrived** is `delivery`, unless the customer asks for their money back instead, which is `refund`.
4. **Changing an order or its delivery date** before it arrives is `order_change`.
5. **"I don't want it"** for an item that is fine is `return`, even if they say "money back".
6. **A question about whether something is normal or compatible** is `product_question`, until the customer says it is faulty.

About **1 ticket in 10 is ambiguous**: the text alone does not settle the category, and `alt_category` names the other reading. That is deliberate. Real tickets are like this, and it means 100% accuracy is very hard. When you study your confusion matrix, look at the ambiguous tickets separately.

### Tickets that fool word counting

About **1 ticket in 3** is harder than it looks. Each still has one right label under the guide above, but its words point somewhere else:

- **Different words**: the same problem told in words the plain tickets never use ("the package is nowhere to be seen").
- **Sarcasm**: praise words for a complaint ("Thanks for charging me twice, really generous").
- **Mixed topics**: the words of a second category that the guide settles ("I'd like a refund: you took the money a second time" is `payment`, rule 1; "I don't want my money back, I want the item" is `delivery`).
- **Close categories**: the line between `return` and `refund`, `payment` and `refund`, `order_change` and `return`.

A careful reader, or a model with a good prompt, gets these right. A classifier that only counts words, such as TF-IDF, gets many of them wrong: that is why P1 compares your prompt with one.

## Urgency

Urgency is about **impact on the customer, not tone of voice**. A few low-urgency tickets are written in capitals with "URGENT!!!"; they are still low.

| Urgency | When |
|---|---|
| `high` | Money taken wrongly; a possible account break-in; a safety problem (sparks, smoke, burning smell, overheating); an order needed within two days; a cancellation for an order that ships today |
| `medium` | Something has gone wrong and needs action, but nothing is at risk today: a late or missing parcel, a damaged or wrong item, a refund overdue or short, a declined card, a sign-in problem, a missed return pickup, a change of address or a cancellation before dispatch |
| `low` | Questions and requests with no harm yet: product questions, returns of unwanted items, refund timing still inside the normal window, tracking that has not updated but is not late, account changes, discount codes, adding or swapping an item in an order that is still processing |

## The reference summary

Each summary is one sentence of at most 120 characters that says **what happened and what the customer wants**, using only facts from the ticket (an order number only if the ticket gives one). Your model's summaries will be worded differently. P1 checks them with a written rubric, not by exact match.

## Train tickets (`--batch train`)

The train batch comes from the same generator with its own seed, so it has the same columns, categories, urgency rules, share of ambiguous tickets and share of hard tickets. Its ids start with `R`, so they never equal a test id, and its order numbers start with 5 (test order numbers start with 4).

**No copies and no near-copies of your test tickets.** Before a train ticket is kept, the generator makes your 200 test tickets (the same `--student` id) and compares the new ticket with each of them:

1. Both texts are **normalised**: lower case, digits removed, every character that is not a letter turned into a space, spaces collapsed. So `Order 412345 is LATE!` and `order 598765 is late` are the same text.
2. A ticket whose normalised text equals any test ticket's, or any earlier train ticket's, is thrown away.
3. A ticket that shares **80% or more of its distinct words** with any test ticket (words in both divided by words in either, after normalising) is thrown away as a near-copy.

The generator then makes another one in its place, so you still get exactly the count you asked for. The command prints the check when it finishes; `--self-test` checks it on 300 train tickets.

The tickets of both batches come from the same kinds of message, so the train tickets teach the same task without showing your test tickets to the model.

## Example rows

From `sample.csv`:

| id | channel | text (shortened) | category | urgency | alt_category |
|---|---|---|---|---|---|
| T0004 | email | Subject: Item arrived broken \| Good morning, My bookshelf from order 441277 arrived broken… | `damaged_or_wrong` | `medium` | |
| T0012 | chat | i love how the tracking for 449767 says 'arriving today' every single day this week… | `delivery` | `medium` | |
| T0014 | email | Subject: Compatibility \| Good morning, I bought the latpop sleeve but I'm not sure it works with my phone… | `product_question` | `low` | `return` |

## Licence

The tickets and the generator are made up by the kit and are under the kit's MIT licence.
