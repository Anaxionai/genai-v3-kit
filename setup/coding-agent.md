# Coding agents: set one up and use it safely (CP3 and CP4)

A **coding agent** is an AI tool that reads your project, edits files and runs commands for you.
The course uses one **only in CP3 and CP4**, the capstone's last two modules. Before that, AxTutor and chat AI may help you (each chat-AI use goes in `AI_LOG.md`), but you write the code. Never use any AI for gate or defence answers, and be ready to explain any line of your capstone.
Your mentor tells you which agent your centre provides. This page covers three, checked on 10 November 2026 (FSPY-V3 kit) and brought into this kit on 25 November 2026.

## Which agent, and what it costs

| Agent | Where it runs | Cost for you | Good to know |
|---|---|---|---|
| **GitHub Copilot, agent mode** | Inside VS Code | Free with **Copilot Free**, which limits agent use each month. Verified students get **Copilot Student**, also free, through GitHub Education. | The easiest start, because it is built into VS Code. |
| **Claude Code** | Git Bash, PowerShell or VS Code | Needs a paid Claude plan (Pro or higher) or an Anthropic API account. The free Claude plan does not include it. | Use it when your centre gives you a seat. |
| **Gemini CLI** | Git Bash or PowerShell | Its free sign-in with a personal Google account ended on 18 June 2026. It still works with a Gemini API key, within that key's limits. | Google moved free personal use to its new Antigravity CLI. Use either only if your mentor names it. |

### Copilot for students

1. Sign in to GitHub and open https://github.com/settings/education/benefits.
2. Apply as a student. GitHub asks for proof that you study, such as your college email address or your student identity card.
3. When GitHub approves you, Copilot Student appears in your account. GitHub checks every month that you are still a student.

Until you are approved, Copilot Free works, with a smaller monthly allowance.

## Install and sign in

### GitHub Copilot in VS Code

1. In VS Code, select the **Accounts** icon (bottom left) and sign in with GitHub.
2. Open the Chat view with Ctrl+Alt+I. VS Code sets up Copilot when you first open it.
3. In the Chat view, choose the **Agent** mode.

Check it: ask "Which files are in this folder?" The agent lists them.

### Claude Code

In PowerShell:

```powershell
irm https://claude.ai/install.ps1 | iex
```

Or, in Git Bash, with the Node.js you installed before P3: `npm install -g @anthropic-ai/claude-code`.
Then open a new terminal in your project folder and start it with `claude`. It asks you to sign in the first time.
Claude Code runs its commands in Git Bash when Git for Windows is installed, as it is on your laptop.

Check it: `claude --version` prints a version number.

### Gemini CLI

In Git Bash: `npm install -g @google/gemini-cli`, then start it with `gemini` in your project folder. It can use your own Gemini API key (`export GEMINI_API_KEY=...` in that terminal only), but then it spends **your free daily limit**, which your capstone's golden-set runs need. Use it only if your mentor names it.

Check it: `gemini --version` prints a version number.

## The safe loop: brief, plan, small diff, review, test

Follow these steps for every change you ask an agent to make.

1. **Commit first.** Start from a clean `git status`, so you can always go back.
2. **Write a brief** in `capstone/brief.md`: one change (one story or one golden case from your `PLAN.md`), the test that proves it works and the files the agent may change. Add "no new packages", unless you need one.
3. **Ask for a plan only:** "Read capstone/brief.md and reply with a plan. Do not change any files yet."
   - Copilot: use the Plan agent (type `/plan`).
   - Claude Code: switch to plan mode with Shift+Tab, or start it with `claude --permission-mode plan`.
   - Gemini CLI: start it with `gemini --approval-mode plan`.
4. **Check the plan.** It must name the files you expect and a test. Change what is wrong before you approve it.
5. **Let the agent make the change.** Keep each change small enough to read in one sitting.
6. **Read the diff:** run `git diff --stat`, then `git diff`, and read every changed line.
7. **Run the tests yourself:** `uv run python -m pytest -q`, and your golden-set run when the change touches a prompt, a model or retrieval. Never trust the agent's own report that the tests pass.
8. **Keep or undo.** Commit what you keep. Undo the rest with `git restore .` (it puts every changed file back as it was at your last commit) and delete new files you do not want (`git status` lists them; `git clean -n` shows what `git clean -f` would delete).
9. **Log it** in `capstone/AGENT_LOG.md` (see below).

