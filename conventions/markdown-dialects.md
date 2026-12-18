# Markdown Dialects

## Purpose

> **Scope:** Catalog of Markdown dialects observed in real documents, detection signals, and the preserve-on-edit rule

> **Key items:** ATX, setext headings, numbered chapters, pandoc artifacts, per-document conventions

Documents in the wild do not all look the same.

This file catalogs the dialects the skill recognizes, and defines how to handle them.

The core rule: the document's own dialect wins over the default style.

Detect it, preserve it, normalize only on explicit request.

## Contents

| Section                       | Line | What it covers                           |
|-------------------------------|------|------------------------------------------|
| Standard ATX                  | 37   | The default dialect                      |
| Setext Headings               | 48   | Underlined headings                      |
| Closed ATX                    | 68   | Trailing heading markers                 |
| Numbered Chapters             | 80   | Chapter-numbered documents               |
| Pandoc And Export Artifacts   | 114  | Converter-produced shapes                |
| YAML Frontmatter              | 138  | Metadata blocks                          |
| Mixed And Unknown Dialects    | 162  | Conflicting signals                      |
| Embedded Payload Documents    | 170  | `markdown` fenced payloads               |
| Wrapping Conventions          | 195  | The wrap axis                            |
| Element-Level Conventions     | 211  | Per-element conventions and spacing axis |
| Flush-Left Lazy Continuations | 231  | Column-0 list continuations              |
| Blockquote Blocks             | 251  | Separate quote paragraphs                |
| Detection Procedure           | 267  | Dialect census steps                     |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## Standard ATX

The default dialect for new documents.

- ATX headings (`#`, `##`, `###`), never deeper than H3.
- Hyphen (`-`) bullets.
- Pipe tables aligned by source width.
- Fenced code blocks with language tags for code in a programming, markup, or data language, untagged for plain text.

This is the dialect the `languages/` files define.

## Setext Headings

Some documents underline headings instead of using `#` markers:

```markdown
Title
=====

Section
-------
```

Signals: lines of `=` or `-` directly below a text line.

Seen in older prose documents and documents produced by converters.

Rule: when editing a setext document, keep using setext for existing headings.

For added headings, match the document's dominant style.

## Closed ATX

A variant of ATX with trailing markers:

```markdown
### Gitara elektryczna ###
```

Signals: `###` at both ends of the heading line.

Rule: keep the closing markers when editing such a document, match the style for added headings.

## Numbered Chapters

Formal documents may number chapters and sections:

```markdown
# 1 Basic Information

## 1.1 Purpose

### Configuration Split
```

Signals: heading text starting with a chapter or section number, one H1 per chapter.

Seen in formal project documents.

The Polish variant of this dialect is described in `languages/pl.md`.

Additional traits that may accompany this dialect:

- H4 headings (`####`) or deeper, used sparingly for enumeration detail.
  Preserve them when established, even though the standard dialect stops at H3.
- Double-backtick inline code for filenames and identifiers: `` ``config.yaml`` ``.
- Bold pseudo-headings such as `**Note**`, `**Important**`, or `**Description:**` standing in for headings.
- Spaced table separator cells (`| ------ |`) instead of compact ones (`|------|`).

Rule: keep the numbering scheme, renumber continuously after adding, removing, or moving a section.

Subsection numbers reflect the parent (`3.1.` inside `3.`).

Preserve the additional traits above when editing.

Apply them to new content when the document uses them consistently.

## Pandoc And Export Artifacts

Documents produced by converters or exports may carry:

- HTML blocks such as `<div style="page-break-after: always;"></div>`
- `*` or `+` bullet markers
- Tables without a closing pipe
- Trailing whitespace at line ends
- Long lines without sentence-per-line layout

Seen in documents produced by converters or written outside the skill's conventions.

Rule: these artifacts are part of the document's conventions.

Do not clean them up during an unrelated edit.

The minimal-diff rule applies.

Normalize them only when the request is about reformatting or cleanup.

