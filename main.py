"""u-mang-the-printer-finally-answers-8fbf0907 (round 2).

Writes a single line of text: the office printer, speaking as a witness
with receipts, answers the human who keeps thumping it.
"""

import os

LINE = (
    "I logged all 47 thumps, kept the jammed page from Tuesday, "
    "and saved every error code you ignored. "
    "Hit me once more and I print the log, with your name on it, "
    "taped to the break room door."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
