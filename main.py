"""The Text You Never Sent — write the entry line.

Stdlib only, deterministic, no network. Writes one line (93 chars)
to /output/entry.txt.

Mechanism: the denial collapses under its own evidence -- draft nine
proves the anger the first sentence rejects. The real tension is the
double goal: win the argument and keep the Christmas invitation, so
every draft is really a negotiation between honesty and belonging.
That impossible brief is why the text is never sent.
"""

import os

LINE = "I'm not mad. I'm on draft nine of the version where I win and still get invited to Christmas."


def main() -> None:
    """Validate the line length, then write it with one trailing newline."""
    assert 1 <= len(LINE) <= 280, "entry line must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
