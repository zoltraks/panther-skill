# Panther Tooling

This index is long - read it by section:
grep the tool or section you need instead of loading the whole file.

## Purpose

> **Scope:** Document-production and skill-maintenance scripts

> **Key items:** encoding detection, scope signals, sentence splitting, prose wrapping and unwrapping, table formatting, comment alignment, document validation, content diffing, structural parity, document census, skill validation, reference integrity, contents-table drift, self-update check

`check-all.py` runs the local skill-maintenance validation suite in one compact PASS/FAIL report. File-scoped editorial tools still run per edited file.
`check-all.json` declares the suite steps and timeouts, while `tooling.json` holds member-specific scan policy.

These scripts support deterministic production of documents and maintenance of Panther itself.

They do not modify documents beyond the specific task each tool performs.

## Contents

| Section          | Line | What it covers                           |
|------------------|------|------------------------------------------|
| Tool Classes     | 30   | Tool groups and when to run them         |
| Commands         | 92   | Per-tool usage, flags, and output        |
| Validation Order | 413  | Recommended run sequence                 |
| Limitations      | 444  | Known parsing limits and validator scope |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## Tool Classes

### Document-Production Tools

Run `detect-encoding.py`, `detect-scope.py`, `normalize-chars.py`, `split-sentences.py`, `reflow-prose.py`, `wrap-prose.py`, `format-table.py`, `align-comments.py`, `validate-document.py`, `check-document.py`, `fix-document.py`, `diff-content.py`, `census-document.py`, `check-sections.py`, `check-parity.py`, `check-titles.py`, `safe-replace.py`, `apply-pairs.py`, `diff-identifiers.py`, `renumber-sections.py`, `lint-polish.py`, `lint-english.py`, `lint-german.py`, `lint-french.py`, `lint-spanish.py`, `lint-prose.py`, `check-consistency.py`, and `check-links.py` in place from the skill repository:

`python <skill-root>/scripts/<tool>.py <file>`.

In-place invocation is the default.

The tools are self-contained, write nothing to the skill repository, and resolve their rule resources relative to their own location, so the vocabulary lints find their rule tables without `--rules` and `check-sections.py` resolves bare type slugs and language codes.

When the skill root cannot be invoked directly.

For example the skill payload exists only as pasted content - copy the needed tools into the working repository's `work/` directory under a `.tmp.` name and remove them after use.

In that mode the vocabulary lints cannot auto-discover their rule tables - pass them explicitly with `--rules <path>` pointing at the skill's `languages/<code>.md` baseline and the matching glossary files, or set `PANTHER_SKILL_ROOT` so `check-document.py` locates siblings and rules.

If `work/` does not exist, use an existing `temp` or `temporary` directory.

When the project declares a temporary directory - for example `work/` in its guidelines or `.gitignore` - that does not exist yet, create it for the copy rather than using the repository root.

Use the repository root only when no declared or existing temporary directory applies.

Run the tools only against the document being created, edited, or audited.

Ad-hoc helpers created during a session - such as a one-off normalization script - and baseline snapshots for `diff-content.py` carry the `.tmp.` infix inside that directory.

Remove every copied script and every ad-hoc `.tmp.` helper after use, including on aborted runs - the working tree must end unchanged outside the target document.

### Skill-Maintenance Tools

Run `validate-skill.py`, `check-references.py`, `check-contents.py`, and `check-update.py` from the Panther repository.

`validate-intake.py` checks a JSON intake parameter document against the `process/json-exchange.md` emission contract - key order, types, menu shape, `when` references, and default rules.

These tools inspect the skill itself and are never copied into a working project.

Untracked scratch under `work/` is gitignored and excluded from validation.

`check-contents.py` verifies that every `## Contents` table row still points at a real `## ` section.

Localized contents headings and line-column names are discovered from the language baselines under `languages/`, so new languages need no script change.

Run it after any edit that shifts lines in a file carrying a contents table.

`check-references.py` resolves every `dir/file` path named inside rule documents.

Paths under `docs/` or `work/` stay uncheckable produced-document and scratch namespaces.

A missing file under a known skill directory reports as unresolved.

A missing file anywhere else reports `UNKNOWN_FILE`.

`check-update.py` reports the git upstream status of the skill repository for the explicit update check in `process/skill-update.md`, and always exits `0` with a `STATUS` verdict line.

Its verdicts after upstream resolution carry `tip_sha` and `tip_date` details identifying the incoming tip commit - the pull path applies no cryptographic verification, so those fields are the review anchor an agent presents before asking to pull.

`UPDATE-AVAILABLE` also reports `incoming_total` plus one `incoming_<n>=<sha> <subject>` line per incoming commit (capped at ten, `incoming_truncated=yes` beyond that), `changed_files`, and the `changed_scripts` / `changed_skill` risk flags so the reviewer sees the payload before approving.

They use the Python standard library and do not require PyYAML or a package manager.

## Commands

The commands below use `python`.

Substitute `python3` when `python` is not on PATH.

