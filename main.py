#!/usr/bin/env python3
"""One-Line Office Jokes.

Writes one single-line joke about office life to /output/entry.txt:
the office printer, which only ever jams when the document matters.
"""

import os

LINE = "Our printer only jams on urgent documents, because it wants my job."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
