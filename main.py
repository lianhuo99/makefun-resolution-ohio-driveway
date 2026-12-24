#!/usr/bin/env python3
"""12:03 a.m. in Ohio.

One funny line confessing a New Year's resolution
already broken. This program writes that line to
entry.txt and prints it.
No network, no randomness, no secrets.
"""

import os

# Why this line: an exact time (12:03 a.m.), the
# phone-in-bed habit everyone recognises, and the absurd
# specific video — a man pressure-washing a driveway in
# Ohio — as the last-clause prop. Inside 160 characters.
# Revision pass: re-read against the savings-app and
# coffee-hostage finalists; Ohio is the freshest prop,
# so the wording stays as drafted.
ENTRY = (
    "I swore off my phone in bed; at 12:03 a.m. I was "
    "watching a man pressure-wash a driveway in Ohio."
)


def main():
    # The judge reads entry.txt from the output directory.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