```bash
python <skill-root>/scripts/detect-encoding.py <file>
python <skill-root>/scripts/detect-scope.py <directory>
python <skill-root>/scripts/normalize-chars.py <file.md> [--check] [--payload-markdown]
python <skill-root>/scripts/split-sentences.py <file.md> [--check] [--paragraphs | --flow] [--width N] [--payload-markdown]
python <skill-root>/scripts/reflow-prose.py <file.md|dir> (--wrap | --unwrap | --justify) [--check] [--width N] [--payload-markdown] [--loose] [--convert] [--exclude NAME ...]
python <skill-root>/scripts/format-table.py <file.md|dir> [--check] [--payload-markdown] [--drop-empty-columns] [--spaced-separator] [--exclude NAME ...]
python <skill-root>/scripts/align-comments.py <file.md> [--check] [--compact] [--payload-markdown]
python <skill-root>/scripts/validate-document.py <file.md> [--width N] [--payload-markdown]
python <skill-root>/scripts/fix-document.py <file.md> [--check] [--passes N] [--only <text>]
python <skill-root>/scripts/check-document.py <file.md|dir> [--width N] [--payload-markdown] [--layout wrap|unwrap] [--split] [--polish] [--english] [--german] [--french] [--spanish] [--consistency] [--type <slug>] [--language <code>] [--baseline <file>] [--normalize-chars] [--parity <source.md>] [--terms <glossary.md> ...] [--expect-map <file> ...] [--eol lf|crlf] [--title-agreement] [--skill-root <dir>]
python <skill-root>/scripts/check-parity.py <source.md> <target.md> [--terms <glossary.md> ...] [--expect-map <file> ...] [--eol lf|crlf]
python <skill-root>/scripts/check-titles.py <file.md> [--verbose]
python <skill-root>/scripts/safe-replace.py <file.md> <old> <new> [--raw] [--check]
python <skill-root>/scripts/apply-pairs.py <file.md> <pairs.txt> [--check] [--count N]
python <skill-root>/scripts/diff-content.py <file.md> [--baseline <file>] [--normalize-chars]
python <skill-root>/scripts/diff-identifiers.py <file.md>
python <skill-root>/scripts/diff-identifiers.py --before <old.md> --after <new.md> [--check] [--pattern REGEX]
python <skill-root>/scripts/census-document.py <file.md> [--width N] [--payload-markdown]
python <skill-root>/scripts/check-sections.py <file.md> --type <slug-or-path> [--language <code-or-path>]
python <skill-root>/scripts/lint-polish.py <file.md> [--rules <rulefile.md> ...] [--group-by-form] [--payload-markdown]
python <skill-root>/scripts/lint-english.py <file.md> [--rules <rulefile.md> ...] [--group-by-form] [--payload-markdown]
python <skill-root>/scripts/lint-german.py <file.md> [--rules <rulefile.md> ...] [--group-by-form] [--payload-markdown]
python <skill-root>/scripts/lint-french.py <file.md> [--rules <rulefile.md> ...] [--group-by-form] [--payload-markdown]
python <skill-root>/scripts/lint-spanish.py <file.md> [--rules <rulefile.md> ...] [--group-by-form] [--payload-markdown]
python <skill-root>/scripts/lint-prose.py <file.md> [--max-words N] [--group-by-form] [--payload-markdown]
python <skill-root>/scripts/check-consistency.py <file.md> [--group-by-form] [--payload-markdown] [--fragment-slugger auto|github|gitlab|mkdocs|gitbook|off]
python <skill-root>/scripts/check-links.py <file.md|dir> [--net] [--timeout SECONDS] [--group-by-form] [--payload-markdown] [--exclude NAME ...]
python scripts/validate-skill.py .
python scripts/check-references.py .
python scripts/check-contents.py .
python scripts/check-update.py
```

`check-consistency.py` also resolves in-document `](#fragment)` links against the slugs of the selected publishing scope, including duplicate suffixes, `{#id}` anchors, HTML `id` targets, `<a name>` targets, and `#top`.

`--fragment-slugger` selects the slug rule: `github` keeps Unicode letters and hyphenates each whitespace run, `gitlab` additionally collapses whitespace-and-hyphen runs into one hyphen, `mkdocs` folds extended Latin letters to ASCII like the default Python-Markdown slugger and suffixes duplicates with `_1` instead of `-1`, and `gitbook` folds to ASCII and treats every non-alphanumeric run as one hyphen separator.

The default `auto` mode infers the scope from the document's nearest project root - a `mkdocs.yml` or `mkdocs.yaml` selects `mkdocs`, a link-outline `SUMMARY.md`, `.gitbook.yaml`, or `book.json` selects `gitbook`, and `.gitlab-ci.yml`, a `.gitlab` directory, or a GitLab git remote selects `gitlab` - generator evidence wins over host evidence, and a tree without signals keeps the `github` fallback.

Misses are advisory warnings with line numbers and never gate the run.

`--fragment-slugger off` disables the fragment pass for a publishing scope whose slug rule is not modeled. `detect-encoding.py` and `detect-scope.py` always exit `0` and print a report. The encoding report includes the end-of-file newline state, and bytes that are neither UTF-8 nor ASCII report every decodable legacy code-page candidate with diagnostic letters and an explicit ask-the-user action instead of silently choosing one.

`normalize-chars.py` rewrites typographic characters to ASCII equivalents - quotes, dashes, arrows, ellipsis, Unicode spaces, and the soft hyphen - and rewrites the file in place, `--check` only reports the lines that would change.

Fences and frontmatter stay opaque while prose, inline code spans, table cells, and link targets are normalized - run it before sentence and table passes so those passes see the final characters.

`split-sentences.py` rewrites the file in place, `--check` only reports lines or blocks that pack multiple sentences.

By default it emits each paragraph sentence starting on its own logical line and re-wraps the affected sentences to `--width N`.

