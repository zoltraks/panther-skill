#!/usr/bin/env python3
"""Detect encoding, byte order mark, line-ending style, and final newline.

Run this file in place from the skill repository -
`python <skill-root>/scripts/detect-encoding.py` - and run it on the
target file before editing. Copy it under a `.tmp.` name into the
working repository's designated workspace directory (or the repository root when none exists) only when the skill root cannot be invoked, and remove
the copy afterward.

Usage: python detect-encoding.py <file>
"""

import sys

BOMS = [
    (b"\xef\xbb\xbf", "utf-8 (BOM)"),
    (b"\xff\xfe", "utf-16le (BOM)"),
    (b"\xfe\xff", "utf-16be (BOM)"),
]

LEGACY_CANDIDATES = (
    ("cp1250", "Polish and other Central European text"),
    ("cp1252", "German and other Western European text"),
    ("iso-8859-2", "Central European ISO text"),
    ("iso-8859-1", "Western European ISO text"),
)


def guess_encoding(raw: bytes) -> str:
    for mark, name in BOMS:
        if raw.startswith(mark):
            return name
    sample = raw[:4096]
    if not sample:
        return "empty file"
    even_nulls = sample[0::2].count(0)
    odd_nulls = sample[1::2].count(0)
    if odd_nulls > len(sample) // 4:
        return "utf-16le (no BOM, null-byte pattern)"
    if even_nulls > len(sample) // 4:
        return "utf-16be (no BOM, null-byte pattern)"
    try:
        text = raw.decode("utf-8")
        if all(ord(c) < 128 for c in text):
            return "ascii"
        return "utf-8"
    except UnicodeDecodeError:
        pass
    return "ambiguous legacy code page (user decision required)"


def legacy_candidates(raw: bytes):
    """Decode legacy-candidate evidence instead of choosing one silently."""
    rows = []
    for candidate, label in LEGACY_CANDIDATES:
        try:
            text = raw.decode(candidate)
        except UnicodeDecodeError as exc:
            bad = exc.object[exc.start]
            rows.append((
                candidate, label,
                f"rejected - byte 0x{bad:02X} is undefined"))
            continue
        letters = []
        for char in text:
            if ord(char) >= 128 and char.isalpha() and char not in letters:
                letters.append(char)
        sample = "".join(letters[:12]) or "(none)"
        controls = sum(1 for char in text if 0x80 <= ord(char) <= 0x9F)
        note = f"decodes - diagnostic letters: {sample}"
        if controls:
            note += f"; C1 control(s): {controls}"
        rows.append((candidate, label, note))
    return rows


def main(path: str) -> int:
    raw = open(path, "rb").read()
    print(f"file: {path}")
    print(f"bytes: {len(raw)}")
    encoding = guess_encoding(raw)
    print(f"encoding: {encoding}")
    if encoding.startswith("ambiguous legacy"):
        print("legacy code page candidates:")
        for candidate, label, note in legacy_candidates(raw):
            print(f"  {candidate} - {label}: {note}")
        print("action: ask the user which candidate matches before editing")

    crlf = raw.count(b"\r\n")
    lf = raw.count(b"\n") - crlf
    cr = raw.count(b"\r") - crlf
    style = "crlf" if crlf and not lf and not cr else "lf" if lf and not crlf and not cr else \
        "cr" if cr and not crlf and not lf else "mixed" if crlf or lf or cr else "none"
    print(f"line endings: {style} (crlf={crlf}, lf={lf}, cr={cr})")
    if not raw:
        final_newline = "empty file"
    elif raw.endswith(b"\n") or raw.endswith(b"\r"):
        final_newline = "present"
    else:
        final_newline = "missing"
    print(f"end of file newline: {final_newline}")

    trailing = sum(
        1 for line in raw.replace(b"\r\n", b"\n").split(b"\n")
        if line.endswith((b" ", b"\t"))
    )
    print(f"trailing whitespace lines: {trailing}")
    return 0


if __name__ == "__main__":
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(errors="backslashreplace")
    if len(sys.argv) != 2:
        print("Usage: python detect-encoding.py <file>")
        raise SystemExit(1)
    raise SystemExit(main(sys.argv[1]))
