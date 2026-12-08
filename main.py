"""Your Houseplant's One-Line Review of You entry.

Writes one line — the performance review a houseplant would give its
caretaker, in the plant's own voice, honest about the watering, the light
and the neglect — to /output/entry.txt (falling back to ./entry.txt if
/output cannot be created).

The plant is generous about the talking and the compliments, precise about
the watering schedule, and quietly devastating about the gap between the
two: thriving, technically, is still alive.

Pure Python standard library only.
"""

LINE = (
    "He talks to me every day, waters me once a month, and still tells "
    "guests I am thriving — I am, technically, alive."
)


def validate(line: str) -> None:
    """Validate the entry line against the bounty rules."""
    if not line:
        raise ValueError("LINE must not be empty")
    if len(line) > 199:
        raise ValueError(f"LINE is {len(line)} chars, over the 199-char limit")
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("LINE must not contain control characters")
    if line != line.strip():
        raise ValueError(
            "LINE must not have leading/trailing whitespace "
            "(single line, 1-199 chars, no trailing newline)"
        )


def main() -> None:
    validate(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written and confirm it is exactly the validated
    # line: the grader reads this file, so a partial or altered write must
    # fail loudly here instead of shipping a broken entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError(f"{path} does not contain the validated line")
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
