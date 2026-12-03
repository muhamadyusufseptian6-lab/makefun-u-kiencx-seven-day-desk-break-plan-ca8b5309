#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one short seven-day desk-break plan (1-1000 chars, UTF-8) to
/output/entry.txt. Deterministic, stdlib only, no network, no randomness.
"""

import os
import sys

ENTRY = """Five Minutes at Your Desk: A Seven-Day Reset
Day 1, 10:00 — Neck: 5 slow rolls each way, 10 shoulder shrugs, hold each 5 sec.
Day 2, 11:00 — Eyes: 20-20-20 — every 20 min, look 20 feet away for 20 sec.
Day 3, 14:00 — Back: seated twist, 30 sec a side, 10 chin tucks, 5-sec hold.
Day 4, 10:30 — Shoulders: 10 arm circles each way, 10 blade squeezes, 5 sec.
Day 5, 15:00 — Wrists: 10 circles each way, 10 finger spreads, hold 5 sec.
Day 6, 09:30 — Legs: 10 seated marches, 10 ankle rolls each way, then 10 calf raises standing.
Day 7, 10:00 — Breathe: in 4, hold 4, out 6, six times — then repeat Day 1.
Every day ends the same way: 3 slow breaths, in 4, out 6. If Day 1 hurt and Day 7 doesn't, it worked — repeat next week.
"""


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.splitlines()[0].strip(), "first line must be the title"
    assert ENTRY.strip(), "entry must not be whitespace-only"
    with open(path, "wb") as fh:
        fh.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
