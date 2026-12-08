"""render.py: turn the 30 call scripts into audio, true transcripts and labels.

For the kit maintainers only. Students never run this: they download the result with
get_calls.py (release `calls-2026-12`). Run it from this folder:

    uv run --no-project --with kokoro-onnx==0.6.1 --with av==18.1.1 python render.py --out <release folder>
    uv run --no-project --with kokoro-onnx==0.6.1 --with av==18.1.1 python render.py --out <folder> --only call-01 call-07
    uv run --no-project --with kokoro-onnx==0.6.1 --with av==18.1.1 python render.py --out <folder> --finish

Text to speech is Kokoro-82M (Apache-2.0 weights, so the audio may be shared freely) through
kokoro-onnx (MIT), on the CPU, with no key. The model files (about 350 MB) are downloaded once
into --models (default ~/genai-models/kokoro) and checked against the SHA-256 values below.

What it writes into --out, per call: call-NN.mp3 (mono, 16 kHz, 48 kbit/s) and call-NN.truth.json
(the words as spoken, in written form, with each turn's start and end measured from the render).
After every run (or with --finish alone): labels.csv and SHA256SUMS.txt for all calls in --out.
The same scripts always give the same audio timing: pauses and noise use a seed per call.
"""
import argparse
import csv
import hashlib
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE / "scripts"
MODEL_BASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
MODEL_FILES = {
    "kokoro-v1.0.onnx": "7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5",
    "voices-v1.0.bin": "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d",
}
TTS_RATE = 24000            # Kokoro's output rate
OUT_RATE = 16000            # enough for Whisper
BITRATE = 48000
CATEGORIES = ["delivery", "damaged_or_wrong", "return", "refund", "payment", "account",
              "order_change", "product_question"]   # TicketSort's 8, spelled as make_tickets.py
URGENCIES = ["low", "medium", "high"]

# Two support agents and a pool of caller voices. A caller voice is always a different voice
# from the agent's, and differs in sex or accent, so the two speakers are easy to tell apart.
AGENT_VOICES = ["af_heart", "am_michael"]
CALLER_VOICES = {
    "af_heart": ["am_fenrir", "bf_emma", "am_puck", "bm_george", "bf_isabella", "bm_fable"],
    "am_michael": ["af_bella", "bf_emma", "af_sarah", "bm_george", "af_kore", "bf_isabella"],
}
DIGIT_WORDS = "zero one two three four five six seven eight nine".split()


def lang_of(voice: str) -> str:
    return "en-gb" if voice.startswith("b") else "en-us"


