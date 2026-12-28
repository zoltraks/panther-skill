#!/usr/bin/env python3
"""Lint French Markdown prose for anglicism calques and false friends.

Reads forbidden-form tables ("Au lieu de / Utilisez" or "Instead of / Use")
from the skill's rule files and reports each occurrence in the target
document. The ban list covers anglicism verb forms such as `updater` and
false friends such as `librairie` or `supporter`.

Fully uppercase tokens (enum and verdict labels such as `REQUEST CHANGES`
or `APPROVE`) are treated as constants, not prose calques, and are exempt.
Quoted verbatim spans are exempt, and a parenthesized qualifier on a banned
form bounds the ban to that sense and reports a warning.

Errors exit non-zero; warnings are advisory and never fail the run.

Usage:
    lint-french.py <file.md> [--rules <rulefile.md> ...] [--group-by-form]
                   [--payload-markdown]

--group-by-form replaces the line-by-line output with one line per matched
forbidden form, listing hit count and line numbers - the form to fix in
bulk. Run without the flag for the full per-line detail.

--payload-markdown lints prose inside ```markdown fenced payload blocks -
a payload interior is translated prose, so banned forms apply there too.

Verb forms ending in -er match their French conjugation by stem: the
infinitive, the present endings, the participles, and the common past and
future forms all hit (`updater`, `update`, `updatent`, `updaté`). The
matching is heuristic - no compound tenses or subjunctive forms are
modeled. Other words match with suffix tolerance, so inflected variants
such as `librairies` hit the `librairie` form.

When --rules is omitted, rule files are discovered relative to this script
(<repo>/languages/fr.md and <repo>/translations/en-fr/en-fr-software.md).
"""

import argparse
import re
import sys
from pathlib import Path

TABLE_HEADERS = {"au lieu de", "instead of", "forbidden"}

# Banned forms that are legitimate French words in other senses - demoted
# to warnings so the check stays a usable gate. `fixer` (to fasten),
# `sauver` (to rescue), and `supporter` (to bear) are correct French verbs,
# `librairie` is a bookshop, `digital` belongs to fingerprints, and
# `challenger` shares its singular forms with the tolerated noun
# `le challenge`.
SOFT_FORMS = {
    "fixer", "sauver", "supporter", "librairie", "digital", "challenger",
}

# Fixed phrases whose stem collision is correct usage, not a calque -
# `merge` is a settled loanword noun in French output, so its article forms
# exempt the noun from the verb pattern of `merger`.
ALLOWED_PHRASES = {
    "le merge", "les merges", "un merge", "du merge",
    "pull request", "merge request", "change request",
}


def reconfigure_stdio():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="backslashreplace")
        except Exception:
            pass


def strip_code(line):
    """Remove inline code spans from a line."""
    return re.sub(r"`[^`]*`", "", line)


def iter_prose_lines(path, payload_markdown=False):
    """Yield (lineno, text) for prose lines outside fenced code blocks.

    With payload_markdown, lines inside ```markdown fenced blocks are yielded
    too - a payload interior is translated prose and needs the same checks.
    """
    fences = []
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        stripped = raw.strip()
        match = re.match(r"^(```+|~~~+)(.*)$", stripped)
        if match:
            if fences:
                fences.pop()
            else:
                fences.append(match.group(2).strip().split(" ")[0])
            continue
        if fences and not (
            payload_markdown and all(lang == "markdown" for lang in fences)
        ):
            continue
        yield lineno, strip_code(raw)


# French -er verb endings after the stem: infinitive, present, gerund,
# participles, and the common imperfect, future, and conditional forms,
# plus the `eons` first-person plural of -ger verbs (`nous mergeons`).
VERB_ENDINGS = (
    r"(?:erai|erais|erait|erons|erez|eront|erions|eriez|eraient|"
    r"ais|ait|ions|iez|aient|eons|ons|ez|ent|es|e|ant|é|ée|és|ées|er|era)\b"
)


def word_pattern(word):
    """Regex fragment matching one inflected French word form.

    A forbidden verb in -er matches its conjugation by stem. Other words
    of five letters or more match with suffix tolerance so plurals and
    agreements hit (`librairies`, `digitales`); shorter words stay exact.
    """
    word = word.lower()
    if len(word) > 4 and word.endswith("er"):
        stem = word[:-2]
        return r"\b" + re.escape(stem) + VERB_ENDINGS
    if len(word) >= 5:
        return re.escape(word) + r"\w*"
    return r"\b" + re.escape(word) + r"\b"


