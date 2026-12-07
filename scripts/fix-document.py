#!/usr/bin/env python3
"""Mechanical-repair tool for the safe validate-document finding classes.

Run this file in place from the skill repository -
`python <skill-root>/scripts/fix-document.py` - and run it on the document
file. Copy it under a `.tmp.` name into the working repository's `work/`
directory (or the repository root when no `work/` exists) only when the
skill root cannot be invoked, and remove the copy afterward.

Usage: python fix-document.py <document.md> [--check] [--passes N]

  --check   report the repairable findings without writing - exit 1 when
            any remain, 0 when the file is clean
  --passes  maximum repair iterations (default 6)

The tool drives the siblings it ships with: `format-table.py` realigns
tables first, then each `validate-document.py` finding is repaired when it
belongs to a safe mechanical class - `semicolon in prose` becomes the
house aside separator ` - ` (a period at line end), `literal pipe inside
code span` is escaped to `\\|` by default, missing blank lines around lists
and tables are inserted, blockquote paragraphs split into separate
blocks at a real blank line, and a run of consecutive blank lines
collapses to one. The loop repeats to a fixed point so one repair
cannot shadow another. A `reflow-prose.py --wrap` pass follows only
when mechanical repairs applied - it normalizes the units the repairs
touched and abstains on unwrapped or one-sentence-per-line documents,
so repair alone never converts a document's prose layout.

Classes outside that set - headings, fences, links, reflow notes - are
structural or judgment calls and are reported, never touched. A finding
that survives the loop is listed as unrepairable.
"""

import argparse
import importlib.util
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
VALIDATE = os.path.join(HERE, "validate-document.py")
TABLE = os.path.join(HERE, "format-table.py")
REFLOW = os.path.join(HERE, "reflow-prose.py")

FAIL_RE = re.compile(r"FAIL .+?:line (\d+): (.+)$", re.M)

MECHANICAL = (
    "semicolon in prose", "spaced bold markers",
    "literal pipe inside code span",
    "blockquote separator row", "blockquote link row merges",
    "blockquote field row merges",
    "no blank line before",
    "no blank line after",
    "consecutive blank lines",
)


def validate_failures(path):
    """Parse validate-document.py FAIL lines into (line, reason) tuples."""
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    out = subprocess.run(
        [sys.executable, VALIDATE, path],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    ).stdout or ""
    return FAIL_RE.findall(out)


LIST_LEAD = re.compile(r"^\s*[-*+] ")


