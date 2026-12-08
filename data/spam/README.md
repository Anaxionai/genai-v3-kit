# Spam or ham: messages for the spam classifier

**Every message is made up.** The names are common first names, the links end in `.example` (a domain reserved for examples, so none of them works), and the numbers are random. There is no personal data, so you may paste messages into a free-tier model.

`make_spam.py` writes **1,000 short text messages**, each labelled `spam` (unwanted: prizes, loans, sales, fake security alerts, scams) or `ham` (a normal message between people). About **30% are spam**. The map week's spam classifier (MAP task 8) trains on them.

## Make your messages

In Git Bash, inside your `spam/` project folder:

```bash
uv run python ~/genai-kit/data/spam/make_spam.py --student <your student id> --out data/messages.json
```

It creates `data/`, writes the file and prints the counts:

```text
Wrote 1000 messages to data/messages.json
spam: 291  ham: 709
```

**The same student id always gives the same 1,000 messages**, so your mentor can make your exact file again. The script uses only Python's standard library.

- `--self-test` checks the generator and exits.
- `--csv` writes `id,text,label` as CSV instead of JSON.
- `sample.csv` holds 20 messages from the id `sample` (made with `--count 20 --csv`), to look at first.

## The fields

`data/messages.json` is a JSON list of objects:

```json
[
 {"id": "M0001", "text": "Thanks for yesterday, it was great to catch up.", "label": "ham"},
 {"id": "M0002", "text": "You are our lucky winner! Reply WIN to claim your ₹25,000 prize.", "label": "spam"}
]
```

| Field | What it holds |
|---|---|
| `id` | `M0001` to `M1000` |
| `text` | The message, UTF-8 (amounts use `₹`). Some are all lower case, as people type |
| `label` | `spam` or `ham` |

Load it with `json.load(open("data/messages.json", encoding="utf-8"))`.

## The hard cases

About **1 message in 10** is hard on purpose, so a word-counting model makes real mistakes for you to explain:

- **Normal messages with sales words**: "Are you free on Friday?", "We won the match 3-1!!", "Got a 50% off voucher for the cinema, coming?"
- **A friend quoting a spam message**: `Is this real? "Your card is suspended. Call now to reactivate, code 6801."` It is ham: a person wrote it to a friend, but most of its words are spam words.
- **Spam with no sales words**: "Hi, sorry to bother you. My phone broke and this is my new number, can you send some money until Friday?" Normal messages also talk about money, phone numbers and codes, so the words alone do not give it away.

With TF-IDF and logistic regression, trained on 80% and tested on 20% (`random_state=42`, stratified), the build machine measured **94-97% accuracy** on ten student ids, and **91.5-95.5%** when trained on only 100 messages. Your numbers will be in that range, not 100%.

## How it was made

`make_spam.py` fills templates with random first names, places, times, amounts and fake links, seeded by your student id. The spam templates follow common kinds of unwanted messages; the ham templates are everyday messages between friends, family and colleagues.

## Licence

The messages and the generator are made up by the kit and are under the kit's MIT licence.
