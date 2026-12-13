"""Write one bathroom-mirror note to /output/entry.txt."""

import os

OPENING = "You're not behind, "
IMAGE = "you're a houseplant with deadlines: "
CARE_LIST = "water, sunlight, floss, "
CLOSING = "and stop reading emails in bed."

LINE = OPENING + IMAGE + CARE_LIST + CLOSING


def main() -> None:
    assert len(LINE) == 110, len(LINE)
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
