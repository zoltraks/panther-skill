# Decision Modes

## Purpose

> **Scope:** How every Panther operation resolves questions, gates, and gated actions in each interaction mode.

> **Key items:** mode selection, matrix, question delivery, resolution precedence, autonomous recording, reporting flags, permission boundary.

This file is the authoritative definition of the interaction modes named in `SKILL.md` and carried by `process/skill-maintenance.md`, `process/session-review.md`, and `process/correct-document.md`.

## Mode Selection

Classify the request first, record the interaction mode once at intake, and carry it through the task.

- Interactive is the default.
- `non-interactive` selects reply-based decisions. It keeps every required approval and is not autonomy.
- `autonomous`, `automatic`, `unattended`, `automated`, or `fully autonomous` selects the single autonomous tier.
- A bare activation with no task stays informational standby in every mode.

## The Matrix

| Mode                  | Routine decision                                        | Required approval or missing input    | Gated action (network, install, overwrite, delete) |
|-----------------------|---------------------------------------------------------|---------------------------------------|----------------------------------------------------|
| Interactive (default) | Ask at every material surface the procedure names.      | Ask before dependent work.            | Seek the required permission.                      |
| Non-interactive       | Present the decision and choices without a host prompt. | Await a prose or JSON reply.          | Seek the required permission.                      |
| Autonomous            | Take the recommended option and report it inline.       | Ask only when no safe default exists. | Seek permission, or skip and report.               |

A gate is a point where the task cannot proceed without an answer - parameter resolution, plan confirmation, apply confirmation - not every routine sub-step.

### Question Delivery

Interactive questions go through the host's question mechanism whenever it has one, even when the options also appear in a plan, report, JSON document, or verbose output. Ask directly when the host cannot deliver a prompt, reissue the pending question on request, and wait for the answer - a prompt acknowledgment is not one.
Non-interactive mode presents the pending decision and choices in prose or JSON and waits for the reply.
A response ending on unapplied proposals (evaluation, audit, or review findings) is a pending decision: close it by asking whether to proceed and with which part, delivered per the current mode, never as a passive offer.

A question lists at most four entries, the last a cancel-class entry (`Cancel`, or `Pause`, `Skip`, `None`, `Break`, `Stop`). A cancel-class answer means no answer: the operation pauses for the next prompt, and a later `repeat` re-asks the last question and continues.
With five or more candidates the question pages: non-final pages end with `Next`, the final page carries the cancel entry, and a page is asked only after `Next` was selected.
A `Proceed` entry may replace the cancel entry where skipping is meaningful. It accepts routine recommendations and leaves separately required approvals pending.
A selection answer mixing a no-answer entry with content entries is re-asked.

## Resolution Precedence

Resolve each surface in this order and record which tier supplied the answer:

1. An explicit user choice or parameter statement.
2. The document's own detected conventions.
3. Evidence from detection - scope, encoding, layout, existing structure.
4. A documented Panther default.
5. Unresolved - ask, or record the surface `Cancel`-aborted.

Never manufacture a convention the document does not show, and never normalize a document that carries its own.

## Autonomous Recording

Report every autonomous resolution inline with its surface name and supplying tier, as an answered question would be recorded.

## Reporting Flags

`verbose`, `diagnostic`, `json`, `timing`, `context usage`, and `informational` change what a task reports, never what it selects or which gates apply.
`verbose` adds offered options and rationale, the context evaluation of `process/context-usage.md`, and the operations table, with no parameter document. `timing`, `context usage`, and `informational` follow `process/operation-timing.md` and `process/context-usage.md`.
Only `json`, `diagnostic` (`verbose` plus the document), or an explicit JSON request emit the `process/json-exchange.md` document.

## Permission Boundary

No mode grants network access, installation, credential use, overwrite, deletion, commit, or publication, and no mode writes a file the request did not name.
An autonomous run that skips a surface or action reports partial coverage.
An upstream check follows `SKILL.md` - apply an update only with user approval.
