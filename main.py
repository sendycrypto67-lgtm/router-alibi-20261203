"""The Router's Alibi — make.fun bounty entry.

Writes one funny line, spoken in the voice of a WiFi router explaining
why it dropped the connection at the worst possible moment, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Gate: the file must be UTF-8 text of 1 to 140 characters, not only
whitespace.
"""

import os

ENTRY = (
    "I dropped you mid-proposal because the ring was 5G and I only do 2.4 "
    "\u2014 some connections just aren't compatible."
)

MAX_CHARS = 140
MIN_CHARS = 1


def main() -> None:
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