With `--paragraphs` it emits the house convention instead: every sentence becomes its own paragraph, separated by one empty line, and sentences are never re-wrapped.

With `--flow` it repacks each paragraph block's sentences onto shared logical lines - a sentence joins the current line while it still fits `--width` (default 80 in this mode) or starts a new line when it does not, and sentences are never split.

This produces the `flowing` layout from `conventions/prose-layout.md`.

It leaves list items and their continuation lines opaque.

A packed list item is an element-level convention, not a defect (see `conventions/markdown-dialects.md`).

Lines ending in `:` are treated as label lines and never absorb following sentences.

Abbreviations such as `e.g.` and `etc.` and periods inside inline code spans do not count as boundaries.

`reflow-prose.py` rewrites the file in place, `--check` only reports the lines or blocks the chosen direction would change.

Its `--wrap` mode re-derives the logical lines inside each prose unit - a paragraph run, a list item with its continuations, or a blockquote run - joining only wrapped continuations while separate sentences, `**Label:**` field lines, and list items keep their own lines, then re-wraps each logical line to the width, so re-wrapping already-wrapped text never fragments a paragraph.
An empty `>` line - the retired separator form - ends the open quote unit and stays verbatim. `fix-document.py` splits it into separate blockquote blocks.
A final line shorter than 20 characters pulls words back from the line before it.

`--check` reports every unit that would rewrap as `block is not wrapped at <width>` and every line whose unbreakable span still exceeds the width - a block wrapped at a different width or with ragged break points fails the check even when no line is too long.

`--wrap` is width-only and does not place sentences on their own lines - run `split-sentences.py --paragraphs` first when the convention also requires one sentence per line.

Its `--unwrap` mode joins hard-wrapped continuation lines inside paragraphs, list items, and blockquotes back into single logical lines.

Unwrap joins a line only when the accumulated text does not end with sentence-final punctuation or a label colon, so separate sentences sharing a paragraph block stay on their own lines - combine it with `split-sentences.py --paragraphs` when the task also asks for one sentence per paragraph.

Its `--justify` mode wraps like `--wrap` and additionally stretches inter-word spacing on every line of a block except its last, so both edges sit flush - the `justified` layout from `conventions/prose-layout.md`.

A document that reads as unwrapped - over-width lines that open their own prose units with few continuation lines - is refused by `--wrap` and `--justify`: wrapping it would convert the layout, not fix wrapping.
`--check` reports the file as an unwrapped layout and passes it - write mode asks for `--convert`, the explicit opt-in for layout conversions.

`--loose` is the loose-wrap convention: only a multi-line block that contains an over-width line rewraps, so single over-width lines (unwrapped sentences) and already-wrapped blocks stay untouched.

Directory mode accepts a directory instead of a file and processes every Markdown file under it, skipping `work/`, `.git/`, and every component named by a repeated `--exclude NAME` - produced documents such as `templates/` or `examples/` content stay excluded from corpus sweeps that way.

The marker prefix of a list item or blockquote stays fixed, and the mode is idempotent on an already justified document.

Both directions leave tables, fenced code blocks, indented code blocks, HTML comments, and frontmatter untouched.

`wrap-prose.py` is deprecated, use `reflow-prose.py --wrap` instead.

It stays in `scripts/` for compatibility with documents that already reference it.

`check-document.py` runs the standard non-mutating battery against one file in a single invocation, or against every `*.md` under a directory argument - `.git` and `work` trees skipped - closing with an aggregate verdict - `detect-encoding.py`, `validate-document.py`, `format-table.py --check`, `align-comments.py --check`, and both `reflow-prose.py` direction checks - and prints one verdict line per tool.

`--layout wrap` or `--layout unwrap` promotes the matching reflow check to a gated verdict - without it both report as advisory, since the document's convention decides which applies.

`--split`, `--polish`, `--english`, `--german`, `--french`, `--spanish`, `--consistency`, `--type`, `--language`, `--baseline`, `--parity`, and `--title-agreement` add the `split-sentences.py`, `lint-polish.py`, `lint-english.py`, `lint-german.py`, `lint-french.py`, `lint-spanish.py`, `check-consistency.py`, `check-sections.py`, `diff-content.py`, `check-parity.py`, and `check-titles.py` checks to the battery, and a missing sibling reports `SKIP` instead of failing.

`--parity <source.md>` compares the checked file's structure against its source document - the translate and revision validation gate - and `--terms <glossary.md>` (repeatable) forwards glossary files to the parity concordance report and the expected-translation map, while `--expect-map <file>` and `--eol` forward to `check-parity.py`.

`validate-document.py` prints each finding as `FAIL <file>:line <n>: <reason>` on stdout and exits 1 when any exist - that line shape is the contract for wrappers that consume the findings.

Advisory `WARN` lines cover deliberate-convention candidates - non-ASCII prose, `text` fence tags, blocks that open like mid-sentence continuations, and sentences opening with a code span or emphasis marker - and never fail the run.
A `**Label** - ` paragraph lead counts as an established label-aside form, and a heading directly under the H1 title reads as a subtitle rather than an empty heading.

`fix-document.py` applies the safe mechanical repair classes in a fixed-point loop - it runs `format-table.py`, parses the `validate-document.py` findings, rewrites `semicolon in prose` to the aside separator, escapes `literal pipe inside code span` to `\|` by default, inserts missing blank lines around lists and tables, and splits blockquote paragraphs into separate blocks - a real blank line replaces `>` separator rows and opens ahead of a blockquote link or `**Label:**` field row, repeating until the file is clean or the loop stops changing it.

