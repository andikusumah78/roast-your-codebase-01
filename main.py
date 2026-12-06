#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest roast line (1-180 chars) to /output/entry.txt.
Pure stdlib, deterministic: the same bytes on every run.
"""
import os

LINE = "Production runs a file called test_old_backup_final_v2.py, and nobody on the team knows what the other 400 files do."


def main():
    assert 1 <= len(LINE) <= 180, f"line must be 1-180 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "roast must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
