# Agent Instruction

## Purpose

> **Scope:** Conventions for documents an AI coding agent executes - preparation procedures, operational specifications, and instruction documents that also serve human readers

> **Key items:** dual audience, activation routing, decision menus, staged procedures, validation checklists, embedded templates

An agent instruction document tells an AI coding agent what to do.

It is written to be executed, not only read.

It carries triggers, mandatory questions, staged procedures, and a done-condition the agent must satisfy.

Many such documents serve two audiences: human readers who review or maintain the document, and agents who execute it.

## Contents

| Section                           | Line |
|-----------------------------------|------|
| When To Use                       | 31   |
| Audiences                         | 47   |
| Structure                         | 59   |
| Writing Rules                     | 72   |
| Embedded Templates                | 100  |
| Deltas From The Language Baseline | 106  |
| Section Names                     | 113  |

Read only the sections relevant to the task.

## When To Use

Use for preparation and bootstrap documents, agent-operational procedures, and self-contained specifications that instruct an agent to set up, transform, or verify a project.

A document belongs to this type when it defines executable machinery - trigger phrases, routing between procedures, decision menus, validation checklists, or embedded templates the agent must instantiate.

A long guide that defines its own section vocabulary across multiple operating modes belongs to `types/procedure-manual.md` instead - its open heading set covers manuals that also instruct an agent but do not fit this type's fixed sections.

**Templates**

- `templates/en/agent-instruction-template-en.md`
- `templates/pl/agent-instruction-template-pl.md`
- `templates/de/agent-instruction-template-de.md`
- `templates/fr/agent-instruction-template-fr.md`
- `templates/es/agent-instruction-template-es.md`

## Audiences

Declare the audiences near the top when the document serves both humans and agents.

State what each audience uses the document for - for example the human reads it as a reference, while the agent treats one named section as an executable instruction.

Write agent-facing parts as imperative, checkable instructions.

Write human-facing parts as explanations.

A rule that applies to both audiences is stated once and referenced, never restated in two diverging forms.

## Structure

The canonical skeleton, adjusted to the request:

1. H1 title - the governed domain or procedure (`# Repository Preparation`).
2. Purpose - what the document does and which audiences it serves.
3. Use cases or applicability - when the document applies, one line per scenario.
4. Activation and routing - the conditions that select each procedure.
5. Decision points - mandatory questions with literal wording, options, and defaults.
6. Procedures - one section per scenario, staged numbered steps.
7. Validation - the checklist the agent must pass before finishing.
8. Example content - embedded copy-ready templates when the document instructs file creation.

## Writing Rules

Give every decision question literal wording in quotes, an explicit option list, a recommended default, and an escape hatch such as accepting all defaults.

Keep the document self-contained. The agent should not need external files to execute it.

When the document defines a governed set - canonical files, directories, rule owners, or options - keep every enumeration of that set identical across tables, lists, menus, checklists, and embedded examples.

Keep each rule in exactly one place - other sections reference the owning section instead of repeating the rule.

Keep embedded templates consistent with the normative text they implement.

### Repository Agent Files

A repository agent file such as `AGENTS.md` is a README for agents: it gives coding agents the project context that does not belong in the human quick start.

Put executable setup, build, test, and validation commands early, then cover project structure, code and document style, testing expectations, git workflow, and operational boundaries.

Write boundaries in three explicit tiers: what the agent may always do, what it must ask about first, and what it must never do.

In a monorepo, place additional agent files inside subprojects when their rules differ - the nearest file to the edited file wins.

Do not require fixed headings or a fixed section order beyond putting commands early - an existing repository file keeps its own structure.

When a repository migrates an older singular or tool-specific instruction file, rename it to `AGENTS.md` and keep a symbolic link under the old name when backward compatibility matters.

This guidance paraphrases the agents.md open-format documentation and GitHub's November 2025 review of more than 2,500 repositories as pattern evidence, not as a controlled study.

## Embedded Templates

A ` ``` markdown ` fenced block that carries a complete document skeleton is a payload region with its own conventions.

Preserve payload interiors on edit - reformat them only when the request covers them, see `conventions/markdown-dialects.md`.

## Deltas From The Language Baseline

- The document may address an AI agent directly, rules phrased as commands are acceptable.
- Quoted decision wording and embedded ` ``` markdown ` templates are payload regions - preserve them on edit.
- A document long enough to need navigation carries a Contents table.
- A version marker such as an HTML version comment is updated only when the request or the document's own versioning rule requires it - the marker's numbering is three-part single-digit rolling over at 9 unless the project declares a different scheme.

## Section Names

| Section         | Requirement |
|-----------------|-------------|
| Purpose         | required    |
| Audiences       | optional    |
| Use Cases       | recommended |
| Decision Points | recommended |
| Procedures      | required    |
| Validation      | recommended |
| Example Content | optional    |
| Best Practices  | optional    |
| References      | optional    |

Section names for other languages are declared in the matching `languages/<code>.md` file.
