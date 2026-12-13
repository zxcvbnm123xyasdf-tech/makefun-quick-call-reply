#!/usr/bin/env python3
"""Entry generator: writes the entry text to /output/entry.txt.

Local testing: pass an output path as argv[1], or set OUTPUT_PATH.
Pure standard library.
"""
import os
import sys

TEXT = 'Sure. Drop the question here first — 90% of quick calls are just emails wearing a calendar invite.'


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
