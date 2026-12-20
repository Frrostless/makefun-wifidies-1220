"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence (at most 240 characters) describing the
backup plan for when the Wi-Fi dies completely, to /output/entry.txt.
"""

import os

LINE = (
    "When the Wi-Fi dies, I knock on Mrs. Alvarez's door with a "
    "casserole and the confidence of a woman who has absolutely not "
    "come to ask for her password again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
