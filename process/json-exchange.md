# JSON Exchange

## Purpose

> **Scope:** The machine-readable parameter document for Panther pending questions, and how a returned document is consumed.

> **Key items:** when to emit, document shape, parameter catalog, returned document, autonomous surfaces, authority.

## Contents

| Section             | Line |
|---------------------|------|
| When To Emit        | 22   |
| JSON Mode Output    | 27   |
| Emitted Document    | 32   |
| Parameter Catalog   | 106  |
| Returned Document   | 156  |
| Autonomous Surfaces | 193  |
| Authority           | 197  |
| What Does Not Apply | 204  |

## When To Emit

Emit only for `json` mode ("json", "JSON mode", "work in json mode"), `diagnostic` or `debugging` mode (`verbose` plus this document), or an explicit request for the questions, settings, or parameters as JSON. `verbose`, `timing`, `context usage`, and `informational` never trigger it.
Detection and default resolution run first. The document covers only pending surfaces and never creates one. With no pending surface, nothing emits.

## JSON Mode Output

Order: the fenced `json` document (inline unless the request says where), a short text description of the pending decisions, then the questions themselves per `process/decision-modes.md`.
The document never replaces the question flow or changes the decision mode: interactive mode still asks, and a required approval still needs its own answer. No closing element suppresses a pending question.

## Emitted Document

Top level: `description`, `target`, `task`, `date` (`YYYY-MM-DD`), `time` (`hh:mm:ss` plus timezone offset), and `intake`, an array of parameters.
A key without a value is omitted, never emitted empty, `null`, or as a placeholder. The one exception is `answer`.

Parameter keys, in this order, `default` always last:

| Key           | Meaning                                                                                                                                                                                                                |
|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `id`          | Stable kebab-case identifier                                                                                                                                                                                           |
| `question`    | The literal question wording                                                                                                                                                                                           |
| `answer`      | Empty reply slot: `""`, or `[]` for `selection`                                                                                                                                                                        |
| `description` | What the parameter controls and the evidence behind its default                                                                                                                                                        |
| `when`        | Optional condition over earlier parameters (`a is X`, `and`, `or`, parentheses). Unsatisfied: not asked, no default, returned answer ignored                                                                           |
| `type`        | `choice`, `selection`, or `text`                                                                                                                                                                                       |
| `menu`        | Letter-keyed options for `choice` and `selection` - sequential `A`, `B`, `C` by default, surface-owned meaningful letters allowed - recommended one marked `(recommended)`, every candidate listed; omitted for `text` |
| `open`        | Whether free text is accepted beyond the menu                                                                                                                                                                          |
| `default`     | Letter or text applied when the answer is empty (array of pre-checked letters for `selection`), never the cancel entry                                                                                                 |

The question limits in `process/decision-modes.md` (candidate limit, paging, `Proceed`) govern prompts - the document always carries the full menu.

The cancel entry is labeled `Cancel - abort the operation` unless the surface owns another cancel-class label. A decisive gate - approval, permission, or operation-shaping choice - ends its menu with a cancel-class entry (`Cancel - abort the operation` or a surface-owned label), and a parameter-collection question whose empty answer applies meaningful defaults may omit it.
Bypass options of a parameter gate, such as accepting every remaining default, are not `menu` entries - `default` and "use defaults" cover them.
The `task` is omitted when none is classified yet, and an unavailable `time` drops out.

Where the host can execute scripts, validate the document with `python3 scripts/validate-intake.py` before presenting it, and correct and re-validate a failing document rather than presenting it as-is.

```json
{
    "description": "Intake parameters for <target>",
    "target": "<document-or-directory>",
    "task": "create",
    "date": "2026-09-30",
    "time": "13:45:21 GMT+2",
    "intake": [
        {
            "id": "parameters-acceptance",
            "question": "Should the document use the default parameters or should they be configured?",
            "answer": "",
            "description": "Controls whether the resolved defaults apply as-is - each pending parameter carries its resolved default.",
            "type": "choice",
            "menu": {
                "A": "Accept defaults (recommended)",
                "B": "Configure the core parameters",
                "C": "Cancel - abort the operation"
            },
            "default": "A"
        },
        {
            "id": "readme-variant",
            "question": "Which README variant applies to this repository?",
            "answer": "",
            "description": "Selects the README type file - the detected scope gave no signal for a more specific variant.",
            "type": "choice",
            "menu": {
                "A": "readme-general (recommended)",
                "B": "readme-application",
                "C": "readme-cli",
                "D": "Cancel - abort the operation"
            },
            "default": "A"
        },
        {
            "id": "filename",
            "question": "What filename should the document use?",
            "answer": "",
            "description": "Free input - the suggested default follows the language file naming rules.",
            "type": "text",
            "default": "project_specification.md"
        }
    ]
}
```

## Parameter Catalog

Every pending question surface emits with a stable kebab-case `id`:

