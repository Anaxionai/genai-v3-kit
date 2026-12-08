"""What TicketSort costs per 1,000 tickets: all cloud, all tuned, or the router's mix (task 23).

Run: uv run python cost_per_1000.py      (reads results/router_log.csv, no model calls)
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_PATH = BASE_DIR / "results" / "router_log.csv"
COSTS_PATH = BASE_DIR / "results" / "router_costs.md"


def per_1000(log_path: str | Path = LOG_PATH) -> dict:
    """From the log's successful rows (empty error), return one entry per option:
    "all-cloud" (mean rupees and seconds of the cloud rows, times 1,000), "all-tuned" (the local
    rows: 0 rupees, their seconds) and "routed" (the run as it happened: total rupees and seconds
    over the tickets answered, times 1,000). Each entry: rupees_per_1000, seconds_per_ticket and
    cloud_calls."""
    raise NotImplementedError(
        "TODO(task 23): rupees and seconds per 1,000 tickets, three options"
    )


def write_costs(costs: dict, accuracy: dict, path: str | Path = COSTS_PATH) -> None:
    """Write results/router_costs.md: the three options with rupees per 1,000, seconds per ticket,
    cloud calls and label accuracy (from route_run.py), then `## A month at 10,000 tickets a day`
    with the monthly rupees per option and one sentence on the tuned model's machine time."""
    raise NotImplementedError("TODO(task 23): the cost table and the monthly estimate")


if __name__ == "__main__":
    for option, row in per_1000().items():
        print(option, row)
