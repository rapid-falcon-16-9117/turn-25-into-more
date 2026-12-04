#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes the final one-line money plan to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
Standard library only.
"""

import os
import sys

LINE = (
    "Spend $18 on car-wash soap, sponges and towels plus $7 on flyers; "
    "offer $20 driveway washes (30 minutes each), book 5 customers today, "
    "target $100 (5 \u00d7 $20) by day 7; if no bookings in 2 days, "
    "drop to $12 and wash one car free for a review."
)


def main() -> int:
    # Built-in character self-check: the gate requires 1-240 characters.
    if not 1 <= len(LINE) <= 240:
        print(f"ERROR: entry is {len(LINE)} characters, must be 1-240",
              file=sys.stderr)
        return 1
    if not LINE.strip():
        print("ERROR: entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
