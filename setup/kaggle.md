# Kaggle, Hugging Face and Colab: a free GPU for fine-tuning

In P9 you fine-tune a small open model. That needs an NVIDIA GPU, which your laptop does not have, so it runs in the kit's notebook on **Kaggle**, a free Google site with GPU notebooks. **Colab** is the fallback. You set up the accounts now, in Launchpad week 2 (task 28), so they are ready weeks before P9: Kaggle's phone check can take a day.

Read on 25 November 2026. Kaggle's own documentation pages load only in a browser, so the facts marked **live check** come from Kaggle's settings pages as students and mentors report them, not from a page the kit could read. Your own numbers are always on your Kaggle screen. You need no Hugging Face account for the course (section 7).

## 1. A Kaggle account

1. Open https://www.kaggle.com and select **Register**. Use your own email address (or Google account). Choose a user name you are happy to show: your notebooks show it.
2. Confirm the email Kaggle sends you.

Check it: you can open https://www.kaggle.com/me and see your profile.

## 2. Phone verification (needed for the GPU)

Kaggle gives GPUs and internet access in notebooks only to accounts with a verified phone number (live check: confirm the wording on your settings page).

1. Open https://www.kaggle.com/settings (your picture at the top right, then **Settings**).
2. Under **Phone verification**, enter your mobile number and the code Kaggle sends by SMS.
3. The page then shows your account as phone verified.

One phone number can verify one Kaggle account. If the code does not arrive, wait an hour and try again, or ask your mentor.

## 3. A notebook with a GPU

1. Select **Create**, then **New Notebook**. A notebook opens with one code cell.
2. Open the notebook's **Settings** panel on the right (or the **Settings** menu at the top), find **Accelerator**, and choose **GPU T4 x2**: two NVIDIA T4 cards, and the course notebook uses one. Kaggle no longer lists the older P100, and the fine-tuning library needs a T4 or newer anyway. Do not choose a TPU: the notebook needs an NVIDIA GPU. If Kaggle asks you to confirm, confirm.
3. In the same panel, switch **Internet** on: the notebook downloads its libraries and the base model.
4. In the code cell, type this and press Shift+Enter:

   ```text
   !nvidia-smi
   ```

   You see a table with two `Tesla T4` rows (the two cards of GPU T4 x2), each with about 15 GB of memory, and the driver version. That is the check for task 28: paste the first lines of the table.

The `!` runs a shell command inside the notebook. Nothing runs on your laptop.

## 4. Save your GPU hours

Kaggle gives each account a **weekly GPU quota** and a limit on how long one session runs. The kit gives no number for either: check both **on your own account**. Kaggle shows the quota in the notebook editor's right-hand session panel ("GPU quota", with the hours used and left, and when it resets). Record yours in task 28's `evidence.md`, under `## Kaggle GPU`. One P9 training run uses about 1 hour of it ([`../finetune/README.md`](../finetune/README.md)).

> TODO (live check before the cohort): a mentor reads the weekly GPU quota, the reset time and the session limit on a phone-verified account and writes them here, with the date read.

- The quota runs while the GPU session is **on**, even when you are not running a cell.
- When you finish, stop the session: the power button at the top right, or **Run**, then **Stop session**. Closing the browser tab does not always stop it at once.
- For a long run in P9, use **Save Version**, then **Save & Run All (Commit)**: Kaggle runs the whole notebook in the background, you can close the page, and the output is kept with the version.

## 5. Save the output

Files the notebook writes to `/kaggle/working/` are its **output**.

- In an interactive session, download a file from the **Output** section of the right-hand panel before you stop the session: the session's files are deleted when it stops.
- A saved version (**Save Version**) keeps its output: open the version, then the **Output** tab, and download the files.

P9's [`finetune/README.md`](../finetune/README.md) says which files to download (the adapter folder and the GGUF files) and where to put them (`~/genai-models/ticketsort/`, outside your repository).

## 6. When the GPU choice is missing

| What you see | Why | What to do |
|---|---|---|
| **Accelerator** offers only **None** (or the GPU options are greyed out) | The phone is not verified | Do section 2 |
| The GPU options are there, but Kaggle says your quota is used up | You used the week's GPU hours | Wait for the weekly reset (the panel shows when), or use Colab (section 8) |
| `!nvidia-smi` says `command not found` or `NVIDIA-SMI has failed` | The session started without a GPU | Choose a GPU under **Accelerator**; the session restarts |
| `pip install` fails with a network error | **Internet** is off | Switch it on in the settings panel (it needs the verified phone) |

## 7. Hugging Face: no account needed

The notebook downloads the base model from Hugging Face, a site that hosts open models. Both base models the notebook can use, the main one and the fallback, are **not gated** (Hugging Face's `gated` flag is false for both, checked on 26 November 2026). So the notebook downloads them with no account, no token and no Kaggle secret, and there is no licence button to press. The fallback's Gemma licence terms still apply to how you use it: the links are in [`../models.md`](../models.md), under "The fine-tuning base model".

If you make a Hugging Face account and a token for your own projects, never commit the token, and never paste it into `evidence.md` or a chat.

## 8. Colab, the fallback

If Kaggle's GPU is not available on the day (quota used up, phone not verified yet, or Kaggle is down), the same notebook runs on **Google Colab**:

1. Open https://colab.research.google.com with your Google account, then **File**, then **Upload notebook**, and choose the kit's notebook.
2. **Runtime**, then **Change runtime type**, then **T4 GPU**, then **Save**.
3. Run `!nvidia-smi` in a cell, as on Kaggle. Colab gives one `Tesla T4`.

Google says free Colab GPUs "vary over time", are "heavily restricted", and that notebooks run "at most 12 hours"; its limits are not published and nothing is guaranteed (Colab FAQ, read 25 Nov 2026). Download your output (the folder icon on the left) before the runtime disconnects: Colab deletes the files when it does.

## Sources (read on 25 November 2026)

- Kaggle: https://www.kaggle.com/docs/notebooks (loads in a browser only), https://www.kaggle.com/settings
- Hugging Face: the model API, `https://huggingface.co/api/models/<name>`, for the two base models in [`../models.md`](../models.md) (`"gated": false` for both, read 26 November 2026)
- Colab FAQ: https://research.google.com/colaboratory/faq.html
