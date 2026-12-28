# Markdown Portability

## Purpose

> **Scope:** Markdown feature selection across CommonMark, GitHub Flavored Markdown, static-site generators, and plain-text consumption

> **Key items:** GFM extension status, fallback behavior, per-scope defaults, opt-in features

| Out of scope                               | See instead                        |
|--------------------------------------------|------------------------------------|
| Heading style, dialect detection, payloads | `conventions/markdown-dialects.md` |
| Prose wrapping and spacing                 | `conventions/prose-layout.md`      |

Markdown renderers do not implement the same extension set.

Use this file when choosing Markdown features for a new document, moving a document between renderers, or deciding whether an extension is safe for a detected scope.

The document's own conventions still win on edit.

Preserve an established feature unless the request covers portability cleanup.

## GFM And CommonMark

GitHub Flavored Markdown 0.29-gfm is a strict superset of CommonMark.

The specification marks tables, task list items, strikethrough, extended autolinks, and disallowed raw HTML filtering as extensions.

GitHub.com and GitHub Enterprise perform additional post-processing and sanitization after conversion.

A feature visible on GitHub is therefore not automatically part of the formal GFM specification.

Footnotes, alert blocks such as `> [!NOTE]`, and emoji shortcodes such as `:warning:` are outside the downloaded GFM specification.

Treat them as renderer-specific features even when a particular host renders them.

## Feature Portability

| Feature           | GFM 0.29 status           | Pure CommonMark fallback                                                       | Portability risk                                                             |
|-------------------|---------------------------|--------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| Pipe tables       | Specified extension       | Paragraph lines with visible pipes and no table structure                      | High in rendered output, low in aligned plain-text source                    |
| Task list markers | Specified extension       | Ordinary list items with literal `[ ]` or `[x]` text                           | Medium, checkbox semantics disappear while the state stays readable          |
| Strikethrough     | Specified extension       | Literal tilde markers and no deletion semantics                                | Medium, the reader may miss the intended deletion                            |
| Footnotes         | Outside the specification | Note definitions may disappear as link reference definitions or remain literal | High, note text and references can diverge across renderers                  |
| Alert blocks      | Outside the specification | An ordinary blockquote with a literal `[!NOTE]` marker                         | Medium, the callout styling disappears while the text usually stays readable |
| Emoji shortcodes  | Outside the specification | A literal `:name:` token                                                       | Low structural risk, poor semantic fallback                                  |

Risk describes loss of rendered structure or meaning, not whether the raw source remains legible.

A plain-text viewer shows the source as written, so an aligned table or task marker remains readable.

A simple Markdown renderer can be less forgiving than the plain-text source because it may collapse table markup into a paragraph or hide a footnote definition.

## Default Statuses

The statuses are authoring defaults, not claims that every renderer in a scope supports the feature.

- **Default** - the feature may be used without a project-specific check when it fits the content.
- **Project opt-in** - use the feature only when the project style, the document convention, or the request permits it.
- **Renderer opt-in** - use the feature only when parser configuration, project evidence, or the request identifies support.
- **Avoid** - do not introduce the feature, though existing uses stay preserved on edit.
- **Inherit** - resolve the nearest concrete scope and apply that scope's row.

## Scope Defaults

| Scope                 | Tables          | Task lists | Strikethrough   | Footnotes       | Alerts         | Emoji shortcodes |
|-----------------------|-----------------|------------|-----------------|-----------------|----------------|------------------|
| `unstructured-layout` | Default         | Default    | Project opt-in  | Renderer opt-in | Project opt-in | Avoid            |
| `agent-skill`         | Default         | Default    | Project opt-in  | Renderer opt-in | Project opt-in | Avoid            |
| `guided-project`      | Default         | Default    | Project opt-in  | Renderer opt-in | Project opt-in | Avoid            |
| `docs-collection`     | Default         | Default    | Project opt-in  | Renderer opt-in | Project opt-in | Avoid            |
| `multi-project`       | Inherit         | Inherit    | Inherit         | Inherit         | Inherit        | Inherit          |
| `sphinx-docs`         | Renderer opt-in | Default    | Renderer opt-in | Renderer opt-in | Avoid          | Avoid            |
| `mkdocs-site`         | Renderer opt-in | Default    | Renderer opt-in | Renderer opt-in | Avoid          | Avoid            |
| `docusaurus-site`     | Renderer opt-in | Default    | Renderer opt-in | Renderer opt-in | Avoid          | Avoid            |
| `vitepress-site`      | Renderer opt-in | Default    | Renderer opt-in | Renderer opt-in | Avoid          | Avoid            |
| `gitbook-site`        | Renderer opt-in | Default    | Renderer opt-in | Renderer opt-in | Avoid          | Avoid            |

Tables are Default in repository and plain-text-oriented scopes because aligned pipe tables remain readable in source and repository viewers commonly render them.

Tables carry Renderer opt-in status in generator scopes because Markdown parser extensions vary and a collapsed table damages the rendered page.

Task list markers stay Default across scopes because the source fallback remains an ordinary readable list and the language baselines already use `- [ ]` and `- [x]` as plain-text state markers.

Default means the marker may carry state in source, not that every renderer produces a checkbox.

Generator scopes avoid GitHub alert syntax by default because each generator has its own callout or admonition mechanism.

Emoji shortcodes stay Avoid even when a host renders them because Panther does not introduce emoji without an explicit request.

## Applying The Defaults

Apply the scope row after scope detection.

In a multi-project repository, resolve the nearest concrete scope for the target file and inherit that row.

Look for renderer evidence before using a Renderer opt-in feature: generator configuration, enabled parser extensions, project style rules, existing pages that use the feature deliberately, or an explicit user instruction.

Treat the feature as unavailable when evidence is absent and the rendered meaning matters.

Choose a plainer CommonMark structure instead, or ask the user when the feature is essential.

Use a bullet list instead of a pipe table when table support is uncertain.

Use a `Notes` section or explicit internal links instead of footnotes when footnote support is uncertain.

Use the generator's native admonition form instead of a GitHub alert when a generator scope needs a callout.

When emoji are explicitly requested and portability matters, prefer the Unicode character over a shortcode.

Never use these defaults to rewrite an existing document.

An existing table, task list, footnote, alert, strikethrough span, or emoji shortcode is part of the document's convention set.

Report a portability concern instead of normalizing it silently.

This file paraphrases the GitHub Flavored Markdown Specification version 0.29-gfm dated 2019-04-06, retrieved on 2026-12-26.
