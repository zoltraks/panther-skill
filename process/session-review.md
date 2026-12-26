# Session Review

## Purpose

> **Scope:** Procedure for improving the skill from the current session's history

> **Key items:** session gather, findings, approval gate, rule-file application, validation

This is the improvement path of maintenance mode: review what happened in this conversation, extract the lessons worth keeping, and land them in the rule corpus.
Follow it when the user picks session review in the maintenance menu of `process/skill-maintenance.md`, or asks to improve the skill from this session.

## Modes

Decision modes and reporting flags follow `process/decision-modes.md` - for example "improve panther-skill from this session, autonomously".
An autonomous run resolves only this procedure's own gates and never commits - it closes with a `Decisions:` list naming each resolved surface and the option taken, and a session that yields no findings reports and stops rather than inventing changes.

## Procedure

### Gather

Read the conversation history and list what failed, surprised, or needed a workaround, and every assumption validated or broken.
Verify real state before recording a lesson: re-check files, rerun commands, confirm the behavior - no guessed findings.

### Findings

Map each durable lesson to its rule files: produced documents to `languages/`, `types/`, `principles/`, or `conventions/`, the workflow to `process/`, a tool to `scripts/README.md` or the tool itself.
Drop lessons existing rules already cover - the list names gaps, not repetitions.
The external-example anonymization rule of `docs/MAINTENANCE.md` applies: describe lessons with skill-owned examples, never with names or paths the session supplied.

### Approval

Report the findings and proposed changes per rule file, and ask before editing.
The gate offers `Apply` (recommended), `Adjust` (free-text correction, then re-present), and `Cancel`, and emits under JSON exchange as `session-review-approval`.

### Apply

Edit the named rule files per `docs/MAINTENANCE.md` and `docs/STYLE.md`.
When a resource is added, removed, or renamed, `SKILL.md`, the `README.md` tree, `## Contents` tables, and `evals/evals.json` move together.

### Validate

Run the skill-maintenance suite from `docs/MAINTENANCE.md` and report every check that ran, failed, or was skipped.

## What Does Not Apply

- A request naming `improvement` or `training` as a mode applies adjustments during the work itself - this procedure runs only when the `improve` operation is named.
- No document-mode machinery runs: no parameter resolution, scope detection, or language baseline cascade.
- No separate findings log is kept, and the session's task output is not reviewed - only transferable rules are extracted.

## Relation To Maintenance

This file is a path inside maintenance mode, not a mode of its own - `process/skill-maintenance.md` routes to it, and the governing set read happens under that intake.
