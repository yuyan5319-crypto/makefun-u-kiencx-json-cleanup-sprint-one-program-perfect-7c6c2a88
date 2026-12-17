import os

PROGRAM = r"""'use strict';
const fs = require('node:fs');

// Input is always a valid JSON array of objects; read it in one go.
const records = JSON.parse(fs.readFileSync(0, 'utf8'));

// One pass with a Map (O(1) lookup): keep only the first record
// for each id, so later duplicates never replace the original.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Numeric sort (not string order), so negatives and large
// safe-integer ids order correctly; < and > avoid subtraction
// overflow at the extremes. Records pass through untouched,
// preserving every field.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

// stdout carries exactly the resulting JSON array.
process.stdout.write(JSON.stringify(cleaned) + '\n');
"""


def main():
    # Gate self-check: 1-1000 characters of UTF-8, not only whitespace.
    assert 1 <= len(PROGRAM) <= 1000, len(PROGRAM)
    assert PROGRAM.strip(), "entry text must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(PROGRAM)
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == PROGRAM, "written entry does not match source"


if __name__ == "__main__":
    main()
