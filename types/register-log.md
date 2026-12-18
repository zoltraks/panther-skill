# Register Or Log

## Purpose

> **Scope:** Living project documents that track evolving information as entry tables - registers and logs.

> **Key items:** ID prefixes, status lifecycles, scoring definitions, append-only entries, one owner per entry.

## Contents

| Section                           | Line |
|-----------------------------------|------|
| When To Use                       | 21   |
| Kinds                             | 45   |
| Structure                         | 61   |
| Deltas From The Language Baseline | 69   |
| Section Names                     | 84   |

Read only the sections relevant to the task.

## When To Use

Use for the PMBOK register and log family:

- risk register
- issue log
- stakeholder register
- assumption log
- change log
- backlog
- lessons learned register

A project change log tracks change requests and their decisions.

It is a different document from `types/changelog-file.md`, which records release history.

**Templates**

- `templates/en/register-log-template-en.md`
- `templates/pl/register-log-template-pl.md`
- `templates/de/register-log-template-de.md`
- `templates/fr/register-log-template-fr.md`
- `templates/es/register-log-template-es.md`

## Kinds

Each register kind has its own ID prefix and column set.

The document's own conventions always win on edit.

| Kind                     | ID prefix | Typical columns                                                                         |
|--------------------------|-----------|-----------------------------------------------------------------------------------------|
| Risk register            | R         | description, category, probability, impact, score, response, owner, status, review date |
| Issue log                | I         | description, priority, owner, raised date, due date, status                             |
| Stakeholder register     | S         | name, role, contact, interest, influence, current engagement, desired engagement        |
| Assumption log           | A         | assumption or constraint, type, validated by, validation date, status                   |
| Change log               | C         | description, submitted by, date, impact, decision, authority                            |
| Backlog                  | B         | item, priority, estimate, status                                                        |
| Lessons learned register | LL        | category, what happened, recommendation, owner                                          |

## Structure

1. H1 title - `# Risk Register`, `# Issue Log`, and the other register names.
2. Purpose - one paragraph stating what the register tracks.
3. Scoring definitions - probability and impact scale tables sit above the first register table in scored registers, agreed once per document.
4. The register table - one row per entry, the ID column first.
5. Notes - any project-specific conventions below the table.

## Deltas From The Language Baseline

- Registers are append-only. Close an entry by changing its status, never by deleting the row.
- IDs are stable and sequential. A deleted entry's number is never reused.
- The document's own column set and ID prefixes win on edit. Prefixes are per-document, not global - an `A-01` assumption and an `A-01` decision in another file do not collide.
- Risk statements use cause-and-effect form - "If X happens, then Y".
- Status lifecycles follow the kind:
  - Risk - identified, assessed, response planned, closed.
  - Issue - open, in progress, resolved, closed.
  - Change - submitted, approved, rejected, deferred.
  - Assumption - open, validated, invalidated.
- Every entry carries exactly one owner.
- The table is the payload. Keep the prose minimal.
- One register per kind, in its own file - `docs/registers/risk-register.md`, `docs/registers/issue-log.md`, kebab-case names.

## Section Names

| Section             | Requirement | Notes            |
|---------------------|-------------|------------------|
| Purpose             | optional    |                  |
| Scoring Definitions | recommended | scored registers |
| Register            | optional    | generic example  |
| Notes               | optional    |                  |
| Probability         | optional    | register column  |
| Impact              | optional    | register column  |
| Score               | optional    | register column  |
| Response Strategy   | optional    | register column  |
| Owner               | optional    | register column  |
| Status              | optional    | register column  |
| Review Date         | optional    | register column  |
| Raised Date         | optional    | register column  |
| Due Date            | optional    | register column  |
| Resolution          | optional    | register column  |
| Priority            | optional    | register column  |
| Description         | optional    | register column  |
| Category            | optional    | register column  |
| Assumption          | optional    | register column  |
| Constraint          | optional    | register column  |
| Validated By        | optional    | register column  |
| Submitted By        | optional    | register column  |
| Decision            | optional    | register column  |
| Authority           | optional    | register column  |
| Recommendation      | optional    | register column  |

The register table sits under a kind-named section - `Risks`, `Issues`, `Changes` - which is always correct for the kind and never flagged.

Section names for other languages are declared in the matching `languages/<code>.md` file.
