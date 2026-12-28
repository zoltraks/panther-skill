# Reference

## Purpose

> **Scope:** Conventions for information-oriented reference material organized for lookup rather than reading as a narrative

> **Key items:** dry structure, stable entry order, tables and parameter lists, exact values, no narrative

A reference document presents factual information for lookup.

It describes what exists and what values mean, not how to learn, act, or reason about them.

## When To Use

Use for manually maintained command references, configuration keys, parameter tables, protocol fields, error-code lists, value enumerations, and other lookup material.

Use `types/how-to-guide.md` for action, `types/tutorial.md` for learning, and `types/explanation.md` for context.

**Templates**

- `templates/en/reference-template-en.md`
- `templates/pl/reference-template-pl.md`
- `templates/de/reference-template-de.md`
- `templates/fr/reference-template-fr.md`
- `templates/es/reference-template-es.md`

## Structure

The canonical skeleton, adjusted to the request:

1. H1 title - the object, interface, or namespace being described.
2. Overview - one or two dry sentences identifying the object and its scope.
3. Lookup sections - stable grouping by command, parameter, field, value, or code.
4. Entry tables or parameter lists - types, defaults, allowed values, meanings, and constraints.
5. Examples - optional minimal syntax or output examples.
6. See Also - optional adjacent reference, task, or explanation material.

## Deltas From The Language Baseline

- Prefer tables and parameter lists over prose, keep cell text terse and factual.
- Keep every entry in the same schema and order so the reader can scan it predictably.
- State exact types, defaults, allowed values, units, constraints, and stability when they apply.
- Avoid narrative arc, persuasion, tutorial voice, and conceptual background.
- Do not write step imperatives - examples may show syntax or output, never walk the reader through a task.
- Link to a how-to guide for action and to explanation material for context instead of embedding either one.

## Section Names

| Section     | Requirement |
|-------------|-------------|
| Purpose     | unusual     |
| Overview    | recommended |
| Parameters  | recommended |
| Options     | optional    |
| Fields      | optional    |
| Values      | optional    |
| Constraints | optional    |
| Examples    | optional    |
| Notes       | optional    |
| See Also    | optional    |
| Steps       | unusual     |
| Background  | unusual     |

Section names for other languages are declared in the matching `languages/<code>.md` file.
