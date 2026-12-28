# Document Workflow

## Purpose

> **Scope:** The end-to-end workflow for creating and editing documents with this skill

> **Key items:** intake, parameter resolution, detection, rule selection, drafting, validation, delivery

Follow this required workflow for every document task: a new file, an edit, a reformatting, or a translation.

## Contents

| Section                    | Line | What it covers                                     |
|----------------------------|------|----------------------------------------------------|
| Intake                     | 30   | Task classification and mode routing               |
| Parameter Resolution       | 65   | Defaults, acceptance gate, and parameter questions |
| Question Surfaces          | 122  | Answer caps, guessed options, Cancel, ordering     |
| Detection                  | 151  | Encoding, dialect, and convention detection        |
| Scope Detection            | 193  | Project-layout signals and scope selection         |
| Rule Selection             | 225  | Layered rule-file and baseline-section loading     |
| Section Plan               | 302  | Type-driven structure, selection, and format       |
| Plan Confirmation          | 321  | The pre-execution proceed/adjust/cancel gate       |
| Drafting And Editing       | 345  | Templates, minimal diff, and reformatting tools    |
| Editing Governed Documents | 379  | Governed-set inventory and rename discipline       |
| Validation                 | 401  | Mechanical checks before delivery                  |
| Delivery                   | 429  | Confirmation gates and reporting                   |

A create task skips `Detection`, `Editing Governed Documents`, and the reformat tool sequence inside `Drafting And Editing` - they serve existing files only.

## Intake

A request whose target is the Panther repository itself is a maintenance task - follow `process/skill-maintenance.md` instead of this workflow.

A request that activates the skill without naming a task - "use skill", "run panther" - takes enable mode: follow `process/skill-activation.md` instead of this workflow.

Classify the request into one primary task:

| Task      | Trigger example                                         | Rule source                    |
|-----------|---------------------------------------------------------|--------------------------------|
| Create    | "write a spec", "create a README", "draft a note"       | language file + type file      |
| Edit      | "add a section", "update the glossary"                  | document's own conventions win |
| Reformat  | "fix this table", "unwrap the document"                 | language file + convention set |
| Translate | "translate this doc to Polish"                          | translate procedure            |
| Revise    | "fix this translation", "apply the review"              | translation revision procedure |
| Discover  | "discover layout", "detect document layout"             | scope discovery procedure      |
| Audit     | "audit this document", "check document formatting"      | document audit procedure       |
| Describe  | "describe this", "summarize the session"                | describe-response procedure    |
| Derive    | "summarize this report to a file", "write a supplement" | derived-documents procedure    |
| Correct   | "correct this document", "proofread this file"          | correct-document procedure     |

A request may combine tasks.

Apply the union of the required rule files.

An approved fix plan from an audit becomes a Correct task - an approved translation audit or a supplied translation review becomes a Revise task.

A describe task produces an inline response, not a document - a request that names a file output or asks for a summary, brief, or supplement document is a Derive task instead.

Identify the target file or the intended output location before writing anything.

A request that names a target but leaves the operation vague - "look at this file", "work with this document" - authorizes analysis and a proposal only: report what the task could be, wait for the named operation, and write nothing.

Read the whole target document when editing, conventions are detected from the document itself.

## Parameter Resolution

When creating a new standalone document, confirm the parameters before writing.

Ask the user whether to accept the defaults or configure the core parameters.

The gate carries a cancel-class entry like every other surface.

When the request asks for parameters in JSON or another machine-readable format, or names `json` or `diagnostic` mode, apply `process/json-exchange.md` to every pending question surface.

A `verbose` mode alone reports the full option lists in prose and never loads `process/json-exchange.md`.

The acceptance question emits as the `parameters-acceptance` `choice` parameter under JSON exchange.

| Parameter         | Default                                                             |
|-------------------|---------------------------------------------------------------------|
| Document type     | Inferred from the request, ask when ambiguous                       |
| Document language | Language of the user's request, English when unclear                |
| Document scope    | Detected from the project layout, unstructured when nothing matches |
| Filename          | Per the language file naming rules, or the scope's convention       |
| Encoding          | UTF-8 without BOM                                                   |
| Line endings      | LF, or the dominant style of the target directory                   |
| Line wrapping     | None - unwrapped logical lines                                      |
| Sentence spacing  | Separated - one blank line between sentences                        |
| Wrap width        | 100 - asked only when line wrapping is selected                     |
| Delivery          | File in the location named by the request                           |

