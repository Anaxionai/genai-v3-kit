# Your DocAnswer goes here

This folder is empty on purpose. TaskPilot's search tool reuses **your own** DocAnswer from
P2 (the copy in your last P2 task folder), not a new search.

Task 7, step 3: from inside `taskpilot/`, copy your `docanswer/` folder here with the copy
command from P1 task 12, with one more `../` in the path. It copies the code and `.env`
without `.venv/`, caches or `data/`. Nothing is embedded again: your index stays in
`CHROMA_DIR` and the handbook in `HANDBOOK_DIR`, outside the task folders, so check your
`.env` has both (task 7, step 4).

`tools.py` puts this folder first on the import path, so `from search import top_passages`
finds your `search.py`. You may delete this note once your copy is in.
