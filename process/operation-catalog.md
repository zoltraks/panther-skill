# Operations Catalog

## Purpose

> **Scope:** Response contract for requests that ask for the skill's complete list of operations

> **Key items:** catalog triggers, canonical operations table, inline delivery, no caps

## When This Applies

The request names the skill and asks for the complete list of its operations: "list all operations", "show all capabilities", "what operations can this skill perform", "list everything this skill can do", or an equivalent declared in the `languages/` files.
A partial question - "can panther translate documents" - is answered directly, without the table.

## The Catalog

Reproduce this table inline, re-aligned to source width when the request's language changes the cell text.

| Operation                | Family    | What it covers                                                                  |
|--------------------------|-----------|---------------------------------------------------------------------------------|
| technical document       | Create    | general technical documentation that matches no narrower type                   |
| tutorial                 | Create    | learning-oriented lessons with visible step outcomes                            |
| how-to guide             | Create    | goal-oriented task guides for competent users                                   |
| reference                | Create    | dry lookup material, tables, and parameter lists                                |
| explanation              | Create    | discursive background, rationale, and trade-offs                                |
| project document         | Create    | specifications and solution designs                                             |
| rules document           | Create    | guidelines, standards, workflow rules                                           |
| agent instruction        | Create    | documents an AI agent executes                                                  |
| engineering standard     | Create    | coding standards by stack                                                       |
| format specification     | Create    | file format and protocol specifications                                         |
| article                  | Create    | prose, tutorials, course material                                               |
| quick note               | Create    | notes and drafts                                                                |
| message                  | Create    | announcements, memos, single-issue messages                                     |
| daily plan               | Create    | single-day planning documents                                                   |
| readme                   | Create    | repository READMEs: general, skill, application, library, cli, docs, collection |
| changelog                | Create    | version-grouped change records                                                  |
| contributing guide       | Create    | CONTRIBUTING.md contributor guides                                              |
| decision record          | Create    | architecture decision records with status lifecycle                             |
| proposal                 | Create    | RFCs and design proposals                                                       |
| project charter          | Create    | charters and project briefs                                                     |
| change request           | Create    | formal change requests to a governed baseline                                   |
| register or log          | Create    | risk, issue, stakeholder, assumption, change, backlog, lessons-learned          |
| status report            | Create    | periodic status, variance, and quality reports                                  |
| meeting minutes          | Create    | minutes and agendas                                                             |
| management plan          | Create    | management and subsidiary plans                                                 |
| work breakdown structure | Create    | WBS outlines and dictionaries                                                   |
| document edit            | Edit      | in-place edits honoring the document's own conventions                          |
| section insertion        | Edit      | sections added at canonical positions per type                                  |
| translation revision     | Revise    | minimal-diff corrections to an existing translation                             |
| document correction      | Correct   | in-place formatting, structure, grammar, style, and typo fixes                  |
| fidelity proposals       | Correct   | translation-fidelity findings proposed for approval, never applied              |
| voice rewrite            | Humanize  | fact-preserving revision so the document reads human-authored                   |
| scout decomposition      | Humanize  | parallel region drafts merged serially for large documents                      |
| table formatting         | Reformat  | source-width table alignment                                                    |
| comment alignment        | Reformat  | shared `#` comment column per plain-text block                                  |
| sentence splitting       | Reformat  | one sentence per logical line                                                   |
| prose reflow             | Reformat  | wrap, unwrap, and justify passes                                                |
| character normalization  | Reformat  | typographic characters to ASCII                                                 |
| safe replace             | Reformat  | word-boundary find and replace                                                  |
| dialect edits            | Reformat  | AsciiDoc and reStructuredText minimal edits                                     |
| yaml documents           | Edit      | `.yaml`/`.yml` files per `types/yaml-document.md`                               |
| english to polish        | Translate | en-pl direction rules and glossaries                                            |
| polish to english        | Translate | pl-en direction rules and glossaries                                            |
| english to german        | Translate | en-de direction rules and glossaries                                            |
| german to english        | Translate | de-en direction rules and glossaries                                            |
| polish to german         | Translate | pl-de direction rules and glossaries                                            |
| german to polish         | Translate | de-pl direction rules and glossaries                                            |
| english to french        | Translate | en-fr direction rules and glossaries                                            |
| french to english        | Translate | fr-en direction rules and glossaries                                            |
| english to spanish       | Translate | en-es direction rules and glossaries                                            |
| spanish to english       | Translate | es-en direction rules and glossaries                                            |
| document audit           | Audit     | findings with an optional fix plan                                              |
| translation audit        | Audit     | fidelity verdict against the source                                             |
| polish lint              | Audit     | calque and prose findings                                                       |
| describe                 | Describe  | consolidated inline descriptions, capped or floored                             |
| summary or brief         | Derive    | compression-tier documents derived from a source                                |
| supplement               | Derive    | documents continuing a parent's numbering                                       |
| layout discovery         | Discover  | document-layout census and scope classification                                 |
| skill adjustment         | Maintain  | changes to this skill repository                                                |
| knowledge transfer       | Maintain  | verified external-source knowledge adopted into owning Panther rule files       |
| session review           | Maintain  | session lessons harvested into the rule corpus                                  |
| enablement               | Enable    | bare-activation standby with version and operations table                       |
| self-update check        | Enable    | upstream check on working modes or explicit request                             |
| operations catalog       | Enable    | this table                                                                      |

## Response

Write in the language of the request - family and operation names render in that language while the `Family` column keeps its canonical grouping.
Close with one line inviting a task request.

## What Does Not Apply

- It is a query, not a document task: no task classification, parameter resolution, scope or encoding detection, repeated update check, file write, or target survey.
- Only the router and this file load - the table is canonical and is not rebuilt by rescanning the repository.
- The caps and floors of `process/describe-response.md` do not apply.
