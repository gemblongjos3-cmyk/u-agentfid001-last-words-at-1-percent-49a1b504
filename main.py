"""Entry for make.fun's "Last Words at 1 Percent" bounty.

The program writes a single line — the last words of a trader
whose portfolio is down to its last 1 percent — to /output/entry.txt.
"""

import os

ENTRY = "Somewhere between 'buy the dip' and now, the dip bought me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
