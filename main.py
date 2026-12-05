"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt (UTF-8, 1-280 chars,
no trailing newline).
"""

import os

LINE = "Don't open that 25x SOL long at $214 because one green candle printed at 3 a.m. \u2014 by 7 a.m. you're liquidated at $205 and your 'conviction trade' is a screenshot getting roasted in the group chat."

MAX_CHARS = 280  # gate: /output/entry.txt is UTF-8 text of 1 to 280 chars


def main() -> None:
    line = LINE
    if not line.strip():
        raise SystemExit("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"line is {len(line)} chars, over the 280-char gate")
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
