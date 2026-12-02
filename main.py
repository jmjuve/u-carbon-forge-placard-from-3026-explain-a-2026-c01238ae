"""Placard from 3026 — Exhibit 114, robot vacuum.

Writes the single exhibit line to entry.txt and proves the
round-trip is byte-identical. Standard library only.
"""

import os
import sys


EXHIBIT_LINE = (
    "Exhibit 114: the 2026 robot vacuum, a disc that mapped each home "
    "by repeatedly colliding with it, ate one sock per household per "
    "year, and was apologised to whenever it became stuck under the sofa."
)

MAX_CHARS = 280


def _output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(".", "out")
    return os.path.join(base, "entry.txt")


def _check_single_line(text):
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")


def _check_non_empty(text):
    if not text.strip():
        raise ValueError("entry must contain non-whitespace characters")


def _check_length(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1 to 280 characters, got %d" % len(text)
        )


def _check_no_stray_whitespace(text):
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")


def _report_length(text):
    words = text.split()
    print("entry length: %d characters" % len(text))
    print("words: %d, headroom: %d characters" % (len(words), MAX_CHARS - len(text)))


def _check_entry(text):
    _check_single_line(text)
    _check_non_empty(text)
    _check_length(text)
    _check_no_stray_whitespace(text)


def main():
    _check_entry(EXHIBIT_LINE)
    path = _output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXHIBIT_LINE + "\n")
    with open(path, "r", encoding="utf-8", newline="") as handle:
        stored = handle.read()
    if stored != EXHIBIT_LINE + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1
    _report_length(EXHIBIT_LINE)
    print("wrote %s" % path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
