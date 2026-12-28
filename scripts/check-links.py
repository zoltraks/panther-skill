#!/usr/bin/env python3
"""Check a document's Markdown links for resolution.

Three kinds of findings:

- ``ERROR`` unresolved target - a relative link destination
  (``[text](path)``) matches no file or directory below the document's
  location. Broken navigation is a defect; errors fail the run.
- ``WARN`` advisory - a fragment into another Markdown document matches
  no heading or anchor there (renderers slug differently, so this stays
  advisory, mirroring ``check-consistency.py``), a root-relative
  destination depends on a publishing root the checker cannot see, a
  reference-style usage never resolves to a definition, or an external
  URL fails its opt-in network probe.
- external links - ``http(s)`` destinations are never contacted unless
  ``--net`` is passed. Offline they count as skipped and cost nothing.

Inline code spans are stripped before parsing, so example links inside
backticks stay data. Fenced blocks stay opaque unless
``--payload-markdown`` opens ```markdown interiors. In-document
fragment links (``[text](#anchor)``) belong to ``check-consistency.py``
and are skipped here.

Usage:

    check-links.py <file.md|dir> [--net] [--timeout SECONDS]
                   [--payload-markdown] [--group-by-form]
                   [--exclude NAME ...]

With ``--net`` every unique external URL is probed once with a HEAD
request (a 405 answer retries as GET), and the result is advisory:
hosts, proxies, and rate limits are outside the document, so a failed
probe warns but never gates.

A directory argument checks every ``*.md`` below it, skipping ``.git``,
``work``, and every component named by a repeated ``--exclude NAME``.

Exits 1 when a relative target does not resolve, 0 otherwise, 2 on a
usage error.
"""

import argparse
import re
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

# Inline links and images: [text](dest) or ![alt](dest). The optional
# ``!`` sits outside the brackets, so one pattern covers both. The
# destination group allows one level of balanced inner parentheses -
# the Wikipedia-style ``A_(b)`` tail - and title splitting happens in
# parse_destination.
INLINE_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]*(?:\([^)]*\)[^)]*)*)\)")

# A reference-style definition: [label]: dest, plus the usages that
# depend on one: [text][label] and the collapsed [text][], whose label
# is the text itself. Bare [text] shortcuts are too ambiguous with
# plain prose brackets to count as usages.
REF_DEF = re.compile(r"^ {0,3}\[([^\]]+)\]:\s*(.*)$")
REF_USE = re.compile(r"\[([^\]]+)\]\[([^\]]*)\]")

SCHEME = re.compile(r"^([a-zA-Z][a-zA-Z0-9+.-]*):")

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
CUSTOM_ANCHOR_RE = re.compile(r"\{#([^}]+)\}\s*$")
HTML_ID_RE = re.compile(r"<[^>]+\bid=[\"']([^\"']+)[\"']", re.I)
HTML_A_NAME_RE = re.compile(r"<a\s+[^>]*\bname=[\"']([^\"']+)[\"']", re.I)

MARKDOWN_SUFFIXES = {".md", ".markdown", ".mdx", ".mdown", ".mkd"}

SKIP_DIRS = {".git", "work"}

USER_AGENT = "panther-check-links/1.0"


def reconfigure_stdio():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="backslashreplace")
        except Exception:
            pass


def strip_code(line):
    """Replace inline code spans with a placeholder.

    A `#` stands in for the span, so an example link inside backticks is
    data and never parses as a live link.
    """
    return re.sub(r"`[^`]*`", "#", line)


def iter_prose_lines(path, payload_markdown=False):
    """Yield (lineno, text) for prose lines outside fenced code blocks.

    With payload_markdown, lines inside ```markdown fenced blocks are
    yielded too - a payload interior is document content too.
    """
    fences = []
    for lineno, raw in enumerate(
            path.read_text(encoding="utf-8").split("\n"), 1):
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


def github_slug(text):
    """Approximate GitHub's heading slug: lowercase, drop punctuation, hyphenate spaces."""
    text = re.sub(r"[^\w\- ]", "", text.lower())
    return text.replace(" ", "-")


