#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

The artwork is committed as entry.png (rendered by render.py with Pillow).
This program copies it out using only the standard library, so it works
whether or not Pillow is available in the grader.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit(f"committed artwork missing: {src}")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print(f"wrote /output/entry.png ({os.path.getsize(src)} bytes)")


if __name__ == "__main__":
    main()
