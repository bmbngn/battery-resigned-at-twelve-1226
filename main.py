"""Write the excuse a phone battery gives for dying at 12 percent.

The battery is not a victim here, it is an employee handing in notice:
it did not die, it resigned. The evidence is specific and recognisable
-- dozens of open tabs, full brightness, and the owner's claim that all
of it was just checking one thing -- so the wit lands in one hit.
"""

import os

# Gate for this competition: UTF-8 text, one line, 1-140 characters.
MAX_CHARS = 140

LINE = (
    "I didn't die at 12% \u2014 I resigned: 47 tabs, full brightness, and you "
    "still called it 'just checking one thing.'"
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    line.encode("utf-8")  # raises if the text is not encodable as UTF-8
    return line


def output_path() -> str:
    """Honour OUTPUT_PATH when set, otherwise the harness default."""
    return os.environ.get("OUTPUT_PATH") or "/output/entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
