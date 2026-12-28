# Tutorial

## Purpose

> **Scope:** Conventions for learning-oriented tutorials that guide a learner through a carefully managed hands-on lesson

> **Key items:** successful learning experience, imperative steps, visible outcomes, no options or digressions

A tutorial is a lesson that helps the learner acquire competence through guided practice.

It serves study rather than work - success means the learner experienced the intended actions and can repeat them, not that a production task was completed.

## When To Use

Use for lessons, onboarding exercises, workshop material, and first-use walkthroughs designed as learning experiences.

Use `types/how-to-guide.md` when the reader is already competent and needs to complete a real-world task.

**Templates**

- `templates/en/tutorial-template-en.md`
- `templates/pl/tutorial-template-pl.md`
- `templates/de/tutorial-template-de.md`
- `templates/fr/tutorial-template-fr.md`
- `templates/es/tutorial-template-es.md`

## Structure

The canonical skeleton, adjusted to the request:

1. H1 title - the skill or concrete outcome the lesson teaches.
2. Learning Goal - the competence the learner acquires, stated observably.
3. Prerequisites - the controlled starting state, materials, and baseline knowledge.
4. Steps - one numbered imperative sequence.
5. Outcome - the finished artifact or capability and how the learner sees it.
6. Next Steps - optional continuation into another lesson or related material.

## Deltas From The Language Baseline

- Write every step as an imperative action in the order the learner performs it.
- Give every numbered step a visible outcome sentence saying what the learner observes when the action succeeded.
- Keep the tutorial on one managed path - options, alternative routes, and digressions stay outside the steps.
- Make the setting concrete and repeatable with exact files, commands, inputs, and starting state.
- Teach only what the learner meets in the lesson, link to explanation material for background instead of embedding it.
- Do not use the tutorial to complete a production task, choose a safe exercise that can be restarted.

## Section Names

| Section         | Requirement |
|-----------------|-------------|
| Purpose         | unusual     |
| Learning Goal   | required    |
| Prerequisites   | recommended |
| Steps           | required    |
| Outcome         | required    |
| Summary         | optional    |
| Next Steps      | optional    |
| Further Reading | optional    |
| Alternatives    | unusual     |
| Troubleshooting | unusual     |

Section names for other languages are declared in the matching `languages/<code>.md` file.
