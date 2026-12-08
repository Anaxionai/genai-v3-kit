"""Search DocAnswer Pro's index for policy passages. It runs INSIDE your docanswer/ folder:

    cd "$DOCANSWER_DIR" && uv run --env-file .env python <full path>/policy_query.py "refund window for damaged items"

tools.search_policy() starts it that way, so it uses DocAnswer's own .env, database and libraries.
It prints one line of JSON: a list of passages (chunk_id, doc_id, title, section, text, ...).
"""

import json
import os
import sys

sys.path.insert(0, os.getcwd())  # given: lets Python find DocAnswer's search_pg.py in the current folder


def main() -> None:
    question = " ".join(sys.argv[1:])
    # TODO(task 7): import search from search_pg and call it with k=3, teams=["all"] and mode="hybrid"
    # (hybrid, not rerank: the cross-encoder would load in every call). The refund policy is a team
    # "all" document.
    passages: list[dict] = []
    raise NotImplementedError(f"TODO(task 7): call DocAnswer's search for {question!r}")
    print(json.dumps(passages, default=str))  # given: one line of JSON on stdout


if __name__ == "__main__":
    main()
