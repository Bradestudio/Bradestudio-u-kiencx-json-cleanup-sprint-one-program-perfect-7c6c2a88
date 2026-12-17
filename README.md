# FIRST WINS, SORTED EXACT: 1 Map pass drops later duplicates with different data, exact comparator (never subtraction) sorts negatives and max safe integers, 0 fields touched, 906/1000 chars, 15/15 tests pass

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Bradestudio/Bradestudio-u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Bradestudio/Bradestudio-u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

## The entry

`main.py` (Python stdlib only, no network, no local imports) gate-checks and writes one text — a 906-character Node.js 22 program (906 of the 1,000 allowed characters) — to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), then re-reads the file to verify byte equality. Output is deterministic and byte-identical across runs.

The program itself: one `Map` pass keeps the first record per `id` (later duplicates, even carrying different data, are dropped untouched; `-0` and `+0` are one id under SameValueZero keys), then survivors sort with the exact relational comparator `(a.id > b.id) - (a.id < b.id)` — never `a.id - b.id`, whose subtraction can round for large safe integers — so negatives order numerically (`-10 < -2 < 0`), never as strings. Records are never mutated, so every field, nested or unicode, survives exactly; `[]` in gives `[]` out with no special case. Complexity: O(n) index + O(k log k) sort, O(n) memory, nothing quadratic. Stdout is exactly the resulting JSON array, no logging.

## Verified locally

15/15 Node tests pass: empty, single, duplicate first-wins with different data, negatives, nested/unicode fields, max safe integers (±9007199254740991), already-sorted, all-duplicates, `-0`/`+0` in both orders, and randomized inputs (n=100 to 20,000, plus 2,000 large safe-integer ids) checked against an independent reference implementation.

```sh
python3 -P -s main.py
```
