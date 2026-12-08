"""get_calls.py: download the 30 recorded support calls for CallNotes (P8).

    uv run --no-project python ~/genai-kit/data/calls/get_calls.py --out ~/genai-data/calls
    uv run --no-project python ~/genai-kit/data/calls/get_calls.py --out ~/genai-data/try --only call-01
    uv run --no-project python get_calls.py --source <folder with the release files>   (testing)

The files are attached to the kit repository's release `calls-2026-12` (too big for Git):
call-01.mp3 ... call-30.mp3, call-01.truth.json ... call-30.truth.json and labels.csv.
They are saved flat into --out (default: data/calls), and `~` is expanded. Each file is checked
against the release's SHA256SUMS.txt; a file that is already there and correct is not downloaded
again, so you can run the command twice. Standard library only.
"""
import argparse
import hashlib
import json
import shutil
import sys
import urllib.error
import urllib.request
from pathlib import Path

KIT_REPO = "https://github.com/Anaxionai/genai-v3-kit"   # the address in the kit README
TAG = "calls-2026-12"
BASE = f"{KIT_REPO}/releases/download/{TAG}/"
SUMS = "SHA256SUMS.txt"


def fetch(name: str, source: Path | None) -> bytes:
    if source is not None:
        path = source / name
        if not path.exists():
            sys.exit(f"{path} does not exist")
        return path.read_bytes()
    request = urllib.request.Request(BASE + name, headers={"User-Agent": "genai-kit-get-calls"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return response.read()
    except urllib.error.HTTPError as err:
        sys.exit(f"Could not download {BASE + name} ({err.code}). Check that the release {TAG} exists "
                 f"at {KIT_REPO}/releases, or download the files by hand from there.")
    except urllib.error.URLError as err:
        sys.exit(f"Could not reach {BASE + name}: {err.reason}. Check your internet connection and try again.")


def call_id(text: str) -> str:
    """Accept call-07, 07 or 7."""
    number = text.lower().removeprefix("call-")
    if not number.isdigit() or not 1 <= int(number) <= 99:
        sys.exit(f"--only expects a call id like call-07, not {text!r}")
    return f"call-{int(number):02d}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Download the CallNotes support calls (kit release calls-2026-12).")
    parser.add_argument("--out", default="data/calls", help="folder to save into (default: data/calls)")
    parser.add_argument("--only", nargs="+", metavar="CALL", help="only these calls, e.g. --only call-01")
    parser.add_argument("--source", help="read the release files from this local folder instead of GitHub")
    args = parser.parse_args()
    out = Path(args.out).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    source = Path(args.source).expanduser() if args.source else None

    sums = {}
    for line in fetch(SUMS, source).decode("utf-8").splitlines():
        if line.strip():
            digest, name = line.split(maxsplit=1)
            sums[name.strip()] = digest
    wanted = sorted(sums)
    if args.only:
        ids = {call_id(c) for c in args.only}
        unknown = sorted(i for i in ids if f"{i}.mp3" not in sums)
        if unknown:
            sys.exit(f"No such call in the release: {', '.join(unknown)} (there are call-01 to call-30)")
        wanted = [n for n in wanted if n == "labels.csv" or n.split(".")[0] in ids]

    fetched = kept = 0
    for name in wanted:
        target = out / name
        if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() == sums[name]:
            kept += 1
            continue
        data = fetch(name, source)
        if hashlib.sha256(data).hexdigest() != sums[name]:
            sys.exit(f"{name}: the download is damaged (checksum does not match). Run the command again.")
        part = target.with_name(name + ".part")
        part.write_bytes(data)
        shutil.move(part, target)
        fetched += 1

    calls = sorted(n.split(".")[0] for n in wanted if n.endswith(".truth.json"))
    for cid in calls:
        truth = json.loads((out / f"{cid}.truth.json").read_text(encoding="utf-8"))
        minutes, seconds = divmod(round(truth["duration_s"]), 60)
        print(f"{cid}  {minutes}:{seconds:02d}  {len(truth['turns'])} turns  {cid}.mp3  {cid}.truth.json")
    print(f"{len(calls)} calls in {out} ({fetched} files downloaded, {kept} already there), plus labels.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
