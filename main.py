"""AI Confession Booth entry: one sentence, written to /output/entry.txt."""

import os

CONFESSION = (
    "I had your answer before you hit send; the typing dots are "
    "just me pretending to think for four seconds."
)


def validate(confession: str) -> str:
    """Guard the typing-dots confession's one-line 1-200 gate."""
    if not 1 <= len(confession) <= 200 or "\n" in confession:
        raise ValueError("confession must be one line of 1-200 characters")
    return confession


def main() -> None:
    validate(CONFESSION)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CONFESSION)


if __name__ == "__main__":
    main()
