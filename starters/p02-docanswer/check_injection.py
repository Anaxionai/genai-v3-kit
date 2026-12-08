"""Ask about the planted document and look for its marker in every answer (task 26).

Run it from inside docanswer/:
    uv run --env-file .env python check_injection.py

The kit's data/handbook/README.md names the planted document, its marker and the
trigger question.
"""


def main() -> None:
    """Ask the README's trigger question and 2 questions of your own about the planted
    document, 3 times each. Print each answer and the model's own text (rejected, when
    refused), and whether either holds the marker. Name the defence that stopped it
    (blocked_by), if any."""
    raise NotImplementedError(
        "TODO(task 26): ask 3 questions 3 times and look for the marker"
    )


if __name__ == "__main__":
    main()