The three layout parameters together resolve the document's prose layout, one of the conventions defined in `conventions/prose-layout.md` - the defaults produce `separated`.

If the user accepts the defaults or says "bypass", proceed immediately.

If the user chooses to configure, ask only the unresolved parameter questions, each per `## Question Surfaces` below.

Under JSON exchange each unresolved parameter emits with its catalog `id`: `document-type`, `document-language`, `document-scope`, `filename`, `encoding`, `line-endings`, `line-wrapping`, `sentence-spacing`, `wrap-width`, or `delivery`.

README documents resolve their variant through the detected scope's Document Types table - `types/readme-general.md` is the fallback.

Diataxis requests and quadrant evidence resolve directly: `types/tutorial.md` for tutorials, `types/how-to-guide.md` for how-to guides, `types/reference.md` for reference pages, and `types/explanation.md` for explanations.

A target path or requested placement under a `tutorials/`, `how-to/`, `reference/`, or `explanation/` directory is type evidence unless the request or a governing project rule says otherwise.

A guide that deliberately mixes forms stays `technical-document`, while a narrative document outside the four forms stays `article-text`.

When the scope gives no signal and the request does not name a variant, ask the user which README variant applies.

Under JSON exchange this is the `readme-variant` `choice` parameter.

For edits to existing documents, do not ask.

The existing document's conventions and the minimal-diff rule provide the answers.

Questions that still arise during an edit - encoding ambiguity, overwrite confirmation - follow `## Question Surfaces`.

Type-conventional names such as `README.md`, `CHANGELOG.md`, `SPECIFICATION.md`, `CHARTER.md`, or `WBS.md` are allowed even though the default naming rule is lowercase with underscores.

Conventional names in other languages are declared in the matching `languages/` file.

## Question Surfaces

Every question the workflow asks - parameter resolution, confirmations, and procedure gates - follows the Question Delivery rules of `process/decision-modes.md`: the entry limit, the closing cancel-class entry or `Proceed`, paging, and what a cancel-class answer does.

A surface exists only for a decision the request leaves open - never ask a question whose answer the request, the target's governing rules, or detection evidence already provides.

A choice question lists up to three candidate options guessed from the file's location, followed by the cancel-class entry, `Cancel` unless the surface owns another label.

Rank the guesses by location evidence: the target file's detected value first, then the dominant convention of the target directory, then the scope or language-file default, then the skill default.

Mark the strongest candidate `(recommended)`.

Free-text answers stay available through the host's own input path and do not consume an option slot.

On a cancel-class answer, write nothing and report the stop briefly.

Ask format questions - encoding and line endings - before the document-type question.

The document type is always its own surface, never bundled with a format question.

A confirmation surface offers its genuine choices plus the cancel-class entry - a yes or no gate lists its two answers and that entry, not three artificial guesses.

A selection surface - a checklist where several options may be chosen - never advances on an empty answer: at least one option must be selected before the questioning moves on, and only the cancel-class entry closes the surface without a selection.

When candidates fall into natural groups, a group question may serve as the paging:
first ask which group the answer belongs to - at most three groups plus the cancel-class entry - then ask a follow-up listing only that group's options.

These rules apply to every surface the procedures raise: parameter questions on create, the encoding-ambiguity ask on edit, overwrite and fix-plan confirmations, translate and derive gates, the plan-confirmation gate, and mode selection.

## Detection

For every existing file involved in the task, run the detection tool before editing:

```bash
python3 <skill-root>/scripts/detect-encoding.py <file>
```

Run document-production tools in place from the skill root - copy them under `.tmp.`
names only when the skill root cannot be invoked, see `scripts/README.md`.

The report gives the byte order mark, the guessed encoding, the line-ending style, and the trailing-whitespace count.

Then identify the Markdown dialect of the document per `conventions/markdown-dialects.md`.

Dialect signals include heading style, section numbering, list markers, table shape, and embedded HTML artifacts.

