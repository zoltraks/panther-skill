#!/usr/bin/env python3
"""Smoke-test every Panther maintenance and document-production script.

Runs each script through its non-mutating entry point and checks for a clean
exit or a controlled finding instead of a crash. A controlled finding means
the tool ran and reported - an unhandled traceback means a regression.

Repo validators are asserted against this repository and must exit 0.
Check-mode tools may exit 0 or 1 - both are verdicts, not crashes.
Prints a PASS or FAIL line per tool plus a summary, and exits 0 when all
tools pass, 1 otherwise.

Usage: python tests/test-scripts.py
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TIMEOUT = 60

# (script, args, accepted exits, required stdout prefix, extra env)
CASES: list[tuple[str, list[str], tuple[int, ...], str | None,
                 dict[str, str] | None]] = [
    ("validate-skill.py", ["."], (0,), None, None),
    ("check-references.py", ["."], (0,), None, None),
    ("check-contents.py", ["."], (0,), None, None),
    ("check-update.py", [], (0,), "STATUS ", None),
    ("detect-encoding.py", ["README.md"], (0,), None, None),
    ("detect-scope.py", ["."], (0,), None, None),
    ("census-document.py", ["README.md"], (0,), None, None),
    ("normalize-chars.py", ["README.md", "--check"], (0, 1), None, None),
    ("split-sentences.py", ["README.md", "--check"], (0, 1), None, None),
    ("split-sentences.py", ["README.md", "--paragraphs", "--check"], (0,), None,
     None),
    ("fix-document.py", ["README.md", "--check"], (0, 1), None, None),
    ("safe-replace.py", ["README.md", "the", "a", "--check"], (0, 1), None,
     None),
    ("safe-replace.py",
     ["README.md", "the\n", "a\n", "--multiline", "--check"], (0, 1), None,
     None),
    ("split-sentences.py", ["README.md", "--flow", "--check"], (0, 1), None,
     None),
    ("wrap-prose.py", ["README.md", "--check"], (0, 1), None, None),
    ("reflow-prose.py", ["README.md", "--wrap", "--check"], (0, 1), None, None),
    ("reflow-prose.py", ["README.md", "--unwrap", "--check"], (0, 1), None, None),
    ("reflow-prose.py", ["README.md", "--justify", "--check"], (0, 1), None,
     None),
    ("format-table.py", ["README.md", "--check"], (0, 1), None, None),
    ("align-comments.py", ["README.md", "--check"], (0, 1), None, None),
    ("align-comments.py", ["conventions/plain-text-comments.md", "--check"], (0,),
     "PASS", None),
    ("check-sections.py", ["README.md", "--type", "types/readme-skill.md"],
     (0, 1), None, None),
    ("check-sections.py",
     ["README.md", "--type", "types/readme-skill.md", "--language",
      "languages/pl.md"], (0, 1), None, None),
    ("check-sections.py",
     ["README.md", "--type", "types/readme-skill.md", "--language",
      "languages/fr.md"], (0, 1), None, None),
    ("check-sections.py",
     ["README.md", "--type", "types/readme-skill.md", "--language",
      "languages/es.md"], (0, 1), None, None),
    ("validate-document.py", ["README.md"], (0, 1), None, None),
    ("check-document.py", ["README.md"], (0, 1), None, None),
    ("check-document.py",
     ["README.md", "--type", "readme-skill", "--language", "en", "--polish",
      "--layout", "wrap"], (0, 1), "check-document:", None),
    ("check-document.py",
     ["README.md", "--type", "readme-skill", "--language", "fr",
      "--layout", "wrap"], (0, 1), "check-document:", None),
    ("check-document.py",
     ["README.md", "--type", "readme-skill", "--language", "es",
      "--layout", "wrap"], (0, 1), "check-document:", None),
    ("diff-content.py", ["README.md"], (0, 1), None, None),
    ("diff-identifiers.py", ["README.md"], (0,), None, None),
    ("diff-identifiers.py",
     ["--before", "README.md", "--after", "README.md", "--check"], (0,),
     None, None),
    ("apply-pairs.py", ["README.md", "tests/nonexistent-pairs.txt", "--check"],
     (2,), None, None),
    ("check-parity.py", ["SKILL.md", "README.md"], (0, 1), "check-parity:",
     None),
    ("check-parity.py",
     ["SKILL.md", "README.md", "--terms",
      "translations/en-pl/en-pl-software.md"], (0, 1), None, None),
    ("check-parity.py",
     ["SKILL.md", "README.md", "--terms",
      "translations/en-fr/en-fr-software.md"], (0, 1), None, None),
    ("check-parity.py",
     ["SKILL.md", "README.md", "--terms",
      "translations/en-es/en-es-software.md"], (0, 1), None, None),
    ("lint-polish.py", ["README.md"], (0, 1), None, None),
    ("lint-polish.py", ["README.md", "--group-by-form"], (0, 1), None, None),
    ("lint-polish.py", ["README.md", "--payload-markdown"], (0, 1), None, None),
    ("lint-english.py", ["README.md"], (0, 1), None, None),
    ("lint-english.py", ["README.md", "--group-by-form"], (0, 1), None, None),
    ("lint-english.py", ["README.md", "--payload-markdown"], (0, 1), None,
     None),
    ("lint-german.py", ["README.md"], (0, 1), None, None),
    ("lint-german.py", ["README.md", "--group-by-form"], (0, 1), None, None),
    ("lint-german.py", ["README.md", "--payload-markdown"], (0, 1), None, None),
    ("lint-french.py", ["README.md"], (0, 1), None, None),
    ("lint-french.py", ["README.md", "--group-by-form"], (0, 1), None, None),
    ("lint-french.py", ["README.md", "--payload-markdown"], (0, 1), None, None),
    ("lint-spanish.py", ["README.md"], (0, 1), None, None),
    ("lint-spanish.py", ["README.md", "--group-by-form"], (0, 1), None, None),
    ("lint-spanish.py", ["README.md", "--payload-markdown"], (0, 1), None,
     None),
    ("lint-prose.py", ["README.md"], (0,), None, None),
    ("lint-prose.py", ["README.md", "--group-by-form"], (0,), None, None),
    ("lint-prose.py", ["README.md", "--payload-markdown"], (0,), None, None),
    ("check-links.py", ["README.md"], (0,), None, None),
    ("check-links.py", ["README.md", "--group-by-form"], (0,), None, None),
    ("check-links.py", ["README.md", "--payload-markdown"], (0,), None, None),
    ("check-consistency.py", ["README.md"], (0, 1), None, None),
    ("check-consistency.py", ["README.md", "--payload-markdown"], (0, 1),
     None, None),
    ("check-consistency.py", ["README.md", "--group-by-form"], (0, 1), None,
     None),
    ("check-document.py", ["README.md", "--parity", "SKILL.md"], (0, 1),
     "check-document:", None),
    ("check-document.py", ["README.md", "--title-agreement"], (0, 1),
     "check-document:", None),
    ("check-document.py", ["README.md", "--english", "--consistency"],
     (0, 1), "check-document:", None),
    ("check-document.py",
     ["README.md", "--german", "--french", "--spanish"],
     (0, 1), "check-document:", None),
    ("safe-replace.py",
     ["README.md", "zzz-not-present-zzz", "yyy", "--check"], (0,), None,
     None),
    ("check-titles.py", ["README.md"], (0,), None, None),
    ("census-document.py", ["README.md"], (0,), None,
     {"PYTHONIOENCODING": "cp1252"}),
    ("validate-document.py", ["README.md"], (0, 1), None,
     {"PYTHONIOENCODING": "cp1252"}),
    ("diff-content.py", ["README.md"], (0, 1), None,
     {"PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0", "LC_ALL": "C",
      "LANG": "C"}),
]


def run_case(script: str, args: list[str],
             env_extra: dict[str, str] | None = None
             ) -> subprocess.CompletedProcess | None:
    try:
        return subprocess.run(
            [sys.executable, str(ROOT / "scripts" / script), *args],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=TIMEOUT,
            cwd=ROOT,
            env={**os.environ, **env_extra} if env_extra else None,
        )
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return None


DEFECT_TABLE = (
    "|| A | B |\n"
    "|  | --- | --- |\n"
    "|  | 1  | 2   |\n"
)

CLEAN_TABLES = (
    "|      | LOW |\n"
    "|------|-----|\n"
    "| CRIT | x   |\n"
    "\n"
    "| Option    | Description |\n"
    "|-----------|-------------|\n"
    "| `--top N` | Limit to N  |\n"
    "|           | items.      |\n"
)


def table_defect_case() -> int:
    """Exercise the table-structure checks against synthetic fixtures."""
    failures = 0
    label = "table-structure fixtures"
    with tempfile.TemporaryDirectory() as tmp:
        bad = Path(tmp) / "defect.md"
        bad.write_text("# Fixture\n\n" + DEFECT_TABLE, encoding="utf-8")
        result = run_case("validate-document.py", [str(bad)])
        if result is None or result.returncode != 1 or not all(
            token in result.stdout
            for token in ("double pipe", "empty in every row",
                          "lack(s) hyphens")
        ):
            print(f"FAIL {label} - defect fixture not reported as expected")
            return 1
        clean = Path(tmp) / "clean.md"
        clean.write_text("# Fixture\n\n" + CLEAN_TABLES, encoding="utf-8")
        result = run_case("validate-document.py", [str(clean)])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - corner/continuation tables must pass")
            return 1
        result = run_case("format-table.py", [str(bad), "--drop-empty-columns"])
        if result is None or result.returncode != 0 \
                or "dropped empty column" not in result.stdout:
            print(f"FAIL {label} - repair run did not drop the empty column")
            return 1
        result = run_case("validate-document.py", [str(bad)])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - repaired fixture must validate clean")
            return 1
        aligned = Path(tmp) / "aligned.md"
        aligned.write_text("| Label | Value |\n| :--- | ---: |\n| a | b |\n", encoding="utf-8")
        result = run_case("format-table.py", [str(aligned)])
        if result is None or result.returncode or "|:------|------:|" not in aligned.read_text():
            print(f"FAIL {label} - alignment markers were lost")
            return 1
        escaped_source = "| Label | Value |\n|---|---|\n| a\\|b | b |\n"
        aligned.write_text(escaped_source, encoding="utf-8")
        result = run_case("format-table.py", [str(aligned)])
        if result is None or result.returncode \
                or "left unchanged" in result.stdout \
                or aligned.read_text() == escaped_source:
            print(f"FAIL {label} - escaped pipe table did not format")
            return 1
        result = run_case("validate-document.py", [str(aligned)])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - escaped pipe table did not validate")
            return 1
        for cell in ("`a|b`", "``a|b``"):
            source = f"| Label | Value |\n|---|---|\n| {cell} | b |\n"
            aligned.write_text(source, encoding="utf-8")
            result = run_case("format-table.py", [str(aligned)])
            if result is None or result.returncode or aligned.read_text() != source:
                print(f"FAIL {label} - unescaped pipe in a code span changed the table")
                return 1
        source = "| Kind | Root |\n|---|---|\n| `fs` | jailed `.md` root |\n"
        aligned.write_text(source, encoding="utf-8")
        result = run_case("format-table.py", [str(aligned)])
        if result is None or result.returncode \
                or "left unchanged" in result.stdout \
                or aligned.read_text() == source:
            print(f"FAIL {label} - pipe between two code spans treated as literal")
            return 1
        aligned.write_text(source, encoding="utf-8")
        result = run_case("format-table.py", [str(aligned), "--check"])
        if result is None or result.returncode != 1 \
                or "need formatting" not in result.stdout:
            print(f"FAIL {label} - misaligned table did not fail --check")
            return 1
        aligned.write_text("| A | B |\n|---|---|\n| `a|b` | x |\n", encoding="utf-8")
        result = run_case("format-table.py", [str(aligned), "--check"])
        if result is None or result.returncode != 1 or "skipped" not in result.stdout:
            print(f"FAIL {label} - literal-pipe table must not pass --check")
            return 1
        aligned.write_text("| A | B |\n|---|---|\n| only-one |\n", encoding="utf-8")
        result = run_case("format-table.py", [str(aligned), "--check"])
        if result is None or result.returncode != 1 or "ragged row" not in result.stdout:
            print(f"FAIL {label} - ragged row was not diagnosed")
            return 1
    print(f"PASS {label}")
    return failures


def heuristic_regressions() -> int:
    """Exercise lint and validator exemptions against synthetic fixtures."""
    failures = 0
    label = "heuristic-exemption fixtures"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        enum_doc = tmp / "enum.md"
        enum_doc.write_text(
            "# Fixture\n\n"
            "**REQUEST CHANGES**\n\n"
            "Warunki: F-01, F-02, F-03 (przed zamknięciem przeglądu).\n",
            encoding="utf-8")
        result = run_case("lint-polish.py",
                          [str(enum_doc), "--rules", "languages/pl.md"])
        if (result is None or result.returncode != 0
                or "calque" in result.stdout or "spliced" in result.stdout):
            print(f"FAIL {label} - enum label or identifier list still flags")
            failures += 1
        splice_doc = tmp / "splice.md"
        splice_doc.write_text(
            "# Fixture\n\nKonfiguracja jest kompletna, wdrożenie ruszy.\n",
            encoding="utf-8")
        result = run_case("lint-polish.py",
                          [str(splice_doc), "--rules", "languages/pl.md"])
        if result is None or "possible spliced clause" not in result.stdout:
            print(f"FAIL {label} - a real comma splice went silent")
            failures += 1
        calque_doc = tmp / "calque.md"
        calque_doc.write_text(
            "# Fixture\n\n"
            'Sekcja "request path" pozostaje cytatem.\n\n'
            "Rozjazd kontraktu jest oczekiwany.\n\n"
            "Musimy requestować zasób.\n",
            encoding="utf-8")
        result = run_case("lint-polish.py",
                          [str(calque_doc), "--rules", "languages/pl.md",
                           "--rules",
                           "translations/en-pl/en-pl-software.md"],
                          {"PYTHONIOENCODING": "utf-8"})
        if (result is None or result.returncode != 1
                or "calque 'request'" in result.stdout
                or "possible calque 'rozjazd'" not in result.stdout
                or "[ERROR] calque 'requestować'" not in result.stdout):
            print(f"FAIL {label} - qualifier or quote handling regressed")
            failures += 1
        inflected_doc = tmp / "inflected.md"
        inflected_doc.write_text(
            "# Fixture\n\nTa instrukcja jest instrukcją wykonywalną.\n",
            encoding="utf-8")
        result = run_case("lint-polish.py",
                          [str(inflected_doc), "--rules",
                           "translations/en-pl/en-pl-software.md"],
                          {"PYTHONIOENCODING": "utf-8"})
        if (result is None or result.returncode != 1
                or "instrukcją wykonywalną" not in result.stdout):
            print(f"FAIL {label} - inflected multi-word form went silent")
            failures += 1
        payload_doc = tmp / "payload.md"
        payload_doc.write_text(
            "# Fixture\n\n```markdown\nTen blok ma czyste szwy.\n```\n\n"
            "```python\nvalue = 'czyste szwy'\n```\n",
            encoding="utf-8")
        result = run_case("lint-polish.py",
                          [str(payload_doc), "--rules",
                           "translations/en-pl/en-pl-software.md"])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - fenced content flags without the flag")
            failures += 1
        result = run_case("lint-polish.py",
                          [str(payload_doc), "--rules",
                           "translations/en-pl/en-pl-software.md",
                           "--payload-markdown"])
        if (result is None or result.returncode != 1
                or result.stdout.count("czyste szwy") != 1):
            print(f"FAIL {label} - --payload-markdown missed or over-flagged")
            failures += 1
        heading_doc = tmp / "heading.md"
        heading_doc.write_text("# T\n\n## Sekcja\nTekst bez blanka.\n",
                               encoding="utf-8")
        result = run_case("validate-document.py", [str(heading_doc)])
        if result is None or "no blank line after heading" not in result.stdout:
            print(f"FAIL {label} - missing blank line after heading passes")
            failures += 1
        diacritics = tmp / "diacritics.md"
        diacritics.write_text("# Żółć\n\nŁąka ślimaka ę óą.\n\nŻółć łąka.\n",
                              encoding="utf-8")
        result = run_case("validate-document.py", [str(diacritics)])
        if (result is None or result.returncode != 0
                or result.stdout.count("non-ASCII letter(s)") != 1):
            print(f"FAIL {label} - diacritics did not aggregate into one warn")
            failures += 1
        before = tmp / "before.md"
        after = tmp / "after.md"
        before.write_text("# T\n\nAla — ma kota.\n", encoding="utf-8")
        after.write_text("# T\n\nAla - ma kota.\n", encoding="utf-8")
        result = run_case("diff-content.py",
                          [str(after), "--baseline", str(before),
                           "--normalize-chars"])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - --normalize-chars still flags the dash swap")
            failures += 1
        norm_doc = tmp / "norm.md"
        norm_doc.write_text("# T\n\nAla — ma kota…\n", encoding="utf-8")
        result = run_case("normalize-chars.py", [str(norm_doc)])
        if (result is None or result.returncode != 0
                or "—" in norm_doc.read_text(encoding="utf-8")):
            print(f"FAIL {label} - normalize-chars did not rewrite the file")
            failures += 1
    print(("PASS" if not failures else "FAIL") + f" {label}")
    return failures


def improvement_regressions() -> int:
    """Exercise the 2026-10 improvement fixes against synthetic fixtures."""
    failures = 0
    label = "improvement fixtures"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        # I-1: word-boundary replace leaves containing words untouched
        replace_doc = tmp / "replace.md"
        replace_doc.write_text(
            "# T\n\nSekcja niesie ryzyko.\n\nOdniesienia zostają.\n",
            encoding="utf-8")
        result = run_case("safe-replace.py",
                          [str(replace_doc), "niesie", "wnosi"])
        text = replace_doc.read_text(encoding="utf-8")
        if (result is None or result.returncode != 0
                or "wnosi" not in text or "Odniesienia" not in text
                or "Odwnosinia" in text):
            print(f"FAIL {label} - safe-replace corrupted containing words")
            failures += 1
        result = run_case("safe-replace.py",
                          [str(replace_doc), "wnosi", "niesie", "--check"])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - safe-replace --check on a clean pattern")
            failures += 1

        # I-3: inflected calque forms flag, allowed words stay silent
        inflect_doc = tmp / "inflect.md"
        inflect_doc.write_text(
            "# T\n\n"
            "Funkcja jest przypięta i przypinana.\n\n"
            "Trzeba ją przypiąć przed bramą.\n\n"
            "Raport jest niesiony wraz z ładunku danych.\n\n"
            "Muszę się zastanowić, co zastanawia zespół.\n",
            encoding="utf-8")
        result = run_case("lint-polish.py",
                          [str(inflect_doc), "--rules",
                           "languages/pl.md", "--rules",
                           "translations/en-pl/en-pl-software.md"],
                          {"PYTHONIOENCODING": "utf-8"})
        if (result is None or result.returncode != 1
                or not all(form in result.stdout for form in (
                    "przypięta", "przypiąć", "bram", "niesiony"))
                or "zastanowić" in result.stdout
                or "zastanawia" in result.stdout):
            print(f"FAIL {label} - inflected calque coverage regressed")
            failures += 1

        # I-4: an unescaped literal pipe inside a table code span flags,
        # the repair writes the GFM escape, and the escaped table validates.
        pipe_doc = tmp / "pipe.md"
        pipe_doc.write_text(
            "# T\n\n| Cmd | Desc |\n|-----|------|\n"
            "| `a | b` run | ok |\n",
            encoding="utf-8")
        result = run_case("validate-document.py", [str(pipe_doc)])
        if (result is None or result.returncode != 1
                or "literal pipe inside code span" not in result.stdout
                or "escape it as `\\|`" not in result.stdout):
            print(f"FAIL {label} - pipe inside table code span passes")
            failures += 1
        result = run_case("fix-document.py", [str(pipe_doc)])
        text = pipe_doc.read_text(encoding="utf-8")
        if (result is None or result.returncode != 0
                or r"`a \| b`" not in text or "&#124;" in text):
            print(f"FAIL {label} - pipe repair did not write the GFM escape")
            failures += 1
        result = run_case("validate-document.py", [str(pipe_doc)])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - escaped pipe table did not validate")
            failures += 1
        entity_dir = tmp / "entity-pipe"
        entity_dir.mkdir()
        (entity_dir / "panther.json").write_text(
            '{"table_pipe_escape": "entity"}\n', encoding="utf-8")
        entity_doc = entity_dir / "pipe.md"
        entity_doc.write_text(
            "# T\n\n| Cmd | Desc |\n|-----|------|\n"
            "| `a | b` run | ok |\n",
            encoding="utf-8")
        result = run_case("fix-document.py", [str(entity_doc)])
        text = entity_doc.read_text(encoding="utf-8")
        if (result is None or result.returncode != 0
                or "`a &#124; b`" not in text or r"\|" in text):
            print(f"FAIL {label} - table_pipe_escape entity was ignored")
            failures += 1

        # I-5 + I-6: declared pairs report DECLARED, repeated spans match
        parity_src = tmp / "src.md"
        parity_tgt = tmp / "tgt.md"
        parity_src.write_text(
            "# T\n\n| S |\n|---|\n| `NOT SPECIFIED` |\n\n"
            + " ".join(["`as unknown as`"] * 6) + "\n",
            encoding="utf-8")
        parity_tgt.write_text(
            "# T\n\n| S |\n|---|\n| `Nieokreślony` |\n\n"
            + " ".join(["`as unknown as`"] * 6) + "\n",
            encoding="utf-8")
        expect_map = tmp / "map.txt"
        expect_map.write_text("NOT SPECIFIED -> Nieokreślony\n",
                              encoding="utf-8")
        result = run_case(
            "check-parity.py",
            [str(parity_src), str(parity_tgt), "--expect-map",
             str(expect_map)])
        if (result is None or result.returncode != 0
                or "DECLARED inline code" not in result.stdout
                or "as unknown as" in result.stdout):
            print(f"FAIL {label} - expect-map or repeated-span parity")
            failures += 1
        result = run_case(
            "check-parity.py",
            [str(parity_src), str(parity_tgt)])
        if (result is None or result.returncode != 1
                or "DELTA inline code" not in result.stdout):
            print(f"FAIL {label} - undeclared code delta must still gate")
            failures += 1

        # I-7: .gitattributes eol=lf downgrades the delta to a NOTE
        (tmp / ".gitattributes").write_text("*.md eol=lf\n",
                                           encoding="utf-8")
        (tmp / "eol-src.md").write_bytes(b"# T\r\n\r\nline\r\n")
        (tmp / "eol-tgt.md").write_bytes(b"# T\n\nline\n")
        result = run_case(
            "check-parity.py",
            [str(tmp / "eol-src.md"), str(tmp / "eol-tgt.md")])
        if (result is None or "matches declared eol=lf" not in result.stdout
                or "DELTA whitespace" in result.stdout):
            print(f"FAIL {label} - gitattributes eol not honored")
            failures += 1
        result = run_case(
            "check-parity.py",
            [str(tmp / "eol-src.md"), str(tmp / "eol-tgt.md"),
             "--eol", "crlf"])
        if (result is None or "contradicts declared eol=crlf"
                not in result.stdout):
            print(f"FAIL {label} - contradicting --eol must still gate")
            failures += 1

        # I-8: one mutated heading reports exactly one finding
        agree_doc = tmp / "agree.md"
        agree_doc.write_text(
            "# T\n\n"
            "| ID | Title |\n|----|-------|\n"
            "| F-01 | Weak [TLS](g.md#tls) setup |\n"
            "| F-02 | Missing rate limiting |\n\n"
            "### F-01: Weak TLS setup\n\nBody.\n\n"
            "### F-02: Missing rate limiting\n\nBody.\n",
            encoding="utf-8")
        result = run_case("check-titles.py", [str(agree_doc)])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - clean title agreement flagged")
            failures += 1
        agree_doc.write_text(
            agree_doc.read_text(encoding="utf-8").replace(
                "### F-02: Missing rate limiting",
                "### F-02: Mutated title"),
            encoding="utf-8")
        result = run_case("check-titles.py", [str(agree_doc)])
        if (result is None or result.returncode != 1
                or result.stdout.count("MISMATCH") != 1
                or "F-02" not in result.stdout):
            print(f"FAIL {label} - mutated heading must give one finding")
            failures += 1

        # I-9: indented code stays opaque, wrapped numbers are not lone
        #      markers, table cells are not running prose
        indent_doc = tmp / "indented.md"
        indent_doc.write_text(
            "# T\n\nIntro line.\n\n"
            "    fn create(&self, x: i32) -> bool;\n"
            "    // semicolons; belong; here\n\n"
            "- A list item whose wrapped tail ends in\n"
            "  403.\n\n"
            "| Col | Desc        |\n"
            "|-----|-------------|\n"
            "| run | fast; twice |\n",
            encoding="utf-8")
        result = run_case("validate-document.py", [str(indent_doc)])
        if (result is None or result.returncode != 0
                or "semicolon" in result.stdout
                or "lone list marker" in result.stdout):
            print(f"FAIL {label} - opaque or scoped checks regressed")
            failures += 1
        semi_doc = tmp / "semi.md"
        semi_doc.write_text("# T\n\nOne; two.\n\n3.\n",
                            encoding="utf-8")
        result = run_case("validate-document.py", [str(semi_doc)])
        if (result is None or result.returncode != 1
                or "semicolon in prose" not in result.stdout
                or "lone list marker" not in result.stdout):
            print(f"FAIL {label} - real findings must still gate")
            failures += 1

        # I-10: panther.json in an ancestor directory parameterizes checks
        cfg_dir = tmp / "cfgroot"
        cfg_dir.mkdir()
        (cfg_dir / "panther.json").write_text(
            '{"status": "draft", "width": 30,'
            ' "findings": ["semicolon in prose"]}\n',
            encoding="utf-8")
        cfg_doc = cfg_dir / "doc.md"
        cfg_doc.write_text(
            "# T\n\nOne; two.\n\nA deliberately long prose line appears here.\n",
            encoding="utf-8")
        result = run_case("validate-document.py", [str(cfg_doc)])
        if (result is None or result.returncode != 1
                or "exceeds width 30" not in result.stdout
                or "semicolon in prose" in result.stdout
                or "suppressed by" not in result.stdout):
            print(f"FAIL {label} - panther.json width or findings ignored")
            failures += 1
        (cfg_dir / "panther.json").unlink()
        result = run_case("validate-document.py", [str(cfg_doc)])
        if (result is None or result.returncode != 1
                or "semicolon in prose" not in result.stdout
                or "exceeds width" in result.stdout):
            print(f"FAIL {label} - checks must resume without panther.json")
            failures += 1

        # I-11: spaced-hyphen aside split across a blank line warns as continuation
        aside_doc = tmp / "aside.md"
        aside_doc.write_text(
            "# T\n\n"
            "Folder names take plural for peers\n\n"
            "- the guideline rule that inverts singular packages.\n",
            encoding="utf-8")
        result = run_case("validate-document.py", [str(aside_doc)])
        if (result is None or result.returncode != 0
                or "block opens like a mid-sentence continuation"
                not in result.stdout):
            print(f"FAIL {label} - blank-line-split hyphen aside went silent")
            failures += 1
        label_list_doc = tmp / "label_list.md"
        label_list_doc.write_text(
            "# T\n\n**Practitioner sources**\n\n- **claude-prototype** - summary.\n",
            encoding="utf-8")
        result = run_case("validate-document.py", [str(label_list_doc)])
        if (result is None or result.returncode != 0
                or "mid-sentence continuation" in result.stdout):
            print(f"FAIL {label} - bold group label before lowercase list item warned")
            failures += 1

        # Ambiguous legacy bytes ask instead of choosing a code page, and the
        # report carries the end-of-file newline state.
        legacy_doc = tmp / "legacy.md"
        legacy_doc.write_bytes(b"# T\n\n\xe6")
        result = run_case("detect-encoding.py", [str(legacy_doc)])
        if (result is None or result.returncode != 0
                or "encoding: ambiguous legacy code page" not in result.stdout
                or "cp1250" not in result.stdout
                or "cp1252" not in result.stdout
                or "ask the user" not in result.stdout
                or "end of file newline: missing" not in result.stdout):
            print(f"FAIL {label} - legacy ambiguity or final newline not reported")
            failures += 1
    print(("PASS" if not failures else "FAIL") + f" {label}")
    return failures


def english_consistency_regressions() -> int:
    """Exercise lint-english and check-consistency on synthetic fixtures."""
    failures = 0
    label = "english-consistency fixtures"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        # Errors gate: doubled word plus a banned vocabulary form.
        dirty = tmp / "dirty.md"
        dirty.write_text(
            "# T\n\nThe the plan must utilize in order to finish.\n\n"
            "The team must make a decision today.\n",
            encoding="utf-8")
        result = run_case("lint-english.py", [str(dirty)])
        if (result is None or result.returncode != 1
                or "doubled word" not in result.stdout
                or "in order to" not in result.stdout
                or "make a decision" not in result.stdout):
            print(f"FAIL {label} - errors did not gate")
            failures += 1

        # Code spans stand in as placeholders - "a `None` option" is not an
        # article error, and "or `x` or" is not a doubled word.
        code_doc = tmp / "code.md"
        code_doc.write_text(
            "# T\n\nPick a `None` option or `x/` or `y/` value.\n\n"
            "An RFC and a README are fine.\n",
            encoding="utf-8")
        result = run_case("lint-english.py", [str(code_doc)])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - code-span placeholders still flag")
            failures += 1

        # Minority dialect warns but never gates.
        dialect = tmp / "dialect.md"
        dialect.write_text(
            "# T\n\nThe behavior and color are right.\n\n"
            "The behaviour is right.\n",
            encoding="utf-8")
        result = run_case("lint-english.py", [str(dialect)])
        if (result is None or result.returncode != 0
                or "minority dialect" not in result.stdout):
            print(f"FAIL {label} - dialect warning lost or gated")
            failures += 1

        # Unresolved quoted reference gates; heading and bold-term anchors
        # resolve; literals and weak-context single words stay silent.
        ref_doc = tmp / "refs.md"
        ref_doc.write_text(
            "# T\n\n## Decision Points\n\nText.\n\n"
            'See "Decision Points" and the "Missing Name" section.\n\n'
            'Pick the "none" option or "a README" literal.\n\n'
            "**Bold Term**\n\nDetails under \"Bold Term\".\n",
            encoding="utf-8")
        result = run_case("check-consistency.py", [str(ref_doc)])
        if (result is None or result.returncode != 1
                or result.stdout.count("UNRESOLVED") != 1
                or "Missing Name" not in result.stdout):
            print(f"FAIL {label} - reference resolution regressed")
            failures += 1

        # Heading-vs-heading parallel names never pair as variants, but a
        # quoted drift term pairs with the heading it resembles.
        drift = tmp / "drift.md"
        drift.write_text(
            "# T\n\n## Setup for New Projects\n\n## Setup for Old Projects\n\n"
            "## Document and Agent-Entry Tree\n\n"
            'See "Document and Agent Structure Tree".\n\n'
            "The document and agent entry tree appears here.\n",
            encoding="utf-8")
        result = run_case("check-consistency.py", [str(drift)])
        if (result is None or result.returncode != 1
                or "Setup for New Projects" in result.stdout
                or "UNRESOLVED" not in result.stdout
                or "VARIANT" not in result.stdout
                or "Document and Agent Structure Tree" not in result.stdout):
            print(f"FAIL {label} - variant suppression or detection regressed")
            failures += 1
    print(("PASS" if not failures else "FAIL") + f" {label}")
    return failures


def prose_links_regressions() -> int:
    """Exercise lint-prose and check-links on synthetic fixtures."""
    failures = 0
    label = "prose-links fixtures"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        # Every lint-prose class warns, and the run never gates on findings.
        dirty = tmp / "prose-dirty.md"
        dirty.write_text(
            "# T\n\n"
            "The report is generated by the build and the the results are "
            "written to disk.\n\n"
            "We must make a decision about the format, e.g. whether the file "
            "is able to store it.\n\n"
            "This is a deliberately long sentence that packs far too many "
            "words into a single thought and keeps going well beyond what a "
            "reader can hold in working memory at once.\n",
            encoding="utf-8")
        result = run_case("lint-prose.py", [str(dirty)])
        if (result is None or result.returncode != 0
                or "passive voice 'is generated'" not in result.stdout
                or "passive voice 'are written'" not in result.stdout
                or "doubled word 'the the'" not in result.stdout
                or "latin abbreviation 'e.g.'" not in result.stdout
                or "weak verb construction 'make a decision'" not in result.stdout
                or "weak verb phrase 'is able to'" not in result.stdout
                or "sentence of 31 words" not in result.stdout):
            print(f"FAIL {label} - advisory classes missing or run gated")
            failures += 1

        # Quoted spans, code spans, and predicate adjectives stay exempt.
        clean = tmp / "prose-clean.md"
        clean.write_text(
            "# T\n\n"
            "The build generates the report and writes the results to disk.\n\n"
            'A quoted "is generated by fiat" span stays exempt.\n\n'
            "The `is generated` code span is not prose.\n\n"
            "It is interested in the outcome, for example today.\n",
            encoding="utf-8")
        result = run_case("lint-prose.py", [str(clean)])
        if result is None or "0 warning(s)" not in result.stdout:
            print(f"FAIL {label} - exemptions still flag")
            failures += 1
        result = run_case("lint-prose.py", [str(tmp / "missing.md")])
        if result is None or result.returncode != 2:
            print(f"FAIL {label} - a missing file must exit 2")
            failures += 1

        # check-links: a broken relative target gates, resolvable links pass.
        target = tmp / "target.md"
        target.write_text("# Target\n\n## Section One\n\nBody.\n",
                          encoding="utf-8")
        broken = tmp / "broken.md"
        broken.write_text("# T\n\nA [missing](missing.md) link.\n",
                          encoding="utf-8")
        result = run_case("check-links.py", [str(broken)])
        if (result is None or result.returncode != 1
                or "unresolved link target 'missing.md'" not in result.stdout):
            print(f"FAIL {label} - broken relative target did not gate")
            failures += 1
        sound = tmp / "sound.md"
        sound.write_text(
            "# T\n\n"
            "See [the target](target.md) and [its section]"
            "(target.md#section-one).\n\n"
            "An [external](https://example.com) link skips offline.\n\n"
            "An `[example](example.md)` code span is data.\n\n"
            "[ref usage][lbl] resolves.\n\n"
            "[lbl]: target.md\n\n"
            "Footnotes [^1] are not links.\n\n"
            "[^1]: The footnote body.\n",
            encoding="utf-8")
        result = run_case("check-links.py", [str(sound)])
        if (result is None or result.returncode != 0
                or "external skipped" not in result.stdout
                or "WARN" in result.stdout or "ERROR" in result.stdout):
            print(f"FAIL {label} - resolvable links flagged")
            failures += 1

        # Fragment, root-relative, and reference warnings never gate.
        warndoc = tmp / "warned.md"
        warndoc.write_text(
            "# T\n\n"
            "A [bad fragment](target.md#no-such-section) warns.\n\n"
            "A [root relative](/abs/path.md) link warns.\n\n"
            "An [undefined usage][nowhere-label] warns.\n",
            encoding="utf-8")
        result = run_case("check-links.py", [str(warndoc)])
        if (result is None or result.returncode != 0
                or result.stdout.count("[WARN]") != 3
                or "fragment" not in result.stdout
                or "root-relative" not in result.stdout
                or "nowhere-label" not in result.stdout):
            print(f"FAIL {label} - advisory link warnings regressed")
            failures += 1

        # The network probe stays opt-in - --net is documented and the
        # default offline run never contacts an external URL.
        result = run_case("check-links.py", ["--help"])
        if result is None or "--net" not in result.stdout:
            print(f"FAIL {label} - --net flag missing from help")
            failures += 1
    print(("PASS" if not failures else "FAIL") + f" {label}")
    return failures


def reference_regressions() -> int:
    """Exercise numeric-reference, empty-heading, and stranded-pipe checks."""
    failures = 0
    label = "reference fixtures"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        dangling = tmp / "dangling.md"
        dangling.write_text(
            "# Fixture\n\n## 1 One\n\n## 2 Two\n\n"
            "See section 9.9 for details.\n\n"
            "See section 1 for basics.\n\n"
            "| ID   | Name |\n"
            "|------|------|\n"
            "| F-01 | One  |\n"
            "\n"
            "Deferred to F-99 for now.\n",
            encoding="utf-8")
        result = run_case("check-consistency.py", [str(dangling)])
        if (result is None or result.returncode != 1
                or "section 9.9" not in result.stdout
                or "F-99" not in result.stdout
                or "section 1'" in result.stdout):
            print(f"FAIL {label} - numeric/ID resolution regressed")
            failures += 1
        clean = tmp / "clean.md"
        clean.write_text(
            "# Fixture\n\n## 1 One\n\n## 2 Two\n\n"
            "See section 1 and chapter 2.\n\n"
            "| ID   | Name |\n"
            "|------|------|\n"
            "| F-01 | One  |\n"
            "\n"
            "F-01 is defined.\n",
            encoding="utf-8")
        result = run_case("check-consistency.py", [str(clean)])
        if result is None or result.returncode != 0 or "UNRESOLVED" in result.stdout:
            print(f"FAIL {label} - resolvable references flagged")
            failures += 1
        dotted = tmp / "dotted.md"
        dotted.write_text(
            "# Fixture\n\n## 10. Report structure\n\nBody.\n\n"
            "See Section 10 for details.\n\n"
            "See Section 11 for nothing.\n",
            encoding="utf-8")
        result = run_case("check-consistency.py", [str(dotted)])
        if (result is None or result.returncode != 1
                or result.stdout.count("UNRESOLVED") != 1
                or "section 10" in result.stdout.lower()
                or "section 11" not in result.stdout):
            print(f"FAIL {label} - dotted numbered headings regressed")
            failures += 1
        empty_doc = tmp / "empty.md"
        empty_doc.write_text(
            "# Fixture\n\n## One\n\nBody.\n\n"
            "## Orphan\n\n## Next\n\nBody text.\n",
            encoding="utf-8")
        result = run_case("validate-document.py", [str(empty_doc)])
        if result is None or "empty heading" not in result.stdout:
            print(f"FAIL {label} - empty heading not reported")
            failures += 1
        stranded = tmp / "stranded.md"
        stranded.write_text(
            "# Fixture\n\nA prose line ending with a pipe.        |\n",
            encoding="utf-8")
        result = run_case("validate-document.py", [str(stranded)])
        if result is None or "stranded table fragment" not in result.stdout:
            print(f"FAIL {label} - stranded pipe not reported")
            failures += 1
        dialect = tmp / "dialect.md"
        dialect.write_text(
            "# Fixture\n\n"
            "The acknowledgment arrives, the acknowledgement is stored. "
            "Acknowledgment twice more.\n",
            encoding="utf-8")
        result = run_case("lint-english.py", [str(dialect)])
        if result is None or "acknowledg" not in result.stdout:
            print(f"FAIL {label} - dialect pair not tracked")
            failures += 1
    print(("PASS" if not failures else "FAIL") + f" {label}")
    return failures


def language_lint_regressions() -> int:
    """Exercise the German, French, and Spanish vocabulary lints."""
    failures = 0
    label = "language-lint fixtures"
    utf8 = {"PYTHONIOENCODING": "utf-8"}
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        # German hard calques gate in infinitive, participle, and finite
        # forms; the settled loanword nouns `das Update`, `der Merge`, and
        # `die Challenge` never hit because the bare -e singular is not
        # part of the verb pattern.
        de_dirty = tmp / "de-dirty.md"
        de_dirty.write_text(
            "# T\n\nWir deployen den Dienst und updaten die Datenbank.\n\n"
            "Er hat gemergt und den Dienst gestern gedeployt.\n\n"
            "Das Update ist installiert; der Merge und die Challenge "
            "bleiben.\n",
            encoding="utf-8")
        result = run_case("lint-german.py", [str(de_dirty)], utf8)
        if (result is None or result.returncode != 1
                or "calque 'deployen'" not in result.stdout
                or "calque 'updaten'" not in result.stdout
                or "calque 'gemergt'" not in result.stdout
                or "calque 'gedeployt'" not in result.stdout
                or "calque 'update'" in result.stdout
                or "calque 'merge'" in result.stdout
                or "calque 'challenge'" in result.stdout):
            print(f"FAIL {label} - german hard/loanword profile regressed")
            failures += 1

        # German soft false friends warn but never gate.
        de_soft = tmp / "de-soft.md"
        de_soft.write_text(
            "# T\n\nDas Merkmal ist dokumentiert.\n",
            encoding="utf-8")
        result = run_case("lint-german.py", [str(de_soft)], utf8)
        if (result is None or result.returncode != 0
                or "[WARN] calque 'merkmal'" not in result.stdout):
            print(f"FAIL {label} - german soft severity regressed")
            failures += 1

        # French future and participle forms hit; the settled noun
        # `le merge` stays exempt and `librairie` only warns.
        fr_dirty = tmp / "fr-dirty.md"
        fr_dirty.write_text(
            "# T\n\nNous updaterons la base et le correctif sera uploadé.\n\n"
            "Le merge est terminé.\n\n"
            "La librairie est installée.\n",
            encoding="utf-8")
        result = run_case("lint-french.py", [str(fr_dirty)], utf8)
        if (result is None or result.returncode != 1
                or "calque 'updaterons'" not in result.stdout
                or "calque 'uploadé'" not in result.stdout
                or "[ERROR] calque 'merge'" in result.stdout
                or "[WARN] calque 'librairie'" not in result.stdout):
            print(f"FAIL {label} - french inflection/exemption regressed")
            failures += 1

        # Spanish conjugation hits; the legitimate noun `el soporte` never
        # hits the `soportar` verb pattern and `soportar` only warns.
        es_dirty = tmp / "es-dirty.md"
        es_dirty.write_text(
            "# T\n\nDeployamos la aplicación y updateamos la base.\n\n"
            "El soporte técnico responde.\n\n"
            "Soportamos la integración.\n",
            encoding="utf-8")
        result = run_case("lint-spanish.py", [str(es_dirty)], utf8)
        if (result is None or result.returncode != 1
                or "calque 'deployamos'" not in result.stdout
                or "calque 'updateamos'" not in result.stdout
                or "calque 'soporte'" in result.stdout
                or "[WARN] calque 'soportamos'" not in result.stdout):
            print(f"FAIL {label} - spanish inflection/precision regressed")
            failures += 1

        # Constants in uppercase, inline code spans, and verbatim quotes
        # stay exempt in every language; a clean document exits 0.
        exempt = tmp / "exempt.md"
        exempt.write_text(
            "# T\n\nDEPLOYEN ist eine Konstante und `deployen` ist Code.\n\n"
            "Wir stellen den Dienst bereit und aktualisieren die Basis.\n",
            encoding="utf-8")
        result = run_case("lint-german.py", [str(exempt)], utf8)
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - uppercase/code exemption regressed")
            failures += 1

        # --group-by-form collapses hits to one line per form.
        result = run_case("lint-german.py", [str(de_dirty), "--group-by-form"],
                          utf8)
        if (result is None or result.returncode != 1
                or "[ERROR] calque: deployen:" not in result.stdout):
            print(f"FAIL {label} - group-by-form output regressed")
            failures += 1

        # A banned form inside a ```markdown payload fence hits only with
        # --payload-markdown.
        payload = tmp / "payload.md"
        payload.write_text(
            "# T\n\n```markdown\nWir deployen den Dienst.\n```\n",
            encoding="utf-8")
        plain = run_case("lint-german.py", [str(payload)], utf8)
        inner = run_case("lint-german.py", [str(payload), "--payload-markdown"],
                         utf8)
        if (plain is None or inner is None or plain.returncode != 0
                or inner.returncode != 1):
            print(f"FAIL {label} - payload-markdown scoping regressed")
            failures += 1
    print(("PASS" if not failures else "FAIL") + f" {label}")
    return failures


def slugger_regressions() -> int:
    """Exercise the per-scope fragment sluggers and scope auto-detection."""
    failures = 0
    label = "slugger fixtures"
    fixture = (
        "# T\n\n## Übersicht\n\n## Section One\n\n## Section One\n\n"
        "## CI/CD Pipeline\n\n## A - B\n\n"
        "[u](#übersicht) [s1](#section-one) [s2](#section-one-1) "
        "[mk](#section-one_1) [ci](#ci-cd-pipeline) [cihub](#cicd-pipeline) "
        "[umk](#ubersicht) [gh](#a---b) [gl](#a-b)\n"
    )
    # Each slugger misses exactly four fragments with a distinct signature.
    expectations = {
        "github": ("#a-b", "#ci-cd-pipeline", "#section-one_1", "#ubersicht"),
        "gitlab": ("#a---b", "#ci-cd-pipeline", "#section-one_1", "#ubersicht"),
        "mkdocs": ("#a---b", "#ci-cd-pipeline", "#section-one-1", "#übersicht"),
        "gitbook": ("#a---b", "#cicd-pipeline", "#section-one_1", "#übersicht"),
    }
    utf8 = {"PYTHONIOENCODING": "utf-8"}
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        doc = tmp / "frag.md"
        doc.write_text(fixture, encoding="utf-8")
        for slugger, misses in expectations.items():
            result = run_case(
                "check-consistency.py",
                [str(doc), "--fragment-slugger", slugger], utf8)
            found = sorted(
                re.findall(r"FRAGMENT '(#[^']*)'", result.stdout or ""))
            if (result is None or result.returncode != 0
                    or tuple(found) != tuple(sorted(misses))):
                print(f"FAIL {label} - {slugger} fragment profile regressed")
                failures += 1

        # off disables the advisory pass entirely.
        result = run_case(
            "check-consistency.py",
            [str(doc), "--fragment-slugger", "off"], utf8)
        if result is None or result.returncode != 0 or "FRAGMENT" in result.stdout:
            print(f"FAIL {label} - off mode still validates fragments")
            failures += 1

        # Auto-detection: generator evidence wins, host evidence selects
        # gitlab, and a bare tree keeps the github fallback.
        mk = tmp / "mk"
        mk.mkdir()
        (mk / "mkdocs.yml").write_text("site_name: T\n", encoding="utf-8")
        (mk / "frag.md").write_text(fixture, encoding="utf-8")
        result = run_case("check-consistency.py", [str(mk / "frag.md")], utf8)
        if (result is None or "FRAGMENT '#übersicht'" not in result.stdout
                or "FRAGMENT '#section-one-1'" not in result.stdout):
            print(f"FAIL {label} - mkdocs auto-detection regressed")
            failures += 1

        gb = tmp / "gb"
        gb.mkdir()
        (gb / "SUMMARY.md").write_text(
            "# Summary\n\n* [Intro](intro.md)\n", encoding="utf-8")
        (gb / "frag.md").write_text(fixture, encoding="utf-8")
        result = run_case("check-consistency.py", [str(gb / "frag.md")], utf8)
        if (result is None or "FRAGMENT '#cicd-pipeline'" not in result.stdout
                or "FRAGMENT '#ci-cd-pipeline'" in result.stdout):
            print(f"FAIL {label} - gitbook auto-detection regressed")
            failures += 1

        gl = tmp / "gl"
        gl.mkdir()
        (gl / ".gitlab-ci.yml").write_text("stages: []\n", encoding="utf-8")
        (gl / "frag.md").write_text(fixture, encoding="utf-8")
        result = run_case("check-consistency.py", [str(gl / "frag.md")], utf8)
        if (result is None or "FRAGMENT '#a---b'" not in result.stdout
                or "FRAGMENT '#a-b'" in result.stdout):
            print(f"FAIL {label} - gitlab auto-detection regressed")
            failures += 1

        plain = tmp / "plain"
        plain.mkdir()
        (plain / "frag.md").write_text(fixture, encoding="utf-8")
        result = run_case(
            "check-consistency.py", [str(plain / "frag.md")], utf8)
        if (result is None or "FRAGMENT '#a-b'" not in result.stdout
                or "FRAGMENT '#a---b'" in result.stdout):
            print(f"FAIL {label} - github fallback regressed")
            failures += 1
    print(("PASS" if not failures else "FAIL") + f" {label}")
    return failures


def reflow_regressions() -> int:
    """Exercise canonical-wrap detection and sentence-preserving unwrap."""
    failures = 0
    label = "reflow fixtures"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        ragged = tmp / "ragged.md"
        ragged.write_text(
            "# T\n\n"
            "A paragraph wrapped at sixty characters instead of the\n"
            "declared one hundred, so every line ends early and the\n"
            "whole block needs a rewrap to fit the width.\n",
            encoding="utf-8")
        result = run_case("reflow-prose.py",
                          [str(ragged), "--wrap", "--check",
                           "--width", "100"])
        if (result is None or result.returncode != 1
                or "would rewrap" not in result.stdout):
            print(f"FAIL {label} - mis-wrapped block passed --wrap --check")
            failures += 1
        result = run_case("reflow-prose.py",
                          [str(ragged), "--wrap", "--width", "100"])
        if (result is None or result.returncode != 0
                or any(len(line) > 100 for line in
                       ragged.read_text(encoding="utf-8").split("\n"))):
            print(f"FAIL {label} - rewrap left over-width lines")
            failures += 1
        result = run_case("reflow-prose.py",
                          [str(ragged), "--wrap", "--check",
                           "--width", "100"])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - a canonical wrap still flags")
            failures += 1
        split = tmp / "split.md"
        split.write_text(
            "# T\n\n"
            "A wrapped first sentence stays on its own logical line.\n"
            "A second sentence in the same block does too.\n",
            encoding="utf-8")
        result = run_case("reflow-prose.py", [str(split), "--unwrap"])
        if (result is None or result.returncode != 0
                or "logical line. A second"
                in split.read_text(encoding="utf-8")):
            print(f"FAIL {label} - unwrap merged separate sentences")
            failures += 1

        # `**Label:**` field lines in a blockquote stay on their own lines
        # under --wrap, and separate sentences in one block never merge.
        fields = tmp / "fields.md"
        fields.write_text(
            "# T\n\n"
            "> **Scope:** A long scope description that wraps to the width\n"
            "> **Key items:** one, two\n\n"
            "A wrapped first sentence stays on its own logical line.\n"
            "A second sentence in the same block does too.\n",
            encoding="utf-8")
        result = run_case("reflow-prose.py",
                          [str(fields), "--wrap", "--width", "60"])
        text = fields.read_text(encoding="utf-8")
        if (result is None or result.returncode != 0
                or "> **Key items:**" not in text
                or "logical line. A second" in text):
            print(f"FAIL {label} - wrap merged field or sentence lines")
            failures += 1
    print(("PASS" if not failures else "FAIL") + f" {label}")
    return failures


def blockquote_regressions() -> int:
    """Exercise the blockquote block-separation check and its repair."""
    failures = 0
    label = "blockquote fixtures"
    defect = (
        "# T\n\n"
        "> A descriptive lead paragraph that carries on\n"
        "> across a wrapped continuation line.\n"
        "> [First Link](./first.md)\n"
        "> [Second Link](https://example.com/second)\n"
    )
    clean = (
        "# T\n\n"
        "> A descriptive lead paragraph that carries on across a wrapped "
        "continuation line.\n"
        "\n"
        "> [First Link](./first.md)\n"
        "\n"
        "> [Second Link](https://example.com/second)\n"
    )
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        bad = tmp / "bad.md"
        bad.write_text(defect, encoding="utf-8")
        result = run_case("validate-document.py", [str(bad)])
        if (result is None or result.returncode != 1
                or result.stdout.count("blockquote link row") != 2):
            print(f"FAIL {label} - merged link rows not reported")
            failures += 1
        result = run_case("fix-document.py", [str(bad)])
        text = bad.read_text(encoding="utf-8")
        if result is None or result.returncode != 0 or text != clean:
            print(f"FAIL {label} - repair did not split into blocks")
            failures += 1
        result = run_case("validate-document.py", [str(bad)])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - repaired fixture must validate clean")
            failures += 1
        result = run_case("reflow-prose.py",
                          [str(bad), "--wrap", "--check"])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - reflow must leave the split blocks alone")
            failures += 1
        fine = tmp / "fine.md"
        fine.write_text(clean, encoding="utf-8")
        result = run_case("validate-document.py", [str(fine)])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - separated quote rows flagged")
            failures += 1
        plain = tmp / "plain.md"
        plain.write_text(
            "# T\n\n"
            "A descriptive paragraph outside any blockquote.\n"
            "[A Link](./doc.md)\n",
            encoding="utf-8")
        result = run_case("validate-document.py", [str(plain)])
        if (result is None or result.returncode != 0
                or "blockquote link row" in result.stdout):
            print(f"FAIL {label} - non-quote link rows must not flag")
            failures += 1
        fields_bad = tmp / "fields-bad.md"
        fields_bad.write_text(
            "# T\n\n"
            "> **Scope:** A scope sentence that wraps\n"
            "> onto a continuation line.\n"
            "> **Key items:** one, two\n",
            encoding="utf-8")
        fields_clean = (
            "# T\n\n"
            "> **Scope:** A scope sentence that wraps onto a "
            "continuation line.\n"
            "\n"
            "> **Key items:** one, two\n"
        )
        result = run_case("validate-document.py", [str(fields_bad)])
        if (result is None or result.returncode != 1
                or result.stdout.count("blockquote field row") != 1):
            print(f"FAIL {label} - merged field row not reported")
            failures += 1
        result = run_case("fix-document.py", [str(fields_bad)])
        if (result is None or result.returncode != 0
                or fields_bad.read_text(encoding="utf-8") != fields_clean):
            print(f"FAIL {label} - field row repair did not split the quote")
            failures += 1
        result = run_case("validate-document.py", [str(fields_bad)])
        if result is None or result.returncode != 0:
            print(f"FAIL {label} - repaired field fixture must validate")
            failures += 1
        # A ```markdown example fence shields the default run - the row check
        # reaches the payload only under --payload-markdown.
        fenced = tmp / "fenced.md"
        fenced.write_text(
            "# T\n\n"
            "```markdown\n"
            "> **Scope:** demo\n"
            "> **Key items:** one, two\n"
            "```\n",
            encoding="utf-8")
        result = run_case("validate-document.py", [str(fenced)])
        if (result is None or result.returncode != 0
                or "blockquote field row" in result.stdout):
            print(f"FAIL {label} - fenced example flagged without --payload-markdown")
            failures += 1
        result = run_case("validate-document.py",
                          [str(fenced), "--payload-markdown"])
        if (result is None or result.returncode != 1
                or "blockquote field row" not in result.stdout):
            print(f"FAIL {label} - fenced field row not reported in payload mode")
            failures += 1
        # --only repairs the named class and leaves other findings alone.
        multi = tmp / "multi.md"
        multi.write_text(
            "# T\n\n"
            "> **Scope:** demo\n"
            "> **Key items:** one, two\n"
            "\n"
            "A sentence with ** spaced bold ** markers.\n",
            encoding="utf-8")
        result = run_case("fix-document.py",
                          [str(multi), "--only", "field row"])
        text = multi.read_text(encoding="utf-8")
        if (result is None or result.returncode != 1
                or "\n\n> **Key items:**" not in text
                or "** spaced bold **" not in text):
            print(f"FAIL {label} - --only repair leaked outside its class")
            failures += 1
        # A `>`-only row between quote lines splits into separate blocks;
        # boundary rows and quoted-fence content stay untouched.
        sep_bad = tmp / "sep-bad.md"
        sep_bad.write_text(
            "# T\n\n"
            "> **Scope:** demo scope text\n"
            ">\n"
            "> **Key items:** one, two\n"
            "\n"
            "> trailing quote\n"
            ">\n"
            "plain paragraph after the quote\n"
            "\n"
            "> ```\n"
            ">\n"
            "> code line\n"
            "> ```\n",
            encoding="utf-8")
        result = run_case("validate-document.py", [str(sep_bad)])
        if (result is None or result.returncode != 1
                or result.stdout.count("blockquote separator row") != 1):
            print(f"FAIL {label} - separator row not reported")
            failures += 1
        result = run_case("fix-document.py", [str(sep_bad)])
        sep_text = sep_bad.read_text(encoding="utf-8")
        if (result is None or result.returncode != 0
                or "> **Scope:** demo scope text\n\n> **Key items:**"
                not in sep_text
                or ">\nplain paragraph" not in sep_text
                or "> ```\n>\n> code line" not in sep_text):
            print(f"FAIL {label} - separator repair did not split the quote")
            failures += 1
    print(("PASS" if not failures else "FAIL") + f" {label}")
    return failures


def corpus_sweep_regressions() -> int:
    """Exercise the corpus-sweep lesson fixes against synthetic fixtures."""
    failures = 0
    label = "corpus-sweep fixtures"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        # CS-1: an abbreviation suppresses a boundary only as a whole token -
        # `deployed.` ends with `ed` but is no abbreviation, `et al.` is one.
        abbr_doc = tmp / "abbr.md"
        abbr_doc.write_text(
            "# T\n\n"
            "The patch landed and the build deployed. Smoke tests follow.\n\n"
            "See et al. References carry the full detail.\n",
            encoding="utf-8")
        result = run_case("split-sentences.py", [str(abbr_doc), "--check"])
        if (result is None or result.returncode != 1
                or result.stdout.count("mid-line sentence boundary") != 1
                or "deployed" not in result.stdout):
            print(f"FAIL {label} - abbreviation word-boundary regressed")
            failures += 1

        # CS-2: lazy_continuation suppresses the blank-line-around-list
        # findings, and fix-document skips those repairs instead of
        # breaking the dialect's items open.
        lazy_dir = tmp / "lazy"
        lazy_dir.mkdir()
        lazy_doc = lazy_dir / "lazy.md"
        lazy_doc.write_text(
            "# T\n\n"
            "- First item continues\n"
            "on a flush-left line.\n\n"
            "Prose followed by a list.\n"
            "- Second item\n",
            encoding="utf-8")
        result = run_case("validate-document.py", [str(lazy_doc)])
        if result is None or "no blank line" not in result.stdout:
            print(f"FAIL {label} - baseline blank-line findings missing")
            failures += 1
        (lazy_dir / "panther.json").write_text(
            '{"lazy_continuation": true}\n', encoding="utf-8")
        result = run_case("validate-document.py", [str(lazy_doc)])
        if (result is None
                or "no blank line before list or table" in result.stdout
                or "no blank line after list or table" in result.stdout):
            print(f"FAIL {label} - lazy_continuation suppression ignored")
            failures += 1
        result = run_case("fix-document.py", [str(lazy_doc)])
        text = lazy_doc.read_text(encoding="utf-8")
        if (result is None
                or "continues\n\non a flush-left" in text
                or "Prose followed by a list.\n\n" in text):
            print(f"FAIL {label} - blank-line repair broke the dialect open")
            failures += 1

        # CS-3: a ref into a never-existing directory reports UNKNOWN_FILE,
        # while docs/ example paths stay uncheckable.
        fake_root = tmp / "fake"
        (fake_root / "process").mkdir(parents=True)
        (fake_root / "SKILL.md").write_text("# Fake\n", encoding="utf-8")
        (fake_root / "README.md").write_text("# Fake\n", encoding="utf-8")
        (fake_root / "process" / "doc.md").write_text(
            "# Doc\n\n"
            "See `references/missing.md` and `docs/guide.md` for details.\n",
            encoding="utf-8")
        result = run_case("check-references.py", [str(fake_root)])
        if (result is None or result.returncode != 1
                or "UNKNOWN_FILE" not in result.stdout
                or "references/missing.md" not in result.stdout
                or "docs/guide.md" in result.stdout):
            print(f"FAIL {label} - phantom-dir reference not reported")
            failures += 1

        # CS-4: panther.json sentence_layout steers the --split verdict.
        layout_dir = tmp / "layout"
        layout_dir.mkdir()
        packed = layout_dir / "packed.md"
        packed.write_text(
            "# T\n\nAlpha beta gamma. Delta epsilon zeta.\n",
            encoding="utf-8")
        result = run_case("check-document.py", [str(packed), "--split"])
        if (result is None or "FAIL split-sentences" not in result.stdout):
            print(f"FAIL {label} - packed layout passed default --split")
            failures += 1
        (layout_dir / "panther.json").write_text(
            '{"sentence_layout": "flowing"}\n', encoding="utf-8")
        result = run_case("check-document.py", [str(packed), "--split"])
        if (result is None or "FAIL split-sentences" in result.stdout
                or "split-sentences --flow --check" not in result.stdout):
            print(f"FAIL {label} - flowing layout not honored")
            failures += 1
        (layout_dir / "panther.json").write_text(
            '{"sentence_layout": "separated"}\n', encoding="utf-8")
        result = run_case("check-document.py", [str(packed), "--split"])
        if (result is None or "FAIL split-sentences" not in result.stdout
                or "split-sentences --paragraphs --check" not in result.stdout):
            print(f"FAIL {label} - separated layout not honored")
            failures += 1
    print(("PASS" if not failures else "FAIL") + f" {label}")
    return failures


VERDICT_CONTENTS = (
    "# Fixture\n\n## Contents\n\n| Section       | Line |\n|---------------|------|\n"
    "| Überschriften | 10   |\n| Listen        | 14   |\n\n"
    "## Überschriften\n\nText one.\n\n## Listen\n\nText two.\n"
)


def verdict_regressions() -> int:
    """Assert exact verdicts, so a check that stops finding defects - or
    starts flagging clean input - fails instead of passing as exit 0 or 1."""
    label = "verdict fixtures"
    shifted = VERDICT_CONTENTS.replace("| Überschriften | 10   |", "| Überschriften | 14   |") \
        .replace("| Listen        | 14   |", "| Listen        | 10   |")
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        sub = base / "sub"
        sub.mkdir()
        nested_parts = [
            "# Fixture",
            "",
            "## Contents",
            "",
            "| Section         | Line |",
            "|-----------------|------|",
            "| Example Heading | 0    |",
            "",
            "## Setup",
            "",
            "````markdown",
            "```markdown",
            "## Example Heading",
            "```",
            "````",
            "",
            "## Example Heading",
            "",
            "Text.",
        ]
        nested_line = nested_parts.index("## Example Heading", 14) + 1
        nested_parts[6] = f"| Example Heading | {nested_line}    |"
        files = {
            "clean.md": "# Fixture Title\n\nOne plain sentence describes the fixture.\n\nA second paragraph closes it.\n",
            "semicolon.md": "# Fixture Title\n\nOne clause ends here; another starts here.\n",
            "contents.md": VERDICT_CONTENTS,
            "shifted.md": shifted,
            "nested.md": "\n".join(nested_parts) + "\n",
        }
        for name, text in files.items():
            with (sub / name).open("w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
        localized = base / "localized"
        (localized / "languages").mkdir(parents=True)
        (localized / "scripts").mkdir()
        (localized / "SKILL.md").write_text("---\nname: localized-fixture\n---\n", encoding="utf-8", newline="\n")
        es_parts = [
            "# Fixture",
            "",
            "## Propósito",
            "",
            "Texto.",
            "",
            "## Tabla de contenidos",
            "",
            "| Section    | Line |",
            "|------------|------|",
            "| Estructura | 0    |",
            "",
            "## Estructura",
            "",
            "Texto.",
        ]
        es_line = es_parts.index("## Estructura") + 1
        es_parts[10] = f"| Estructura | {es_line}    |"
        (localized / "languages" / "es.md").write_text(
            "\n".join(es_parts) + "\n", encoding="utf-8", newline="\n")
        cases = [
            ("check-document.py", [str(sub / "clean.md")], 0, None),
            ("check-document.py", [str(sub / "semicolon.md")], 1, "FAIL validate-document"),
            # A relative path resolves from the caller, not the document folder.
            ("check-document.py", ["sub/clean.md", "--baseline", "sub/clean.md"], 0, "PASS diff-content"),
            ("check-contents.py", [str(sub / "contents.md")], 0, None),
            ("check-contents.py", [str(sub / "shifted.md")], 1, "its heading is at line 10"),
            ("check-contents.py", [str(sub / "nested.md")], 0, None),
            ("check-contents.py", [str(localized / "languages" / "es.md")], 0, "PASS 1 contents table(s) verified"),
        ]
        for script, args, expected, token in cases:
            try:
                result = subprocess.run(
                    [sys.executable, str(ROOT / "scripts" / script), *args],
                    capture_output=True, encoding="utf-8", errors="replace",
                    timeout=TIMEOUT, cwd=base,
                )
            except (subprocess.TimeoutExpired, FileNotFoundError):
                result = None
            if (result is None or "Traceback" in result.stderr
                    or result.returncode != expected
                    or (token and token not in result.stdout)):
                code = None if result is None else result.returncode
                print(f"FAIL {label} - {script} {' '.join(args)}: exit {code}, expected {expected}")
                return 1
    print(f"PASS {label}")
    return 0


def tool_output_regressions() -> int:
    """Directory-mode findings name their file, and --unwrap joins a
    flush-left list continuation unless the dialect is declared."""
    label = "tool output fixtures"
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        with (base / "t.md").open("w", encoding="utf-8", newline="\n") as fh:
            fh.write("# T\n\n| a | b |\n|--|--|\n| 1 | 22 |\n")
        result = run_case("format-table.py", [str(base), "--check"])
        if result is None or result.returncode != 1 \
                or f"{base / 't.md'}: line 3: table would be reformatted" not in result.stdout:
            print(f"FAIL {label} - format-table directory finding does not name its file")
            return 1
        doc = base / "lazy.md"
        with doc.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write("# T\n\n- First item that wraps:\nonto a flush-left line.\n- Second item.\n")
        result = run_case("reflow-prose.py", [str(doc), "--unwrap"])
        if result is None or result.returncode != 0 \
                or "- First item that wraps: onto a flush-left line." not in doc.read_text(encoding="utf-8"):
            print(f"FAIL {label} - --unwrap left a flush-left list continuation split")
            return 1
        dialect = base / "dialect"
        dialect.mkdir()
        (dialect / "panther.json").write_text('{"lazy_continuation": true}', encoding="utf-8")
        kept = dialect / "doc.md"
        source = "# T\n\n- First item that wraps\nonto a flush-left line.\n"
        with kept.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(source)
        result = run_case("reflow-prose.py", [str(kept), "--unwrap"])
        if result is None or kept.read_text(encoding="utf-8") != source:
            print(f"FAIL {label} - --unwrap joined a declared flush-left dialect")
            return 1
        split = base / "split.md"
        with split.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write("# T\n\nRead `Source and Method`, `UX Details and\nSmall Findings`, and `Caveats`.\n")
        result = run_case("validate-document.py", [str(split)])
        warned = [] if result is None else [
            line for line in result.stdout.splitlines() if "code span continues" in line]
        if result is None or result.returncode != 0 or len(warned) != 1 or ":line 3:" not in warned[0]:
            print(f"FAIL {label} - a split code span must warn once, on its opening line, without failing")
            return 1
    print(f"PASS {label}")
    return 0


def main() -> int:
    failures = 0
    for script, args, exits, prefix, env_extra in CASES:
        result = run_case(script, args, env_extra)
        label = " ".join([script, *args])
        if result is None:
            print(f"FAIL {label} - no result (timeout or missing executable)")
            failures += 1
            continue
        if "Traceback" in result.stderr:
            print(f"FAIL {label} - unhandled traceback")
            failures += 1
            continue
        if result.returncode not in exits:
            print(f"FAIL {label} - exit {result.returncode}, expected one of {exits}")
            failures += 1
            continue
        if prefix and not result.stdout.startswith(prefix):
            print(f"FAIL {label} - stdout missing '{prefix.strip()}' prefix")
            failures += 1
            continue
        print(f"PASS {label} - exit {result.returncode}")
    failures += table_defect_case()
    failures += heuristic_regressions()
    failures += improvement_regressions()
    failures += english_consistency_regressions()
    failures += prose_links_regressions()
    failures += reference_regressions()
    failures += language_lint_regressions()
    failures += slugger_regressions()
    failures += reflow_regressions()
    failures += blockquote_regressions()
    failures += corpus_sweep_regressions()
    failures += verdict_regressions()
    failures += tool_output_regressions()
    print(f"RESULT {len(CASES) + 13 - failures}/{len(CASES) + 13} tools passed")
    return 1 if failures else 0


if __name__ == "__main__":
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(errors="backslashreplace")
    raise SystemExit(main())
