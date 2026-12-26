#!/usr/bin/env python3
"""Writes Santa's excuse for the wrong gift to /output/entry.txt."""
import os

TEXT = (
    "Ho ho ho, sorry kiddo. Your letter said drone, my 400-year-old glasses "
    "read scone. There's a blueberry scone under the tree, receipt "
    "taped right to the bag."
)


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print("wrote %s (%d chars)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
