# Document Audit

## Purpose

> **Scope:** The standalone procedure for auditing a single document against its governing rules

> **Key items:** mechanical checks, structural census, convention evaluation, content review, findings, fix plan, report

An audit answers "how well does this document follow the rules that govern it".

It is analysis only.

It changes nothing in the audited location.

Use it when the request asks to audit, check, review, or assess a document's formatting, structure, conformance, or content quality.

## Contents

| Section               | Line |
|-----------------------|------|
| Target Resolution     | 34   |
| Governing Rules       | 44   |
| Mechanical Checks     | 57   |
| Structural Census     | 92   |
| Convention Evaluation | 112  |
| Content Review        | 130  |
| Findings              | 146  |
| Fix Plan              | 172  |
| Report                | 195  |
| Non-Goals             | 212  |

Read only the sections relevant to the task.

## Target Resolution

The target is the document named by the request.

When the request names none, the target is the file the request centers on.

Markdown documents get the full procedure.

Other formats get a limited census - encoding and characters only - reported with a `Note` finding that coverage was partial.

## Governing Rules

Read the target repository's own rule documents first.

Candidates are `README.md`, `AGENTS.md`, and rule files the repository declares, such as `GUIDELINES.md`, `STYLE.md`, or `TABLE.md` inside a docs tree.

The document's own conventions win over skill defaults.

Where the repository is silent, the `types/` file and the matching `languages/` baseline supply the defaults, with the baseline selected by section per `process/document-workflow.md`.

Directories the repository marks frozen or excluded stay out of scope unless the request names them.
An `archive/` tree is the common case.

## Mechanical Checks

Run the document-production tools in place from the skill root - copy them under `.tmp.`
names only when the skill root cannot be invoked, see `scripts/README.md` and the File Handling Contract in `SKILL.md`.

The `check-document.py` tool runs the standard battery in one invocation - `--layout` promotes the reflow check matching the document's detected wrap convention (`wrap` for fixed-width documents, `unwrap` for logical-line documents):

```bash
python3 <skill-root>/scripts/check-document.py <file> --width <convention> --layout <wrap-or-unwrap>
```

Run the individual tools instead when only a subset applies:

```bash
python3 <skill-root>/scripts/detect-encoding.py <file>
python3 <skill-root>/scripts/validate-document.py <file>
python3 <skill-root>/scripts/reflow-prose.py <file> --wrap --check --width <convention>
python3 <skill-root>/scripts/reflow-prose.py <file> --unwrap --check
python3 <skill-root>/scripts/format-table.py <file> --check
python3 <skill-root>/scripts/lint-english.py <file>
python3 <skill-root>/scripts/check-consistency.py <file>
python3 <skill-root>/scripts/lint-prose.py <file>
python3 <skill-root>/scripts/check-links.py <file>
```

The `check-document.py` tool flags `--english` and `--consistency` cover the lint and reference checks in the standard battery, `lint-english.py` runs only for English documents, and a German, French, or Spanish document substitutes the matching `--german`, `--french`, or `--spanish` lint.

The `lint-prose.py` output is advisory review material, never a gate, and `check-links.py` stays offline unless the audit request covers network validation - `--net` is the opt-in probe.

The width comes from the document's convention, declared by the repository's rules or observed in the document itself - 100 when neither declares one.

