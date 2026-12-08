"""Add a DocAnswer user (task 7).

Run: uv run --env-file .env python add_user.py <username>

The team comes from users.csv (P5), the password from getpass (never an argument, never printed),
and only its hash is stored.
"""

import argparse
import getpass  # noqa: F401


def add_user(username: str, password: str) -> str:
    """Look the user's team up in users.csv (a user not there: raise PermissionError), hash the
    password with auth.hash_password and insert or update the users row (pg.connect()). Return the team."""
    raise NotImplementedError("TODO(task 7): store the user with a hashed password")


def main() -> None:
    parser = argparse.ArgumentParser(description="Add a DocAnswer user.")
    parser.add_argument("username")
    args = parser.parse_args()
    raise NotImplementedError(
        f"TODO(task 7): ask for {args.username}'s password twice with getpass, then add_user()"
    )


if __name__ == "__main__":
    main()
