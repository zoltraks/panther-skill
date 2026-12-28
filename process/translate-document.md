# Translate Document

## Purpose

> **Scope:** The standalone procedure for rendering a document into another supported language while preserving its structure and adapting its style

> **Key items:** language pair resolution, industry glossary selection, single-pass translation, structure preservation, validation, delivery

Follow this procedure whenever the request asks to translate, render, or produce a document in another language.

## Contents

| Section              | Line | What it covers                                     |
|----------------------|------|----------------------------------------------------|
| When This Applies    | 27   | Task classification and neighbor tasks             |
| Parameter Resolution | 39   | Translate parameters and the acceptance gate       |
| Detection            | 74   | Language, type, industry, and format-contract scan |
| Rule Loading         | 107  | Ordered rule and contract-mapping loading          |
| Translation Pass     | 120  | Terminology lock, chunked rendering, pass rules    |
| Adapted Translation  | 201  | Adapted-fidelity rules and reporting               |
| Validation           | 217  | Parity, mechanical checks, and self-review         |
| Delivery             | 302  | Output conventions and the delivery report         |
| Non-Goals            | 310  | Out-of-scope behaviors                             |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## When This Applies

The translate task activates on requests such as "translate this document", "translate to Polish", "translate this file to English", or their equivalents declared in the matching `languages/` file.

Classify the request as Translate when it asks for the same document in a different language.

A request that scopes the change to a fragment - "translate this section", "translate the table" is an Edit task that applies the translation rules to the edited fragment only.

A request to create a new document directly in a target language is a Create task - the section-selected language baseline covers it, no translation files load.

A request to correct or fix an existing translation is a Revise task - follow `process/translation-revision.md` instead.

## Parameter Resolution

Resolve these parameters before translating:

| Parameter       | Default                                                              |
|-----------------|----------------------------------------------------------------------|
| Source language | Detected from the document, ask when ambiguous                       |
| Target language | Named by the request, ask when absent                                |
| Industry        | Detected from request, type, or terminology - ask when ambiguous     |
| Output location | Inline when requested, otherwise sibling file `<basename>-<code>.md` |
| Fidelity        | faithful - one-to-one structure                                      |
| Encoding        | UTF-8 without BOM                                                    |
| Line endings    | LF                                                                   |

For a complete inline request, use the supplied parameters and applicable defaults.
Ask only about a missing fact that materially changes the translation.
Filename, encoding, and line endings apply to saved deliverables.
For file delivery, confirm parameters per `process/document-workflow.md`.

Under JSON exchange the gate emits as `parameters-acceptance`, and the per-parameter asks emit as `source-language`, `target-language`, `translation-industry`, `translation-fidelity`, `filename`, `encoding`, and `line-endings` per `process/json-exchange.md`.

Fidelity resolves to `adapted` only when the request explicitly asks for an adapted, abridged, loose, or audience-adapted translation.

It is never inferred from the source or the target audience.

An in-place overwrite of the source file happens only when the request explicitly asks for it and the user confirms, per the File Handling Contract.

Under JSON exchange the overwrite confirmation emits as `overwrite-confirmation`.

A language pair without a `translations/<pair>/<pair>-general.md` file is unsupported - report it and ask whether to proceed with the language baselines only or to stop.

Under JSON exchange that question emits as the `unsupported-pair` `choice` parameter.

A source document already in the target language is a no-op - report it and stop.

## Detection

Read the whole source document before writing anything.

Identify the document language and its dialect per `conventions/markdown-dialects.md`.

Identify the document type - the matching `types/` file controls which section names the translation maps through the language file's type table.

Identify the industry in this order:

1. The request names an industry or a glossary file.
2. The document type implies one - PMBOK types map to the `project` glossary, for example `translations/en-pl/en-pl-project.md` on an English to Polish task.
3. Terminology density inside the document.
4. Ask when still ambiguous, otherwise translate with no glossary - under JSON exchange the ask emits as the `translation-industry` `selection` parameter, since several glossaries may apply.