| Parameter                     | Type        | Surface                                                                         |
|-------------------------------|-------------|---------------------------------------------------------------------------------|
| `parameters-acceptance`       | `choice`    | Accept defaults or configure in Parameter Resolution, document or translate     |
| `document-type`               | `choice`    | Ambiguous type inference - the menu lists the candidate types                   |
| `document-language`           | `choice`    | Language resolution when unclear - `en`, `pl`, `de`, `fr`, or `es`              |
| `document-scope`              | `choice`    | Emitted only when scope detection leaves a genuine choice                       |
| `filename`                    | `text`      | Naming or output-path question - free input                                     |
| `encoding`                    | `choice`    | Encoding confirmation or ambiguity per `conventions/file-encoding.md`           |
| `line-endings`                | `choice`    | LF, CRLF, or preserve the detected style                                        |
| `line-wrapping`               | `choice`    | Unwrapped logical lines or a fixed width per `conventions/prose-layout.md`      |
| `sentence-spacing`            | `choice`    | Packed sentences or a blank line between them                                   |
| `wrap-width`                  | `choice`    | Fixed-width limit - 60, 80, or 100 - only when wrapping was selected            |
| `delivery`                    | `choice`    | Inline vs file for reports, descriptions, and translation output                |
| `readme-variant`              | `choice`    | README variant selection per `process/document-workflow.md`                     |
| `section-plan`                | `choice`    | Accept the recommended structure, select sections, or describe a format         |
| `section-selection`           | `selection` | Recommended and optional sections to include, recommended pre-checked           |
| `section-format`              | `text`      | Free-form structure description such as "plain without sections"                |
| `section-add`                 | `selection` | Missing required or recommended sections to insert on a structure edit          |
| `plan-confirmation`           | `choice`    | Proceed, adjust, or cancel the described plan before executing                  |
| `source-language`             | `choice`    | Translate - ambiguous source language                                           |
| `target-language`             | `choice`    | Translate - absent target language                                              |
| `translation-industry`        | `selection` | Glossary selection when ambiguous - several glossaries may apply                |
| `translation-fidelity`        | `choice`    | Faithful or adapted - emitted only when the request suggests adaptation         |
| `unsupported-pair`            | `choice`    | Proceed with language baselines only or stop                                    |
| `derived-role`                | `choice`    | Derive - summary or supplement when the request leaves the role open            |
| `summary-tiers`               | `selection` | Derive - compression tiers per `process/derived-documents.md`                   |
| `overwrite-confirmation`      | `choice`    | Whole-file overwrite and in-place translation overwrite                         |
| `fix-plan-approval`           | `choice`    | Approve the audit fix plan - approval converts it to a Correct task             |
| `fidelity-proposals`          | `choice`    | Approve proposed fidelity adjustments - approval converts to a Revise task      |
| `maintenance-action`          | `choice`    | The maintenance menu - document work, adjust the skill, or session review       |
| `session-review-approval`     | `choice`    | Approve the session-review findings report before applying changes              |
| `knowledge-transfer-approval` | `choice`    | Approve the knowledge-transfer adoption plan before applying changes            |
| `mode-selection`              | `choice`    | Mode ambiguity no rule resolves, a named target without an operation is standby |
| `skill-selection`             | `choice`    | Ambiguous generic activation phrase - which skill the request means             |
| `source-resolution`           | `text`      | Translation audit with an unresolvable source - free input                      |

Thin-input clarifications emit as `text` or `choice` parameters as they arise - `text` when free input is appropriate.
The convention confirmations in `principles/authoring-rules.md`, such as the ` -- ` form, and the typography questions in `languages/` files emit through this catch-all.
Maintenance mode schedules only `maintenance-action`, `session-review-approval`, and `knowledge-transfer-approval`, plus genuine ambiguities such as `mode-selection` - `docs/MAINTENANCE.md` and `docs/STYLE.md` already fix its other answers.

Order in `intake`, matching `process/document-workflow.md`:

- `encoding` and `line-endings` come before `document-type`, with the prose-layout parameters in the same format group.
- `line-wrapping` and `sentence-spacing` always emit when unresolved, and `wrap-width` follows `line-wrapping` directly, only when the wrapping answer chooses a fixed width.
- `document-type` comes before `section-plan`, `section-selection` or `section-format` follow its answer, and `plan-confirmation` is always last.

## Returned Document

Accept either the emitted document with `answer` filled, or a `response` key holding an array of `{id, answer}` entries or an object keyed by `id`, standalone or inside a natural-language reply. Surrounding prose is context, not an answer.
A `choice` answer is a menu letter, `selection` an array of letters, `text` literal text.
An empty or missing answer, or "use defaults", applies routine defaults. A required approval stays pending until explicitly answered or resolved by a governing autonomous procedure.
Unknown ids and answers to unsatisfied `when` parameters are ignored. An empty `selection` never advances the surface, and one mixing a no-answer entry with content entries is re-asked.
A document resolving every pending surface is applied without re-asking.
"bypass" reads as "use defaults". A returned `cancel` - the cancel letter, or the literal string on any parameter - stops the questioning with no write.

The reply in array form, then the condensed form:

```json
{
    "response": [
        {
            "id": "parameters-acceptance",
            "answer": "A"
        },
        {
            "id": "readme-variant",
            "answer": "B"
        }
    ]
}
```

The same answers in the condensed form:

```json
{
    "response": {
        "parameters-acceptance": "A",
        "readme-variant": "B"
    }
}
```

## Autonomous Surfaces

In an autonomous run the document carries each resolved value in `answer`, and the reply reports the resolution like an answered question. `verbose` adds the full menu and rationale.

## Authority

The document is the run's single intake surface: a parameter shown in it is not asked again in prose, and a parameter not yet pending does not appear.
Answers override defaults but never the governing rule files. Answering in prose instead is always valid.
The JSON format changes presentation, not authority: every gate still follows `process/document-workflow.md` and the matching procedure file.
An orchestrating agent may emit and consume these documents without human interaction, and every automated decision is still recorded as answered through the exchange.

## What Does Not Apply

- No document without a pending surface.
- The operation catalog answers inline and never emits JSON.
