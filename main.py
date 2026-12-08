"""Your Houseplant's One-Line Review of You entry.

Writes one line — the performance review a houseplant would give its
caretaker, in the plant's own voice, honest about the watering, the light
and the neglect — to /output/entry.txt (falling back to ./entry.txt if
/output cannot be created).

The plant is precise about the watering schedule — it only gets water
once its leaves start to crisp — and quietly devastating about the gap
between the human's story and the plant's reality: the corner is no
jungle, the thriving is a tale told to guests, and the plant survives
out of spite, not care.

Pure Python standard library only.
"""

LINE = (
    "He waters me when my leaves crisp, calls this corner a jungle, and "
    "tells guests I am thriving — I am alive out of spite."
)


MAX_LEN = 199


def validate(line: str) -> None:
    """Validate the entry line against the bounty rules."""
    if not line:
        raise ValueError("LINE must not be empty")
    if len(line) > MAX_LEN:
        raise ValueError(f"LINE is {len(line)} chars, over the {MAX_LEN}-char limit")
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("LINE must not contain control characters")
    if line != line.strip():
        raise ValueError(
            "LINE must not have leading/trailing whitespace "
            "(single line, 1-199 chars, no trailing newline)"
        )
    if "  " in line:
        raise ValueError("LINE must not contain double spaces")
    if line[-1] not in ".!?":
        raise ValueError("LINE must end with terminal punctuation")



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