Add `--payload-markdown` to `check-document.py` or the individual payload-aware tools when the document carries ` ``` markdown ` payload blocks.

Record every `PASS`, `WARN`, `NOTE`, `SKIP`, and `FAIL` for the report.

## Structural Census

```bash
python3 <skill-root>/scripts/census-document.py <file> --width <convention-or-100>
```

The output lists heading counts and violations, list markers, fenced blocks and payloads, special characters, paragraph shape, tables, task markers, and internal links.

Add `--payload-markdown` when the request covers payload interiors.

When the document's type is known or declared, run the section check on top:

```bash
python3 <skill-root>/scripts/check-sections.py <file> --type <name>
```

It reports missing required and recommended sections, sections unusual for the type, and headings the type does not know - record them as findings and feed the missing set into the fix plan's `section-add` surface when fixes are approved.

A document whose type defines an open section vocabulary - `procedure-manual`, or a vocabulary the repository's own rules declare - treats unknown-heading notes as informational, and the fix plan never forces generic section names onto custom headings.

## Convention Evaluation

Compare the mechanical results and the census against the governing rules.

Classify the document's prose layout per `conventions/prose-layout.md` - the census `prose layout` lines report `separated`, `flowing`, `bounded`, `justified`, or `mixed` per element type.

A `mixed` result or diverging layouts across element types is an inconsistency - report it as a `Minor` or `Note` finding naming the dominant convention, and put normalization into the fix plan only when the request asks for one.

Distinguish a violation from an in-document convention.

A rule broken once is a violation.

A rule broken systematically and consistently - em-dashes everywhere, paired short sentences throughout is a convention the document adopted.

Report conventions as `Minor` or `Note` findings that name the diverging rule.

Never normalize them silently.

## Content Review

Read the document for content quality after the mechanical pass.

Report only observations with line evidence - never taste judgments:

- clarity - vague instructions, undefined terms on first use, ambiguous references
- completeness - sections the document type expects but the document lacks, empty headings, unfilled placeholders
- consistency - contradictory statements, version numbers that disagree between sections, quoted section references that resolve nowhere, and names that drift between variants
- redundancy - the same statement repeated across sections
- structural residue - empty headings, stranded table fragments such as a prose line ending in a bare `|`, and dangling numeric references (`section X.Y`, record identifiers) left behind by a renumbering

The review is best-effort.

Report what surfaces, do not grade every sentence.

## Findings

Structure every finding the same way:

| Column          | Content                                          |
|-----------------|--------------------------------------------------|
| ID              | `FINDING-001`, `FINDING-002`, ...                |
| Severity        | `Critical`, `Major`, `Minor`, or `Note`          |
| Finding         | one sentence naming the problem                  |
| Evidence / Rule | line references plus the rule source that judges |

Number findings `FINDING-001` style by default.

Use the compact `F-01` style when the request or the report context prefers short IDs.

Never mix the two styles in one report.

Severity levels:

- `Critical` - the document is broken or unusable, for example wrong encoding or unreadable content
- `Major` - a clear rule violation, for example a missing H1 or a dead internal link
- `Minor` - a style divergence from a stated or default rule
- `Note` - an observation or usability gap, for example no Contents section in a very long document

Findings the user deliberately accepts - an intentional dialect choice, a rule the document's own convention overrides, a check result that does not apply - are recorded with their acceptance reason so later passes do not re-flag them as new defects.

## Fix Plan

Produce a Fix Plan section only when the request asks for one.

Map every finding to a fix:

| Column       | Content                                      |
|--------------|----------------------------------------------|
| Finding      | the finding ID                               |
| Action       | the concrete edit that resolves it           |
| Scope        | the lines or sections the edit touches       |
| Verification | the tool or check that re-proves conformance |

Order the plan by severity - `Critical` first, `Note` last.

Note explicitly that executing the plan is a Correct task per `process/correct-document.md` the user must approve.

When the request asks to decide findings individually - "go through the findings interactively", "ask me about each one" - group the findings into approval rounds of at most four related findings per question, offer a fix or skip decision on each, and apply only the approved fixes through `process/correct-document.md`.

Under JSON exchange the approval question emits as the `fix-plan-approval` `choice` parameter.

The audit never applies fixes itself.

## Report

Deliver the report inline unless the request asks for a file.

A file goes to the location the request names - a conventional name such as `docs/report/AUDIT-1.0.md` is allowed when the target carries a report tree.

Structure every report the same way:

1. **Verdict** - the conformance summary and whether the document is clean, divergent, or broken.
2. **Document Facts** - path, scope, type, language, encoding, line endings, size.
3. **Mechanical Results** - every tool run and its `PASS`, `WARN`, or `FAIL`.
4. **Structural Census** - the census numbers that matter.
5. **Findings** - the findings table.
6. **Content Review** - the evidence-based observations.
7. **Fix Plan** - present only when requested.
8. **Limitations** - what was not checked and why.

## Non-Goals

An audit does not modify the audited location.

It performs no registration or index updates.

Those belong to document tasks.

It is not a security review, code audit, or production-readiness assessment.

Those belong to a dedicated engineering-audit capability, not to document work.

It does not re-ask after a declined fix plan, and it never applies the plan it writes - an approved plan executes through `process/correct-document.md`.
