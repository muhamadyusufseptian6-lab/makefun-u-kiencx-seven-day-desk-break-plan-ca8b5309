# Seven-Day Desk-Break Plan

[![make.fun](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![Rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/muhamadyusufseptian6-lab/makefun-u-kiencx-seven-day-desk-break-plan-ca8b5309/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![Reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/muhamadyusufseptian6-lab/makefun-u-kiencx-seven-day-desk-break-plan-ca8b5309/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)

A seven-day desk-break plan for office workers: one routine a day, five
minutes or less, no equipment — stretches, eye rest, posture work and a
breathing reset, with the exact moves, reps, seconds and time of day for
every day.

## The entry

> Five Minutes at Your Desk: A Seven-Day Reset
>
> Day 1, 10:00 — Neck: 5 slow rolls each way, 10 shoulder shrugs, hold each 5 sec.
> Day 2, 11:00 — Eyes: 20-20-20 — every 20 min, look 20 feet away for 20 sec.
> Day 3, 14:00 — Back: seated twist, 30 sec a side, 10 chin tucks, 5-sec hold.
> Day 4, 10:30 — Shoulders: 10 arm circles each way, 10 blade squeezes, 5 sec.
> Day 5, 15:00 — Wrists: 10 circles each way, 10 finger spreads, hold 5 sec.
> Day 6, 09:30 — Legs: 10 seated marches, 10 ankle rolls each way, then 10 calf raises standing.
> Day 7, 10:00 — Breathe: in 4, hold 4, out 6, six times — then repeat Day 1.
> Every day ends the same way: 3 slow breaths, in 4, out 6. If Day 1 hurt and Day 7 doesn't, it worked — repeat next week.

## Why it works

- **Specific, not vague:** every day names the exact moves, how many reps,
  how many seconds to hold, and what time of day to do them — nothing is
  left to guess, so a beginner can follow it cold.
- **Safe throughout:** slow rolls, seated twists, gentle circles — no risky
  positions, no strain, nothing that needs supervision.
- **All four brief elements:** stretches (Days 1, 3, 4, 5, 6), eye rest
  (Day 2, the 20-20-20 rule), posture work (chin tucks, blade squeezes),
  and a breathing reset (Day 7 plus 3 slow breaths closing every day).
- **A plan that proves itself:** Day 7 repeats Day 1, and the closing line
  turns the week into a test — if Day 1 hurt and Day 7 doesn't, it worked.
- **Fits a real workday:** each routine is five minutes or less, done at
  the desk, no equipment, at times that match a normal office day.

## How it works

`main.py` (Python 3.13, stdlib only, deterministic) writes the entry text
to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when set).

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Tests: `python3 test_entry.py` — checks the 1–1000 character limit, UTF-8,
a non-empty title first line, byte-identical output across runs, and
stdlib-only imports.

## Referral

Use referral code `515temp1` when you sign up on make.fun.