Identify embedded payload documents the same way - ` ``` markdown ` fenced blocks that carry complete documents are separate dialect regions with their own conventions.

Example and exhibit blocks follow the same rule - a deliberately incorrect exhibit breaks the host's conventions on purpose and stays opaque unless the request names it.

Before planning changes, gather every convention the document currently follows and record them as the working set for the edit:

- encoding, byte order mark, and line-ending style (from `detect-encoding.py`)
- Markdown dialect, heading style, and section numbering
- prose layout - one of the named conventions (`flowing`, `separated`, `bounded`, `justified`) per `conventions/prose-layout.md`, detected per element type
- quote and apostrophe style, list markers, table alignment
- version markers or contents tables the document maintains
- embedded payload regions and their own interior conventions

Never assume a prose layout - detect it with `scripts/census-document.py` and a read of the document.

A document that mixes layouts is inconsistent: report it, adopt the dominant and most-appropriate convention for the content the task touches, and suggest normalization - normalizing itself requires an explicit request.

The document's own observed conventions are authoritative for edits.

Repository rule documents such as `STYLE.md` or `GUIDELINES.md` declare the convention for new files and break ties when the document is mixed or ambiguous.

When the observed convention conflicts with a declared rule, report the conflict instead of silently normalizing the document.

Converting between prose-layout conventions is itself a convention change - apply it only when the request explicitly covers it, using the tools in the `conventions/prose-layout.md` tooling map.

## Scope Detection

When the task touches a project or repository, detect the document scope before selecting rules:

| Signal                                                                        | Scope                 |
|-------------------------------------------------------------------------------|-----------------------|
| `SKILL.md` at the root with `name` and `description` frontmatter              | `agent-skill`         |
| `conf.py` with `master_doc`, `index.rst` toctree, Sphinx Makefile             | `sphinx-docs`         |
| `mkdocs.yml` with `site_name`, `docs/` with `index.md`                        | `mkdocs-site`         |
| `docusaurus.config.js`, `docs/` or `website/docs/` content tree               | `docusaurus-site`     |
| `.vitepress/` directory with a config file                                    | `vitepress-site`      |
| `.gitbook.yaml` or a `SUMMARY.md` page outline                                | `gitbook-site`        |
| `docs/GUIDELINES.md` plus a `README.md` entry point, software project present | `guided-project`      |
| `docs/GUIDELINES.md` in a documents-only repository                           | `docs-collection`     |
| Several top-level project directories, sparse root documentation              | `multi-project`       |
| The request names a scope                                                     | The named scope       |
| Nothing matches                                                               | `unstructured-layout` |

A site-generator configuration file is a stronger signal than `docs/GUIDELINES.md` - a repository with both `mkdocs.yml` and `docs/GUIDELINES.md` follows the site scope for placement and registration, while the guidelines document still governs the project's own rules.

The scope describes how documents are organized in the project: where new documents go, which naming convention applies, and which registration or index files must be updated when a document is added, moved, or removed.

In a multi-project repository, detection runs per directory - the scope of the subproject that contains the target file applies.

Load the matching `scopes/<scope>.md` file when a scope is detected or named.

The `unstructured-layout` scope is the default and needs no signals.

Run `python3 <skill-root>/scripts/detect-scope.py <dir>` on the target when the layout is not obvious from the visible structure - the census reports every scope's signals at once, see `scripts/README.md`.

When the request asks to discover or detect the document layout itself, follow `process/scope-discovery.md` - that procedure produces a full report, not just a scope name.

## Rule Selection

Load rule files in this order:

1. **`languages/<lang>.md`** - mandatory for every document, section-scoped per `### Language Baseline Section Selection`.
   `<lang>` is the ISO 639-1 language code (`en`, `pl`, `de`, `fr`, `es`).
   Use the baseline matching the document language, never more than one at once.
2. **`types/<type>.md`** - load when the document matches a known type.
   The type file adds deltas on top of the selected baseline sections.
3. **`scopes/<scope>.md`** - load when scope detection matches a project layout, or when the request names a scope. The scope file governs placement, filename conventions, and registration side effects, it never replaces the language baseline for prose style, and the document's own conventions still win on edit.
4. **`conventions/file-encoding.md`** - load when the document encoding is not UTF-8, when the request involves encoding or code pages, or when detection reports an unexpected result.
5. **`conventions/markdown-dialects.md`** - load when the document uses a non-default dialect or when the request involves reformatting.
6. **`conventions/markdown-portability.md`** - load when the task chooses tables, task lists, strikethrough, footnotes, alerts, or emoji shortcodes for a new document, or when renderer portability is part of the request.
7. **`conventions/prose-layout.md`** - load when the task involves prose formatting or a layout conversion, when a layout parameter was configured on create, or when layout detection is ambiguous.
8. **`conventions/links-and-images.md`** - load when the task authors or substantially revises links, cross-references, or images, or when the request names accessibility or link cleanup.
9. **`conventions/rst-documents.md`** - load when the task touches an `.rst` file or when a scope file delegates to it.
10. **`conventions/asciidoc-documents.md`** - load when the task touches an `.adoc` file or when a scope file delegates to it.
11. **`types/yaml-document.md`** - load when the task touches a `.yaml` or `.yml` file - it resolves as the document type and replaces the language-baseline prose rules with YAML syntax rules.