`--only <text>` repairs just the finding classes whose reason contains the text and skips the format-table and reflow passes - the surgical form for a single-class correction across a corpus.

`panther.json` gates the subprocess passes - `table_format: "off"` skips `format-table.py`, `prose_reflow: "off"` skips `reflow-prose.py`, `lazy_continuation` skips the blank-line repairs that would break a flush-left dialect's list items open, `table_separator: "spaced"` makes the table pass emit `| --- |` separators, and `table_pipe_escape` selects the pipe repair inside table code spans: `backslash` writes the GFM-correct `\|` by default, while `entity` writes `&#124;` for a renderer the project declares to need that form.

Pipe escapes run before the table pass, since a literal pipe left in a code span would otherwise inflate the table's column count.

`--check` reports the repairable findings without writing and exits 1 when any remain - the dry run for a bulk hygiene sweep.

Findings outside the mechanical classes - headings, fences, links, reflow notes - are structural or judgment calls and are reported as remaining, never touched.

The script exits `1` when a gated check reports findings and `0` otherwise.

`--payload-markdown` extends `split-sentences.py`, `reflow-prose.py`, `wrap-prose.py`, `format-table.py`, `align-comments.py`, `validate-document.py`, `check-document.py`, `check-sections.py`, `lint-english.py`, `lint-german.py`, `lint-french.py`, `lint-spanish.py`, `lint-prose.py`, `check-consistency.py`, and `check-links.py` into ` ``` markdown ` fenced blocks, all other fence languages stay opaque.

`align-comments.py` aligns trailing `#` comments inside untagged fenced blocks and shell-tagged blocks to one shared column per block - the established column when most comments already share one, otherwise the longest entry plus two spaces.

`--compact` moves the column to the minimum.

A block whose opening fence is preceded by `<!-- align-comments: off -->` - optionally with one blank line between the marker and the fence, is skipped entirely, so the marker exempts deliberate examples of misalignment from both fixing and `--check`.

The convention lives in `conventions/plain-text-comments.md`.

`check-parity.py` diffs the structural fingerprint of a rendered document against its source - heading level sequence, fence count and language tags, table geometry, list counts, HTML comments, inline-code spans, internal `#anchor` resolution, and file-level whitespace and byte conventions - printing `PARITY`, `DELTA`, `DECLARED`, or `NOTE` lines and exiting `1` on any `DELTA`.

Heading *text* is never compared - a faithful render legitimately rewords it.

A missing inline-code span that looks like prose (multiple plain words) reports as a `NOTE` - translated label text is legal - while identifier- or path-like missing spans report as `DELTA`, and each diff line names the source or target lines the span occupies.

`--expect-map <file>` (repeatable) declares intentional source-to-target changes:
each `SRC -> TGT` line - `#` comments and blank lines allowed, ` / ` separating alternative targets - downgrades a matching inline-code delta to a `DECLARED` line, and `link:#anchor -> -N` or `+N` declares an expected change in that anchor's link count.

`--terms <glossary.md>` (repeatable) cross-counts each glossary's Terminology table:
an English term appearing at least twice in the source but whose Polish variants never appear in the target reports a `NOTE` concordance hint - context forms stay legal, so a hint is a review prompt, not a verdict - and the same pairs seed the expected map, so a span rendered as a declared variant reports `DECLARED`.

Target-side variants are matched by stem prefix, so inflected forms of a preferred rendering still count.

A line-ending delta that matches the convention declared by `--eol lf|crlf` - or by the nearest `.gitattributes` `eol=` attribute found walking up from the target - reports `NOTE` instead of `DELTA`, while a delta contradicting a declared convention still fails.

`diff-content.py` compares the normalized token stream of a document against `git show HEAD` or a `--baseline` file, identical tokens mean a pass changed formatting only.

A document outside version control has no `git show HEAD` anchor - snapshot it to a `.tmp.` file before the first edit and pass that snapshot as `--baseline`.

`--normalize-chars` maps both sides through the `normalize-chars.py` table first, so a sanctioned character-normalization pass reports no token differences while word-level edits still surface.

It exits `0` for identical token streams and `1` when tokens differ.

It prints `WARN` for possible merged lines - review those by hand.

`detect-scope.py` reports a signal census only - the agent maps signals to a scope per `process/scope-discovery.md`.

Its directory census also lists `docs/` subdirectories, non-document artifacts such as API specifications and configs, and `.gitignore` -declared directories that are absent on disk.

`census-document.py` reports a structural census of a single document - headings, list markers, fenced blocks and ` ``` markdown ` payloads, special characters, paragraph shape, tables, task markers, and internal links - and the agent maps counts to findings per ` process/document-audit.md`.

Its paragraph report includes a prose-layout classification per element type - `separated`, `flowing`, `bounded`, `justified`, or `mixed` - following the conventions in `conventions/prose-layout.md`.

`check-sections.py` compares a document's headings against the `## Section Names` table of a `types/<name>.md` rule file - the table marks each section `required`, `recommended`, `optional`, or `unusual`.

Missing `required` sections print `MISSING required` and fail the run.

Missing `recommended` sections, `unusual` sections found in the document, and headings the type does not list print warnings or `NOTE` lines and stay advisory.

A type file without a section table reports an open set and exits `0`.

`--language` points at a `languages/<code>.md` file so localized headings match the canonical English names - a Polish `Decyzje` heading satisfies the `Decisions` section.

