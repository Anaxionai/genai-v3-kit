"""Kill a case inside a node, then prove it resumes from its last checkpoint (task 8).

    uv run --env-file .env python crash_test.py R01

The crash switch lives in your nodes: when os.environ.get("CRASH_AT") names the node, its FIRST line
is os._exit(1), like a laptop losing power (task 10 adds CRASH_AT=after_pay, after pay_refund).
"""

import sys

CRASH_NODE = "check_policy"


def run_until_crash(case_id: str, thread_id: str) -> int:
    """Run run_case.py as a subprocess (import os and subprocess) with CRASH_AT set; return its exit code (1 = crashed as planned).

    subprocess.run([sys.executable, "run_case.py", case_id, "--thread", thread_id],
    env=os.environ | {"CRASH_AT": CRASH_NODE}).
    """
    raise NotImplementedError("TODO(task 8): run the case with CRASH_AT in its env")


def main() -> None:
    """Pick a thread id, crash the run, then open the saver and print graph.get_state(config).next and
    .values["path"] (the case waits before check_policy), resume with
    graph.invoke(None, config, durability="sync") and print the final path: intake and lookup_order
    appear once. Task 8's "async" rerun: the `next` printed before the resume is what runs again; a node
    that reruns still appears once in the final path (its first entry was lost with its checkpoint)."""
    case_id = sys.argv[1] if len(sys.argv) > 1 else "R01"
    raise NotImplementedError(f"TODO(task 8): crash {case_id}, read the state, resume")


if __name__ == "__main__":
    main()
