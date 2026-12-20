"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence (at most 240 characters) describing the
backup plan for when the Wi-Fi dies completely, to /output/entry.txt.
"""

import os

LINE = (
    "When the Wi-Fi dies, my roommate and I hold a candlelit funeral "
    "for the router, then spend the evening reading aloud the 214 "
    "screenshots I saved for exactly this emergency."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
