"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence (at most 240 characters) describing the
backup plan for when the Wi-Fi dies completely, to /output/entry.txt.
"""

import os

LINE = (
    "When the Wi-Fi dies, I dig out my childhood Game Boy, discover "
    "the batteries still work, and lose three hours to a save file "
    "older than my marriage."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