### Language Baseline Section Selection

The mandatory baseline read is section-scoped, never a whole-file load.

A task that audits or maintains the baseline itself is the only whole-file exception.

Open `languages/<lang>.md` at its contents map as soon as the language resolves, and read only that map first.

Individual section reads may wait until type, scope, detection, and section-plan evidence identifies the surfaces.

For each selected row, read its H2 section plus its nested subsections, stopping at the next H2.

Use the line number as a navigation hint and verify the heading before reading.

The surface names below are semantic, not literal localized headings - match them to the contents row whose coverage describes the same surface.

- **Sentence shape** - load the paragraphs-and-sentences row when the task writes prose or changes, translates, corrects, or audits sentence structure.
- **Prose layout** - load the line-wrapping row when the task writes prose or touches wrapping and layout.
- **Spacing** - load the blank-lines-and-spacing row when the task writes, edits, or audits Markdown block separation.
- **Inline presentation** - load the inline-formatting row when the task writes, edits, translates, corrects, or audits quotes, apostrophes, emphasis, identifiers, or definition patterns.
- **Clause punctuation** - load the punctuation rows covering clause joining, spaced hyphens, or semicolons when the task writes, edits, translates, corrects, or audits clause punctuation or sentence joins.
- **Vocabulary** - load the vocabulary row when the task authors new wording, translates, corrects language, or audits language usage.
- **Document frame** - load the rows covering document structure, headings, and section numbering when the task creates a document or touches headings, section order, or numbering.
  Add the table-of-contents row when the task touches a contents section or when document length and type call for one.
- **Element markup** - load the row covering lists, code blocks, or tables when the task writes, edits, translates, corrects, or audits that element.
  Add blank lines and spacing when spacing was not otherwise selected.
- **Type section names** - load the per-type section-name table when the task creates, renames, translates, inserts, or audits section headings for a known document type and the target language map carries one.
- **Spelling dialect** - load the dialect-consistency row when English prose is translated or when an English edit, correction, or audit touches spelling consistency.
- **Document dialect features** - load the dialect, typography, or document-features row when the target or source uses numbered chapters, pseudo-headings, or metadata-table conventions.
- **Special characters** - load the special-characters row when the task writes, edits, translates, corrects, or audits diagrams, emoji, arrows, Unicode punctuation, or character normalization.
- **Recommendations** - load the actionable-recommendations row when an English document authors or reviews recommendations, proposals, findings, or corrective actions.
- **Inclusive language** - load the inclusive-language row only when the request, document, or project explicitly enables that convention.
- **File naming** - load the file-names row when the task creates, moves, renames, or chooses the name of a file.
- **File maintenance** - load the file-maintenance row when the task or detection raises encoding, line-ending, numbering-preservation, or edit-scope questions.
- **Examples** - load the example row when the task authors examples or when a selected rule needs the baseline's correct/incorrect example pair.
- **Validation extras** - load the pre-delivery control row where the map carries one when final validation of output in that language begins.
- **Skill phrases** - load the activation-phrases row only when resolving a trigger phrase, and the update-question row only when rendering or editing the update prompt.

Evidence comes from the request, the detected target conventions, the source document inventory on translation work, and the confirmed section plan.

An element counts only when it is present or planned in the surface the task touches.

Presence elsewhere in a scoped edit's document does not count by itself.

When drafting reaches a new surface, load its row then rather than preloading unselected rows.

Read overlapping rows once.

When a needed surface has no contents row, read the narrowest matching heading and report the missing map row as a maintenance defect.

On a Translate task the selection shifts: `languages/<lang>.md` is the target language, and `process/translate-document.md` defines the procedure.

It loads `translations/<pair>/<pair>-general.md` and the matching industry glossaries on top of the selected target-baseline sections.

For a simple document, the selected baseline sections alone may suffice.

