#!/usr/bin/env python3
"""Battery at 12 Percent: the funniest one-line excuse.

The battery did not die. It faked it, because fear is the only
language its owner reliably answers with a charger.
"""
import pathlib

LINE = (
    "I didn't die at 12% \u2014 I faked it. You only plug me in "
    "when you're scared, never when I ask nicely."
)
DEST = pathlib.Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
