# Set up your Windows laptop

This guide sets up a Windows 11 laptop for the whole course. Everything runs on Windows.
Follow it part by part; after each step, run its check before you go on.

- **Day 1** (Launchpad task 3): VS Code and uv, in **PowerShell**. That is all you need for [`hello/ask.py`](../hello/README.md).
- **Day 2** (Launchpad tasks 7 and 8): Git for Windows, then **Git Bash as VS Code's terminal** and UTF-8 for Python.
- **Week 2** (Launchpad tasks 28 and 29), in this order: uv and Python 3.12, line endings, the course kit, **Smart App Control** (Steps 4 to 7, task 28, the laptop's part 1), then WSL 2, Docker Desktop, Ollama (Steps 8 to 10, task 29, part 2). Task 30 pulls your first local model.
- **Before P3**: Node.js.

From day 2 on, **Git Bash is your terminal**, inside VS Code. Run every course command in Git Bash, unless a step says PowerShell.
The versions the course uses are in [`../VERSIONS.md`](../VERSIONS.md). The model names are in [`../models.md`](../models.md).

## Before you start

- **Windows 11, version 23H2 or newer.** Press Windows+R, type `winver` and press Enter. Docker Desktop needs 23H2 or newer.
- **At least 8 GB of memory** (16 GB is easier) and **30 GB of free disk space** (Docker Desktop, the lab images and a small local model take most of it).
- **Virtualisation turned on.** Open Task Manager, select Performance, then CPU. It must say `Virtualization: Enabled`. If it says Disabled, ask your mentor to turn on Intel VT-x or AMD SVM in the laptop's BIOS.
- **An administrator account** on the laptop, for WSL 2 and Docker Desktop.
- Keep the charger plugged in. If your laptop does not run Windows, ask your mentor for the matching steps.

## Day 1: VS Code and uv (PowerShell)

You have no Git Bash yet, so every command here runs in **PowerShell** (press the Windows key, type `PowerShell`, press Enter).

### VS Code

1. Install VS Code from https://code.visualstudio.com/download with the default options.
2. Open VS Code, select **Extensions** (Ctrl+Shift+X), search for **Python** and install the extension from Microsoft.

Check it in PowerShell: `code --version` prints a version number.

### uv

uv installs Python and runs your programs. In PowerShell:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close every terminal window and VS Code, then open a new PowerShell window and check it:

```powershell
uv --version
```

It prints `uv` and a version number. You do not install Python yourself: the first `uv run` downloads it. You can now run [`../hello/ask.py`](../hello/README.md).

## Day 2: Git, Git Bash in VS Code, UTF-8

### Step 1: Git for Windows (Launchpad task 7)

Install Git from https://git-scm.com/downloads/win with the default options. They include Git Bash and Git Credential Manager (for signing in to GitHub).

Check it: open **Git Bash** from the Start menu and run `git --version`. It prints `git version 2.` and more numbers. Any version from 2.45 is fine.

### Step 2: Git Bash as VS Code's terminal (Launchpad task 8)

1. In VS Code, press Ctrl+Shift+P and type `Terminal: Select Default Profile`.
2. Choose **Git Bash**.

Check it: open a new terminal (**Terminal**, then **New Terminal**). The prompt shows `MINGW64`, and `uname -s` prints a line that starts with `MINGW64`.

### Step 3: Python and UTF-8 (Launchpad task 8)

Without UTF-8 mode, Python in Git Bash cannot print characters such as `₹`, `é` or `नमस्ते` through a pipe or into a file, and model answers often contain them. Turn it on once, in Git Bash:

```bash
setx PYTHONUTF8 1
```

It prints `SUCCESS: Specified value was saved.` Close and reopen VS Code (the setting reaches new windows only). Check it:

```bash
uv run --python 3.12 python -c "print('₹ ok')" | cat
```

You see `₹ ok`. An error that names `charmap` means the setting is not on yet: close every VS Code window and open it again.

## Week 2: the rest of the laptop (Launchpad tasks 28 and 29)

Steps 4 to 7 belong to task 28 (part 1) and Steps 8 to 10 to task 29 (part 2). Do these steps in this order. Only the `wsl` commands and the Smart App Control check run in PowerShell; everything else runs in Git Bash.

### Step 4: uv and Python 3.12

```bash
uv --version
uv python install 3.12
uv run --python 3.12 python --version
```

The last line prints `Python 3.12.` and more numbers. uv's Python is the only Python you need.

**Pin 3.12 in every project.** uv may download a newer Python (3.15) when a project does not say which one to use, and some course libraries do not support it yet. In each new project folder run, once:

```bash
uv init --bare --python 3.12 ticketsort
cd ticketsort
uv python pin 3.12
```

`uv python pin 3.12` writes a `.python-version` file; commit it. Three ways you will use uv:

| Command | What it does |
|---|---|
| `uv run ~/genai-kit/hello/ask.py "..."` | Runs a single script. If the script lists its libraries in a `# /// script` block at the top, uv installs them first |
| `uv add google-genai pydantic` | Adds libraries to the project in this folder (`pyproject.toml` and `uv.lock`) |
| `uv run python -m pytest -q` | Runs a command inside the project's environment |

### Step 5: Line endings (the Eol check)

Windows ends each line of a text file with two characters (CRLF); Linux ends it with one (LF). Containers need LF: a file saved with CRLF can fail inside a container with errors such as `$'\r': command not found`.

1. In VS Code, open **Settings** (Ctrl+,), select the **User** tab, and search for `eol`.
2. Set **Files: Eol** to `\n`.

Check it in Git Bash:

```bash
grep eol "$APPDATA/Code/User/settings.json"
```

It prints a line with `"files.eol": "\n"`. If it prints nothing, you set it under the **Workspace** tab: set it under **User**. A new file then shows `LF`, not `CRLF`, at the bottom right of VS Code.

### Step 6: Clone the course kit

```bash
git clone https://github.com/Anaxionai/genai-v3-kit.git ~/genai-kit
```

This makes `~/genai-kit` (`C:\Users\<your name>\genai-kit`). Keep it next to your course repository, never inside it. Update it when a task says so: `git -C ~/genai-kit pull`.

Check it: `ls ~/genai-kit` lists `README.md`, `VERSIONS.md`, `models.md`, `setup`, `hello`, `lab` and more.

### Step 7: Smart App Control

Smart App Control is a Windows 11 security feature. It blocks programs and program parts (DLL files) that Microsoft does not know or that are not signed. A new Windows 11 laptop may have it **On**.

**For this course, Smart App Control must be Off, or you must work in the dev container (Way 2 below).** With it on, uv projects fail: the small `python.exe` that uv puts in each project's `.venv` folder is not signed, so Windows blocks it, and `uv run`, `uv add` and `uv run python -m pytest` stop with `An Application Control policy has blocked this file`. It also blocks parts of libraries the course uses:

- the `python.exe` in every uv project's `.venv` folder;
- `psycopg`'s binary driver (`psycopg[binary]`), the PostgreSQL library (P4 onwards);
- native parts of other libraries, such as `onnxruntime` (P7), `pyarrow` and some PyTorch files (P5);
- uv's newest Python (3.15): its `_ctypes` module. Pinning 3.12 (Step 4) avoids it;
- sometimes `pytest.exe`. Run tests as `uv run python -m pytest -q`, which works the same.

**Check whether it is on.** Open **Windows Security**, select **App & browser control**, then **Smart App Control settings**. It says On, Evaluation or Off. Or in PowerShell:

```powershell
(Get-MpComputerStatus).SmartAppControlState
```

It prints `On`, `Eval` or `Off`. With `Off` you are done: go to Step 8.

**Test it** (Git Bash):

```bash
mkdir -p ~/sac-test && cd ~/sac-test && uv init --bare --python 3.12 && uv add "psycopg[binary]" && uv run python -c "import psycopg; print('project OK')"
cd ~ && rm -rf ~/sac-test
```

Success prints `project OK`. If it says `Failed to spawn: python` or `An Application Control policy has blocked this file`, Smart App Control blocks the course. Choose one of the two ways below.

**Way 1: turn Smart App Control off on your own laptop.**

1. Open **Windows Security**, then **App & browser control**, then **Smart App Control settings**.
2. Select **Off**. Windows asks for confirmation: confirm.
3. Run the test again. It prints `project OK`.

Do this only on a laptop that is yours. On a laptop that belongs to your centre or employer, ask its owner first. Microsoft's page "What is Smart App Control?" says recent Windows updates allow it to be turned on again without reinstalling Windows; on older builds, turning it off was permanent until a reset. Keep Windows updated, and keep Microsoft Defender Antivirus on either way.

**Way 2: keep it on, and run the course's Python in the dev container.** The kit's [`.devcontainer`](../.devcontainer/devcontainer.json) is Linux with Python 3.12, uv and Docker. Smart App Control does not apply inside it. You need Docker Desktop first (Step 9), then:

1. Install the VS Code extension **Dev Containers** (from Microsoft).
2. Copy the kit's folder into your course repository once, and commit it:

   ```bash
   cp -r ~/genai-kit/.devcontainer <your course repository>/
   ```

3. Open the repository in VS Code, press Ctrl+Shift+P and run `Dev Containers: Reopen in Container`. The first time takes 5 to 10 minutes. VS Code's terminal then runs inside the container, and every course command works there.

Inside the dev container: start the lab from its terminal (`cd` to a copy of the kit inside the container: `git clone https://github.com/Anaxionai/genai-v3-kit.git ~/genai-kit` there too), and use the lab's `ollama` profile instead of Ollama for Windows ([`../lab/README.md`](../lab/README.md)).

For one script, you can also run Python 3.12 in a container without the dev container:

```bash
MSYS_NO_PATHCONV=1 docker run --rm -v "$(pwd -W)":/w -w /w ghcr.io/astral-sh/uv:python3.12-bookworm-slim uv run --no-project --with "psycopg[binary]" python your_script.py
```

### Step 8: WSL 2

WSL 2 runs a small Linux system inside Windows. Docker Desktop runs on it; you will not use Linux directly.
Open **PowerShell as administrator** (right-click PowerShell and choose **Run as administrator**) and run:

```powershell
wsl --install
```

Restart the laptop when it asks. If a Linux window opens after the restart and asks for a user name and password, choose a short name and a password you will remember; the course does not use it, so you can close the window.

Check it in PowerShell:

```powershell
wsl --version
wsl -l -v
```

`wsl --version` shows `WSL version: 2.` and more numbers (if it is not recognised, run `wsl --update`). `wsl -l -v` lists at least one line with `2` under `VERSION`.

### Step 9: Docker Desktop

Docker Desktop runs containers on Windows. The course uses it for the lab (PostgreSQL, Phoenix, Mailpit) and to package your projects.
**Licence:** Docker Desktop is free under the Personal plan for individual learning, and for small businesses with fewer than 250 employees and less than $10 million in yearly revenue.

1. Download **Docker Desktop for Windows (x86_64)** from https://docs.docker.com/desktop/setup/install/windows-install/.
2. Run the installer. Keep **Use WSL 2 instead of Hyper-V** ticked, then finish. Restart the laptop if it asks.
3. Start **Docker Desktop** from the Start menu, accept the agreement (signing in is optional), and wait until it says **Engine running**.

Check it in Git Bash:

```bash
docker run hello-world
docker compose version
```

You see `Hello from Docker!`, then `Docker Compose version` and a number.

**Limit Docker's memory on an 8 GB laptop**, so Windows, VS Code and your browser keep enough. Create the file `~/.wslconfig` (`C:\Users\<your name>\.wslconfig`) with these lines:

```ini
[wsl2]
memory=3GB
swap=2GB
```

Then run `wsl --shutdown` in PowerShell, wait 8 seconds and start Docker Desktop again. On 16 GB, `memory=8GB` is a good limit, or skip the file.

**Git Bash and Docker: the path rule.** Git Bash turns any word that looks like a Linux path, such as `/data`, into a Windows path before Docker sees it. When a `docker` command names a path inside a container, put `MSYS_NO_PATHCONV=1` in front of it, one command at a time (never `export` it):

```bash
MSYS_NO_PATHCONV=1 docker run --rm alpine ls /etc
```

You do not need it for `docker compose up`, for paths inside a Compose file, or for `docker exec -i ... < file.sql`.

### Step 10: Ollama for Windows

Ollama runs small open models on your own laptop, with no key, no limit and no internet once a model is downloaded. It needs about 4 GB of disk for the program, plus the models.

1. Download and run `OllamaSetup.exe` from https://ollama.com/download/windows (no administrator rights needed). Or, in PowerShell: `irm https://ollama.com/install.ps1 | iex`.
2. Ollama starts in the background (a llama icon in the tray) and listens on `http://localhost:11434`.
3. Close and reopen VS Code.

Check it in Git Bash:

```bash
ollama --version
curl http://localhost:11434
```

You see a version number, then `Ollama is running`. Do not pull a model yet: Launchpad task 30 pulls your `LOCAL_MODEL` (16 GB and 8 GB values in [`../models.md`](../models.md)). Models are stored in your home folder; if C: is short of space, set `OLLAMA_MODELS` to a folder on another drive in your user environment variables, then quit and restart Ollama.

**Which memory do you have?** Task Manager, Performance, Memory: the total is at the top right. 8 GB laptops use the 8 GB values in `models.md`.

## Before P3: Node.js

You need Node.js only for two tools that run with `npx`: the MCP Inspector (P3) and promptfoo (P2, P11). You write no JavaScript with it. In PowerShell:

```powershell
winget install OpenJS.NodeJS.LTS
```

On 25 November 2026 this installs Node.js 26 LTS, which both tools support. Close and reopen VS Code, then check it in Git Bash: `node --version` prints `v26.` (or `v24.22.1` or newer); `npx --version` prints a number.

## Laptops with 8 GB of memory

The course works on 8 GB with these habits:

- **The smaller local model**: use the 8 GB values of `LOCAL_MODEL` and `LOCAL_VISION_MODEL` in [`../models.md`](../models.md), and `STT_MODEL_FAST` in P8 if speech to text runs out of memory.
- **One lab profile at a time** ([`../lab/README.md`](../lab/README.md)); stop it at the end of each task. P6 and P11 need two profiles together: close other programs then.
- **Never a local model and Docker at once**: quit Docker Desktop from the tray while Ollama answers.
- **Docker's memory limit** in `~/.wslconfig` (Step 9).
- **PyMuPDF in place of docling** for PDFs (P5): docling downloads large layout models. `uv add pymupdf` and read headings and tables like this:

  ```python
  import pymupdf

  doc = pymupdf.open("data/handbook/pdf/travel-hotels-and-meals.pdf")
  for page in doc:
      for block in page.get_text("dict")["blocks"]:
          for line in block.get("lines", []):
              for span in line["spans"]:
                  if span["size"] >= 13:                 # bigger text = a heading (check the sizes in your PDFs)
                      print("HEADING:", span["text"])
      for table in page.find_tables().tables:            # ruled tables
          print(table.to_markdown())                     # the table as Markdown, amounts kept whole
  ```

  Each heading starts a new section, as docling's `SectionHeaderItem` does; each `table.to_markdown()` replaces a `TableItem`. Use `to_markdown()`, not `table.extract()`: `extract()` splits an amount such as `₹6,000` into `₹6 000` and a stray comma.

## Final check

Run these in Git Bash, in VS Code's terminal.

| Command | You see |
|---|---|
| `uname -s` | a line starting with `MINGW64` |
| `git --version` | `git version 2.` and more |
| `uv run --python 3.12 python --version` | `Python 3.12.` and more |
| `grep eol "$APPDATA/Code/User/settings.json"` | a line with `"files.eol": "\n"` |
| `ls ~/genai-kit` | `README.md`, `VERSIONS.md`, `models.md` and the kit folders |
| `docker run hello-world` | `Hello from Docker!` |
| `ollama --version` | a version number |
| `node --version` | `v26.` or `v24.22.` or newer (before P3) |

## If something goes wrong

| What you see | What to do |
|---|---|
| `uv`, `ollama`, `node` or `npx` is not recognised | The terminal was open before the install. Close every terminal and VS Code, then open them again. |
| `An Application Control policy has blocked this file`, or `Failed to spawn: python` | Smart App Control blocks it: Step 7. |
| `uv run python --version` shows 3.15 or another version | Run `uv python pin 3.12` in the project, delete `.venv` (`rm -rf .venv`), then run the command again. |
| `wsl --install` or Docker Desktop says virtualisation is off | Turn on Intel VT-x or AMD SVM in the BIOS. Ask your mentor if you are unsure. |
| Docker Desktop says WSL needs an update | Run `wsl --update` in PowerShell, then start Docker Desktop again. |
| `error during connect` or `Is the docker daemon running?` | Start Docker Desktop and wait for **Engine running**, then open a new terminal. |
| An error shows a path such as `C:/Program Files/Git/...` | Add `MSYS_NO_PATHCONV=1` in front of the `docker` command (Step 9). |
| `the input device is not a TTY` | Put `winpty` in front of a `docker exec -it ...` command. |
| `UnicodeEncodeError` and `charmap` | Do Step 3, then reopen VS Code. |
| `$'\r': command not found` or `bad interpreter` | The file has CRLF line endings. In VS Code, select `CRLF` in the status bar, choose `LF` and save. Then do Step 5. |
| `port is already allocated` for 5432, 6006, 1025, 8025 or 11434 | Another container or program uses the port. `docker ps`, then `docker stop <name>`; for 11434, do not run the lab's `ollama` profile beside Ollama for Windows. |
| A local model answers very slowly or the laptop freezes | Use the 8 GB model, quit Docker Desktop and close browser tabs. |
| `curl http://localhost:11434` fails | Start Ollama from the Start menu and wait for the tray icon. |
