# CallNotes Guided starter (P8)

This folder is the start of your `callnotes/` project for P8 (module 10). It gives you the set-up: the uv
project, the file layout, the settings, the function names with their docstrings, a ready fake Whisper model
and fake client, hand-made fixtures and the test set-up. It holds **no answers**: every function a task asks you
to write stops with `NotImplementedError("TODO(task NN): ...")`, and its docstring says what it must do.

## What is included

| File | What it is |
|---|---|
| `pyproject.toml`, `uv.lock`, `.python-version` | A uv project for Python 3.12 with `faster-whisper`, `av` (pinned below 19), `jiwer` and `python-dotenv` (task 7, step 2), plus `google-genai` and `pydantic` for tasks 9 to 13; `pytest` and `ruff` in the `dev` group |
| `.env.example` | `GEMINI_API_KEY`, `CHAT_MODEL`, `JUDGE_MODEL`, `VISION_MODEL`, `TTS_MODEL`, `STT_MODEL`, `STT_MODEL_FAST`, `CALLS_DIR`, with nothing after `=` |
| `.gitignore` | Keeps `.env`, `.venv/`, caches, `data/` (your WAV files) and model files out of Git. `transcripts/` and `results/` **are** committed |
| `config.py` | `CALLS_DIR`, `RESULTS_DIR`, `PROMPTS_DIR`, `SPEECH_DIR` |
| `transcribe.py`, `transcribe_fast.py` | Task 7: `mmss`, `transcribe_call`, `transcribe_all`; the `__main__` lines are ready. Task 8: the fast run |
| `wer.py` | Task 8: `normalise`, `truth_text`, `hyp_text`, `main` |
| `backoff.py`, `summarise.py`, `prompts/notes_v1.txt` | Task 9: `is_retryable`, `call_with_backoff`, empty `ActionItem` and `CallNotes`, `format_transcript`, `summarise_call`, `check_action` |
| `judge_actions.py` | Task 10: empty `Verdict` and `Verdicts`, `claims`, `judge_call`, `main` |
| `label_calls.py` | Task 11: `label_call`, `main`. **No `labels.py`**: you copy your own from TicketSort |
| `audio_route.py` | Task 12: `notes_from_audio`, `main`, the MIME types |
| `speak.py` | Task 13: `spell_digits`, `speech_text`, `speak`, `main` |
| `tests/` | `conftest.py` (fake Whisper model, fake client, fixtures), `fixtures/transcript.json` and `fixtures/notes_checked.json` (hand-made, one short call), `test_starter.py` and one test file per task. Tests for code you have not written yet are skipped |

No audio is included. You download the 30 calls once in task 7 (step 3) into `CALLS_DIR`.

## Copy it in (task 7, instead of step 1)

In Git Bash, in task 7's folder:

```bash
mkdir -p callnotes
cp -r ~/genai-kit/starters/p08-callnotes/. callnotes/
cd callnotes
uv sync
uv run python -m pytest -q
```

`uv sync` installs what step 2's `uv add` would, at the versions in the kit's `VERSIONS.md`. The tests end
with `11 passed, 8 skipped`. Steps 1 and 2 are done too (the uv project, `.gitignore`, `pythonpath`). Carry on with step 3 (download
the calls) and step 4 (copy `.env.example` to `.env` and fill in the lines the task names). `git status` must not
list `.env`.

## How to run it

| Command | What it does | Works after |
|---|---|---|
| `uv run python transcribe.py 1` (then without `1`) | Transcribes into `transcripts/`, logs `results/transcribe_times.csv` | Task 7 |
| `uv run python transcribe_fast.py`, `uv run python wer.py` | The fast size on 10 calls; `results/wer.md` | Task 8 |
| `uv run --env-file .env python summarise.py` | Notes for 30 calls in `results/notes.json` | Task 9 |
| `uv run --env-file .env python judge_actions.py` | `results/action_check.md`, `notes_checked.json` | Task 10 |
| `uv run --env-file .env python label_calls.py` | Two labelling runs and `results/call_labels.md` | Task 11 |
| `uv run --env-file .env python audio_route.py` | call-07 as audio: `results/audio_notes_call-07.json` | Task 12 |
| `uv run --env-file .env python speak.py` | `data/speech/call-07-<voice>.wav` | Task 13 |
| `uv run python -m pytest -q` and `uv run ruff check` | Tests (never a real model) and lint | Always |

## Every TODO

Search them with `grep -rn "TODO(task" .`

| Task | File | What you write |
|---|---|---|
| 7 | `transcribe.py` | `mmss`, `transcribe_call`, `transcribe_all` |
| 7 | `tests/test_transcribe.py` | Three tests with the fake Whisper model; remove the skips |
| 8 | `transcribe_fast.py` | The one call to `transcribe_all` |
| 8 | `wer.py` | `normalise`, `truth_text`, `hyp_text`, `main` |
| 9 | `backoff.py` | `is_retryable`, `call_with_backoff` (copied from your TicketSort) |
| 9 | `summarise.py` | The fields of `ActionItem` and `CallNotes`, `format_transcript`, `summarise_call`, `check_action`, `main` |
| 9 | `prompts/notes_v1.txt` | Your system instruction |
| 9 | `tests/test_summarise.py` | Three `check_action` tests; remove the skips |
| 10 | `judge_actions.py` | The fields of `Verdict` and `Verdicts`, `claims`, `judge_call`, `main` |
| 11 | `label_calls.py` | The `TicketLabel` import, `label_call`, `main` |
| 12 | `config.py` | The prices and `USD_TO_INR`, with the date read |
| 12 | `audio_route.py` | `notes_from_audio`, `main` |
| 13 | `speak.py` | `spell_digits`, `speech_text`, `speak`, `main` |
| 13 | `tests/test_speak.py` | Two tests; remove the skips |

Task 14 (the wrap-up) writes no new functions. `results/hand_check.csv` (task 10) is filled in by you, by hand.

## What you still write yourself

- All the logic above, the prompts, the judge's instruction and the tests' bodies.
- From your TicketSort (task 11): `labels.py`, `prompts/ticketsort.txt`, then `prompts/calls_v2.txt` and `PROMPTS.md`.
- `.env` (never committed); the calls stay in `CALLS_DIR` and the WAV files in `data/` (never committed).
- Everything in `transcripts/`, `transcripts_fast/` and `results/`, and `evidence.md` and `AI_LOG.md` in the task folders.

## Notes

- `config.py` reads `CALLS_DIR` with `os.environ.get(...)`, so the tests run without a `.env`. Read the model
  settings with `os.environ["CHAT_MODEL"]` (and the rest) where you call the model.
- Create the client inside `main()`; pass it into `summarise_call`, `judge_call`, `label_call`,
  `notes_from_audio` and `speak`, so tests can pass the fake one.
- Truth files may hold keys you do not use (`noise`, `implied`): ignore them.
- A symlinks warning on the first Whisper download is harmless on Windows.
- You may change any name or signature if your code still does what the task asks.