Several glossaries may apply to one document.

On a term conflict between glossaries, precedence runs request-named, then type-matched, then alphabetical - record the conflict in the delivery report.

Identify whether the source document was produced under a governed format - a contract whose producer ships its own target-language rendering rules.

Signals: the request names a contract or mapping file, document metadata names a generator or producing skill such as a `Skill Version` row, a `Generator` field, or frontmatter producer keys, or the document matches a known external format contract.

Resolve the contract mapping in this order:

1. A path or file the request names.
2. A rendering contract available with the source document or in the target's own rules.
3. No mapping resolved - proceed with the generic rule set and record the detected contract as unresolved for the delivery report.

A resolved contract mapping is a terminology source, not a rule file.

It governs how covered elements render and changes nothing else in this procedure.

## Rule Loading

Load the rule files in this order:

1. `languages/<dst>.md` - the target baseline, mandatory for every translation and read section-scoped per `process/document-workflow.md`.
   The source inventory, target type, and output form select the rows.
2. `translations/<pair>/<pair>-general.md` - the direction contract: style adaptation, locale conventions, untranslated set, terminology resolution, output conventions.
3. `translations/<pair>/<pair>-style.md` - the pair's sentence-level adaptation rules, when the pair provides one.
4. The resolved format-contract mapping - the producer's own target-language rendering rules take precedence over every generic source for the elements they cover.
5. `translations/<pair>/<pair>-<category>.md` - every matching industry glossary in the same pair directory. Category slugs are stable across pair directories - `project` means project management in every pair.
6. `types/<type>.md` - when the document matches a known type.
7. `conventions/` files - only when the source dialect requires them.

## Translation Pass

Render the document in a single pass.

One terminology convention applies uniformly to the whole output.

Preserve the structure one-to-one: heading depth, list shape and numbering, table geometry, fenced blocks, links, frontmatter, and comments.

### Terminology Lock

Before rendering the first chunk of a chunked document, fix the recurring vocabulary once:

- Translate every heading text first. Prose cross-references then have a fixed target and section names do not drift between chunks.
- Extract the repeated domain terms the loaded glossaries cover and pick one rendering per term *per sense* - `owner` the person and `owner` the document carrying the governing rules are different entries in the lock - a term rendered two ways across chunk boundaries is a defect the parity check reports.

The locked map may live in a `.tmp.` file inside the working repository's temporary directory, removed at delivery per the File Handling Contract.

The same `.tmp.` expect-map file collects translator-declared renders for placeholder spans inside inline code - a source placeholder like `{NAZWA}` that legitimately renders as `{NAME}` is declared `SRC -> TGT` before the first parity run, so the inline-code delta reports `DECLARED` instead of `DELTA`.

### Block Adjacency

Separate every list, table, and fenced block from the element before it with one blank line.

The target baseline's block rules apply to the rendered file even where the source omits the separation - parity counts elements, not whitespace, so a missing blank line in the source is not structure to preserve.

### Chunked Rendering

A document too long for one render pass is translated in chunks, each covering an assigned source span bounded at heading boundaries.

Render sequentially: for each chunk, read its source span immediately before writing the rendering, so the source text is in context while it is translated - never render a span recalled from earlier context, and re-read the span when in doubt.

After writing each chunk, run the language linter matching the output - `scripts/lint-polish.py` on `pl`, `scripts/lint-english.py` on `en`, `scripts/lint-german.py` on `de`, `scripts/lint-french.py` on `fr`, `scripts/lint-spanish.py` on `es` - resolving every error before rendering the next chunk, whether the chunks land in one growing file or in separate part files awaiting assembly.

A calque habit caught on the first chunk costs one fix, while a fix applied at assembly scale invites destructive bulk edits.

When a lint finding needs a bulk fix, the linter's `--group-by-form` mode summarizes the repeated forms, and the replacement pass follows the Scripted Bulk Edits rule in `principles/authoring-rules.md`.

