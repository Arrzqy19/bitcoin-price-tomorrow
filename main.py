#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

The call: Bitcoin closes tomorrow at $43,750.

Why $43,750, in three steps:
1. Saturday 5 December printed a $40,833 low and flushed $1.92B of
   leverage. The bounce off that low is real, but a bounce is not a
   breakout: it runs straight into the $45,500 weekly-close ceiling,
   and ceilings that held all week do not break on a Sunday.
2. It is Fed week, and Fed-week caution keeps buyers from chasing.
   Nobody wants to be the person who bought the top the day before
   the central bank speaks, so the buying stays careful and the
   price drifts instead of running.
3. A drifting price settles toward the middle of the range. The base
   case for the week was $42,500-$45,500, whose middle is $44,000;
   $43,750 sits just below that middle, which is where a cautious
   bounce fades: above the flush low, below the ceiling, and slightly
   heavy because the buyers are waiting for the Fed.

So the number is a bounce that fades, not a bounce that flies: $43,750.
If the Fed surprises dovish, tear this up — the ceiling breaks and the
number is wrong.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# The call for tomorrow, with the reasoning in one breath: the bounce
# meets the $45,500 ceiling, Fed-week caution keeps buyers from chasing,
# and price drifts back toward the middle of the $42,500-$45,500 range.
LINE = "$43,750\nBitcoin closes tomorrow at $43,750, because the post-liquidation bounce runs into the $45,500 weekly-close ceiling while Fed-week caution keeps buyers from chasing, so price drifts back toward the middle of the $42,500–45,500 range."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