def fragment_anchors(lines):
    """Collect GitHub-style slugs, duplicate suffixes, explicit and HTML anchors."""
    fragments = {"top"}
    counts = {}
    for _lineno, raw in lines:
        match = HEADING_RE.match(raw)
        if match:
            heading = match.group(2)
            explicit = CUSTOM_ANCHOR_RE.search(heading)
            if explicit:
                fragments.add(explicit.group(1))
            slug = github_slug(CUSTOM_ANCHOR_RE.sub("", heading).strip())
            if slug:
                index = counts.get(slug, 0)
                counts[slug] = index + 1
                fragments.add(slug if index == 0 else "%s-%d" % (slug, index))
        for match in HTML_ID_RE.finditer(raw):
            fragments.add(match.group(1))
        for match in HTML_A_NAME_RE.finditer(raw):
            fragments.add(match.group(1))
    return fragments


def parse_destination(content):
    """Split a link body into (destination, title-present).

    Angle brackets delimit a destination containing spaces. Without
    them the destination ends at the first whitespace, and a remainder
    shaped like a title (quoted or parenthesized) is discarded - any
    other remainder means the whole body is an informal spaced path.
    """
    content = content.strip()
    if content.startswith("<"):
        end = content.find(">")
        if end != -1:
            return content[1:end], True
    match = re.match(r"^(\S+)(?:\s+(.*))?$", content, re.S)
    if not match:
        return "", False
    dest, rest = match.group(1), (match.group(2) or "").strip()
    if rest and rest[0] not in "\"'(":
        return content, False
    return dest, True


def normalize_label(text):
    return re.sub(r"\s+", " ", text.strip()).lower()


def classify(dest):
    """Return (kind, path, fragment) for a link destination.

    Kinds: external, scheme, fragment-only, root-relative, relative,
    empty.
    """
    if not dest:
        return "empty", "", ""
    if dest.startswith("#"):
        return "fragment-only", "", dest[1:]
    match = SCHEME.match(dest)
    if match:
        scheme = match.group(1).lower()
        if scheme in ("http", "https"):
            return "external", dest, ""
        return "scheme", dest, ""
    if dest.startswith("//"):
        return "external", "https:" + dest, ""
    body, _, fragment = dest.partition("#")
    body, _, _query = body.partition("?")
    decoded = urllib.parse.unquote(body)
    if decoded.startswith("/"):
        return "root-relative", decoded, fragment
    return "relative", decoded, fragment


def probe_url(url, timeout):
    """HEAD-probe one URL, retrying a 405 as GET. Returns (ok, detail)."""
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(
            url, method=method, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=timeout) as resp:
                status = resp.status
            if status >= 400:
                return False, "http status %d" % status
            return True, "http status %d" % status
        except urllib.error.HTTPError as exc:
            if exc.code == 405 and method == "HEAD":
                continue
            return False, "http status %d" % exc.code
        except (urllib.error.URLError, socket.timeout, OSError) as exc:
            reason = getattr(exc, "reason", exc)
            return False, "unreachable (%s)" % reason
    return False, "unreachable"


def collect_file_links(path, payload_markdown):
    """Parse one document. Returns (links, ref_defs, ref_uses).

    links: (lineno, raw destination body)
    ref_defs: label -> lineno
    ref_uses: (lineno, label)
    """
    links = []
    ref_defs = {}
    ref_uses = []
    for lineno, text in iter_prose_lines(path, payload_markdown):
        if text.strip().startswith("<!--"):
            continue
        def_match = REF_DEF.match(text)
        if def_match:
            label = normalize_label(def_match.group(1))
            if label.startswith("^"):
                # A footnote definition [^1]: text is not a link.
                continue
            if label not in ref_defs:
                ref_defs[label] = lineno
            links.append((lineno, def_match.group(2).strip()))
            continue
        for match in INLINE_LINK.finditer(text):
            links.append((lineno, match.group(1)))
        for match in REF_USE.finditer(text):
            label = match.group(2) if match.group(2) else match.group(1)
            ref_uses.append((lineno, label))
    return links, ref_defs, ref_uses


def target_anchors(path, cache):
    """Resolve the anchors a renderer would build for the target document.

    Payload interiors stay fenced content even when the source scan opens
    them - a heading inside a fence is literal text, never an anchor.
    """
    key = str(path)
    if key not in cache:
        try:
            cache[key] = fragment_anchors(list(iter_prose_lines(path, False)))
        except (OSError, UnicodeDecodeError):
            cache[key] = set()
    return cache[key]