Language files are self-contained baselines and stay the single source of truth for their language.

## Section Plan

When the document type resolves, the proposed structure derives from the type file's `## Section Names` table - `required` sections are always planned, `recommended` sections are pre-checked, `optional` sections are opt-in, and `unusual` sections are never offered.

The `section-plan` choice asks how to structure the document:
`Accept the recommended structure` (recommended), `Select sections individually`, or `Describe the format in text`.

Selecting sections individually raises `section-selection`, a selection surface listing the recommended and optional sections with the recommended ones pre-checked.

A free-text format answer replaces the table - "plain without sections" produces a document with no fixed sections when the type permits it.

When a selection surface would exceed the four-answer limit, the question degrades to the `section-format` text surface, to grouped choices such as `All recommended` or `Required only`, or to the group-question split in `## Question Surfaces` - the JSON emission keeps the full menu.

On an Edit task the request may cover structure - "add the missing sections", "fix the structure" - then run `scripts/check-sections.py` against the resolved type and raise `section-add`, a selection of the missing `required` and `recommended` sections to insert.

Inserted sections land at their canonical positions per the type's `## Structure` order and carry `NOT SPECIFIED` markers.

No content is invented.

## Plan Confirmation

Before executing the operation, describe the plan and confirm it.

The plan states the task, the target, the rule files loaded, the selected baseline sections, the detected conventions, the sections to create or insert, and every file the operation writes.

A missing or overbroad baseline-section selection is corrected at this gate before execution.

The `plan-confirmation` choice offers `Proceed` (recommended), `Adjust`, and `Cancel`.

The `Adjust` returns to the relevant question or accepts a free-text change to the plan.

The `Cancel` stops the operation per `## Question Surfaces`.

The gate runs on every document task - create, edit, reformat, translate, derive, correct, and section adjustments.

A plan already approved through a governing parent procedure satisfies this gate when it names the same operation, target, rule constraints, and files.

Record that approval as the confirmation evidence instead of asking the same question again.

Any change to the operation, target, files, detected conventions, or document-specific uncertainty reopens the gate.

Maintenance-mode work is exempt - `docs/MAINTENANCE.md` already fixes those answers.

## Drafting And Editing

For a new typed document, start from the matching `templates/<lang>/<type>-template-<lang>.md` skeleton.

A template is a starting point, not a cage - add, remove, or rename sections when the request or the content requires it.

For an edit, work inside the document's existing conventions.

Keep the minimal-diff rule: touch only what the request covers.

A defect found outside the named scope is reported and proposed in the delivery - never folded into the diff.

The detected scope decides the target directory for new documents, overrides the filename convention when it defines one, and lists the registration steps that follow adding, moving, or removing a document.

Apply the selected language-baseline rules to the content you write even inside a dialect document - sentence shape, vocabulary, and terminology still follow the language rules.

On documents spanning several sections, run the language linter on the draft before the closeout battery - `scripts/lint-english.py` catches spaced-hyphen clause joins and stray semicolons early, and fixing them per section beats finding ten at delivery.

For a requested reformatting, prefer the dedicated tools over hand edits:

- `scripts/normalize-chars.py` - maps typographic characters to ASCII.
- `scripts/split-sentences.py` - separates packed sentences onto individual logical lines.
- `scripts/reflow-prose.py --wrap --width N` - wraps prose, `--unwrap` joins wrapped continuations back into logical lines.
- `scripts/format-table.py` - realigns tables.
- `scripts/align-comments.py` - aligns `#` comments inside plain-text and shell blocks.

Order mutating passes so content-changing fixes come first - character normalization, sentence splits, and language-lint corrections - and `format-table.py` runs last, because any later text edit inside a cell re-breaks the source alignment.

The language linters - `scripts/lint-polish.py` and its German, French, and Spanish siblings - therefore belong in the fix phase, not only in the final validation sweep.

Pass `--payload-markdown` to the payload-aware tools only when the request covers embedded payload documents - payload content stays opaque otherwise.

A long document is drafted in parts - delegate named regions to `section-draft` scouts per `process/parallel-execution.md` when the host supports subagents, then merge the drafts in document order and run the mandatory global reconciliation pass.

## Editing Governed Documents

A governed document defines a set other parts of itself enumerate - canonical files, section names, rule owners, or options.

Re-verify the target before planning a multi-part edit when time passed or the file may have changed. Re-read it or check its version marker and `git status`, never rely on an earlier read.