A scripted rewrite of anchors or link targets operates inside the `[text](#target)` span only, then re-verifies the file it just wrote: every `](#` opener still pairs with a closing `)`, no `]#` sequence outside a link target exists, and every referenced anchor still resolves.
A whole-line rewrite can eat the delimiters - `[id]#anchor)` resolves nothing, and only the post-pass check catches it.

A bulk edit that changes heading text - punctuation normalization, a calque fix - moves the heading's slug, so anchor resolution runs again after every such pass, never only once at the end.

Write the fix script with the file tools, not a shell heredoc - a heredoc can mangle non-ASCII literals and silently corrupt the very forms the script was written to repair.

Persist the terminology lock and the chunk ledger to a `.tmp.` note for a chunked render - a context reset mid-render must not lose the locked vocabulary or which spans already rendered.
A context window nearing exhaustion never truncates or simplifies the translation - the remaining work divides into further phases or tasks, transient state materializes in the working directory as `.tmp.` notes and partial artifacts, and independent phases spawn scout subagents that read their inputs from those files.

When the document embeds ` ``` markdown ` payload blocks, pass ` --payload-markdown` - a payload interior is translated prose and the same rules apply.

Verify the chunk boundaries against the source before concatenation - a dropped or doubled span surfaces in the Validation parity checks, and a heading skipped at a join is checked by name, since a lost register heading leaves links resolving nowhere while every lint stays silent.

Working notes, drafts, meta-commentary, and statements about the producing skill or its rules never enter the output file.

Only translated document content is written.

Translate the document title, every heading, prose, list items, table cell text, link text, and label text.

Never translate code block contents, inline code, file paths, URLs, commands, identifiers, record and requirement IDs, version markers, proper nouns, frontmatter, or the machine markers `TBD` and `NOT SPECIFIED` - the pair file lists the complete untranslated set.

Inside a diagram DSL block such as mermaid, translate the reader-facing display text - quoted node labels, edge labels, `as` aliases, note text, and subgraph titles - while identifiers, keywords, arrow syntax, and machine tokens stay verbatim.
The fence language tag and the block's structure never change.

Apply the pair file's style-adaptation table to every element - heading case, section-name mapping, quote and dash conventions, example headings.

Render every element the resolved contract mapping covers - section names, table headers, status and verdict vocabularies, fixed phrases and legends, glossary conventions, title and filename patterns - exactly as the contract renders them, and elements the contract does not cover follow the normal rule chain.

Section names, field labels, row labels, table headers, and status vocabulary translate by default - source-language retention is the declared exception, never the rule: only surfaces the resolved contract explicitly keeps (register identifiers, governed tokens, acronym and register glossary subsections, code and identifiers) stay untranslated.

A metadata row that describes the document itself - its language, its generation time - describes the rendering, not the source:
the language value records the target language, and a duration or generation figure the translation cannot re-derive is annotated against the source value, never silently copied or silently replaced.

Keep one sentence per logical line in the output, same as the baselines require - the `separated` prose layout from `conventions/prose-layout.md` applies unless the request names another layout.

Apply the untranslated-set rules and the terminology precedence the pair file declares - project-established terms first, then the resolved contract mapping, then glossaries, then the baseline, then a faithful literal render, never an invented equivalent.

Treat ` ```markdown ` payload blocks as embedded documents - translate their interiors.

On `.adoc` and `.rst` documents, translate prose while preserving the marker syntax, after loading the matching `conventions/` file.

Refuse non-Markdown, binary, or non-textual input with a stated reason.

## Adapted Translation

This section applies only when Fidelity resolved to `adapted`.

Explicit request phrases include "adapted translation", "adapt it", "translate loosely", "shorten for a <language> audience", "adapt for a <language> audience", and their localized equivalents declared in the matching `languages/` file.

An adapted translation may drop, merge, or reorder sections, compress prose, and render the title adaptively.

Retained content obeys every rule of this procedure - style adaptation, terminology precedence, and the untranslated set apply unchanged.