Unlike the artifacts above, a row starting with `||`, a column empty in every row, or a separator cell without hyphens is a structural defect, not a dialect convention - the column it leaves behind is spurious, and `format-table.py --drop-empty-columns` repairs it.

A paragraph line ending in a padded `|` carries the same verdict - it is table-row residue left by a table-to-prose conversion, and the pipe and its padding go.

## YAML Frontmatter

Many documents open with a metadata block between fence lines:

```yaml
---
title: Installation Guide
sidebar_position: 3
---
```

Signals: the file opens with a `---` line, followed by `key: value` lines, and closed by a second `---` line.

Seen in MkDocs, Docusaurus, VitePress, and GitBook sites, and in blog engines.

Rule: the frontmatter belongs to the document's conventions.

- Preserve every existing key on edit, keep the original key order.
- Never remove or rename a key silently, report a key that seems wrong instead of fixing it.
- Add or change a key only when the task requires it, for example `sidebar_position` when reordering pages.
- The block is metadata, not prose. The sentence-per-paragraph and wrapping rules do not apply inside it.
- Keep values in their existing scalar style, quoted or bare.
- Common keys: `title`, `description`, `slug`, `sidebar_position`, `sidebar_label`, `layout`, `nav_order`, `order`, `weight`, `draft`.

## Mixed And Unknown Dialects

A document may mix dialects, for example ATX headings with a numbered chapter scheme.

When signals conflict, the dominant pattern wins.

When no pattern is clear, apply the standard ATX dialect to new content and leave existing content untouched.

## Embedded Payload Documents