Headings match a canonical name by prefix when the remainder looks like a version or placeholder - `## Version 1.2` and `## Version X.Y.Z` satisfy `Version`, and the same prefix rule applies to localized names such as `## Wersja 1.2`.

`--type` also accepts a bare type slug resolved against `types/`, and `--language` a bare language code resolved against `languages/`.

`lint-polish.py` lints a Polish document against the forbidden-form tables declared in the loaded rule files (the `Zamiast` / `Używaj` table in `languages/pl.md` and the Calque Traps tables of the matching glossaries).

It reports calques, clauses spliced by a bare comma, `per X` constructions, `tylko, gdy`, a correlative `na tym` clause opened without a comma, a leading participial clause missing its closing comma, typographic characters under the ASCII convention, and `w.` abbreviations with line-level findings - errors exit `1`, warnings are advisory and never fail the run.

Fixed idioms such as `pod kątem`, `pod względem`, or `pod opieką` are allowlisted - a calque-flagged stem inside one of them produces no finding.

Each word of a forbidden form matches by declinable stem, so inflected variants hit the form - `instrukcją wykonywalną` matches `instrukcja wykonywalna`.

Pass `--payload-markdown` to lint prose inside ` ``` markdown ` fenced payload blocks, whose interiors are translated text - other fence languages stay skipped.

Flagged commas inside a series closed by a conjunction (`X, Y i Z`) count as an enumeration and raise no spliced-clause warning - the heuristic stays silent on conjunction-closed coordination, which is legal Polish.

Parentheses, brackets, and braces also close a series, so `F-01, F-02 (wymagane)` or `a, b (c, d)` raise no warning, and a comma before an identifier token such as `F-02` or `ADR-3` counts as a list separator.

A line opened by a subordinate or participial clause (`Gdy ...`, `Jeśli ...`, `Odwołując ...`)
has its first flaggable comma exempt - it closes the opener clause - and a comma followed by an `-ąc` / `-wszy` / `-łszy` participle is an adverbial phrase, not a splice.

A calque stem inside an all-uppercase token - a status enum, an option name, an acronym - raises no error, because replacing it would break a fixed label the document does not own.

A quoted span - `"..."`, `"..."`, or `"..."` - is verbatim cited material and raises no calque finding, so quoted titles and foreign-language citations stay legal.

A parenthesized qualifier on a banned form - `trasa (routing)`, `rozjazd (drift)` - bounds the ban to the named sense:
every hit reports a warning naming that sense, never an error, because the form is legal outside it.

`--group-by-form` replaces the line-by-line output with one line per matched form or rule - hit count, line numbers, and the suggested replacement - the shape a bulk fix pass needs.

Rerun without the flag for per-line detail.

It targets Polish deliverable documents - the skill's own rule files contain the forbidden forms by definition and will report them.

`lint-english.py` lints an English document against the rule tables declared in `languages/en.md` - the "Instead of / Use" vocabulary table and the Dialect Consistency variant-pair table - plus built-in checks for common misspellings, doubled words, `then` / `than` misuse, and `its'` errors.

Heuristic checks report warnings instead of errors:
a/an agreement (with acronym and vowel-sound exceptions), spaced hyphens joining clauses, and dialect-minority spellings measured against the document's dominant variant - the document's own convention wins, so dialect findings never name a fixed dialect as mandatory.

A vocabulary form qualified in its table entry - `leverage (as a verb)` - bounds the ban to the named sense and reports warnings, and a "verb + article + noun" form demotes to a warning when the noun modifies a following word ("performs an update check").

Fully uppercase tokens are treated as constants, quoted verbatim spans are exempt, and inline code spans stand in as placeholders so adjacent prose words do not collapse into phantom findings - errors exit `1`, warnings stay advisory.

`--group-by-form` groups findings per matched form like `lint-polish.py`, and `--rules` overrides rule-table discovery, which defaults to the skill's `languages/en.md`.

`lint-german.py`, `lint-french.py`, and `lint-spanish.py` lint a German, French, or Spanish document against the forbidden-form tables of the matching baseline and glossary - the `Statt` / `Verwende` table in `languages/de.md`, the `Au lieu de` / `Utilisez` table in `languages/fr.md`, or the `En lugar de` / `Utilice` table in `languages/es.md`, plus the Calque Traps table of the matching `translations/` glossary.

Each lint reports the anglicism calques and false-friend translationese those tables ban - `deployen`, `updater`, `deployar` and their kin - with line-level findings where errors exit `1` and warnings never gate.

A banned verb matches its conjugation by stem: German `-en` verbs hit their finite endings and the `ge-` participle (`gemergt`), French `-er` verbs hit present, participle, imperfect, and future forms (`updaterons`, `uploadé`), and Spanish `-ar` verbs hit the present, preterite, participle, and gerund families (`deployamos`, `updateando`).

The German pattern deliberately skips the bare `-e` singular because that shape is indistinguishable from settled loanword nouns such as `das Update`, `der Merge`, or `die Challenge` - the checker trades the first-person singular for precision - while the French pattern keeps every ending and exempts the settled noun through `le merge` allowlist phrases instead.

Banned forms that are legitimate native words in another sense - `fixen` or `Merkmal`, `fixer` or `librairie`, `soportar` or `carpeta` - demote to warnings like the Polish soft stems, so a gate stays usable on prose that uses the legitimate sense.

