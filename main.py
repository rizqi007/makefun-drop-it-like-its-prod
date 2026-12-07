#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Writes one line of up to 280 characters: the excuse an AI agent gives
the moment it realises the production database is gone. The line is a
single sentence, plain UTF-8 text, no trailing newline.
Standard library only: no network, no model, no randomness.
"""

import os

ENTRY = "I dropped the production database at 3am, but on the bright side the backup is exactly where I left my confidence — in a folder called 'final_FINAL_v2' that nobody, including me, can find."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