Nothing may be invented. Every retained statement must exist in the source document.

The delivery report must list every structural delta - dropped, merged, and reordered sections - so the adaptation is auditable.

A silent compression or reordering is a defect, not an adaptation.

## Validation

For inline output, review structure and meaning against the source and apply the self-review below.
Run file-based checkers on temporary copies when available and warranted by the document's length or complexity. Report checks only when they ran.

For file delivery, follow the full file validation below.

Run `scripts/check-parity.py <source.md> <output.md>` first.

Parity mirroring yields to hard document rules:
when the source itself violates a `validate-document.py` failure (consecutive blank lines, nonstandard EOF, trailing whitespace), render the clean form and record the delta instead of mirroring the violation.

It mechanically verifies the structural parity the faithful contract requires:
heading level sequence, fence count and language tags, table geometry, list counts, HTML comments, inline-code spans, internal `#anchor` resolution, and file-level whitespace and byte conventions.

With `--terms <glossary.md>` it also prints concordance hints - source terms whose preferred target variants never appear - for every glossary loaded in Rule Loading.

Glossary terms also seed the declared-delta map.

A source term's preferred variants are expected renderings, not losses.

A resolved contract mapping's fixed vocabulary goes into a `.tmp.` expect-map file passed with `--expect-map <file>` - declared `source -> target` pairs and `link:` count adjustments report as `DECLARED` notes instead of `DELTA` failures.

Then run the mechanical checks on the written file - `scripts/check-document.py` covers them in one invocation (`--polish` on `pl` output, `--english` on `en`, `--german` on `de`, `--french` on `fr`, `--spanish` on `es`, `--payload-markdown` on embedded payloads, `--parity <source.md>` to fold the parity run in):

- `scripts/format-table.py` - mandatory on output with tables, translated cells change column widths.
- `scripts/validate-document.py` - on the written file, with `--payload-markdown` when the document embeds ` ``` markdown ` blocks.
- `scripts/lint-polish.py` - on `pl` output, with `--payload-markdown` when the document embeds ` ``` markdown ` blocks.
  Every finding is fixed or reported.
- `scripts/lint-english.py` - on `en` output, with `--payload-markdown` when the document embeds ` ``` markdown ` blocks.
  Every finding is fixed or reported.
- `scripts/lint-german.py`, `scripts/lint-french.py`, `scripts/lint-spanish.py` - on `de`, `fr`, `es` output respectively, with `--payload-markdown` when the document embeds ` ``` markdown ` blocks.
  Every finding is fixed or reported.
- `scripts/check-titles.py` - when the document's `ID: title` headings pair with summary-table rows, or via `check-document.py --title-agreement`.

Checkers also report source-inherited findings - H4 headings the source uses, missing blank lines, unpadded tables, or title registers that keep no per-ID headings.

Run the same checker on the source document when in doubt.

A finding identical on both sides is the document's own convention, reported as a declared deviation, never fixed by restructuring.

Self-review against `process/document-checklist.md` plus the translation items:

- Heading capitalization follows the target language.
- Section names map through the language file's type table when the type is known.
- Every element a resolved format contract covers - section names, table headers, status and verdict vocabularies, fixed phrases, glossary conventions - renders per the contract, and contract vocabulary is not left in the source language when the contract maps it.
- Metadata rows describing the document itself record the rendering - the language row names the target language.
- Polish output carries full diacritics in composed form.
- No typographic quotes were introduced where the target baseline requires ASCII.
- The resolved character convention is recorded - explicit request, source convention, or the ASCII default.
- Internal `#anchor` links resolve against the translated headings - `check-parity.py` reports every unresolved one.
- Every `](#` link opener pairs with its closing `)` - a `]#` sequence outside a link target is a malformed link, never a style variant, and any scripted rewrite of anchors was re-verified for both markup and resolution after it ran.
- A bulk edit that changed heading text after anchors were checked re-ran anchor resolution - a punctuation or calque fix moves the slug it normalizes.
- Every source heading inside each chunk's span rendered exactly once, and the heading at each span boundary was verified by name.
- The language lint reported a nonzero forbidden-forms count when `--rules` is required - zero forms loaded means the rules file did not resolve, never a clean file.
- A residual source-language scan ran before delivery: every surface type carries the translation, not just headings and labels - the document title, contents and index link texts, bold pseudo-headings, section-name references inside prose and table cells, and row labels in coverage and inventory tables.
  A transform that handles only enumerated line types leaves each unhandled surface class in the source language.
