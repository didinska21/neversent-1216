"""A calm denial, nine drafts deep, still hoping for Christmas.

The speaker opens with the classic sentence people type when the
opposite is obviously true. Then the evidence arrives: not one
angry message, but nine revisions of it. The effort is the tell.
Nobody reaches draft nine by accident, and nobody polishes a reply
that carefully unless winning the argument actually matters.

What makes the line tender instead of merely bitter is the second
goal hiding inside the first. The perfect version must do two jobs
at once: settle the score completely, and still leave the door
open for a holiday invitation. Revenge is easy to draft. Revenge
with table manners takes nine attempts and counting.

That tension deserves a clean delivery. No extra explanation, no
footnote about who started it, no tenth draft stapled on for
context. The unsent message should arrive exactly as composed,
because its restraint is part of the performance.

This program therefore does the smallest faithful job: validate
that the text is one bounded line, append a single newline, and
write it to the required output file.
"""

import os
import sys

LINE = (
    "I'm not mad. I'm on draft nine of the version where I win "
    "and still get invited to Christmas."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """Check the denial stays short, single, and self-contained."""
    if not text:
        raise ValueError("the unsent draft must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the draft must stay on one line")
    if len(text) > MAX_CHARS:
        raise ValueError("draft ten would need a smaller font")
    if text.strip() != text:
        raise ValueError("outer whitespace betrays the editing")
    if "Christmas" not in text:
        raise ValueError("the invitation is the whole second goal")
    return text


def render(text):
    """Return the validated draft plus exactly one newline."""
    return validate(text) + "\n"


def write_entry(path=OUTPUT_PATH, text=LINE):
    """Write the draft, creating the output folder when absent."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(render(text))
    return path


def main():
    """Emit the entry and report its length."""
    written = write_entry()
    assert "draft nine" in LINE  # the revision count is the confession
    print(f"wrote {len(LINE)} chars to {written}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