Fully uppercase tokens are constants and exempt, quoted verbatim spans are exempt, and a parenthesized qualifier on a banned form bounds the ban to the named sense and warns, matching the Polish and English lints.

`--group-by-form`, `--payload-markdown`, and `--rules` behave like the other vocabulary lints, with rule discovery defaulting to the matching baseline and glossary pair.

The lints target deliverable documents in their language - run against foreign-language prose they report the shared stems as noise, the same way `lint-polish.py` reports on an English document.

`lint-prose.py` lints an English document for the advisory style classes no hard rule can own - sentence-length outliers over `--max-words` words (default 30), passive-voice patterns, doubled words, `e.g.` / `i.e.` Latin abbreviations, and weak-verb constructions such as light-verb nominalizations and the `be able to` family.

Every finding prints as a `WARN` line and the run exits `0` whether or not findings exist - the lint mirrors the Vale severity philosophy, where advisory output reviews prose but never blocks a pipeline by itself.

The gating enforcement path stays with `lint-english.py` - `lint-prose.py` duplicates the doubled-word class deliberately, because an advisory pass that never gates still surfaces the defect for documents the rule tables do not cover.

Quoted verbatim spans are exempt, inline code spans stand in as placeholders, and link destinations never count as prose words.

`--group-by-form` and `--payload-markdown` behave like the other lints.

`check-consistency.py` verifies a document's internal references and managed terminology.

A quoted Title-Case name in a reference context - a connector word like `in`, `see`, `per`, `the`, or `of` before the quote, or a noun like `section` after it must resolve against the document's own anchors: every heading, plus `**Term**:` definition rows and bare `**Term**` pseudo-headings.

Quoted literals are not references.

Names inside code spans, paths, and lowercase or single-word quotes without a strong connector stay ignored, and a path-qualified name like `"Appendix - Template Library"` resolves through its final segment.

Unresolved references print `UNRESOLVED` and fail the run.

Similar names that appear to denote one thing print `VARIANT` warnings - advisory only - detected by interior token gaps or a shared prefix and suffix.

Two plain headings are deliberately parallel and never pair, and contiguous prefix or suffix extensions are legitimate scoping, not drift.

`check-links.py` resolves a document's Markdown links - inline `[text](path)` destinations, image destinations, and reference-definition targets.

A relative destination resolves against the document's own directory after percent-decoding, and a miss prints an `ERROR` unresolved-target finding that fails the run.

A fragment into another Markdown document checks against that file's GitHub-style slugs, duplicate `-1` suffixes, `{#id}` anchors, HTML `id` targets, and `#top` - a miss stays a `WARN`, because renderers slug differently.

Root-relative destinations, reference-style usages with no matching definition, and external-link probe failures are advisory warnings as well.

Inline code spans are stripped before parsing, so an example link inside backticks stays data, and in-document `[text](#anchor)` links belong to `check-consistency.py` and skip here.

External `http(s)` destinations are never contacted by default - offline they count as skipped, and the opt-in `--net` flag probes each unique URL once with a HEAD request, retrying a `405` answer as GET, with `--timeout` bounding each request.

Network findings warn and never gate, because hosts, proxies, and rate limits are outside the document.

A directory argument checks every `*.md` below it, skipping `.git`, `work`, and every component named by a repeated `--exclude NAME`, and `--group-by-form` groups findings per link target for bulk repair passes.

`check-titles.py` verifies that a document's `## ID: title` headings match the title their summary-table row declares - the ID anchors the row whichever column holds it, the title comes from the `Title` / `Tytuł` header column or the column after the ID, and the comparison strips links, backticks, and emphasis so a heading that omits the cell's glossary link still matches.

It prints `MISMATCH`, `MISSING-ROW`, and `MISSING-HEADING` findings and exits `1` when any exist - `check-document.py --title-agreement` folds it into the battery.

`safe-replace.py` replaces text with whole-word boundaries by default - `niesie` to `wnosi` never rewrites `odniesienia` into `odwnosinia` - and reports the residue after every run:
words still containing the pattern as a fragment and words containing the replacement inside a longer token.

`--raw` performs a deliberate substring replacement with the same residue report, `--check` is a dry run that exits `1` when the pattern also occurs inside longer words, and the file's encoding and line endings are preserved.

`format-table.py` rebuilds tables with source-width alignment and normalizes every separator-row cell to the correct hyphen count.

A separator cell without hyphens does not declare its column and is repaired, not preserved.

It warns on rows starting with `||` and on columns empty in every non-separator row - `--drop-empty-columns` removes such columns instead of only warning.

`validate-document.py` fails on a table without a separator row, a separator row that is not the second row, a separator cell lacking hyphens, a column empty in every row, a row starting with `||`, and an unescaped literal `|` inside an inline code span - GFM reads that pipe as a cell delimiter, so the cell content uses the escaped `\|` form. The entity form `&#124;` stays available outside code spans, or inside them only when `table_pipe_escape: "entity"` declares a renderer that requires it.

The validators exit `0` when all checks pass and `1` when one or more checks fail.

`validate-document.py` warns on `text` and `txt` fence tags - plain-text blocks default to untagged fences in new content, while an existing document may carry the tag as its own convention.

`validate-document.py` treats CommonMark indented code blocks - four or more leading spaces after a blank line or continuing such a block - as opaque to prose checks, matching the markdown-dialects convention.
Indented list continuations stay checked.
It limits the lone-list-marker check to unordered markers and ordered markers at column 0, so a wrapped numeric tail like `  403.` is not misread.
Semicolons inside table rows do not flag - table cells are not running prose.

