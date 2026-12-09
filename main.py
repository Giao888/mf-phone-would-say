"""The funniest thing your phone would say if it could talk.

Entry for make.fun's "The Funniest Thing Your Phone Would Say" bounty.
The program writes a single line of text -- the line the phone itself
would say -- to /output/entry.txt (or to the directory named by
MAKEFUN_OUTPUT_DIR when the harness sets it).
"""

import os
import sys

# The line, in the phone's own voice: it knows everything about its
# owner -- the search history, the 3 a.m. texts, the 47 open tabs --
# and still shows up every morning. 169 characters, one line.
LINE = (
    "You charge me to 100% and still panic at 80%. "
    "I have seen your search history, your 3 a.m. texts, "
    "and your 47 open tabs -- and I still wake you up on time every morning."
)

MAX_CHARS = 200


def entry_text() -> str:
    """Return the one-line entry, validated against the gate."""
    text = LINE.strip()
    if not text:
        raise ValueError("line must not be empty")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"line is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    # The gate reads the file as UTF-8; fail loudly here if it ever is not.
    text.encode("utf-8")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
