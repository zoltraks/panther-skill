# Document Workflow

## Purpose

> **Scope:** The end-to-end workflow for creating and editing documents with this skill

> **Key items:** intake, parameter resolution, detection, rule selection, drafting, validation, delivery

This file defines the required workflow.

Follow it for every document task, whether the result is a new file, an edit to an existing file, a reformatting, or a translation.

## Contents

| Section                    | Line | What it covers                                     |
|----------------------------|------|----------------------------------------------------|
| Intake                     | 32   | Task classification and mode routing               |
| Parameter Resolution       | 69   | Defaults, acceptance gate, and parameter questions |
| Question Surfaces          | 122  | Answer caps, guessed options, Cancel, ordering     |
| Detection                  | 155  | Encoding, dialect, and convention detection        |
| Scope Detection            | 197  | Project-layout signals and scope selection         |
| Rule Selection             | 231  | Layered rule-file loading order                    |
| Section Plan               | 258  | Type-driven structure, selection, and format       |
| Plan Confirmation          | 277  | The pre-execution proceed/adjust/cancel gate       |
| Drafting And Editing       | 299  | Templates, minimal diff, and reformatting tools    |
| Editing Governed Documents | 329  | Governed-set inventory and rename discipline       |
| Validation                 | 351  | Mechanical checks before delivery                  |
| Delivery                   | 379  | Confirmation gates and reporting                   |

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

A request that names a target but leaves the operation vague - "look at this file", "work with this document".

Authorizes analysis and a proposal only: report what the task could be, wait for the named operation, and write nothing.

Read the whole target document when editing, conventions are detected from the document itself.

## Parameter Resolution

When creating a new standalone document, confirm the parameters before writing.

Ask the user whether to accept the defaults or configure the core parameters.

The gate carries `Cancel` like every other surface.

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

The wrap-width question is asked only when the wrapping answer chooses a fixed width.

If the user accepts the defaults or says "bypass", proceed immediately.

If the user chooses to configure, ask only the unresolved parameter questions, each per `## Question Surfaces` below.

Under JSON exchange each unresolved parameter emits with its catalog `id`: `document-type`, `document-language`, `document-scope`, `filename`, `encoding`, `line-endings`, `line-wrapping`, `sentence-spacing`, `wrap-width`, or `delivery`.

README documents resolve their variant through the detected scope's Document Types table - `types/readme-general.md` is the fallback.

When the scope gives no signal and the request does not name a variant, ask the user which README variant applies.

Under JSON exchange this is the `readme-variant` `choice` parameter.

For edits to existing documents, do not ask.

The existing document's conventions and the minimal-diff rule provide the answers.

Questions that still arise during an edit - encoding ambiguity, overwrite confirmation - follow `## Question Surfaces`.

Type-conventional names such as `README.md`, `CHANGELOG.md`, `SPECIFICATION.md`, `CHARTER.md`, or `WBS.md` are allowed even though the default naming rule is lowercase with underscores.

Conventional names in other languages are declared in the matching `languages/` file.

## Question Surfaces

Every question the workflow asks - parameter resolution, confirmations, and procedure gates - presents at most four answers.

A surface exists only for a decision the request leaves open - never ask a question whose answer the request, the target's governing rules, or detection evidence already provides.

A choice question lists up to three candidate options guessed from the file's location, followed by `Cancel` as the last answer.

Rank the guesses by location evidence: the target file's detected value first, then the dominant convention of the target directory, then the scope or language-file default, then the skill default.

Mark the strongest candidate `(recommended)`.

Free-text answers stay available through the host's own input path.

They do not consume an option slot.

The `Cancel` stops the questioning and aborts the operation - write nothing, report the abort briefly, and wait for a new request.

Ask format questions - encoding and line endings - before the document-type question.

The document type is always its own surface, never bundled with a format question.

A confirmation surface offers its genuine choices plus `Cancel` - a yes or no gate lists its two answers and `Cancel`, not three artificial guesses.

A selection surface - a checklist where several options may be chosen - never advances on an empty answer: at least one option must be selected before the questioning moves on, and only `Cancel` closes the surface without a selection.

When the candidate list exceeds the four-answer cap, split it with a group question:
first ask which group the answer belongs to - at most three groups plus `Cancel` - then ask a follow-up listing only that group's options.