def check_file(path, args, anchor_cache, externals, findings, stats):
    links, ref_defs, ref_uses = collect_file_links(
        path, args.payload_markdown)
    doc_dir = path.resolve().parent
    for lineno, body in links:
        dest, _title = parse_destination(body)
        kind, value, fragment = classify(dest)
        stats["total"] += 1
        if kind in ("empty", "fragment-only", "scheme"):
            stats["skipped"] += 1
            continue
        if kind == "external":
            externals.setdefault(value, []).append((path, lineno))
            continue
        if kind == "root-relative":
            findings.append(
                ("warn", path, lineno,
                 "root-relative link '%s' - resolution depends on the "
                 "publishing root" % value,
                 "root-relative: %s" % value))
            continue
        target = (doc_dir / value).resolve()
        if not target.exists():
            findings.append(
                ("error", path, lineno,
                 "unresolved link target '%s' - no such file or directory"
                 % value,
                 "unresolved: %s" % value))
            continue
        if fragment and target.is_file() \
                and target.suffix.lower() in MARKDOWN_SUFFIXES:
            anchors = target_anchors(target, anchor_cache)
            decoded_fragment = urllib.parse.unquote(fragment)
            if decoded_fragment not in anchors:
                findings.append(
                    ("warn", path, lineno,
                     "fragment '#%s' - no heading or anchor in '%s' "
                     "resolves it" % (decoded_fragment, value),
                     "fragment: %s#%s" % (value, decoded_fragment)))
    for lineno, label in ref_uses:
        if normalize_label(label).startswith("^"):
            continue
        if normalize_label(label) not in ref_defs:
            findings.append(
                ("warn", path, lineno,
                 "reference link label '%s' has no definition in the "
                 "document" % label,
                 "reference: %s" % normalize_label(label)))


def iter_targets(path, excludes):
    if path.is_file():
        yield path
        return
    banned = SKIP_DIRS | set(excludes)
    for candidate in sorted(path.rglob("*.md")):
        try:
            parts = set(candidate.relative_to(path).parts)
        except ValueError:
            parts = set(candidate.parts)
        if parts & banned:
            continue
        yield candidate


def main():
    reconfigure_stdio()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--net", action="store_true",
                        help="probe external http(s) links with HEAD "
                             "requests - opt-in, never the default")
    parser.add_argument("--timeout", type=float, default=10.0,
                        metavar="SECONDS",
                        help="per-request network timeout (default 10)")
    parser.add_argument("--payload-markdown", action="store_true",
                        help="check links inside ```markdown fenced "
                             "payload blocks")
    parser.add_argument("--group-by-form", action="store_true",
                        help="group findings by link target instead of "
                             "listing every line")
    parser.add_argument("--exclude", action="append", default=[],
                        metavar="NAME",
                        help="skip directory components with this name in "
                             "directory mode (repeatable)")
    args = parser.parse_args()

    if not args.file.exists():
        print("check-links: %s: no such file or directory" % args.file)
        return 2

    findings = []
    externals = {}
    anchor_cache = {}
    stats = {"total": 0, "skipped": 0}
    files = list(iter_targets(args.file, args.exclude))
    for path in files:
        check_file(path, args, anchor_cache, externals, findings, stats)

    external_note = ""
    if args.net:
        probed = {}
        for url in externals:
            probed[url] = probe_url(url, args.timeout)
        failed = 0
        for url, (ok, detail) in probed.items():
            if ok:
                continue
            failed += 1
            first_path, first_line = externals[url][0]
            findings.append(
                ("warn", first_path, first_line,
                 "external link '%s' - %s" % (url, detail),
                 "external: %s" % url))
        external_note = ", %d external probed (%d failed)" \
            % (len(probed), failed)
    elif externals:
        external_note = ", %d external skipped (pass --net to probe)" \
            % len(externals)

    errors = sum(1 for f in findings if f[0] == "error")
    if args.group_by_form:
        groups = {}
        for severity, path, lineno, message, key in findings:
            groups.setdefault(key, []).append((severity, path, lineno, message))
        for key, items in groups.items():
            lines = ", ".join(str(ln) for _, _, ln, _ in items)
            tag = "ERROR" if any(s == "error" for s, _, _, _ in items) \
                else "WARN"
            hint = items[0][3].split(" - ", 1)[-1]
            print("[%s] %s: %d hit(s) at line(s) %s - %s"
                  % (tag, key, len(items), lines, hint))
    else:
        for severity, path, lineno, message, _key in findings:
            print("%s:%d: [%s] %s" % (path, lineno, severity.upper(), message))
    print("check-links: %d link(s) in %d file(s), %d error(s), "
          "%d warning(s)%s"
          % (stats["total"], len(files), errors, len(findings) - errors,
             external_note))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
