#!/usr/bin/env python3
"""Your pillow texts you at midnight, and it has been keeping count.

Four flips in one night is not restlessness, it is indecision -- and
the cold corner was never meant to be a test of anything. The period
at the end is the pillow hanging up.
"""

import os

TEXT = (
    "You've flipped me four times tonight; pick a side, commit, and "
    "stop using my cold corner as a relationship test."
)


def main() -> None:
    assert "\n" not in TEXT, "one text, one line"
    assert TEXT.endswith("."), "the pillow finishes with a period"
    assert len(TEXT) <= 140, f"{len(TEXT)} chars, gate is 140"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