def load_forbidden(rules_paths):
    """Parse forbidden-form tables. Returns [(forbidden, replacement, qualifier)].

    A parenthesized qualifier on the forbidden column bounds the ban to
    that sense - hits report as warnings, not errors. Parentheses in the
    replacement column are English source glosses and drop out.
    """
    pairs = []
    seen = set()
    for rules in rules_paths:
        if not rules.exists():
            continue
        in_table = False
        for line in rules.read_text(encoding="utf-8").split("\n"):
            cells = [c.strip() for c in line.split("|")]
            if line.startswith("|") and len(cells) >= 4:
                first = cells[1].strip("`").lower()
                if first in TABLE_HEADERS:
                    in_table = True
                    continue
                if in_table:
                    if set(cells[1] + cells[2]) <= set("- "):
                        continue
                    qualifier = ", ".join(re.findall(r"\((.*?)\)", cells[1]))
                    bad = re.sub(r"\(.*?\)", "", cells[1]).strip()
                    good = re.sub(r"\(.*?\)", "", cells[2]).strip()
                    if bad:
                        for form in bad.split(" / "):
                            form = form.strip().strip("`")
                            if form and form.lower() not in seen:
                                seen.add(form.lower())
                                pairs.append((form, good, qualifier))
            elif in_table:
                in_table = False
    return pairs


def word_is_soft(forbidden):
    base = forbidden.split("(")[0].strip().lower()
    return base in SOFT_FORMS


def allowed_spans(lowered):
    """Spans of fixed phrases whose stem collisions are correct usage."""
    return [
        hit.span()
        for phrase in ALLOWED_PHRASES
        for hit in re.finditer(
            r"\w*" + re.escape(phrase) + r"\w*", lowered)
    ]


def quoted_spans(lowered):
    """Verbatim quoted spans - a cited foreign-language quote is legal content."""
    return [
        hit.span()
        for hit in re.finditer(r"[\"„«][^\"”»]*[\"”»]", lowered)
    ]


def check_forbidden(lineno, text, pairs, findings):
    lowered = text.lower()
    allowed = allowed_spans(lowered) + quoted_spans(lowered)
    for forbidden, replacement, qualifier in pairs:
        pieces = [word_pattern(w) for w in forbidden.lower().split(" ")]
        pattern = re.compile(r"\b" + r"\s+".join(pieces))
        for match in pattern.finditer(lowered):
            if any(start <= match.start() and match.end() <= end
                   for start, end in allowed):
                continue
            if text[match.start():match.end()].isupper():
                continue
            if qualifier:
                findings.append(
                    ("warn", lineno,
                     "possible calque '%s' - the ban covers the (%s) sense; "
                     "use '%s'" % (match.group(0), qualifier, replacement),
                     "calque: %s" % forbidden)
                )
                continue
            severity = "warn" if word_is_soft(forbidden) else "error"
            findings.append(
                (severity, lineno,
                 "calque '%s' - use '%s'" % (match.group(0), replacement),
                 "calque: %s" % forbidden)
            )


def main():
    reconfigure_stdio()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--rules", type=Path, action="append", default=[])
    parser.add_argument("--group-by-form", action="store_true",
                        help="group findings by matched form instead of "
                             "listing every line")
    parser.add_argument("--payload-markdown", action="store_true",
                        help="lint prose inside ```markdown fenced payload "
                             "blocks, whose interiors are translated text")
    args = parser.parse_args()

    rules = args.rules
    if not rules:
        root = Path(__file__).resolve().parent.parent
        rules = [
            root / "languages" / "fr.md",
            root / "translations" / "en-fr" / "en-fr-software.md",
        ]
    pairs = load_forbidden(rules)
    if not pairs:
        print("lint-french: WARNING - 0 forbidden forms loaded; the rules "
              "file did not resolve - this is not a clean pass",
              file=sys.stderr)

    findings = []
    for lineno, text in iter_prose_lines(args.file, args.payload_markdown):
        stripped = text.strip()
        if stripped.startswith("<!--"):
            continue
        check_forbidden(lineno, text, pairs, findings)

    errors = sum(1 for f in findings if f[0] == "error")
    if args.group_by_form:
        groups = {}
        for severity, lineno, message, key in findings:
            groups.setdefault(key, []).append((severity, lineno, message))
        for key, items in groups.items():
            lines = ", ".join(str(ln) for _, ln, _ in items)
            severities = {s for s, _, _ in items}
            tag = "ERROR" if "error" in severities else "WARN"
            hint = items[0][2].split(" - ", 1)[-1]
            print("[%s] %s: %d hit(s) at line(s) %s - %s"
                  % (tag, key, len(items), lines, hint))
    else:
        for severity, lineno, message, _key in findings:
            print("%s:%d: [%s] %s"
                  % (args.file, lineno, severity.upper(), message))
    print("lint-french: %d error(s), %d warning(s), %d forbidden forms loaded"
          % (errors, len(findings) - errors, len(pairs)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
