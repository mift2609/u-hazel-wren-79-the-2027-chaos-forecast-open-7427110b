#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one line forecasting how chaotic the
2027 economic crisis will be (max 140 characters)."""

import os
import stat

LINE = (
    "By March 2027, bread is $11 a loaf, the food bank queue wraps the "
    "block, and the woman at the front says, 'I had a job last Tuesday.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
