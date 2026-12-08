"""Who may read what: a user's teams come from users.csv on the server, never from the question."""

import csv
from pathlib import Path

HERE = Path(__file__).parent
USERS_CSV = HERE / "users.csv"
TEAMS_CSV = HERE / "teams.csv"


def load_all_teams(path: Path = TEAMS_CSV) -> list[str]:
    """Every team in teams.csv (including "all"), sorted; [] before teams.csv is copied in. Given."""
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return sorted({row["team"] for row in csv.DictReader(f)})


ALL_TEAMS = load_all_teams()


def allowed_teams(username: str, path: Path = USERS_CSV) -> list[str]:
    """[team, "all"] for a user in users.csv (columns username,name,team).

    An unknown user raises PermissionError: they get nothing, never everything.
    """
    raise NotImplementedError("TODO(task 11): read the user's team from users.csv")
