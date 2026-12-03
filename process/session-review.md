# Session Review

## Purpose

> **Scope:** Procedure for improving the skill from the current session's history

> **Key items:** session gather, findings, approval gate, review modes, rule-file application, validation

This file defines the improvement path of maintenance mode:
the agent reviews what happened in this conversation, extracts the lessons worth keeping, and lands them in the rule corpus.

Follow it when the user picks the session-review option of the maintenance menu, or when the request explicitly asks to improve the skill from this session.

## Modes

The request can select how the review's question surfaces behave - "improve panther-skill from this session, autonomously".

- **Non-interactive** - present pending decisions in prose or JSON and wait for a reply without opening a host prompt.
- **Autonomous** - `autonomous`, `automatic`, or `unattended`.
  Every gate in this procedure resolves to its recommended option without waiting, and the completion report carries a `Decisions:` list naming each resolved surface and the option taken.
- **Verbose** - `verbose`. Every surface additionally reports the full option list and the rationale for the recommended choice, whether the surface was asked or auto-resolved.

Verbose can accompany any decision mode.

Autonomous plus verbose resolves every gate and reports all options.

Autonomous mode resolves only this procedure's own gates: it never commits, and a session that yields no findings still reports and stops rather than inventing changes.

## Procedure

### Gather

Read the session's conversation history.

List what failed, surprised, or needed a workaround, and every assumption the session made - validated or broken.

Verify real state before recording a lesson: re-check files, rerun commands, confirm the reported behavior - no guessed findings.

### Findings

Map each durable lesson to the rule file or files it belongs in.

A lesson about produced documents goes to `languages/`, `types/`, `principles/`, or the matching `conventions/` file.

A lesson about the workflow goes to `process/`, a lesson about a tool goes to `scripts/README.md` or the tool itself.

Drop lessons already covered by existing rules - the findings list names gaps, not repetitions.

The external-example anonymization rule from `docs/MAINTENANCE.md` applies:
findings describe the lesson with skill-owned examples, never with names or paths the session supplied.

### Approval

Report the findings and the proposed changes per rule file.

Ask for approval before editing.

Under JSON exchange the gate emits as the `session-review-approval` `choice` parameter per `process/json-exchange.md`.

The gate offers `Apply` (recommended), `Adjust`, and `Cancel`.

The `Adjust` accepts a free-text correction to the findings or the proposal and re-presents the report.

Under autonomous mode the gate resolves to `Apply` without asking and the resolution is recorded in the decisions list, per Modes above.

### Apply

On approval, edit the named rule files per `docs/MAINTENANCE.md` and `docs/STYLE.md`.

Apply the registration contract when the change adds, removes, or renames a resource.

`SKILL.md`, the `README.md` directory tree, `## Contents` tables, and `evals/evals.json` move together.

### Validate

Run the skill-maintenance suite from `docs/MAINTENANCE.md` after the edits and report every check that ran, failed, or was skipped.

## What Does Not Apply

- A request naming `improvement` or `training` as a mode does not route here - the mode applies adjustments during the work itself, this procedure runs only when the `improve` operation is named, and a mode request reviews no history that precedes it.
- No document-mode machinery runs - parameter resolution, scope detection, and the language baseline cascade do not apply to skill files.
- No separate findings log is kept - findings land directly in the rule files they correct.
- The session's concrete task output is not part of the review - the review extracts transferable rules, not a report of the work itself.

## Relation To Maintenance

This file is a path inside maintenance mode, not a mode of its own.

The maintenance menu in `process/skill-maintenance.md` routes to it, and the governing set read happens under that intake.