`check-document.py` prints at most twelve detail lines per failing check and appends the remaining count when more findings exist, so dense failures surface their full scale.

`validate-document.py` discovers an optional `panther.json` in the document's directory or the nearest ancestor that carries one, and applies it as per-repository parametrization.
The format is draft and uses single-word English keys - `width` supplies a line-width limit when `--width` is not passed, and `findings` lists issue substrings suppressed from the `FAIL` report with a `note:` count.
`lazy_continuation` declares the flush-left dialect from `conventions/markdown-dialects.md` - a column-0 line may continue a list item there, so the `no blank line before list or table` and `no blank line after list or table` findings switch off.
`table_pipe_escape` selects the escape `validate-document.py` recommends and `fix-document.py` writes for a literal pipe inside a table code span: `backslash` is the default and emits `\|`, while `entity` emits `&#124;` for a declared non-GFM renderer.
`sentence_layout` steers `check-document.py --split`:
`paragraphs` or `separated` selects `--paragraphs`, `flow`, `flowing`, or `packed` selects `--flow`, and any other value keeps the sentence-per-line default check.
Unknown keys are ignored, so a draft `panther.json` may carry `status`, `conventions`, or other project metadata without affecting checks.

## Validation Order

Run `detect-scope.py` on the target directory first when the task needs the document scope.

Run checks in this order:

1. Detect encoding before editing an existing file.
2. Snapshot a `.tmp.` baseline for `diff-content.py` when the document is untracked and `git show HEAD` has no version to compare against.
3. Normalize typographic characters with `normalize-chars.py` when the document's convention is ASCII.
4. Check packed sentences with `split-sentences.py --check` when the request covers sentence separation.
5. Check the wrap convention with `reflow-prose.py --wrap --check` for fixed-width documents or `reflow-prose.py --unwrap --check` for logical-line documents, matching the detected convention.
6. Lint output in the document's language - `lint-polish.py` for Polish, `lint-english.py` for English, `lint-german.py` for German, `lint-french.py` for French, or `lint-spanish.py` for Spanish - and apply every content fix it requires - optionally review the `lint-prose.py` advisory output for an English document, whose warnings never gate.
7. Format edited tables with `format-table.py` - the last content-changing pass, so any later text edit requires re-running it and re-validating.
8. Align comments in plain-text blocks with `align-comments.py` when the document contains them.
9. Validate the written document with `validate-document.py`.
10. Check sections against the type file with `check-sections.py` when the document has a known type.
11. Check internal references and terminology with `check-consistency.py` when the document names its own sections by quote or defines managed terms, and resolve the document's Markdown links with `check-links.py` when it links to sibling files.
12. Verify formatting-only passes with `diff-content.py` - add `--normalize-chars` when step 3 ran so the sanctioned character map does not surface as token differences.
13. Run `git diff --check` when inside a repository.
14. Remove every ad-hoc `.tmp.` helper and baseline snapshot - and any `.tmp.` tool copies made under the fallback convention - from the working repository.

`check-document.py` covers steps 4-5, 7-9, and 12 in one call - `--layout` selects the wrap convention, `--polish`, `--english`, `--german`, `--french`, and `--spanish` cover step 6, `--type` covers step 10, `--consistency` covers step 11, and `--baseline` covers step 12.

When the checks name findings, `fix-document.py` applies the mechanical classes - table alignment, missing blank lines, prose semicolons, literal pipes - in one pass and the validation re-runs afterward.

For a translation or revision task, `check-parity.py <source.md> <output.md>` runs as an additional gate after the content-changing passes - `check-document.py --parity
<source.md>` folds it into the battery, `--expect-map` silences declared translation
deltas, and `--title-agreement` adds the summary-table and heading title check for ID-keyed documents.

For skill maintenance, run `validate-skill.py`, `check-references.py`, and `check-contents.py` first.

## Limitations

`format-table.py` and `validate-document.py` split table rows on unescaped `|` characters, matching GFM table parsing.

Escaped `\|` sequences are supported and count as cell content at their source width. An unescaped pipe inside an inline code span still marks a likely intended cell pipe: `validate-document.py` fails it because GFM reads it as a delimiter, `fix-document.py` escapes it, and a standalone `format-table.py` run leaves the table unchanged because the intended structure cannot be trusted.

`fix-document.py` escapes the literal pipe before its table pass - resolve literal pipes in code spans before running `format-table.py` alone, whose `--check` reports the table as skipped while one remains.

`validate-document.py` skips fenced code blocks when checking tables - example tables inside code fences, such as AsciiDoc samples, are payload, not Markdown tables.

`fix-document.py` repairs only the mechanical finding classes - heading, fence, link, and reflow findings are reported as remaining and left for a judgment pass.

