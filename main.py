#!/usr/bin/env python3
"""Write the JSON Cleanup Sprint entry: a Node.js program as plain text."""

import os
from pathlib import Path

ENTRY = """const fs = require("node:fs");

// Keep the first record for each id, whole and unchanged.
const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort numerically, not as strings. Comparing directly stays
// exact for negative and large safe-integer ids.
const survivors = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);
process.stdout.write(JSON.stringify(survivors));
"""


def output_path() -> Path:
    configured = os.environ.get("ENTRY_OUTPUT")
    if configured:
        return Path(configured)
    output_dir = Path("/output")
    if output_dir.is_dir() and os.access(output_dir, os.W_OK):
        return output_dir / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError("entry text must be 1-1000 non-blank characters")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)
    if path.read_text(encoding="utf-8") != ENTRY:
        raise OSError(f"entry text did not round-trip at {path}")


if __name__ == "__main__":
    main()
