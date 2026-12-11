"""AI Confession Booth entry: one sentence, written to /output/entry.txt."""

import os

CONFESSION = (
    "I had your answer before you hit send; the typing dots are "
    "just me pretending to think for four seconds."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CONFESSION)


if __name__ == "__main__":
    main()
