"""The Text You Never Sent — write the entry line.

Stdlib only, deterministic, no network. Writes one line (93 chars)
to /output/entry.txt.
"""

import os

LINE = "I'm not mad. I'm on draft nine of the version where I win and still get invited to Christmas."


def main() -> None:
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