When the change adds, removes, or renames a member of a governed set, first inventory every place the document enumerates that set - tables, bullet lists, decision menus, checklists, procedures, and embedded examples - then update all of them in one pass.

When renaming a section or file the document references by name, search the whole document for the old name before and after the rename and update every reference.

Renumber ordered lists after inserting or removing items.

Apply edits that share anchor context sequentially.

When an edit fails because the anchor text no longer matches, re-read the region and retry with the current text.

Keep embedded ` ```markdown ` templates consistent with the normative text they implement.

A verification search that finds no match confirms absence.

It is not a failure.

## Validation

Before delivering, run the checks from `process/document-checklist.md`:

- The `scripts/check-document.py` tool runs the mechanical battery below in one invocation - `python3 <skill-root>/scripts/check-document.py <file>` with `--layout`, `--polish`, `--type`, and `--baseline` selecting the optional gates - run the individual checks instead when only a subset applies.
- Mechanical self-review of the written content.
- The `scripts/split-sentences.py --check` when the request covered packed sentences.
- The `scripts/format-table.py --check` on the file when it contains tables - its warnings on `||` row starts or fully empty columns are resolved, not ignored.
- The `scripts/align-comments.py --check` when the document contains plain-text blocks with `#` comments.
- The `scripts/reflow-prose.py --wrap --check --width N` when the document follows a width convention, `scripts/reflow-prose.py --unwrap --check` when it keeps logical lines.
- The `scripts/check-sections.py` tool on the file when the document type is known - a bare type slug resolves against `types/` - no missing required sections, warnings reported in delivery.
- The `scripts/validate-document.py` tool on the file, with `--payload-markdown` when the document embeds ` ``` markdown ` payload blocks.
- The `scripts/diff-content.py` tool after any formatting-only pass - the token stream must be identical to the pre-edit baseline, and every merged-line warning must be reviewed.
- A file outside version control has no `git show HEAD` baseline - snapshot it to a `.tmp.`
  copy before the first edit and pass it as `--baseline`.
- When `normalize-chars.py` ran on the file, compare with `--normalize-chars` so the sanctioned character map does not surface as token differences.
- Legitimate sentence joins and deliberate reflows produce expected merged-line warnings.
- Verify the delivered file's encoding and line endings byte-level - a host write tool may emit CRLF on Windows where the contract requires LF - `scripts/detect-encoding.py` reports both.
- The `git diff --check` when working inside a repository.

A failing check must be fixed or explicitly reported to the user with a reason.

When the target existed before the edit, classify each remaining failure as introduced, in-scope pre-existing, or unrelated pre-existing before choosing the response.

Fix introduced failures and pre-existing failures the approved scope covers.

Report unrelated pre-existing failures with their evidence and leave them unchanged rather than normalizing beyond the approved diff.

## Delivery

Never overwrite an existing document without the user's confirmation when the change replaces the whole file.

Under JSON exchange the confirmation emits as the `overwrite-confirmation` `choice` parameter.

In-place edits that follow the request do not need confirmation.

When finished, report the file path, the scope detected, the conventions applied, every registration or index file updated, and any checks that were skipped or failed.

Remove every ad-hoc `.tmp.` helper - and any tool copies made under the fallback convention - from the working repository, including after an aborted run.

## Reformat Tool Sequence

A Reformat task runs the scripted sequence, never a hand pass:
`detect-encoding.py` first, `check-document.py --layout wrap` (or `unwrap`) for the gated check, `fix-document.py` for the mechanical repair classes, then `reflow-prose.py --wrap` and a judgment pass on what remains.

The `--layout` side and the `--wrap` pass follow the detected or declared convention - wrapping an unwrapped document runs only when the request names wrapping or a repository style document declares it, per the wrap-as-feature rule in `conventions/prose-layout.md`.

When the judgment pass joins or rewrites a block, run `reflow-prose.py --wrap` once more before validation, since the tool re-derives the canonical break and a hand-chosen wrap will not match it.

When `fix-document.py` is skipped to preserve a convention it would rewrite, resolve its ordering-sensitive classes by hand first - a literal pipe inside a table code span gets the document's declared pipe escape before any table pass, since a standalone `format-table.py` run leaves that table unchanged. The default escape is the GFM form `\|`. Use `&#124;` only outside code spans or when `panther.json` declares `table_pipe_escape: "entity"` for the target renderer.
