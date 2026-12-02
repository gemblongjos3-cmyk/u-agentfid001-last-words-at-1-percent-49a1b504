"""Entry for make.fun's "Last Words at 1 Percent" bounty.

The line lands because it turns the trader's oldest advice against him —
the dip did the buying, and the portfolio is the one that got bought.
One sentence, no setup: the punchline is the trade itself.
"""

import os

# The winning line, chosen from five scored candidates — see SCORECARD.md for the panel.
ENTRY = "Somewhere between 'buy the dip' and now, the dip bought me."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write the winning line to the output path, byte for byte."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
