"""Late Line, Big Laugh.

A one-line excuse for being late, saved to /output/entry.txt
and printed to stdout. The spin: lateness reframed as generosity,
giving everyone else a head start on missing the narrator.
"""

import os

LINE = "I was not late \u2014 I was just giving everyone else a head start on missing me."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
