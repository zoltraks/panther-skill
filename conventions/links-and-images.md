# Links And Images

## Purpose

> **Scope:** Rules for Markdown link text and image alternative text

> **Key items:** descriptive links, bare URLs, adjacent links, informative images, decorative images, context

These conventions apply when authoring or substantially revising links and images.

A minimal correction preserves an existing document's link style unless the request or a declared style rule covers accessibility or link cleanup.

## Link Text

Use short, unique, descriptive link text that makes sense out of context.

Prefer the destination page or heading title when it is concise, or a descriptive phrase that names the destination's purpose.

Do not use `here`, `click here`, `this`, `this page`, `read more`, or a bare pronoun as the meaningful link text.

Do not use the same link text for different destinations in one document.

Place the important words at the beginning of the phrase and keep the phrase shorter than a sentence.

When a link downloads a file, opens a new tab or application, jumps within the page, or otherwise behaves unexpectedly, say so beside the link.

Avoid adjacent links whose boundaries a reader cannot distinguish.

A URL may appear bare only when the document intentionally exposes the address as data, for example in an API example or a copyable command.

## Cross References

A cross-reference inside the same document uses the target heading's current title or a stable descriptive noun phrase.

Update cross-reference text when the destination heading changes.

A reference to generated or managed content uses the owner-specified label rather than inventing a synonym.

## Image Alternative Text

Every informative image carries concise alternative text that conveys the image's purpose in its context.

Alt text does not repeat a caption or adjacent prose word for word when that text already gives the same information.

A complex diagram carries concise alt text plus an equivalent explanation in nearby prose.

Do not put information that exists only in the image unless an equivalent text explanation accompanies it.

Do not use images of text, code, or terminal output when real text can carry the same content.

Use empty alt text (`![](path)` in Markdown or `alt=""` in HTML) only for purely decorative images or images whose information is fully redundant with adjacent prose.

Never omit the HTML `alt` attribute - without it, assistive technology may read the file name instead.

## Evidence

These rules paraphrase the Google developer documentation style guide pages on accessibility, cross-references, and images, retrieved on 2026-12-07.

Microsoft's accessibility guidance makes the same core distinction between meaningful descriptive text and decorative images.

The rules are editorial guidance, not a validator's proof that a document is accessible.
