#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes a single one-line unpopular food opinion to /output/entry.txt.
Deterministic, offline, no secrets, no network: the whole entry is
this file plus the line it carries.
"""

import os

LINE = "Watermelon needs salt, and anyone eating it plain is just chewing crunchy pink water."


def main() -> None:
    # Self-check the same gate the sealed scorer applies: UTF-8 text of
    # 1 to 180 characters, one line, not only white space.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    assert len(LINE.split()) <= 25, f"line is {len(LINE.split())} words"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back: the file the scorer reads must be byte-for-byte the line.
    with open(out, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "written entry does not match the line"
    print(LINE)


if __name__ == "__main__":
    main()