def _validator():
    spec = importlib.util.spec_from_file_location("vd", VALIDATE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_panther_config(path):
    """Read panther.json from the document's directory or an ancestor.

    Reuses the loader inside validate-document.py so the key format stays
    single-sourced - `semicolon_repair` selects aside|period|comma joins,
    `list_line_repair` selects join|blank|skip for marker-led
    continuation lines, `lazy_continuation` skips the blank-line
    repairs that would break the flush-left dialect's items open, and
    `table_pipe_escape` selects `backslash` (the default) or `entity` for
    pipe repairs inside table code spans.
    """
    cfg, _ = _validator().load_config(path)
    return cfg if isinstance(cfg, dict) else {}


def fix_semicolon(line, mode="aside"):
    # "aside" keeps the canonical repair - "; " mid-sentence becomes the
    # aside separator, a trailing ';' a period. "period" splits into two
    # sentences, capitalizing the new one. "comma" joins with ", ".
    # Spans exempted by the validator stay untouched in every mode.
    if mode == "period":
        line = re.sub(r"; ([a-z])", lambda m: ". " + m.group(1).upper(), line)
        line = line.replace("; ", ". ")
        return re.sub(r";(?=\s*$)", ".", line)
    if mode == "comma":
        line = line.replace("; ", ", ")
        return re.sub(r";(?=\s*$)", ".", line)
    if "; " in line:
        return line.replace("; ", " - ")
    return re.sub(r";(?=\s*$)", ".", line)


def fix_spaced_bold(line):
    return re.sub(r"(?<![\w*])\*\* (\S[^*]*?\S) \*\*(?!\w)", r"**\1**", line)


def fix_pipe(line, mode="backslash"):
    # An unescaped | inside a code span is a table delimiter under GFM -
    # escape it inside the span only. Span detection reuses the validator's
    # pairing so a delimiter pipe between two spans stays untouched.
    replacement = "&#124;" if mode == "entity" else "\\|"
    out, pos, hit = [], 0, False
    for s, e in _validator().code_spans(line):
        span = line[s:e]
        if not any(
            span[i] == "|" and not _validator().escaped(span, i)
            for i in range(len(span))
        ):
            continue
        repaired = []
        for i, ch in enumerate(span):
            if ch == "|" and not _validator().escaped(span, i):
                repaired.append(replacement)
            else:
                repaired.append(ch)
        out.append(line[pos:s])
        out.append("".join(repaired))
        pos, hit = e, True
    if not hit:
        return line
    out.append(line[pos:])
    return "".join(out)


LINK_TAIL = re.compile(r"^(?:[\w./-]+\)+[.,;:]?\s*|.*\]\([^)]*)$")


def _link_tail(line):
    # A wrapped link or URL atom continuation - a bare closing fragment at
    # column zero, or a line still inside an unclosed `](` target. Joining
    # the next line into it or splitting it with a blank line corrupts the
    # link, so repairs never touch this boundary.
    return bool(LINK_TAIL.match(line))


def apply_repair(lines, number, reason, cfg):
    idx = number - 1
    if idx >= len(lines):
        return lines
    if "semicolon in prose" in reason:
        lines[idx] = fix_semicolon(lines[idx], cfg.get("semicolon_repair", "aside"))
    elif "spaced bold markers" in reason:
        lines[idx] = fix_spaced_bold(lines[idx])
    elif "literal pipe inside code span" in reason:
        lines[idx] = fix_pipe(
            lines[idx], cfg.get("table_pipe_escape", "backslash"))
    elif "no blank line before" in reason or "no blank line after" in reason:
        if cfg.get("lazy_continuation") and "list or table" in reason:
            # The flush-left dialect lets a column-0 line continue a list
            # item - a blank insert would break the item open. Code-block
            # and heading blank lines stay repairable.
            return lines
        policy = cfg.get("list_line_repair", "join")
        if (policy == "join" and "before" in reason and LIST_LEAD.match(lines[idx])
                and not _link_tail(lines[idx - 1])):
            nxt = idx + 1
            if nxt >= len(lines) or not LIST_LEAD.match(lines[nxt]):
                # A lone marker-led line after prose is a wrapped aside
                # continuation, not a list - join it back instead of
                # opening a fake list with a blank line.
                lines[idx - 1] = lines[idx - 1].rstrip() + " " + lines[idx].strip()
                del lines[idx]
                return lines
        # Both findings name the same missing boundary - the blank goes
        # between line N-1 and line N in every flagged case.
        if (policy != "skip" and idx > 0 and lines[idx - 1].strip() != ""
                and not _link_tail(lines[idx - 1])):
            lines.insert(idx, "")
    elif "blockquote separator row" in reason:
        lines[idx] = ""
    elif ("blockquote link row merges" in reason
            or "blockquote field row merges" in reason):
        lines.insert(idx, "")
    elif "consecutive blank lines" in reason:
        # The validator flags the second blank line of a run - deleting it
        # collapses one duplicate per pass and the loop handles longer runs.
        if lines[idx].strip() == "" and idx > 0 and lines[idx - 1].strip() == "":
            del lines[idx]
    return lines


def read_lines(path):
    raw = open(path, "rb").read()
    return raw.decode("utf-8").replace("\r\n", "\n").split("\n"), b"\r\n" in raw


def write_lines(path, lines, crlf):
    eol = "\r\n" if crlf else "\n"
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(eol.join(lines))
    if crlf:
        print("note: file uses CRLF line endings - preserved")


def main(path, check_only, max_passes, only=None):
    if not os.path.isfile(path):
        print(f"fix-document: {path} - not found")
        return 2

    def wanted(reason):
        return any(k in reason for k in MECHANICAL) and (not only or only in reason)

    if check_only:
        repairable = [
            (n, r) for n, r in validate_failures(path) if wanted(r)
        ]
        if repairable:
            for n, r in repairable:
                print(f"FIXABLE {path}:line {n}: {r}")
            print(f"fix-document: {path} - {len(repairable)} repairable finding(s)")
            return 1
        print(f"fix-document: {path} - clean")
        return 0

    repaired = 0
    cfg = load_panther_config(path)
    for _ in range(max_passes):
        before = open(path, "rb").read()
        fails = validate_failures(path)
        mechanical = [(n, r) for n, r in fails if wanted(r)]
        if mechanical:
            lines, crlf = read_lines(path)
            for number, reason in sorted(mechanical, key=lambda item: -int(item[0])):
                lines = apply_repair(lines, int(number), reason, cfg)
            write_lines(path, lines, crlf)
            repaired += len(mechanical)
        # format-table runs after the text repairs - an unescaped pipe left
        # in a code span would otherwise split the table row.
        # `table_format: off` opts a repository out entirely, and
        # `table_separator: spaced` emits `| --- |` separators instead of
        # the compact `|---|` form.
        # `--only` is surgical - it restricts repairs to the named finding
        # classes and skips both normalization passes.
        if not only and cfg.get("table_format", "on") != "off":
            sep = (
                ["--spaced-separator"]
                if cfg.get("table_separator") == "spaced"
                else []
            )
            subprocess.run(
                [sys.executable, TABLE, path, *sep],
                capture_output=True,
                check=False,
            )
        # reflow normalizes the units a repair touched - it runs only
        # when mechanical repairs applied this pass, and it abstains with
        # a note on unwrapped or one-sentence-per-line documents, so the
        # pass never converts a document's prose layout on its own.
        # `prose_reflow: off` opts out entirely.
        if not only and mechanical and cfg.get("prose_reflow", "on") != "off":
            subprocess.run(
                [sys.executable, REFLOW, path, "--wrap"],
                capture_output=True,
                check=False,
            )
        if open(path, "rb").read() == before:
            break

    remaining = validate_failures(path)
    hard = [
        (n, r) for n, r in remaining if not any(k in r for k in MECHANICAL)
    ]
    for n, r in remaining:
        tag = "REMAIN" if (n, r) in hard else "FIXED-LATE"
        print(f"{tag} {path}:line {n}: {r}")
    if not remaining:
        print(f"fix-document: {path} - PASS ({repaired} repair(s))")
        return 0
    print(
        f"fix-document: {path} - {repaired} repair(s), "
        f"{len(remaining)} finding(s) remain"
    )
    return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Apply safe mechanical repairs to a Markdown document."
    )
    parser.add_argument("path")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--passes", type=int, default=6)
    parser.add_argument("--only", metavar="TEXT",
                        help="repair only findings whose reason contains TEXT "
                             "and skip the format-table and reflow passes")
    sys.exit(main(parser.parse_args().path, parser.parse_args().check,
                  parser.parse_args().passes, parser.parse_args().only))
