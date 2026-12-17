"""FIRST WINS, SORTED EXACT: 1 Map pass, O(n log n), 0 fields touched, 906/1000 chars.

JSON Cleanup Sprint: One Program, Perfect Output -- make.fun entry.
Writes the 906-character Node.js 22 program below to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Stdlib only, no network,
deterministic. The program keeps the first record per id in one Map
pass, sorts survivors with an exact relational comparator (never
subtraction, which can round at large safe integers), and writes
exactly the resulting JSON array to stdout.
"""

import os
import sys

ENTRY = """// JSON cleanup: first record per id wins, survivors sorted by numeric id.
// One Map pass: O(n) index + O(k log k) sort, O(n) memory. Records are
// never mutated, so every field survives exactly; [] in gives [] out.
const fs = require("node:fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();
for (const record of records) {
  // SameValueZero keys make -0 and +0 one id; first write wins, later
  // duplicates (even with different data) are dropped untouched.
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}
const survivors = [...firstById.values()];
// Relational comparator, never a.id - b.id: subtraction can round for
// large safe integers; comparisons stay exact and negatives order
// numerically (-10 < -2 < 0), not as strings.
survivors.sort((a, b) => (a.id > b.id) - (a.id < b.id));
process.stdout.write(JSON.stringify(survivors));
"""


def gate(text):
    """Self-checks mirroring the brief: gate caps, then the invariants."""
    if not text.strip():
        sys.exit("entry text is blank")
    if not 1 <= len(text) <= 1000:
        sys.exit("entry must be 1-1000 characters, got %d" % len(text))
    if len(text) != 906:
        sys.exit("entry must be exactly 906 characters, got %d" % len(text))
    # One-pass first-wins indexing, records untouched.
    for needle in ("new Map()", "firstById.has(record.id)",
                   "firstById.set(record.id, record)"):
        if needle not in text:
            sys.exit("entry lost its first-wins Map pass: %s" % needle)
    # Exact relational comparator; subtraction must never appear as code.
    if "(a.id > b.id) - (a.id < b.id)" not in text:
        sys.exit("entry lost its exact relational comparator")
    # Stdin in, exactly the JSON array out, stdlib only, no log noise.
    for needle in ('require("node:fs")', 'fs.readFileSync(0, "utf8")',
                   "JSON.parse", "JSON.stringify(survivors)",
                   "process.stdout.write"):
        if needle not in text:
            sys.exit("entry lost its I/O discipline: %s" % needle)
    for banned in ("console.log", "console.error"):
        if banned in text:
            sys.exit("entry must not log: %s" % banned)


def main():
    gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        if fh.read() != data:
            sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes)" % (path, len(ENTRY), len(data)))


if __name__ == "__main__":
    main()
