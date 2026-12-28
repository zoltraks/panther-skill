# Article

## Purpose

> **Scope:** Conventions for prose documents - articles, essays, and educational material read for understanding rather than scanned for rules

> **Key items:** prose flow, illustrative tables and figures, looser structure, dialect tolerance

An article is a narrative document.

It explains a topic through connected prose, examples, and figures rather than through rules or requirements.

Typical shape: a themed essay built from prose sections, illustrative tables, and embedded media.

## When To Use

Use for articles, essays, course material, blog posts, and narrative documents that do not follow one of the dedicated Diataxis forms.

**Templates**

- `templates/en/article-text-template-en.md`
- `templates/pl/article-text-template-pl.md`
- `templates/de/article-text-template-de.md`
- `templates/fr/article-text-template-fr.md`
- `templates/es/article-text-template-es.md`

## Structure

The canonical skeleton, adjusted to the request:

1. H1 title - the article topic.
2. Lead - a short opening that states the subject.
3. Themed sections - H2 per theme, H3 for subtopics when needed.
4. Closing section - summary, references, or further reading.

Articles may keep connected prose paragraphs.

The one-sentence-per-paragraph rule relaxes here:
a paragraph may hold a small number of related sentences when the text is narrative.

Keep sentences short even inside paragraphs.

## Deltas From The Language Baseline

- Existing articles may use the setext heading dialect (underlined `===` / `---`), closed ATX headings (`### Title ###`), or embedded HTML such as page-break divs.
  Preserve the dialect when editing, see `conventions/markdown-dialects.md`.
- Images and media are referenced relative to the document (`![](media/figure.png)`), keep media paths consistent with the existing layout.
- Illustrative tables are allowed to be small and loose in older documents, apply the table rules to any table you create or touch.
- A closing `---` horizontal rule may separate major parts in narrative documents that already use it.

## Diataxis Mapping

In Diataxis terms, the dedicated quadrant types cover tutorials, how-to guides, reference material, and explanations.

When a project organizes docs into Diataxis quadrants, use `types/tutorial.md`, `types/how-to-guide.md`, `types/reference.md`, or `types/explanation.md` for the matching form and reserve this type for narrative documents outside those forms.

## Section Names

| Section              | Requirement |
|----------------------|-------------|
| Introduction         | optional    |
| Summary              | optional    |
| Further Reading      | optional    |
| References           | optional    |
| Document Information | unusual     |
| Version History      | unusual     |

Section names for other languages are declared in the matching `languages/<code>.md` file.
