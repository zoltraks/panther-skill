# Authoring Rules

## Purpose

> **Scope:** Non-negotiable rules applied to every document created or edited with this skill

> **Key items:** named-operation authorization, plain-text readability, one-sentence paragraphs, convention preservation, minimal diffs, explicit unknowns

These rules override stylistic preferences and convenience.

Apply them to every section of every document produced by this skill.

If a requested change conflicts with these rules and the user has not explicitly overridden them, keep the rule and flag the conflict.

## Contents

| Section                            | Line |
|------------------------------------|------|
| Named Operations                   | 34   |
| Plain Text First                   | 48   |
| The Document's Own Conventions Win | 68   |
| Minimal Diff                       | 88   |
| Intentional Variance               | 96   |
| Scripted Bulk Edits                | 106  |
| No Production Metadata             | 122  |
| Explicit Unknowns                  | 130  |
| Default Structure                  | 145  |
| Language Authority                 | 157  |
| Characters And Formatting          | 169  |
| Encoding And Bytes                 | 193  |

Read only the sections relevant to the task.

## Named Operations

A file changes only on a request that names the operation and the target - "align the tables in SPEC.md" instructs, "use the skill" does not.

A request that names no operation, or names the work only in general terms - "work with the skill", "improve the docs".

Authorizes analysis and a proposal, never a write.

Analysis is free: read, inspect, and reason about whatever the request plausibly covers, then propose the concrete change and wait for confirmation.

A defect noticed outside the request's scope.

In a file or section the request did not cover is reported and proposed, never fixed silently.

## Plain Text First

Write documents that remain readable in a plain text editor, a terminal viewer, and a diff.

The Markdown source is the primary artifact, the rendered output is secondary.

Use short sentences.

Use one sentence per paragraph for technical descriptions - the `separated` prose layout from `conventions/prose-layout.md`, which is the default for new documents.

Separate every sentence with a blank line.

A standalone information item - a date, a method statement, a scope note - gets its own paragraph, so related items still render on separate lines in formatted output.

Adjacent non-blank lines collapse into a single paragraph under HTML rendering conventions, so a blank line is the only separator that produces separate rendered lines.

Write a labeled information item in the plain form `Label: value.` - the label leads as a plain word, not bold or code formatting, so the sentence opens with a word.

A sentence may contain several related clauses if they express a single thought.

## The Document's Own Conventions Win

When editing an existing document, preserve its conventions.

This covers the Markdown dialect, section numbering, heading style and depth, list style, table layout, prose layout, character encoding, line-ending style, and file naming.

The prose layout - `flowing`, `separated`, `bounded`, or `justified` - comes from the document itself, never from an assumption.

Detect it before reformatting and never convert between layouts unless the request explicitly covers the conversion.

Wrapping is a feature of the document - introduce it only on explicit instruction, a resolved parameter, or a declared style convention, and confirm before changing an unwrapped document's layout.

See `conventions/prose-layout.md` for the convention definitions and detection signals.

Never normalize an existing document silently.

Change an established convention only when the request explicitly covers it, then apply the change consistently across the whole document.

See `conventions/markdown-dialects.md` for the dialect catalog and detection guidance.

## Minimal Diff

Limit changes to the scope resulting from the request.

Do not reformat untouched sections, rename untouched headings, or fix unrelated typos unless the request covers it.

Every unrelated edit makes review harder and hides the real change.

## Intentional Variance

Example and exhibit blocks may break the document's rules on purpose - a fenced example, a ` ``` markdown ` payload, or an exhibit showing the wrong form is a demonstration, not a defect.

Never reformat the interior of such a block - its wrapping, tables, comments, quote style, or dialect - unless the request names the block or a force surface applies.

Force surfaces are explicit: `--payload-markdown` for payload fences, an opt-in marker such as `<!-- align-comments: off -->`, or a request that names the example itself.

An example that fails its own teaching point is a finding to report, never a silent fix.