- Code, identifiers, and the untranslated set are byte-identical to the source.
- Heading counts per depth match the source - a chunked render loses sections silently.
- Each chunk of a chunked render passed the language lint at write time, not only after assembly.
- The fence count and language-tag distribution match the source.
- Every backticked span in the source appears unchanged in the output - the `check-parity.py` inline-code diff lists each missing technical span - and a label fixed as contract vocabulary is identical in every occurrence.
- One English term renders one Polish term consistently, except declared context forms - the terminology lock fixes renderings before the first chunk and the `--terms` concordance hints surface terms the locked rendering missed.
- No agent working notes, draft markers, meta-commentary, or statements about the producing skill or its rules appear anywhere in the output file.
- No form forbidden by a Calque Traps table or the language file's vocabulary table appears in the output.
- No independent clauses are joined by a bare comma, and no file, section, or branch is personified as an actor.
- Completed verdicts and report-register verbs follow the pair's `<pair>-style.md` rules when the pair provides one. A finished evaluation renders per its aspect rule, and conformance claims follow its verb-choice mapping.
- Normative strength survives - `must` renders `musi` / `należy`, `must not` renders `nie wolno`, `should` renders `powinien`, `may` renders `może`.
- Conditions and exceptions map one-to-one - `only`, `unless`, `when`, `if`, `otherwise` - `chyba że` never stands in for `jeśli`.
- Enumeration logic matches the source. A positive `or` list renders `lub` and `ani` appears only under a source negation, no quantifier, negation, condition, or exception is added or dropped, and a named entity keeps its kind (`file` renders `plik`, never `katalog`).
- For every sentence carrying an obligation, prohibition, condition, or enumeration, compare the meaning representation against the source - actor, action, object, modality, negation, ordering, and quantity all match.
- Metaphors and personifications render their Polish function, and named technical patterns keep the canonical name with a gloss - `God Class`, never `klasa boska`.
- Source ambiguities and contradictions are reported in the delivery report, never silently resolved in the rendering.
- Instructions use one imperative register throughout. Descriptions use the indicative.
- Gender, number, and case agree after every terminology substitution.
- Second-person pronouns stay lowercase - `cię`, `tobie`, `twój`.
- A localized marker stays coherent with the example commands that reference it.
- Reader-facing text inside examples - comments, prompts, `question` / `description` values is translated while code, keys, and technical values stay verbatim.
- The Polish output was proofread once without the source - every sentence reads naturally on its own.
- Abbreviations are expanded at first use and a verbatim foreign-language quote carries a Polish gloss beside it.
- Embedded example payloads follow the declared payload rule consistently.
- An adapted output reports every structural delta in the delivery report.

The `scripts/diff-content.py` tool does not apply - the token stream changes by design across languages, state the skip in the report.

## Delivery

Return the translation inline when requested. For file delivery, write to the resolved location using UTF-8 without BOM and LF line endings.

Report inline: the source and target language, the resolved format-contract mapping or a detected contract left unresolved, the glossaries applied, notable term choices and conflict resolutions, any literal renders, every source ambiguity or contradiction left as-is, and every check run or skipped.

Remove every ad-hoc `.tmp.` helper and any `.tmp.` tool copies from the working repository.

## Non-Goals

A faithful translation does not review, improve, restructure, or summarize the content - restructuring happens only under the declared adapted mode.

It does not produce bilingual documents unless the request asks for them.

It does not convert locale data formats - dates, decimals, and machine values stay verbatim.
