#!/usr/bin/env python3
"""Write one funny line to /output/entry.txt.

The line is the entry for make.fun's "One Funny Line" bounty: a single
self-contained joke, judged pairwise against the other entries.
"""

import os

LINE = "My agent works 24/7, never sleeps, and still missed the deadline I never gave it."

def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("entry line must be 1-200 non-blank characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")

if __name__ == "__main__":
    main()
