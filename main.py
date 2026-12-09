#!/usr/bin/env python3
"""ETH Tomorrow Call - make.fun entry program.

Writes one sharp ETH forecast for tomorrow (2026-12-10) to
$OUTPUT_DIR/entry.txt (default /output/entry.txt).

The forecast rests on live market data captured 2026-12-09 00:15 UTC:
ETH at $1,430.50, off 0.9% over 24 hours, having recovered roughly 17%
from the $1,243 low printed on 5 December. The Federal Reserve delivers
its December rate decision on 9 December at 2:00 p.m. ET; futures imply
about a 95% probability of a 25-basis-point hike to 4.00-4.25%, with
further tightening already priced for early 2027. ETH trades well under
its 50-day average near $1,870, while US spot ETH ETFs have recorded 13
consecutive sessions of outflows. The $1,500 level is the first
resistance to watch: ETH briefly reached it on 8 December before
retreating.

The program runs in a sandbox with no network, so the text is baked in
here and written deterministically. Standard library only.
"""

import os
import sys

ENTRY_TEXT = (
    "ETH falls tomorrow as the Federal Reserve's 25-basis-point rate "
    "hike on December 9 tightens financial conditions and extends the "
    "sell-off. The call is wrong if ETH trades above $1,500."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> int:
    # Clean only the output directory's contents, never the directory
    # itself: on the grader it is a volume mount, and removing it fails.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)

    out_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

    # Gate self-check: the sealed scorer requires UTF-8 text of
    # 1-240 characters, not only whitespace.
    chars = len(ENTRY_TEXT)
    if chars < 1 or chars > 240 or not ENTRY_TEXT.strip():
        print(f"entry.txt failed the gate: {chars} characters", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({chars} characters, "
          f"{len(ENTRY_TEXT.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
