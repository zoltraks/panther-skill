# Technical Document

## Purpose

> **Scope:** Conventions for general technical documentation - guides, architecture notes, API descriptions, and mixed technical material

> **Key items:** purpose-first structure, progressive detail, example blocks

A technical document explains a system, a feature, or a procedure to a technical reader.

This is the default type for documentation that does not match a more specific type.

## When To Use

Use for developer guides, architecture overviews, mixed task-and-concept documentation, API documentation that is not organized as pure lookup reference, and technical material that does not match a more specific type.

**Templates**

- `templates/en/technical-document-template-en.md`
- `templates/pl/technical-document-template-pl.md`
- `templates/de/technical-document-template-de.md`
- `templates/fr/technical-document-template-fr.md`
- `templates/es/technical-document-template-es.md`

## Structure

The canonical skeleton, adjusted to the request:

1. H1 title - the topic, not the document kind.
2. Purpose - one paragraph stating what the document covers.
3. Overview or context - what the reader needs to know first.
4. Main content sections - H2 topics, H3 subtopics, ordered from general to specific.
5. Examples - fenced blocks, tagged with the language they carry, untagged for plain text.

## Deltas From The Language Baseline

- Order sections from what the reader needs first to what they need last.
- Put commands, file paths, and identifiers in inline code, put runnable commands in fenced `bash` blocks.
- Prefer a table for enumerations of options, parameters, or fields.
- Keep each section self-contained enough to be found by search, do not rely on pronouns that resolve only in earlier sections.

## Diataxis Mapping

Documentation organized per the Diataxis framework maps onto this skill's types:

| Diataxis kind                                    | Panther handling |
|--------------------------------------------------|------------------|
| Tutorial - learning-oriented lesson              | `tutorial`       |
| How-to guide - task-oriented, problem-first      | `how-to-guide`   |
| Reference - information-oriented, dry facts      | `reference`      |
| Explanation - understanding-oriented, discursive | `explanation`    |

When a project organizes docs into Diataxis quadrants - `docs/tutorials/`, `docs/how-to/`, `docs/reference/`, `docs/explanation/` - place a new document in the directory matching its kind, resolve the type through the table, and follow the dominant style of that directory when editing.

## Section Names

| Section         | Requirement |
|-----------------|-------------|
| Purpose         | required    |
| Overview        | recommended |
| Prerequisites   | optional    |
| Configuration   | optional    |
| Usage           | recommended |
| Examples        | recommended |
| Troubleshooting | optional    |
| Limitations     | optional    |
| References      | optional    |

Section names for other languages are declared in the matching `languages/<code>.md` file.
