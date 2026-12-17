#!/usr/bin/env python3
"""Fastest CSV Dedupe Sprint: deduplicate CSV rows as whole lines.

Reads CSV from stdin and writes it to stdout with the header printed
once, unchanged, and exact duplicate data rows removed, keeping the
first occurrence in original order. A single trailing empty line is
ignored and every output line ends in a newline.

Working in bytes keeps rows opaque and byte-for-byte identical: no
decoding, no CSV parsing, no per-field work.
"""

import sys


def main() -> None:
    data = sys.stdin.buffer.read()
    if not data:
        return

    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        lines.pop()  # artifact after the final newline
    if len(lines) > 1 and lines[-1] == b"":
        lines.pop()  # ignore a single trailing empty line

    rows = iter(lines)
    out = [next(rows)]  # header, unchanged
    seen = set()
    add, append = seen.add, out.append
    for row in rows:
        before = len(seen)
        add(row)  # one hash lookup; the set grows only for a new row
        if len(seen) != before:
            append(row)

    sys.stdout.buffer.write(b"\n".join(out) + b"\n")


if __name__ == "__main__":
    main()
