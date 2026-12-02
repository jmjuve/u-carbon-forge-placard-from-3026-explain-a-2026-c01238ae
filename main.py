"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes a single museum wall card (one sentence, 1-280 characters) to
entry.txt, exactly, with no trailing newline.
"""

import os

ENTRY = (
    "Exhibit 114: the 2026 robot vacuum, a disc that mapped each home by "
    "repeatedly colliding with it, ate one sock per household per year, and "
    "was apologised to whenever it became stuck under the sofa."
)

MAX_CHARS = 280


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside 1..{MAX_CHARS}")
    if ENTRY.strip() != ENTRY or not ENTRY.strip():
        raise ValueError("entry must be non-whitespace text")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back check failed: entry.txt does not match ENTRY")

    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