Some documents carry complete documents inside ` ``` markdown ` fenced blocks - embedded templates, examples, and prompt payloads that readers copy into other files.

The host document and its payloads can legitimately follow different conventions, treat each payload as its own dialect region.

Recognize a payload by context: the fence language is `markdown`, the content forms a complete document (own headings, lists, tables, sometimes indented code blocks such as directory trees), and surrounding prose says the content is copied elsewhere or defines a target file.

Inside a payload:

- The payload's own established style is authoritative, not the host document's and not this skill's defaults.
- Content is opaque unless the user asks for changes inside payloads. In particular, reformat tables inside payloads only on explicit request - `scripts/format-table.py --payload-markdown` exists for that case.
- Wrap payload prose only when the host convention requires it or the user asks, via `scripts/reflow-prose.py --wrap --payload-markdown`.
- Payload content can carry real formatting defects (trailing whitespace, lone list markers, merged indented lines). Surface them with `scripts/validate-document.py --payload-markdown`.
- Other fence languages (` ``` bash `, ` ```python `, ` ``` text `, bare ` ``` `) and indented code blocks are always opaque.
  They may contain table-like `|` text or prose-like lines that must never be reformatted.

The same opacity covers example exhibits - a fenced or indented block shown as the wrong way to write something breaks the host's rules on purpose and stays as written.

Reformat the interior of an example or payload block only on explicit request or a force surface - `--payload-markdown` for payload fences, an opt-in marker such as `<!-- align-comments: off -->`, or a request that names the block itself.

When a document embeds another fenced block inside a payload, the inner fence must use a longer marker than the outer one (four backticks inside a three-backtick fence).

Nested fences never nest at the same marker length.

## Wrapping Conventions

The wrap axis of the prose layout decides whether a sentence may break across lines.

Fixed-width wrapping breaks prose at a character limit such as 80, 100, or 120, indenting continuation lines inside list items and repeating the marker inside blockquotes, while unwrapped layout keeps every sentence on one logical line of any length.

Signals: in a wrapped document most prose lines cluster below one width and continuation lines are common, in an unwrapped document prose lines vary in length and regularly run past the usual limits.

The dominant pattern per element type is the convention - paragraphs, list items, and blockquotes are evaluated separately.

Rule: detect the wrap convention with the rest of the dialect census, preserve it on edit, and never convert between layouts unless the request covers the conversion.

The full prose-layout model - the named `flowing`, `separated`, `bounded`, and `justified` conventions, their detection signals, and the mixed-document rule - lives in `conventions/prose-layout.md`.

`scripts/reflow-prose.py --wrap` applies a fixed width, `--unwrap` joins wrapped continuations into logical lines, `--justify` produces the justified variant.

## Element-Level Conventions

Conventions may differ between element types within one document.

A document may place every paragraph sentence on its own logical line while its list items pack several sentences into a wrapped block, or the reverse.

Detect the dominant pattern per element type.

Paragraphs, list items, and headings are separate conventions.

Normalize one element type only when the request covers it, and never impose the paragraph convention on list items or vice versa.

Within paragraphs, the spacing axis of the prose layout decides how sentences separate.

`separated` puts every sentence in its own paragraph divided by one empty line - the house convention in `docs/STYLE.md` and the `languages/` baselines.

While `flowing` keeps consecutive sentences inside one shared paragraph block.

`split-sentences.py` defaults to sentence-per-line output, `--paragraphs` produces `separated`, and `--flow` produces `flowing`.

## Flush-Left Lazy Continuations

Some documents let a list item's continuation sit at column 0 with no blank line - a plain-text line directly after `- First item` that reads as that item's tail rather than a new paragraph.

Signals: non-empty flush-left lines directly below a list item or directly above the next item, written deliberately and consistently across the document.

CommonMark renders such a line inside the open item, so the writer sees one continuous list - the blank-line separation the standard dialect requires never existed in the source.

Rule: the dialect is legal - preserve it on edit and never insert blank lines that break items open.

Declare it for the mechanical tools through `panther.json` in the document's directory or an ancestor:

```json
{ "lazy_continuation": true }
```

`validate-document.py` then suppresses its `no blank line before list or table` and `no blank line after list or table` findings for the document, and `fix-document.py` skips the matching blank-line repairs instead of breaking items open.

Blank-line findings around headings and code blocks stay in force - only the list and table class belongs to the dialect.

## Blockquote Blocks

Consecutive `>` lines form one blockquote paragraph - the renderer collapses the line boundaries into spaces.

Separate quote paragraphs are separate blockquote blocks - close the quote, leave one blank line, and open a new `>` block.

A `>`-only separator row inside a quote is the retired form, flagged by `validate-document.py` and replaced by `fix-document.py` with the blank line.

A standalone row inside the quote - a link row, an image row, an address entry, a `**Label:**` field row such as `**Key items:**` - that must render on its own line opens a new blockquote block the same way, and the validator flags it when it directly follows quote content.

A `>`-only row at a quote boundary - one side not a `>` line - stays untouched, since a following lazy-continuation line may still belong to the quote.

Hard breaks made of trailing spaces are not the mechanism - trailing whitespace is a defect class of its own, and invisible separators break silently under cleanup passes.

`fix-document.py` repairs both findings by inserting the blank line that splits the quote.

## Detection Procedure

1. Read the document, or its outline when it is long.
2. Note the heading style, section numbering, list markers, table shape, wrap convention, and embedded HTML.
3. Read repository tool configuration as convention evidence when present: `.editorconfig` for `max_line_length`, `end_of_line`, `charset`, and `insert_final_newline`, `.gitattributes` for `eol` and `text`, `.markdownlint*` for Markdown lint settings, `.prettierrc*` for `proseWrap` and print width, and `.vale.ini` for prose-lint packages, rule levels, and language settings.
4. Treat Prettier's default `proseWrap: "preserve"` as preservation evidence, not as permission to rewrap - only an explicit `always` or `never` setting signals a conversion convention.
5. Classify the dialect or dialects.
6. Record the classification and the configuration evidence in the working notes, and apply them consistently for the rest of the edit.

Tool configuration is evidence only.

Report what it declares, never edit it as part of document detection, and never install or run the external tools.

This procedure paraphrases the EditorConfig 0.17.2 specification, the Prettier options documentation, and Vale's `.vale.ini` reference retrieved on 2026-12-07.
