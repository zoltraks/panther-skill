# How-to Guide

## Purpose

> **Scope:** Conventions for goal-oriented guides that direct an already competent user through a specific real-world task

> **Key items:** task goal, imperative steps, conditional branches, verification, no teaching digression

A how-to guide directs work rather than study.

It assumes the reader already has the underlying skills and needs the safest reliable path to one concrete result.

## When To Use

Use for operational tasks, setup and configuration procedures, recovery procedures, and other work with a concrete completion state.

Use `types/tutorial.md` when the document is a learning experience, `types/reference.md` when it is lookup material, and `types/explanation.md` when it supplies background.

**Templates**

- `templates/en/how-to-guide-template-en.md`
- `templates/pl/how-to-guide-template-pl.md`
- `templates/de/how-to-guide-template-de.md`
- `templates/fr/how-to-guide-template-fr.md`
- `templates/es/how-to-guide-template-es.md`

## Structure

The canonical skeleton, adjusted to the request:

1. H1 title - the task outcome as a verb and object.
2. Goal - the exact result and the boundary of the task.
3. Prerequisites - required access, tools, starting state, and assumed competence.
4. Steps - one numbered imperative sequence, with conditional branches only where real-world cases diverge.
5. Verification - the observable check that proves completion.
6. Troubleshooting - optional likely failure modes and recovery actions.
7. Next Steps - optional related tasks.

## Deltas From The Language Baseline

- Start every step with an imperative action and keep the guide focused on one goal.
- Assume competence - do not teach basic concepts, vocabulary, or background inside the steps.
- Keep explanatory digression out of the guide, link to explanation material when the reader needs context.
- Branch only through conditions such as "If this applies, do that", and keep every branch aimed at the same result.
- Include warnings only when they change the action or prevent damage.
- Make verification observable through output, state, or a concrete check.

## Section Names

| Section         | Requirement |
|-----------------|-------------|
| Purpose         | unusual     |
| Goal            | required    |
| Prerequisites   | recommended |
| Steps           | required    |
| Verification    | recommended |
| Troubleshooting | optional    |
| Examples        | optional    |
| Next Steps      | optional    |
| Background      | unusual     |

Section names for other languages are declared in the matching `languages/<code>.md` file.