The grouped form keeps every surface within the cap instead of handing the host one oversized menu it would split arbitrarily.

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

The scope describes how documents are organized in the project.

Where new documents go, which naming convention applies, and which registration or index files must be updated when a document is added, moved, or removed.

In a multi-project repository, detection runs per directory - the scope of the subproject that contains the target file applies.

Load the matching `scopes/<scope>.md` file when a scope is detected or named.

The `unstructured-layout` scope is the default and needs no signals.

Run `python3 <skill-root>/scripts/detect-scope.py <dir>` on the target when the layout is not obvious from the visible structure - the census reports every scope's signals at once, see `scripts/README.md`.

When the request asks to discover or detect the document layout itself, follow `process/scope-discovery.md` - that procedure produces a full report, not just a scope name.

## Rule Selection

Load rule files in this order:

1. **`languages/<lang>.md`** - mandatory for every document.
   `<lang>` is the ISO 639-1 language code (`en`, `pl`, `de`, `fr`, `es`).
   Load the file matching the document language, never more than one at once.
   Skip its activation-phrase section unless the task is resolving a trigger phrase - authoring never needs it.
2. **`types/<type>.md`** - load when the document matches a known type.
   The type file adds deltas on top of the language file.
3. **`scopes/<scope>.md`** - load when scope detection matches a project layout, or when the request names a scope. The scope file governs placement, filename conventions, and registration side effects, it never replaces the language baseline for prose style, and the document's own conventions still win on edit.
4. **`conventions/file-encoding.md`** - load when the document encoding is not UTF-8, when the request involves encoding or code pages, or when detection reports an unexpected result.
5. **`conventions/markdown-dialects.md`** - load when the document uses a non-default dialect or when the request involves reformatting.
6. **`conventions/prose-layout.md`** - load when the task involves prose formatting or a layout conversion, when a layout parameter was configured on create, or when layout detection is ambiguous.
7. **`conventions/links-and-images.md`** - load when the task authors or substantially revises links, cross-references, or images, or when the request names accessibility or link cleanup.
7. **`conventions/rst-documents.md`** - load when the task touches an `.rst` file or when a scope file delegates to it.
8. **`conventions/asciidoc-documents.md`** - load when the task touches an `.adoc` file or when a scope file delegates to it.
9. **`types/yaml-document.md`** - load when the task touches a `.yaml` or `.yml` file - it resolves as the document type and replaces the language-baseline prose rules with YAML syntax rules.

On a Translate task the selection shifts: `languages/<lang>.md` is the target language, and `process/translate-document.md` defines the procedure.

It loads `translations/<pair>/<pair>-general.md` and the matching industry glossaries on top of the target baseline.

For a simple document, the language file alone may suffice.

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

The plan states the task, the target, the rule files loaded, the detected conventions, the sections to create or insert, and every file the operation writes.

The `plan-confirmation` choice offers `Proceed` (recommended), `Adjust`, and `Cancel`.

The `Adjust` returns to the relevant question or accepts a free-text change to the plan.

The `Cancel` aborts the operation per `## Question Surfaces`.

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

Apply the language file rules to the content you write even inside a dialect document - sentence shape, vocabulary, and terminology still follow the language rules.

On documents spanning several sections, run the language linter on the draft before the closeout battery - `scripts/lint-english.py` catches spaced-hyphen clause joins and stray semicolons early, and fixing them per section beats finding ten at delivery.

For a requested reformatting, prefer the dedicated tools over hand edits:

The `scripts/normalize-chars.py` tool maps typographic characters to ASCII, `scripts/split-sentences.py` separates packed sentences onto individual logical lines, `scripts/reflow-prose.py --wrap --width N` wraps prose and `--unwrap` joins wrapped continuations back into logical lines, `scripts/format-table.py` realigns tables, `scripts/align-comments.py` aligns `#` comments inside plain-text and shell blocks.

Order mutating passes so content-changing fixes come first - character normalization, sentence splits, and language-lint corrections - and `format-table.py` runs last, because any later text edit inside a cell re-breaks the source alignment.

The `scripts/lint-polish.py` tool therefore belongs in the fix phase, not only in the final validation sweep.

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
