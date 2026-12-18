# Project Document

## Purpose

> **Scope:** Conventions for technical project documents - project specifications and solution designs that are the primary source of truth for implementation

> **Key items:** version comment, document navigation, glossary, goals, requirements tables, numbered chapters variant

A project document describes how a system should be built and how it should behave.

Typical titles: `Project Specification`.

## Contents

| Section                           | Line |
|-----------------------------------|------|
| When To Use                       | 26   |
| Structure                         | 38   |
| Requirements And Decision Tables  | 76   |
| Deltas From The Language Baseline | 89   |
| PMBOK Artifact Mapping            | 97   |
| Section Names                     | 119  |

Read only the sections relevant to the task.

## When To Use

Use for project specifications, solution designs, and architecture documents that define a system's structure, requirements, and conventions.

**Templates**

- `templates/en/project-document-template-en.md`
- `templates/pl/project-document-template-pl.md`
- `templates/de/project-document-template-de.md`
- `templates/fr/project-document-template-fr.md`
- `templates/es/project-document-template-es.md`

## Structure

The canonical skeleton, adjusted to the request:

1. H1 title - plain document title (`# Project Specification`).
2. Version comment - an HTML comment line recording version, date, and author.
3. Document navigation - optional table mapping sections to contents for large documents.
4. Glossary and abbreviations - tables defining domain terms before they are used.
5. Vision, goals, non-goals.
6. Architecture and components.
7. Requirements - functional and non-functional, with identifiers.
8. Implementation phases, testing strategy, conventions.

### Version Comment

Place an HTML comment with document metadata directly below the H1:

```markdown
<!-- Version: 0.1.0 | Date: 2026-01-15 | Author: Name -->
```

Update the version and date on every content change.

The version is the document's own counter, independent of the project version:
three-part `<major>.<minor>.<patch>` with single-digit components that roll over at 9, unless the project declares a different scheme.

Keep the comment minimal - `Version` and `Date` are the durable fields, and a conventional extra such as `Author` appears only when the document's own convention calls for it.

Never add decaying fields such as `Status`, especially to documents not meant for regular updates - a stale field misleads rather than informs.

### Document Navigation

For long documents, add a `Document Navigation` section after the purpose or version block.

The table maps top-level sections to their contents so a reader can locate a component without reading linearly.

Use a `->` prefix in the section column for subsection rows.

## Requirements And Decision Tables

Use identifier columns for requirements (`F-01`, `N-01`), decisions (`A-01`), and use cases (`C-01`).

Keep one sentence per table cell, put the long explanation in prose below the table.

Define the priority legend (for example `Must Have`, `Should Have`, `Won't Have`) before the first requirements table that uses it.

Requirements may be grouped under H3 milestone headings (`Milestone 1: ...`)
instead of one flat table.

Use cases may get one H3 subsection each (`### C-01 Product synchronization`) with a bold `**Mechanisms used:**` line listing the features it exercises.

## Deltas From The Language Baseline

- Section numbering is optional. If used, number chapters and subsections (`1`, `1.1`) and keep the numbering continuous after any change.
  Both the numbered variant (`# 1 Basic Information`) and the unnumbered variant occur in real documents - follow the request or the existing convention.
- A metadata table with an empty header row may replace the version comment when the document uses that convention - the Polish variant is declared in `languages/pl.md`.

- The glossary table defines terms before first use, keep it early in the document.

## PMBOK Artifact Mapping

When documenting a project with PMBOK 7, map its artifacts to the Panther types:

| PMBOK artifact                                 | Panther handling                                                |
|------------------------------------------------|-----------------------------------------------------------------|
| Business case, business need                   | `proposal-document` type - benefits and financial justification |
| Project charter, project brief                 | `project-charter` type                                          |
| Vision statement, roadmap                      | `project-document` type                                         |
| Requirements documentation, activity list      | `project-document` type - requirement tables                    |
| Team charter                                   | `rules-document` type                                           |
| Management plans                               | `management-plan` type                                          |
| Logs and registers                             | `register-log` type                                             |
| Status, variance, forecasting, quality reports | `status-report` type                                            |
| Meeting agendas and minutes                    | `meeting-minutes` type                                          |
| WBS and WBS dictionary                         | `work-breakdown-structure` type                                 |
| Baselines                                      | Frozen artifacts - change control only, never informally edited |
| Contracts, MOU, SLA                            | Verbatim legal text - preserve, never restyle                   |
| Visual data artifacts                          | Out of scope - generated visuals, not text documents            |

Boundary rule: architectural decisions go to `decision-record`, scope and budget changes go to the change log per `register-log`, and meeting decisions go to `meeting-minutes`.

## Section Names

| Section                     | Requirement |
|-----------------------------|-------------|
| Document Purpose            | required    |
| Document Navigation         | optional    |
| Glossary                    | recommended |
| Abbreviations               | optional    |
| Vision                      | optional    |
| Goals                       | recommended |
| Non-Goals                   | recommended |
| Quality Requirements        | optional    |
| System Architecture         | recommended |
| Component Diagram           | optional    |
| Functional Requirements     | recommended |
| Non-Functional Requirements | optional    |
| Use Cases                   | optional    |
| Design Decisions            | recommended |
| Implementation Phases       | optional    |
| Testing Strategy            | optional    |
| Naming Conventions          | optional    |
| Version Control             | optional    |
| Documentation               | optional    |

Section names for other languages are declared in the matching `languages/<code>.md` file.

### Dialect Aliases

Section-name aliases used by the numbered-chapter dialect (`# 1 Basic Information` and `## 1.1 Purpose` chapter/section numbering):

| Alias                   | Maps To             |
|-------------------------|---------------------|
| Purpose                 | Document Purpose    |
| Definitions             | Glossary            |
| Solution Architecture   | System Architecture |
| Architectural Decisions | Design Decisions    |
