# Support calls for CallNotes (P8)

Thirty recorded support calls between a customer and a support agent of the same online shop as the TicketSort tickets, with the true transcript of every call, the time of every turn, the action items and the call's label. You turn them into checked call notes in P8.

Everything here is **made up**: the dialogues were written for this kit and read aloud by a text-to-speech engine. The names are invented, there are no real people, companies, phone numbers or addresses, and you may send the calls and transcripts to a free-tier model.

## Get the calls

The audio is too big for Git, so it is attached to the kit release **`calls-2026-12`** (https://github.com/Anaxionai/genai-v3-kit/releases/tag/calls-2026-12). Download it once, outside your project:

```bash
uv run --no-project python ~/genai-kit/data/calls/get_calls.py --out ~/genai-data/calls
```

Inside a uv project you can also write `uv run python ...`. The script uses only the standard library. It expands `~`, creates the folder, checks every file against the release's `SHA256SUMS.txt`, skips files that are already there, and lists the calls it saved:

```text
call-01  1:51  18 turns  call-01.mp3  call-01.truth.json
...
30 calls in C:\Users\you\genai-data\calls (61 files downloaded, 0 already there), plus labels.csv
```

| Flag | What it does |
|---|---|
| `--out <folder>` | Where to save (default `data/calls`). The briefs use `~/genai-data/calls` for all 30 and `~/genai-data/try` for one |
| `--only call-01` | Only these calls (audio and truth file), plus `labels.csv`. Several ids are allowed: `--only call-01 call-07` |
| `--source <folder>` | Read the release files from a local folder instead of GitHub (for testing, or a copy from your mentor) |

No internet at the centre? Open the release page in a browser and download the files under **Assets** by hand into one folder (with `SHA256SUMS.txt`, if you then copy them with `--source`).

## The files

All files sit flat in the folder:

| File | What it is |
|---|---|
| `call-01.mp3` … `call-30.mp3` | The audio: MP3, mono, 16 kHz, 48 kbit/s (MIME type `audio/mpeg`), 1:51 to 2:57 (call-01 is the short one), 73 minutes in all |
| `call-01.truth.json` … `call-30.truth.json` | The true transcript, turn by turn with times, the label and the action items |
| `labels.csv` | One row per call: `call_id,category,urgency,n_actions` |

A truth file (shortened):

```json
{
 "call_id": "call-07",
 "duration_s": 158.56,
 "category": "damaged_or_wrong",
 "urgency": "high",
 "noise": false,
 "turns": [
  {"n": 1, "speaker": "agent", "start": 0.25, "end": 3.6, "text": "Thanks for calling customer support, you're speaking with Riley."},
  {"n": 2, "speaker": "caller", "start": 4.4, "end": 14.75, "text": "Hi Riley. I bought a coffee grinder from you ..."}
 ],
 "actions": [
  {"text": "Send a replacement grinder today by free express delivery, to arrive on Friday the 4th", "owner": "agent", "turn": 10}
 ]
}
```

- `turns[].speaker` is `agent` or `caller`; `start` and `end` are seconds from the start of the MP3, measured from the audio itself (each turn's first and last sound), so a model's timestamp for something said in turn 10 should fall between turn 10's `start` and `end`.
- `actions[].turn` is the number of the turn in which the action is stated; `owner` is who has to do it. An empty `actions` list is correct for a call with no action item. One action has `"implied": true` (see the traps).
- `category` is one of TicketSort's 8 categories, spelled exactly as `data/tickets/make_tickets.py` spells them (`delivery`, `damaged_or_wrong`, `return`, `refund`, `payment`, `account`, `order_change`, `product_question`), and `urgency` is `low`, `medium` or `high`, so your P1 `TicketLabel` validates them.
- `noise` is `true` for the five calls with light background noise.

### How the truth text is written

As a typist would write it, so that word error rate (WER) measures hearing, not formatting:

- order numbers as digits: `47291` (spoken "four seven two nine one");
- dates as `4th`, `14th`, `22nd`, `the 4th of December` (spoken "the fourth", ...);
- money as `1,250 rupees`; other numbers from 10 up as digits (`14 days`, `24 hours`, `size 10`, `30 degrees`);
- numbers below 10 as words (`two days`, `five to seven working days`), except sizes and money (`size 8`);
- times as said: `11:40`, `ten past three`, `between nine and one`.

Whisper will not always write numbers the same way (`fourth` against `4th`, `5-7` against `five to seven`), so normalise both sides before you compute WER, and look at your top substitutions to tell writing differences from real mistakes.

## The traps

Real calls are messy, and these are written to test your notes:

| Call | Length | What happens | Category | Urgency | Actions | Traps |
|---|---|---|---|---|---|---|
| `call-01` | 1:51 | Tracking has not moved for a desk lamp | `delivery` | low | 1 | short and clean; order number spoken digit by digit |
| `call-02` | 2:42 | A refund that has not reached the card | `refund` | medium | 2 | amounts and dates spoken aloud; one action for each side |
| `call-03` | 2:25 | Locked out of the account with an order going out today | `account` | high | 3 | mixed topics (account and an order); a time limit |
| `call-04` | 2:15 | A blender jar that arrived cracked | `damaged_or_wrong` | medium | 3 | light background noise; a pickup date; actions for both sides |
| `call-05` | 2:18 | Charged twice for one order | `payment` | high | 2 | an amount spoken aloud; a reference the agent emails |
| `call-06` | 2:15 | Change the shoe size before the order ships | `order_change` | medium | 1 | sizes and an order number spoken aloud; the change is done on the call, one follow-up |
| `call-07` | 2:39 | A faulty coffee grinder needed by Friday the 4th | `damaged_or_wrong` | high | 3 | mid-call date correction (the 4th, not the 14th); 5-digit order number; several actions; amounts spoken aloud |
| `call-08` | 2:33 | Return a hoodie that does not fit | `return` | low | 2 | return window and a drop-off date spoken aloud |
| `call-09` | 2:06 | Questions about a rain jacket before buying | `product_question` | low | 0 | no action item (the caller only says they will think about it); sizes and numbers spoken aloud |
| `call-10` | 2:32 | A refund asked for after the return window | `refund` | medium | 1 | the agent declines the request (a summary that says the refund was granted is unfaithful); day counts and an amount spoken aloud |
| `call-11` | 2:36 | A parcel marked as delivered that never came | `delivery` | high | 3 | light background noise; a call-back day; three actions on two sides |
| `call-12` | 2:34 | Change the email address on the account | `account` | medium | 2 | a 24-hour limit; a request done on the call (texts turned off) that is not an action item |
| `call-13` | 2:23 | The welcome coupon did not come off the order | `payment` | low | 2 | a percentage and amounts spoken aloud; a refund of the difference |
| `call-14` | 2:57 | Cancel a duplicate order before it ships | `order_change` | high | 2 | two order numbers that differ by one digit (70415 kept, 70416 cancelled); amounts spoken aloud |
| `call-15` | 2:20 | Questions about a new electric kettle and a missing warranty card | `product_question` | low | 1 | an action that is only implied (the agent never says what they will send) |
| `call-16` | 2:10 | Swap a denim jacket for another colour | `return` | low | 3 | light background noise; a collection on Saturday the 5th; the new jacket is sent only after the collection |
| `call-17` | 2:28 | A refund for a cancelled order is 12 days late | `refund` | high | 2 | an upset caller; day counts and amounts spoken aloud; a promised call-back within 24 hours |
| `call-18` | 2:16 | A yoga mat came instead of a bedsheet set | `damaged_or_wrong` | medium | 2 | the wrong item and the right item named; a delivery and collection on the 3rd |
| `call-19` | 2:07 | Where is my rice cooker today | `delivery` | low | 0 | no action item (the delivery is already on its way and nothing is promised); small numbers spoken aloud (stops, kilos, cups) |
| `call-20` | 2:55 | Money taken but no order created | `payment` | high | 2 | an amount and a day count spoken aloud; the money is held, not taken (careful summaries say so) |
| `call-21` | 2:36 | Delete the account | `account` | low | 2 | day counts spoken aloud (7 and 14 days); store credit that will be lost |
| `call-22` | 2:24 | Hold an order until after a trip | `order_change` | medium | 2 | light background noise; travel dates and a new delivery date (Saturday the 12th) spoken aloud |
| `call-23` | 2:26 | A bookshelf without its screws | `damaged_or_wrong` | low | 2 | a part missing, not damage; amounts of parts spoken aloud |
| `call-24` | 2:31 | Return one item from an order of two | `return` | low | 3 | one item kept and one returned; a pickup on Thursday the 3rd; refund after a check |
| `call-25` | 2:30 | A refund that is 250 rupees short | `refund` | medium | 3 | three amounts spoken aloud (1,350, 1,100 and 250 rupees); the agent agrees after checking the reason |
| `call-26` | 2:27 | A gift card that did not come off the order | `payment` | low | 2 | a gift card amount and an order total spoken aloud; the gift card balance changes |
| `call-27` | 2:19 | Two missed deliveries and a redelivery on Saturday | `delivery` | medium | 2 | dates spoken aloud; a delivery code the caller must give the driver |
| `call-28` | 2:42 | An order the caller did not place | `account` | high | 4 | light background noise; four actions on two sides; an amount spoken aloud |
| `call-29` | 2:20 | Change a kettle to white and wait for stock | `order_change` | low | 2 | two dates (in stock on the 15th, delivery on the 17th); a conditional action (cancel if not sent by the 17th) |
| `call-30` | 2:21 | Swap running shoes for trail shoes and pay the difference | `return` | medium | 4 | a price difference (600 rupees) and a 48-hour payment link; three actions; a size spoken aloud |

- **The date correction (call-07).** The caller says "I need it by the 14th. No, sorry, the 4th. The 4th, not the 14th. Friday the 4th." The true date is **the 4th**; notes that say the 14th are wrong. If your transcript has `14th` in the wrong place, only a WER check on numbers, the audio route or a person catches it.
- **Two order numbers one digit apart (call-14).** 70415 is kept, 70416 is cancelled.
- **The declined request (call-10).** The caller asks for a refund after the 30-day window and the agent says no. A summary that says a refund was given is unfaithful.
- **The implied action (call-15).** The agent asks whether the email address on the account is still right and says "Leave that with me", but never says what they will do: send a copy of the warranty card. The truth file marks it `"implied": true`.
- **No action items (call-09 and call-19).** Both calls end with nothing left to do. A model that invents an action ("caller to decide", "agent to follow up") is wrong.
- **Things done on the call are not action items.** An order changed or cancelled during the call (call-06, call-14, call-29), offer texts turned off (call-12) or an account locked (call-28) are finished; the action items are what still has to happen.
- **Background noise (call-04, call-11, call-16, call-22, call-28).** Light noise, as from a car park, a bus stop, a cafe, a station or a kitchen fan, about 17 to 21 dB below the voices.
- **Numbers spoken aloud** in every call: 5-digit order numbers, rupee amounts, dates, day counts, sizes, and card digits (call-20, said digit by digit).

## How the calls were made

- **Scripts:** `scripts/call-01.json` … `call-30.json` hold each dialogue (turns with `speaker` and `text`, and `say` where the spoken words differ from the written ones), the label, the action items with their turn, the traps, and whether to add noise. Change a script and re-render to change a call.
- **Speech:** [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) v1.0, an open text-to-speech model whose weights are under the **Apache-2.0** licence, so the audio it makes can be shared and used freely; run on the CPU through [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) 0.6.1 (MIT), which uses espeak-ng (GPL-3.0) only to turn text into sounds. It runs offline with no key. Two voices per call: the agent is `af_heart` (odd calls) or `am_michael` (even calls), and the caller is a different voice of the other sex or accent (`am_fenrir`, `bf_emma`, `am_puck`, `bm_george`, `bf_isabella`, `bm_fable`, `af_bella`, `af_sarah`, `af_kore`). The caller's side is filtered to a phone-line band (about 250 to 3,600 Hz), turns are separated by 0.45 to 1 second of silence (longer while the agent looks something up), and five calls get light noise.
- **Render:** `render.py` (kit maintainers only; you never need it) makes every MP3 and truth file, then `labels.csv` and `SHA256SUMS.txt`. The same scripts always give the same timings.

  ```bash
  cd ~/genai-kit/data/calls
  uv run --no-project --with kokoro-onnx==0.6.1 --with av==18.1.1 python render.py --out <release folder>
  ```

  It downloads the model files (about 350 MB, checked by SHA-256) into `~/genai-models/kokoro` the first time. Options: `--only call-07` renders one call, `--threads 4` limits the CPU threads so several renders can run side by side, `--finish` only rewrites `labels.csv` and `SHA256SUMS.txt`.

**Sizes and times (26 Nov 2026):** 30 calls, 73 minutes of audio, 25.2 MB for the 62 release files (about 0.8 MB per call). Rendering all 30 took about 75 minutes on an 8-core laptop (Ryzen 7 5825U) that was already busy, as four `--threads 4` processes side by side; one process alone is about 1 to 3 times slower than real time on that machine.

**Checked with faster-whisper** 1.2.1 on the CPU (int8, `vad_filter=True`) against the truth files: word error rate after lower-casing and removing punctuation was 0 to 1% on the clean calls (call-01, call-07) and 2 to 3% on the noisy call-11 for the sizes tiny, base and small. The synthetic voices are clearer than a real phone line, so most remaining errors are writing differences (`3rd` against `third`, `okay` against `ok`, `metres` against `meters`) and **order numbers**: tiny heard 38104 as `3804` (call-01), and on the noisy call-11 tiny wrote `5126` and base `6` for 85126. All three sizes got `47291` and every `4th` and `14th` of call-07 right.

## Licence

The scripts, transcripts and labels are part of this kit (MIT, see the kit's `LICENSE`). The audio was made with Kokoro-82M (Apache-2.0) and may be used and shared freely. Any likeness to a real person or company is chance.
