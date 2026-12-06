# Decision Modes

## Purpose

> **Scope:** The interaction-mode contract for every Panther operation - how question surfaces, gates, and gated actions resolve in each mode

> **Key items:** mode selection, the autonomous flag, resolution precedence, reporting flags, permission boundary

This file is the authoritative definition of the interaction modes named in `SKILL.md` and carried by `process/skill-maintenance.md`, `process/session-review.md`, and `process/correct-document.md`.

Every procedure resolves its question surfaces through this matrix.

The session review uses the shared review decision modes and reporting flag of `process/session-review.md` - the same decision rules govern both procedures.

## Mode Selection

Classify the request first, then record the interaction mode once at intake and carry it through the task.

- `non-interactive` uses reply-based decisions.
- `autonomous`, `automatic`, `unattended`, or `fully autonomous` wording selects the autonomous mode.
  Panther keeps a single no-questions tier - `fully autonomous` resolves to the same `autonomous` mode, no stronger mode exists.
- `verbose`, `informational`, `diagnostic`, `json`, and `timing` are reporting flags that change what the task emits, never what it decides or is permitted to do, per `process/json-exchange.md`, `process/operation-timing.md`, and `process/context-usage.md`.
- Explicit parameter statements in the request outrank every detected or default resolution.
- A bare activation with no task stays informational standby in every mode - no question surfaces exist to resolve.

## The Matrix

| Mode                  | Question surfaces and gates                            | Missing inputs                 | Separately gated actions            |
|-----------------------|--------------------------------------------------------|--------------------------------|-------------------------------------|
| Interactive (default) | Ask at every surface per the governing procedure.      | Ask before dependent work.     | Seek the required permission.       |
| Non-interactive       | Present decisions without a host prompt.               | Await a prose or JSON reply.   | Seek the required permission.       |
| Autonomous            | Resolve to the recommended option, report each inline. | Ask only when no safe default. | Seek permission or skip and report. |

A gate is a point where the task cannot proceed without an answer - parameter resolution, plan confirmation, apply confirmation - not every routine sub-step.

In interactive mode, ask each pending question through the host's question mechanism when available, including when a prose plan, summary report, JSON document, or verbose output also describes it.
Ask the question directly with its choices if the host cannot deliver a prompt. Reissue the pending question when the user asks to see it again.
Wait for the user's answer before advancing the gate. A prompt acknowledgment only confirms that the host accepted the prompt.
In non-interactive mode, present the pending decision and choices in prose or JSON, then wait for the user's reply without opening a host question prompt.

A response that ends on unapplied proposals, such as evaluation, audit, or review findings with recommended changes, is a pending decision.

In interactive mode, close it through the host's question mechanism when available, or directly otherwise, by asking whether to proceed and with which part, never with a passive offer.

In non-interactive mode, present the same proceed decision and choices in prose or JSON and wait for the reply.

An interactive question lists at most four entries and ends with a cancel-class entry - `Cancel`, `Pause`, `Skip`, `None`, `Break`, or `Stop` - which means no answer and pauses the operation for the next user prompt.
Five or more candidates split the question into pages or a group question per `process/document-workflow.md` - non-final pages end with `Next`, the final page carries the cancel entry, and a page asks only after `Next` was selected.
A `Proceed` entry may replace the cancel entry where skipping is meaningful. It accepts routine recommendations and leaves separately required approvals pending.
A canceled questionnaire resumes on `repeat` - the last question is re-asked and the task continues.
A `selection` answer mixing a no-answer entry with content entries warns and re-asks.

## Resolution Precedence

Resolve each surface in this order, and record which tier supplied the answer:

1. An explicit user choice or parameter statement.
2. The document's own detected conventions.
3. Evidence from detection - scope, encoding, layout, existing structure.
4. A documented Panther default.
5. Unresolved - ask, or record the surface `Cancel`-aborted.

Never manufacture a convention the document does not show, and never normalize a document that carries its own.

## Autonomous Recording

Every autonomous resolution is reported inline with its surface name and the tier that supplied it, the same record an answered question would leave.

An upstream check follows `SKILL.md`. Apply an update only with user approval.

## Reporting Flags

The `verbose` mode adds the offered options and the rationale to every resolved surface and never changes a selection or a gate.

The `informational` mode arms the timing report alone, `timing` adds only the operations table, and `context usage` arms only the evidence-gated context report of `process/context-usage.md`.

The `verbose` mode also closes with the evidence-gated context evaluation and the operations table, and never emits a parameter document.

Only `json` mode and `diagnostic` mode - `verbose` plus the document - emit the `process/json-exchange.md` parameter document for every pending surface.

## Permission Boundary

No mode commits, pushes, or publishes, and no mode writes a file the request did not name.

An autonomous run reports partial coverage rather than claiming the surfaces it skipped.