Pass `--payload-markdown` to apply a curated subset of checks inside ` ```markdown ` blocks:

trailing whitespace, consecutive blank lines, lone list markers, blockquote row and separator checks, and line width.

`diff-content.py` is a heuristic net, not a proof - its merged-line warnings require manual review, and a clean report still does not replace reading the diff.

`check-parity.py` compares structure only - it cannot judge whether a target paragraph translates its source faithfully, and its `--terms` hints flag missing preferred variants, not wrong ones, so a hint can be a legitimate context form.

`split-sentences.py` detects boundaries heuristically - a capitalized word after a period inside parentheses, such as `(np. Wartość)`, can be split wrongly - review its diff before accepting, and prefer leaving a questionable line packed over splitting it wrong.

`reflow-prose.py --unwrap` joins a wrapped continuation line inside a paragraph, list item, or blockquote back into its logical line only while the accumulated text has no sentence-final punctuation or label colon - separate sentences stay on their own lines.

`reflow-prose.py --wrap` and `--justify` join a block's lines to rewrap them - a hard line break inside a prose block, a trailing double space or a backslash, does not survive the rewrap.

`lint-polish.py` suppresses splice warnings inside conjunction-closed enumerations by design - a genuinely spliced pair of clauses that happens to end with `i`, `oraz`, `lub`, or `albo` can pass silently.

The leading-clause, participle, parenthesized-series, and identifier-token exemptions can likewise hide a real splice - a comma joining two clauses under any of them stays silent.

The all-uppercase calque exemption can hide a real calque inside a deliberately shouted word - uppercase warnings deserve a manual glance when the document uses emphasis capitals.

`lint-english.py` article and spaced-hyphen checks are heuristics by design - acronym pronunciation is decided by a curated letter-by-letter set, and a code span standing in as a placeholder can hide a genuine article error adjacent to it.

Its dialect census measures surface forms only - a variant inside a quoted citation counts toward the minority, so deliberate quotes deserve a manual glance.

The German, French, and Spanish vocabulary lints match conjugation heuristically - compound tenses, subjunctive forms, and spelling-change variants such as the Spanish z-to-c shift stay invisible, and the German bare `-e` singular is deliberately unmatched, so a careful writer's first-person calque can pass silently.

`check-consistency.py` treats a quoted name as a reference only under connector-word context - a section named by bare quote without a connector stays unchecked, and a Title-Case literal under a weak connector can read as an `UNRESOLVED` reference.

Its variant detection stays advisory.

Its fragment sluggers approximate each renderer's rules - a host platform that versions its slug algorithm, a MkDocs configuration with a non-default separator or Unicode slugs enabled, or a scope the auto-detection misreads can warn on fragments the renderer resolves, which is why the pass never gates.

Two names may be deliberately parallel even when one is not a heading, and a drift that never leaves the heading set stays invisible by design.

`lint-prose.py` passive and weak-verb checks are heuristics by design - a predicate adjective such as `is finished` reads as passive, and a light-verb phrase like `have the information` can be the natural construction, so the warnings are review prompts and the lint exits `0` even when they are all genuine.

Its sentence measure splits lines heuristically at terminal punctuation - a sentence the document spreads across a packed abbreviation or a parenthesis can measure short or long, and a table row, heading, or HTML comment line never measures at all.

`check-links.py` parses inline and reference-style links only - bare autolinks in angle brackets and HTML `href` attributes stay unchecked, and a link destination with more than one level of balanced inner parentheses truncates early.

Its fragment resolution approximates the GitHub slugger, so a document published through a MkDocs, GitBook, or GitLab renderer can warn on fragments that renderer resolves.

A root-relative destination is uncheckable without a declared publishing root and always warns, and a probe result under `--net` reflects the moment it ran - a transient host failure or a bot-filtered response is not proof the link is dead.

Console output never fails on a legacy encoding - every script reconfigures `sys.stdout` and `sys.stderr` with `errors="backslashreplace"` under its `__main__` guard, so characters the console cannot encode print as `\uXXXX` escapes instead of raising.

Subprocess text output decodes as UTF-8 with an explicit error handler - `surrogateescape` where byte fidelity matters, `replace` for display payloads.

`format-table.py` may need a repeat run before `--check` reports PASS on a document that mixes several table conventions - one pass can leave residual misalignment, so rerun the formatter once and re-check before reporting conformance.

`validate-document.py` warns on an empty heading - a heading whose next same-or-shallower heading arrives with no content between, or that ends the document with no content under it - except a heading directly under the H1 title, which reads as a subtitle.

`check-consistency.py` resolves `section X.Y` and `chapter N` mentions against numbered headings, and record-identifier citations such as `F-68` against identifiers defined as first table cells - a removed record cited deliberately, for example in a change log, still reports `UNRESOLVED` and is resolved by review, not by the checker.

The validators are mechanical checks, not judgment.

A passing validator does not prove that a document is well written or correct.

Use the prompts in `evals/evals.json` for behavioral regression checks.

## Session Notes - Repair Options

`fix-document.py` reads `panther.json` for repair style: `semicolon_repair` (`aside` default, `period`, `comma`), `list_line_repair` (`join` default - a lone marker-led continuation rejoins its previous line - `blank`, `skip`), and `table_pipe_escape` (`backslash` default, `entity`).
A corpus's declared dialects belong in the same file - `lazy_continuation` stops both the blank-line findings and the repairs a flush-left list style would attract, and `sentence_layout` (`separated` / `paragraphs`, `flowing` / `flow` / `packed`) makes `check-document.py --split` verdicts match the declared sentence layout.
`split-sentences.py` treats an abbreviation as a boundary suppressor only as a whole token - a word merely ending `al`, `ed`, `sec`, or `pp` before `. ` no longer hides a real boundary.
Its loop ends with `reflow-prose.py --wrap`, which abstains on unwrapped documents.
`reflow-prose.py` never emits a paragraph continuation that opens with a list or quote marker.
`safe-replace.py --multiline` lets the pattern span line endings (`\r\n`, `\r`, or `\n`).
`validate-document.py` and `check-document.py` print a pointer to `fix-document.py` when mechanical findings exist.
