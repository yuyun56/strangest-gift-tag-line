"""Write the gift-tag entry to /output/entry.txt.

The joke: an ordinary wrapped ladder turns out to be a nine-year-old
loan finally coming home, with an apology for the paint baked in.
"""

import os

LINE = (
    "To: Dad — it's the ladder you lent Uncle Rob in 2019; "
    "he says Merry Christmas and sorry about the blue paint."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