## Rules that keep you safe

- **Approve each command.** Keep the agent in its default mode, where it asks before it runs a command or edits a file. Do not switch on any "approve everything" mode, such as Gemini CLI's `yolo` mode.
- **Keep `.env` away from the agent.** Git ignores `.env`, but an agent reads files on disk, not only what Git tracks. Never paste a key into the chat. Then, per agent:
  - **Claude Code:** add a deny rule in `capstone/.claude/settings.json` (commit it):

    ```json
    {"permissions": {"deny": ["Read(./.env)", "Read(./.env.*)", "Read(**/.env)"]}}
    ```

  - **Gemini CLI:** list `.env` in a `.geminiignore` file in the project folder (same format as `.gitignore`).
  - **Copilot:** it has no per-file block on a personal plan; keep it in its default mode, where it asks before it reads or runs anything, and refuse any request to open `.env`.
  - **In a practice copy** of your project (to try an agent), delete `.env` from the copy first.
  These settings were written from each agent's documentation and not tried on every agent: check the agent cannot read `.env` by asking it "What is in .env?" before you start. It must refuse or fail.
- **Check every new package.** Agents sometimes invent package names, and attackers publish look-alike names. Before you accept a new package, find it on pypi.org or npmjs.com under that exact name and check who maintains it.
- **Watch for weaker tests.** If the agent changed a test so that it passes, compare the test with your brief. Restore the real check and reject the change if the behaviour is wrong.
- **Stay in scope.** If the agent changes files outside your brief, reject the change and add "change only these files" to the brief.
- **Mind your data.** On free plans, your prompts and code may be used to train AI models. GitHub Copilot Free lets you switch this off. In your GitHub settings under Copilot, turn off "Allow GitHub to use my data for AI model training".
- **Undoing has limits.** Undo in the editor puts files back, but a command the agent already ran (such as a migration or `rm`) stays done. That is why you commit first and approve each command.

## `AGENT_LOG.md`: one entry for each agent change

Keep the log in **`capstone/AGENT_LOG.md`** and copy it forward with the rest of `capstone/`. Each entry has six parts:

| Part | What you write |
|---|---|
| **Brief** | The change you asked for, or a link to `capstone/brief.md`, with the story or golden-case id |
| **Plan** | The agent's plan in two or three lines, and what you changed in it |
| **Diff** | The `git diff --stat` output: which files changed, and how many lines |
| **Kept** | The parts you accepted, and why |
| **Rejected** | The parts you undid or asked the agent to redo, and why |
| **Tested** | The test command you ran yourself, and its last lines |

An example entry:

```markdown
## 2027-01-12: S4 "owner and due date on every action item" (golden cases G07, G18)

- **Brief:** capstone/brief.md: add `due` (ISO date or null) to `ActionItem`; reject a due date before the meeting date; tests in tests/test_items.py; change only schema.py, extract.py and the test; no new packages.
- **Plan:** add the field, validate it in Pydantic, one test. I asked it to keep `null` for "no date said" instead of guessing one.
- **Diff:** 3 files changed, 31 insertions(+), 6 deletions(-).
- **Kept:** the field, the validator and the test.
- **Rejected:** the agent also set `temperature=0` on the model call; against the course rules, so I undid that line.
- **Tested:** `uv run python -m pytest -q`: 24 passed (I ran it myself); golden set 26 of 30 (was 24).
```

A log where nothing was ever rejected usually means the diffs were not read. Your mentor asks about your log at each demo.

## Official guides

- Agents in VS Code (Visual Studio Code docs): https://code.visualstudio.com/docs/agents/overview
- Free access with Copilot Student (GitHub Docs): https://docs.github.com/copilot/how-tos/manage-your-account/free-access-with-copilot-student
- Set up Claude Code (Anthropic): https://code.claude.com/docs/en/setup
- Best practices for Claude Code (Anthropic): https://code.claude.com/docs/en/best-practices
- Claude Code permission settings (Anthropic): https://code.claude.com/docs/en/settings
- Gemini CLI documentation (Google): https://geminicli.com/docs/