## Scripted Bulk Edits

Every scripted find/replace on prose uses word-boundary matching - `scripts/safe-replace.py` or an equivalent `(?<!\w)form(?!\w)` pattern - never a bare substring.

A pattern inside a longer word is not the target word:
replacing `niesie` must not rewrite `odniesienia` into `odwnosinia`.

After every bulk replacement, review the residue - every word still containing the pattern and every word containing the replacement inside a longer token is inspected before delivery.

A scripted edit over a file set verifies the whole set afterward - a file believed already conformant is checked, never assumed.

A scripted transform over document text must skip the protected regions - YAML frontmatter, fenced code blocks, HTML comments, and tables - or run through a canonical tool that already respects them, since a flat line scan corrupts structure, not just text.

Extend the canonical formatting tool when it lacks a needed behavior rather than scripting around it.
A fix inside the tool ships to every document the tool serves, while a one-off script duplicates the logic and drifts.

## No Production Metadata

A produced document never states which skill, tool, procedure, or rules rendered it.

Production metadata belongs to the delivery report, not to the document - a sentence, cell, or section attributing the rendering to this skill or its rules is added content the request did not cover.

Such a statement appears only when the request explicitly requires it, or when the document's own subject covers it - a report comparing rendering methods names them as its subject.

## Explicit Unknowns

Never invent content to fill a gap.

Use observed values when stating savings, percentages, measurements, or other impact claims.

When the evidence supports a magnitude but not a number, use a labeled magnitude such as `low`, `medium`, or `high`, or mark the value `TBD` instead of inventing precision.

When required information is missing, mark it explicitly:

- `NOT SPECIFIED` - the request is silent on this point.
- `TBD` - the value is expected but not yet known.

A clearly marked gap is more valuable than a plausible guess.

## Default Structure

New documents follow this layout unless the matching `types/` file or the request says otherwise:

1. An H1 title (`#`), one per document, concise and descriptive.
2. A purpose section stating what the document covers.
3. Main sections at H2 (`##`), subsections at H3 (`###`).

Do not use H4 or deeper headings in new documents.

Do not add a Document Information or Version History section unless the document type calls for it or the request requires it.

## Language Authority

The matching `languages/` file is the authoritative style source for the document's language.

Language files are named by ISO 639-1 code (`languages/en.md`, `languages/pl.md`) and identified by the `code` field in their frontmatter.

Load exactly one language file per document, matching the document language.

The language file governs headings, lists, spacing, inline formatting, tables, file naming, and the language vocabulary rules.

A `types/` file may add or override rules for its document type, it never replaces the language file.

## Characters And Formatting

Use straight ASCII double quotes (`"`) and apostrophes (`'`) in prose, unless the edited document consistently follows another convention.

Do not use the semicolon character in running prose, join related clauses with a comma or split them into sentences.

When an enumeration grows beyond a few items, write it as a list rather than chaining clauses with semicolons or commas.

Do not use emoji unless explicitly requested.

Extended characters beyond ASCII are allowed when they render correctly in plain HTML output and the edited document's own conventions use or permit them - arrow and anchor symbols such as `->`, box-drawing and frame characters, and typographic dashes.

A document that already uses such characters keeps them, they are not normalized to ASCII substitutes.

When a request requires ASCII-only text and the document contains em or en dashes, replace them with ` - `.

Use ` -- ` only when the edited document already uses the double-minus form or when the request explicitly asks for it.

A repository style document that prescribes ` -- ` makes it an eligible option - ask for confirmation before applying it.

Write file names, commands, column names, and values in inline code.

Write term definitions with bold in the form **Term**: definition.

## Encoding And Bytes

Create new files in UTF-8 encoding without a byte order mark.

Preserve the encoding and line-ending style of every existing file you edit.

Never transcode or change line endings silently.

See `conventions/file-encoding.md` for the full encoding rules and `scripts/detect-encoding.py` for detection.
