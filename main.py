"""Text From Dad entry.

Writes one short line -- the reply a dad sends his kid -- to
/output/entry.txt. The gate allows 1 to 160 characters of UTF-8
text on a single line, so the program checks its own line before
writing and refuses to emit anything the scorer would reject.
"""

import os
import sys

# Dad has been put in charge of the kid's plant. He reports back the
# only way he knows how: a status update, unsolicited advice, and
# affection disguised as an insult.
LINE = (
    "Your plant's still alive. I water it and give it advice it "
    "never asked for. Basically you're home, just quieter."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> str:
    """Return the line if it passes the gate, else raise."""
    if not line.strip():
        raise ValueError("entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> int:
    line = check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"{len(line)} characters, within the {MAX_CHARS}-character gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
