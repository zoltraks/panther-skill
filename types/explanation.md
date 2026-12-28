# Explanation

## Purpose

> **Scope:** Conventions for understanding-oriented explanations that give background, context, rationale, and trade-offs

> **Key items:** discursive prose, why and how, alternatives, implications, no step imperatives

An explanation deepens understanding rather than directing action.

It helps the reader make sense of a system, decision, concept, or practice through connected discussion.

## When To Use

Use for conceptual orientations, architecture background, design rationale, comparisons, trade-off discussions, and other documents whose purpose is understanding.

Use `types/how-to-guide.md` for action, `types/tutorial.md` for learning, and `types/reference.md` for lookup material.

**Templates**

- `templates/en/explanation-template-en.md`
- `templates/pl/explanation-template-pl.md`
- `templates/de/explanation-template-de.md`
- `templates/fr/explanation-template-fr.md`
- `templates/es/explanation-template-es.md`

## Structure

The canonical skeleton, adjusted to the request:

1. H1 title - the question or topic being explained.
2. Introduction - the question and why it matters.
3. Background - the context the reader needs before the explanation.
4. Discursive sections - themes, causes, constraints, alternatives, and trade-offs.
5. Implications or Conclusion - what the reader should understand after the explanation.
6. Further Reading or References - optional supporting material.

## Deltas From The Language Baseline

- Write discursive prose that explains why and how, not what to do next.
- A paragraph may hold a small number of related sentences when the explanation needs connected reasoning, keep sentences short.
- Do not use numbered procedures or step imperatives, link to a how-to guide when action is necessary.
- Distinguish established facts from interpretation, inference, and opinion.
- Compare alternatives by explicit criteria and name the trade-offs plainly.
- Move exact parameter and value details into reference material and link to it.

## Section Names

| Section         | Requirement |
|-----------------|-------------|
| Purpose         | unusual     |
| Introduction    | recommended |
| Background      | recommended |
| Context         | optional    |
| Rationale       | optional    |
| Trade-Offs      | optional    |
| Alternatives    | optional    |
| Implications    | optional    |
| Conclusion      | optional    |
| Examples        | optional    |
| Further Reading | optional    |
| References      | optional    |
| Steps           | unusual     |
| Troubleshooting | unusual     |

Section names for other languages are declared in the matching `languages/<code>.md` file.