def voices_for(n: int) -> dict:
    agent = AGENT_VOICES[(n - 1) % 2]
    pool = CALLER_VOICES[agent]
    return {"agent": agent, "caller": pool[(n - 1) // 2 % len(pool)]}


def speakable(text: str) -> str:
    """The text the engine reads. Order numbers (5 or more digits) are read digit by digit,
    as people say them; dates (4th), amounts (1,250) and counts are read by the engine itself."""
    return re.sub(r"\b\d{5,}\b", lambda m: " ".join(DIGIT_WORDS[int(d)] for d in m.group(0)), text)


def ensure_models(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for name, digest in MODEL_FILES.items():
        path = folder / name
        if not path.exists():
            print(f"downloading {name} ...", flush=True)
            urllib.request.urlretrieve(MODEL_BASE + name, path)
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            sys.exit(f"{path}: SHA-256 does not match; delete it and run again")


def trim(x: np.ndarray, threshold: float = 0.01, margin: float = 0.03) -> np.ndarray:
    loud = np.flatnonzero(np.abs(x) > threshold)
    if loud.size == 0:
        return x
    pad = int(margin * TTS_RATE)
    return x[max(0, loud[0] - pad): loud[-1] + pad]


def band(x: np.ndarray, low: float, high: float) -> np.ndarray:
    """A phone-line band (soft edges) for the caller's side."""
    spec = np.fft.rfft(x)
    f = np.fft.rfftfreq(x.size, 1 / TTS_RATE)
    gain = np.clip((f - low * 0.6) / (low * 0.4), 0, 1) * np.clip((high * 1.15 - f) / (high * 0.15), 0, 1)
    return np.fft.irfft(spec * gain, n=x.size).astype(np.float32)


def pink_noise(size: int, rng: np.random.Generator) -> np.ndarray:
    spec = np.fft.rfft(rng.standard_normal(size))
    f = np.fft.rfftfreq(size, 1 / TTS_RATE)
    f[0] = f[1]
    noise = np.fft.irfft(spec / np.sqrt(f), n=size)
    # a slow swell, like a room or a street behind the caller
    swell = 0.75 + 0.25 * np.sin(np.linspace(0, rng.uniform(6, 14), size) + rng.uniform(0, 6))
    noise = noise * swell
    return (noise / np.sqrt(np.mean(noise ** 2))).astype(np.float32)


def render_call(kokoro, script: dict, out: Path) -> dict:
    n = int(script["call_id"].split("-")[1])
    rng = np.random.default_rng(1000 + n)
    voices = voices_for(n)
    speed = {"agent": 0.92, "caller": float(rng.choice([0.88, 0.92, 0.95, 0.98]))}   # phone pace
    pieces, turns, cursor = [], [], 0.0
    for turn in script["turns"]:
        who = turn["speaker"]
        audio, rate = kokoro.create(speakable(turn.get("say", turn["text"])), voice=voices[who],
                                    speed=speed[who], lang=lang_of(voices[who]))
        assert rate == TTS_RATE
        audio = trim(audio.astype(np.float32))
        if who == "caller":
            audio = band(audio, 250, 3600)
        audio *= 0.12 / max(1e-6, float(np.sqrt(np.mean(audio ** 2))))     # same loudness for both
        gap = turn.get("pause_before", float(rng.uniform(0.45, 1.0)))
        start = 0.25 if not turns else max(0.0, cursor + gap)
        pieces.append((start, audio))
        end = start + audio.size / TTS_RATE
        turns.append({"n": turn["n"], "speaker": who, "start": round(start, 2), "end": round(end, 2),
                      "text": turn["text"]})
        cursor = max(cursor, end)
    total = int((cursor + 0.6) * TTS_RATE)
    mix = np.zeros(total, dtype=np.float32)
    for start, audio in pieces:
        i = int(round(start * TTS_RATE))
        mix[i:i + audio.size] += audio[: total - i]
    if script.get("noise"):
        mix += pink_noise(total, rng) * 0.12 / 10 ** (float(rng.uniform(17, 21)) / 20)
    mix *= 0.89 / max(1e-6, float(np.max(np.abs(mix))))
    write_mp3(out / f"{script['call_id']}.mp3", mix)
    truth = {"call_id": script["call_id"], "duration_s": round(total / TTS_RATE, 2),
             "category": script["category"], "urgency": script["urgency"], "noise": bool(script.get("noise")),
             "turns": turns,
             "actions": [{k: a[k] for k in ("text", "owner", "turn", "implied") if k in a} for a in script["actions"]]}
    write_truth(out / f"{script['call_id']}.truth.json", truth)
    return truth


def write_truth(path: Path, truth: dict) -> None:
    """One turn and one action per line, so the file is easy to read in an editor."""
    head = [f' {json.dumps(k)}: {json.dumps(v)},' for k, v in truth.items() if k not in ("turns", "actions")]
    turns = ",\n".join("  " + json.dumps(t, ensure_ascii=False) for t in truth["turns"])
    actions = ",\n".join("  " + json.dumps(a, ensure_ascii=False) for a in truth["actions"])
    text = "{\n" + "\n".join(head) + f'\n "turns": [\n{turns}\n ],\n'
    text += f' "actions": [\n{actions}\n ]\n}}\n' if actions else ' "actions": []\n}\n'
    assert json.loads(text) == truth
    path.write_text(text, encoding="utf-8", newline="\n")


def write_mp3(path: Path, samples: np.ndarray) -> None:
    import av
    container = av.open(str(path), "w", format="mp3")
    stream = container.add_stream("mp3", rate=OUT_RATE)
    stream.layout = "mono"
    stream.bit_rate = BITRATE
    resampler = av.AudioResampler(format=stream.codec_context.format.name, layout="mono", rate=OUT_RATE)
    frame = av.AudioFrame.from_ndarray(samples[np.newaxis, :].astype(np.float32), format="flt", layout="mono")
    frame.sample_rate = TTS_RATE
    for chunk in resampler.resample(frame) + resampler.resample(None):
        for packet in stream.encode(chunk):
            container.mux(packet)
    for packet in stream.encode(None):
        container.mux(packet)
    container.close()


def check_script(script: dict) -> list[str]:
    problems = []
    if script["category"] not in CATEGORIES:
        problems.append(f"category {script['category']!r}")
    if script["urgency"] not in URGENCIES:
        problems.append(f"urgency {script['urgency']!r}")
    numbers = [t["n"] for t in script["turns"]]
    if numbers != list(range(1, len(numbers) + 1)):
        problems.append("turns are not numbered 1, 2, 3, ...")
    for a in script["actions"]:
        if a["owner"] not in ("agent", "caller") or not 1 <= a["turn"] <= len(numbers):
            problems.append(f"action {a['text'][:30]!r}")
    return problems


def finish(out: Path) -> None:
    rows = []
    for path in sorted(out.glob("call-*.truth.json")):
        truth = json.loads(path.read_text(encoding="utf-8"))
        write_truth(path, truth)
        rows.append([truth["call_id"], truth["category"], truth["urgency"], len(truth["actions"])])
    with open(out / "labels.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["call_id", "category", "urgency", "n_actions"])
        writer.writerows(rows)
    names = sorted(p.name for p in out.iterdir() if p.name != "SHA256SUMS.txt" and p.is_file())
    sums = [f"{hashlib.sha256((out / name).read_bytes()).hexdigest()}  {name}" for name in names]
    (out / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n", encoding="utf-8", newline="\n")
    size = sum((out / name).stat().st_size for name in names)
    print(f"{len(rows)} calls in {out}, {size / 1048576:.1f} MB; wrote labels.csv and SHA256SUMS.txt")


def main() -> int:
    parser = argparse.ArgumentParser(description="Render the call scripts to audio (kit maintainers only).")
    parser.add_argument("--out", required=True, help="the release folder, e.g. out/kit-release/calls-2026-12")
    parser.add_argument("--only", nargs="*", help="call ids to render, e.g. call-01 call-07")
    parser.add_argument("--models", default="~/genai-models/kokoro", help="folder for the Kokoro model files")
    parser.add_argument("--finish", action="store_true", help="only rewrite labels.csv and SHA256SUMS.txt")
    parser.add_argument("--threads", type=int, default=0, help="CPU threads for this process (0 = all); use it when running several")
    args = parser.parse_args()
    out = Path(args.out).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    scripts = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(SCRIPTS.glob("call-*.json"))]
    bad = {s["call_id"]: check_script(s) for s in scripts if check_script(s)}
    if bad:
        sys.exit(f"script problems: {bad}")
    if not args.finish:
        import onnxruntime
        from kokoro_onnx import Kokoro
        models = Path(args.models).expanduser()
        ensure_models(models)
        options = onnxruntime.SessionOptions()
        options.intra_op_num_threads = args.threads
        session = onnxruntime.InferenceSession(str(models / "kokoro-v1.0.onnx"), options,
                                               providers=["CPUExecutionProvider"])
        kokoro = Kokoro.from_session(session, str(models / "voices-v1.0.bin"))
        for script in scripts:
            if args.only and script["call_id"] not in args.only:
                continue
            began = time.time()
            truth = render_call(kokoro, script, out)
            print(f"{script['call_id']}: {truth['duration_s']:.0f} s of audio, {len(truth['turns'])} turns, "
                  f"rendered in {time.time() - began:.0f} s", flush=True)
    finish(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
