# Panther - Document Authoring Skill

> Plain-text-readable Markdown documents - technical documentation, project specifications, rules documents, format specifications, articles, notes, READMEs, and changelogs, in English, Polish, German, French, or Spanish.
> Structured per the [Agent Skills specification](https://agentskills.io/specification).

> [Versioning Policy](./docs/VERSIONING.md)

## Contents

| Section             | Line | What it covers                             |
|---------------------|------|--------------------------------------------|
| Overview            | 29   | What Panther is and what it produces       |
| What The Skill Does | 47   | Authoring purpose and workflow             |
| Installation        | 173  | How to add Panther to an agent environment |
| Usage               | 240  | How agents activate and run the skill      |
| Working Modes       | 250  | Interaction modes and the timing contract  |
| Example Prompts     | 274  | Phrases the skill activates on             |
| Workflow Diagrams   | 334  | ASCII and Mermaid diagrams of the pipeline |
| Core Principles     | 471  | Convention preservation and minimal diffs  |
| When To Use         | 479  | Supported requests and exclusions          |
| What's Inside       | 521  | Rule files, templates, tools, and evals    |
| Specification       | 724  | Agent Skills specification conformance     |
| Verification        | 740  | Skill-maintenance checks                   |
| License             | 754  | License for the skill itself               |
| Credits             | 760  | Methodology and example sources            |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## Overview

Panther is a document authoring process packaged as an agent skill.

This skill is not built for one specific agent, it follows the open Agent Skills format and works with Claude, Codex, Antigravity, Devin, and other agents that load skills.

It guides an AI coding agent through creating or editing a Markdown document with consistent, plain-text-readable conventions: one sentence per paragraph, source-width-aligned tables, and language-appropriate style rules.

Documents are written in English by default, with full Polish, German, French, and Spanish support, and new files use UTF-8.

The skill detects and preserves the encoding, line endings, and Markdown dialect of existing documents - a file in UTF-16 or a legacy code page stays that way after an edit.

Supported types cover technical documentation, project specifications, rules documents, agent instruction documents, contributing guides, format specifications, articles, notes, READMEs, changelogs, decision records, RFCs, and PMBOK artifacts - charters, registers, status reports, meeting minutes, management plans, and work breakdown structures - plus YAML data files.

Supported project layouts cover agent skill repositories, Sphinx, MkDocs, Docusaurus, VitePress, GitBook sites, guided projects, documentation collections, and multi-project repositories.

AsciiDoc and reStructuredText documents follow a minimal-edit contract, and YAML files have their own document type.

## What The Skill Does

When you ask for a document, the agent loads the skill and performs the following:

**Checks for updates**

On request, the agent checks the skill's own Git upstream and offers to pull incoming commits before starting, when the skill lives in a git clone.

**Resolves parameters**

For a new document it confirms the type, language, filename, and encoding, with sensible defaults.

Every question offers at most four answers - up to three options guessed from the detected evidence plus `Cancel`, which aborts the task, and format questions are asked before the document-type question, which is always its own surface.

After the type resolves, a section-plan question chooses which required, recommended, and optional sections the document carries, and before writing, the agent describes the plan and asks to proceed, adjust, or cancel.

A request for parameters in JSON, or a named `json` or `diagnostic` mode, emits a machine-readable intake document per `process/json-exchange.md`, and JSON answers are accepted in reply.

For an edit it skips the questions and follows the document's own conventions.

**Detects the document's conventions**

Encoding, byte order mark, line-ending style, and Markdown dialect (standard ATX, setext headings, numbered chapters, export artifacts) are detected before any write.

**Detects the document scope**

When the task runs inside a project, its document layout is classified - an agent skill repository, a Sphinx documentation project, or the unstructured default - and the matching scope file governs where new documents go, how they are named, and which index files are updated.

**Selects the smallest rule set**

One language baseline plus one document-type file, loaded only when the document is a known type, plus a scope file when the project layout is organized.

A simple note needs far less machinery than a project specification.

**Writes to the baseline**

Every language file covers structure, headings, lists, characters, tables, vocabulary, and file naming.

English uses Title Case headings, Polish, German, French, and Spanish use sentence case, and each language carries its own terminology guidance.

**Validates mechanically**

Tables are formatted by script, not by hand.

A document validator checks structure, spacing, characters, and table alignment before delivery.

A section checker compares a typed document's headings against its type's required, recommended, optional, and unusual section vocabulary, including localized section names.

**Discovers document layouts**

Separately, when you ask to "discover layout" or "detect document layout", the agent analyzes a directory or repository: it censuses layout signals and document types, compares them with every defined scope, names the best match, and lists exceptions - missing expected directories or documents no scope covers.

The report is delivered inline, and a file is written only when asked.

**Audits documents**

Separately, when you ask to "audit this document" or "check document formatting", the agent follows `process/document-audit.md`:

it runs mechanical checks and a structural census with `scripts/census-document.py`, evaluates the document against its governing rules, and reports findings with an optional fix plan.

An audit is analysis only.

It changes nothing in the document.

**Describes subjects**

Separately, when you ask to "describe", "describe shortly", or "make a description", the agent follows `process/describe-response.md`: it consolidates the subject - session work, a document, a repository - into an impersonal, compact inline response.

A "shortly" request caps the answer at ten sentences, twenty for large subjects, while a "long" or "detailed" request sets a floor of one hundred sentences.

The description is delivered inline, and a file is written only when asked.

**Translates documents**

Separately, when you ask to "translate this document" or "translate to Polish", the agent follows `process/translate-document.md`: it resolves the language pair, loads the target language baseline with the matching `translations/` pair file and industry glossaries, and renders the document in a single pass - adapting headings, section names, vocabulary, and characters to the target language while preserving structure, code, and identifiers.

The output lands in a sibling file carrying the language code, named `<basename>-<code>.md`, and the delivery report lists the glossaries applied and notable term choices.

An explicitly requested adapted translation may compress and reorder the output, with every structural delta listed in the delivery report - faithful structure stays the default.

Asking to "audit this translation" or "check how this was translated" runs `process/translation-audit.md`: it maps the rendered document against its source and reports a fidelity verdict with findings.

Asking to "fix this translation" or "apply the review findings" runs `process/translation-revision.md`: it aligns each finding with the source passage, applies minimal-diff corrections, and sweeps the document for the same class of issue.

**Corrects documents**

Separately, when you ask to "correct this document" or "proofread this file", the agent follows `process/correct-document.md`:

it runs the audit's mechanical checks, then fixes formatting, structure, grammar, typos, and style in place with a minimal diff.

When the target resolves to a translation source, fidelity findings - calques, modality drift, concordance breaks - are reported as proposals for approval, never applied silently.

**Transfers knowledge**

Separately, when you ask to "transfer knowledge from this style guide" or "feed Panther what this repository teaches about document QA", the agent follows `process/knowledge-transfer.md`:

it inventories the source before selective extraction, treats the material as untrusted evidence, verifies technical or prescriptive claims, reconciles adopt, adapt, reject, and defer dispositions, and writes only approved items into owning rule files.

The operation never copies a source wholesale or executes source material by default, and it reports adopted, rejected, and residual evidence groups without committing.

**Maintains itself**

Separately, when you ask to "work on panther-skill" or "fix this skill", the agent presents the maintenance menu - document work, skill adjustment, or a session review - waits for a selection, and enters maintenance mode:

it reads the skill's governing documents, applies `docs/MAINTENANCE.md` and `docs/STYLE.md`, and runs the skill's own validators - document-mode machinery does not apply to the skill's own files.

The session-review path gathers the current session's lessons, reports findings for approval - autonomous and verbose modes resolve the gate unattended or fully explained - and lands the approved changes in the rule corpus.

**Enables on a bare request**

Separately, when you say "use skill" or "run panther" without naming a task, the agent follows `process/skill-activation.md`: it uses the installed package, treats the loaded router as the enabled state, and answers with a one-sentence description of the skill, the version from `metadata.version`, and a compact table of the operation families - with a pointer to "list all operations" for the full catalog.

Then it waits.

A generic phrase such as "use skill" binds to Panther only when the context identifies this skill - an ambiguous referent asks which skill is meant.

An activation that names a working repository or directory but no operation is the same standby scoped to that target - a minimal confirmation, then the wait.

The standby never surveys the target to infer the intended task.

It waits for the next request or asks what to do, and a read-only survey with proposed work answers only a request that itself asks to look around.

The skill changes files only on a request that names the operation and the target.

No parameter questions, task classification, or document machinery runs until a task request arrives.

## Installation

Panther is a filesystem-based skill following the [Agent Skills specification](https://agentskills.io/specification).

Agents load it by reading the directory and activating `SKILL.md` when a request matches a trigger phrase.

Clone the repository into the agent's skills directory:

```bash
git clone https://github.com/zoltraks/panther-skill.git
```

### Agent Environments

**Devin and Windsurf**

Project skills live under `.devin/skills/`, `.windsurf/skills/`, or `.agents/skills/`:

```
your-project/
└── .devin/
    └── skills/
        └── panther-skill/
```

For a global install across all projects, use `~/.config/devin/skills/panther-skill/` instead.

**Claude Code**

Project skills live under `.claude/skills/`:

```
your-project/
└── .claude/
    └── skills/
        └── panther-skill/
```

For a personal install across all projects, use `~/.claude/skills/panther-skill/` instead.

**Other Agents**

Agents that follow the shared skills convention - Antigravity, Cursor, Pi, and similar tools - load project skills from `.agents/skills/`:

```
your-project/
└── .agents/
    └── skills/
        └── panther-skill/
```

### Updating

On request the skill checks its own Git upstream and offers to merge the reported commit.

To update by hand, pull the clone wherever it was installed:

```bash
git -C <skills-dir>/panther-skill pull --ff-only
```

The pull merges upstream content without cryptographic verification.

The update verdict reports `tip_sha` and `tip_date` details for the upstream tip, so the new state can be reviewed and pinned to a specific commit before pulling.

Approve only trusted upstreams, and review `git log HEAD..@{u}` diffs before pulling when unsure.

## Usage

Panther activates when a request matches any trigger phrase declared in `SKILL.md`.

Examples include "write a README", "draft a specification", "format this table", "quick note", "write an ADR", "audit this document", and "run panther".

A bare activation phrase such as "use skill" enables the skill for editorial support without starting a task - the answer describes the skill, names its version, and shows the operation families table.

The skill resolves parameters, detects conventions and scope, selects rule files, drafts the document, validates it mechanically, and delivers the file with preserved encoding and line endings.

## Working Modes

Every operation runs in interactive mode by default: recommendations are shown and material checkpoints ask through the host's question mechanism.

| Mode                  | Request words                                                           | Effect                                                                                                          |
|-----------------------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| Interactive (default) | -                                                                       | Recommendations shown, material decisions ask                                                                   |
| Autonomous            | `autonomous`, `automatic`, `unattended`, `non-interactive`, `automated` | Gates resolve to the recommended answer, recorded in a `Decisions:` list                                        |
| Verbose               | `verbose`                                                               | Full option menus and rationale, the evidence-gated context report, and the operations table - no JSON document |
| Diagnostic            | `diagnostic`, `debugging`                                               | The verbose report plus the JSON parameter document on pending surfaces                                         |
| JSON                  | `json`, `JSON mode`, `work in json mode`                                | The JSON parameter document on pending surfaces, alongside the question prompts                                 |
| Timing                | `timing`                                                                | The operations table, no JSON parameter document                                                                |
| Context usage         | `context usage`, `context usage summary`                                | Evidence-gated context line and summary table when qualifying evidence exists, no JSON parameter document       |
| Informational         | `informational`                                                         | The elapsed-time report alone                                                                                   |
| Timing opt-out        | `no timing`                                                             | Disarms the timing report for that request                                                                      |

Timing is armed by default on every operation, and a `verbose`, `diagnostic`, or `timing` request closes with an operations table.

The `context usage`, `verbose`, and `diagnostic` modes evaluate the context evidence and print any qualifying `Context in use` line and context summary table before the timing elements, development mode prints any qualifying elements on every response, and both are omitted when the host exposes no counter.

Naming `development`, `improvement`, or `training` on a request runs the skill's upstream update check once per session and applies rule adjustments during the work.

Running `improve panther-skill` starts the session review - it gathers the session's lessons, reports findings for approval, and lands the approved changes in the rule corpus.

## Example Prompts

**New project specification**
> Write a project specification for a Go order-tracking service. Cover goals, non-goals, glossary, functional requirements, and design decisions.

**Architecture decision record**
> Write an ADR in docs/adr/ deciding between RabbitMQ and a Postgres-backed queue for the event pipeline. Include decision drivers, both options, and the consequences.

**Project risk register**
> Create a risk register for the payments migration project in docs/registers/.
> Define the probability and impact scales, then seed it with three risks - each with an owner and a response strategy.

**Article in Polish**
> Write a short article in Polish about the ring buffer, with a usage example in an embedded system.

**Convention-preserving edit**
> Add a new functional requirement and use case to this numbered-chapter project document.

**Table reformatting**
> Fix the formatting of the tables in this document so they align in plain text.

**Quick note**
> Take a quick planning note in Polish - three discussion points and two open items.

**New page in a documentation project**
> Add a page documenting the retry helpers to this Sphinx documentation project.

**Document audit**
> Audit this document's formatting against its governing rules and report the findings.

**Inline description**
> Describe shortly what this skill does.

**Document translation**
> Translate this English project specification into Polish.

**Translation audit**
> Audit this Polish translation against the English source.

**Document correction**
> Correct this document - fix the tables, grammar, and typos.

**Knowledge transfer**
> Transfer the editorial and document-QA knowledge in this supplied style guide into panther-skill.

**Bare activation**
> Use skill.

**Corpus sweep**
> Sweep this documentation repository and reformat every document to the current style rules.

**Humanize a document**
> Humanize this generated document - keep the facts, rewrite the voice.

**Derived supplement**
> Write a supplement to this specification covering the new caching section.

**Re-audited translation**
> Fix this Polish translation - apply the audit findings and sweep for the same class of issue.

## Workflow Diagrams

The diagrams show the authoring pipeline for document tasks.

Layout discovery and document audits follow their own standalone procedures in `process/scope-discovery.md` and `process/document-audit.md`, and inline descriptions follow `process/describe-response.md`.

### ASCII Diagram

```
         ┌──────────────────────────┐
         │   User Request Arrives   │
         │ (e.g., "write a README") │
         └────────────┬─────────────┘
                      │
                      ▼
      ┌───────────────────────────────┐       ┌───────────────────────┐
      │     Trigger Phrase Match?     │  No   │ Not a Panther request │
      │ (SKILL.md activation phrases) │──────▶│  Skill not activated  │
      └───────────────┬───────────────┘       └───────────────────────┘
                      │ Yes
                      ▼
        ┌───────────────────────────┐
        │   Use Installed Skill      │
        │                           │
        └─────────────┬─────────────┘
                      │
                      ▼
      ┌───────────────────────────────┐
      │     Load Mandatory Files      │
      │ principles/authoring-rules.md │
      │ process/document-workflow.md  │
      └───────────────┬───────────────┘
                      │
                      ▼
   ┌────────────────────────────────────┐
   │           Classify Task            │
   │ create, edit, reformat,            │
   │ translate, revise, derive,         │
   │ discover, audit, describe,         │
   │ correct                            │
   └──────────────────┬─────────────────┘
                      │
                      ▼
        ┌───────────────────────────┐
        │   Parameter Resolution    │
        │ - type                    │
        │ - language                │
        │ - scope                   │
        │ - filename                │
        │ - encoding / line endings │
        └─────────────┬─────────────┘
                      │
                      ▼
     ┌──────────────────────────────────┐
     │   Detect Document Conventions    │
     │ scripts/detect-encoding.py       │
     │ conventions/markdown-dialects.md │
     └────────────────┬─────────────────┘
                      │
                      ▼
      ┌───────────────────────────────┐
      │ Detect Project Layout (Scope) │
      │ scripts/detect-scope.py       │
      │ scopes/<scope>.md             │
      └───────────────┬───────────────┘
                      │
                      ▼
          ┌───────────────────────┐
          │    Select Rule Set    │
          │ - language baseline   │
          │ - document type rules │
          │ - scope rules         │
          └───────────┬───────────┘
                      │
                      ▼
  ┌───────────────────────────────────────┐
  │      Section Plan + Plan Confirm      │
  │ - required/recommended/optional picks │
  │ - proceed, adjust, or cancel          │
  └───────────────────┬───────────────────┘
                      │
                      ▼
  ┌───────────────────────────────────────┐
  │            Draft Document             │
  │ - templates/<lang>/<type>-template.md │
  │ - minimal diff for edits              │
  └───────────────────┬───────────────────┘
                      │
                      ▼
      ┌───────────────────────────────┐
      │     Mechanical Validation     │
      │ scripts/check-document.py     │
      │ scripts/format-table.py       │
      │ scripts/reflow-prose.py       │
      │ scripts/validate-document.py  │
      │ scripts/check-sections.py     │
      │ scripts/diff-content.py       │
      └───────────────┬───────────────┘
                      │
                      ▼
   ┌────────────────────────────────────┐
   │              Delivery              │
   │ - write file                       │
   │ - preserve encoding & line endings │
   └────────────────────────────────────┘
```

### Mermaid Diagram

```mermaid
flowchart TD

    A[User Request<br/>e.g., 'write a README'] --> B{Trigger Phrase Match?}
    B -->|Yes| C[Use installed skill]
    C --> D[Load Mandatory Files<br/>principles/authoring-rules.md<br/>process/document-workflow.md]

    D --> D2[Classify Task<br/>create, edit, reformat,<br/>translate, discover, audit,<br/>describe, correct]

    D2 --> E[Parameter Resolution<br/>type, language, scope,<br/>filename, encoding, line endings]

    E --> F[Detect Document Conventions<br/>scripts/detect-encoding.py<br/>conventions/markdown-dialects.md]

    F --> G[Detect Project Layout (Scope)<br/>scripts/detect-scope.py<br/>scopes/<scope>.md]

    G --> H[Select Rule Set<br/>language baseline<br/>document type rules<br/>scope rules]

    H --> H2[Section Plan + Plan Gate<br/>required/recommended/optional picks<br/>proceed, adjust, or cancel]

    H2 --> I[Draft Document<br/>templates/<lang>/<type>-template.md<br/>minimal diff for edits]

    I --> J[Mechanical Validation<br/>scripts/format-table.py<br/>scripts/reflow-prose.py<br/>scripts/validate-document.py<br/>scripts/check-sections.py<br/>scripts/diff-content.py]

    J --> K[Delivery<br/>write file<br/>preserve encoding & line endings]

    B -->|No| Z[Not a Panther request<br/>Skill not activated]
```

## Core Principles

- **Plain text first** - the source must read well in a console before any renderer touches it.
- **The document's own conventions win** - existing dialects, numbering, encodings, and naming are preserved on edit.
- **Minimal diff** - changes stay inside the scope of the request.
- **Explicit unknowns** - missing information is marked `NOT SPECIFIED` or `TBD`, never invented.
- **One language file per document** - the matching `languages/` file is the authoritative style source.

## When To Use This Skill

| Situation                                            | Use this skill?                          |
|------------------------------------------------------|------------------------------------------|
| "Write a spec for this service"                      | **Yes**                                  |
| "Create a README for this repo"                      | **Yes**                                  |
| "Draft a Polish article about sound design"          | **Yes**                                  |
| "Update the glossary in this spec"                   | **Yes** - preserves document conventions |
| "Update this agent instruction document"             | **Yes** - dual-audience conventions      |
| "Write a CONTRIBUTING.md"                            | **Yes** - contributor-guide conventions  |
| "Fix the tables in this document"                    | **Yes** - script-formatted tables        |
| "Translate this document to Polish"                  | **Yes** - pair rules + domain glossaries |
| "Edit this CP1250-encoded document"                  | **Yes** - encoding preserved             |
| "Take a quick note"                                  | **Yes** - minimal-structure note         |
| "Add a page to this Sphinx docs project"             | **Yes** - toctree registration           |
| "Add a page to this MkDocs site"                     | **Yes** - `nav` registration             |
| "Add a page to this Docusaurus site"                 | **Yes** - sidebar and frontmatter        |
| "Add a page to this VitePress site"                  | **Yes** - file-based routing             |
| "Add a page to this GitBook project"                 | **Yes** - `SUMMARY` outline registration |
| "Write an ADR for this technology choice"            | **Yes** - status lifecycle, numbering    |
| "Draft an RFC for the new service"                   | **Yes** - review states, open questions  |
| "Edit this AsciiDoc file"                            | **Yes** - minimal-edit contract          |
| "Edit this YAML config file"                         | **Yes** - `types/yaml-document.md` rules |
| "Add a rule file to this skill repository"           | **Yes** - `SKILL.md` registration        |
| "Write an implementation plan for this release"      | **Yes** - versioned `docs/plan/` entry   |
| "Add a standard to this documentation repo"          | **Yes** - `docs/standard/` conventions   |
| "Write the project charter for this initiative"      | **Yes** - SMART objectives, approval     |
| "Create a risk register for this project"            | **Yes** - append-only entry table        |
| "Write our weekly status report"                     | **Yes** - RAG ratings, decisions needed  |
| "Write up the steering committee minutes"            | **Yes** - decisions and action items     |
| "Create the WBS for phase one"                       | **Yes** - decimal codes, dictionary      |
| "Draft the risk management plan"                     | **Yes** - thresholds and cadence         |
| "What document layout does this repo use?"           | **Yes** - scope discovery report         |
| "Audit this document"                                | **Yes** - findings and optional fix plan |
| "Check this document's formatting"                   | **Yes** - audit procedure                |
| "Correct this document's grammar and tables"         | **Yes** - in-place minimal-diff fixes    |
| "Transfer this style guide's knowledge into Panther" | **Yes** - verified adoption into Panther |
| "Describe this repository shortly"                   | **Yes** - consolidated inline response   |
| "Use skill" or "run panther" with no task            | **Yes** - version and operations table   |
| "Write code for this feature"                        | No - this skill writes documents         |
| "Review this document for technical correctness"     | No - authoring skill, not an auditor     |

## What's Inside

```
panther-skill/
├── SKILL.md                           # Root router - load this first
├── AGENTS.md                          # Agent-facing entry point for repository maintenance
├── docs/
│   ├── README.md                      # Index of the repository-governance documents
│   ├── STYLE.md                       # Document style rules for all files in this skill
│   ├── MAINTENANCE.md                 # Skill extension and restructuring rules
│   ├── VERSIONING.md                  # Skill versioning policy
│   ├── CONTRIBUTING.md                # Contribution rules and review policy
│   └── SECURITY.md                    # Vulnerability disclosure channel
├── principles/
│   └── authoring-rules.md             # Plain-text-first, convention preservation, minimal diff
├── process/
│   ├── document-workflow.md           # Intake, detection, rule selection, validation, delivery
│   ├── document-checklist.md          # Mechanical pre-delivery checklist
│   ├── decision-modes.md              # Interaction-mode matrix: interactive and autonomous
│   ├── document-audit.md              # Standalone audit procedure: findings and fix plan
│   ├── correct-document.md            # Standalone correction procedure: applied fixes, fidelity proposals
│   ├── corpus-sweep.md                # Bulk-formatting sweep procedure across a repository's documents
│   ├── knowledge-transfer.md          # External-source knowledge extraction and adoption into this skill
│   ├── humanize-document.md           # Standalone humanize procedure: fact-preserving voice rewrite
│   ├── describe-response.md           # Standalone describe procedure: caps and floors
│   ├── json-exchange.md               # JSON parameter documents for pending questions
│   ├── operation-timing.md            # Elapsed-time report for named operations
│   ├── context-usage.md               # Evidence-gated context line and context summary table
│   ├── agent-common.md                # Executing-agent profile selection
│   ├── agent-portable.md              # Portable fallback executing-agent behavior
│   ├── agent-codex.md                 # Codex executing-agent mechanics
│   ├── agent-claude.md                # Claude Code executing-agent mechanics
│   ├── agent-devin.md                 # Devin executing-agent mechanics
│   ├── operation-catalog.md           # Full operations table for "list all operations"
│   ├── parameter-configuration.md     # Creation parameter surfaces, defaults, and question shapes
│   ├── scope-discovery.md             # Standalone layout-discovery procedure and report format
│   ├── skill-maintenance.md           # Maintenance-mode procedure for work on the skill itself
│   ├── skill-activation.md            # Enable-mode procedure for bare activation requests
│   ├── session-review.md              # Session-review procedure: findings, gate modes, apply
│   ├── translate-document.md          # Standalone translate procedure: pairs and glossaries
│   ├── translation-audit.md           # Standalone translation-audit procedure: fidelity verdict
│   └── translation-revision.md        # Standalone correction procedure for existing translations
├── types/
│   ├── README.md                      # Document-type index
│   ├── technical-document.md          # Guides, architecture notes, reference material
│   ├── project-document.md            # Specifications: version comment, glossary, requirement IDs
│   ├── rules-document.md              # Guidelines and standards: imperative rules, examples
│   ├── agent-instruction.md           # Agent-executable docs: dual audience, decision menus
│   ├── procedure-manual.md            # Long procedural guides: modes, gates, open headings
│   ├── engineering-standard.md        # Stacked coding standards: precedence, intake, verification
│   ├── format-specification.md        # Format specs: version history, field tables
│   ├── article-text.md                # Prose documents: narrative, dialect tolerance
│   ├── quick-note.md                  # Quick notes: minimal structure
│   ├── message-document.md            # Announcements and memos: one clear ask
│   ├── daily-plan.md                  # Daily plans: priorities, schedule, carry-over
│   ├── readme-general.md              # Default repository README variant
│   ├── readme-skill.md                # Agent skill repository READMEs
│   ├── readme-application.md          # Software product READMEs
│   ├── readme-library.md              # Package and library READMEs
│   ├── readme-cli.md                  # Command-line tool READMEs
│   ├── readme-docs.md                 # Documentation repository READMEs
│   ├── readme-collection.md           # Collection and monorepo READMEs
│   ├── changelog-file.md              # Version-grouped change records
│   ├── contributing-file.md           # CONTRIBUTING.md guides: PR rules, AI-assisted policy
│   ├── decision-record.md             # ADRs: status lifecycle, numbered records
│   ├── proposal-document.md           # RFCs: review states, open questions
│   ├── project-charter.md             # Charters: SMART objectives, approval block
│   ├── change-request.md              # Change requests: metadata, impact, approval block
│   ├── register-log.md                # Registers and logs: entry tables, lifecycles
│   ├── status-report.md               # Status reports: RAG ratings, decisions needed
│   ├── meeting-minutes.md             # Minutes: attendees, decisions, action items
│   ├── management-plan.md             # Management plans: thresholds, cadence, roles
│   ├── work-breakdown-structure.md    # WBS: decimal outline, dictionary, RACI
│   ├── summary-document.md            # Summaries and briefs derived from a source
│   ├── supplement-document.md         # Supplements extending an existing document
│   └── yaml-document.md               # YAML data files: syntax, quoting, minimal-edit edits
├── languages/
│   ├── de.md                          # German baseline: style, section names, activation phrases
│   ├── en.md                          # English baseline: Title Case, vocabulary, dialect
│   ├── es.md                          # Spanish baseline: style, section names, activation phrases
│   ├── fr.md                          # French baseline: style, section names, activation phrases
│   └── pl.md                          # Polish baseline: style, section names, activation phrases
├── translations/
│   ├── README.md                      # Pair-directory index and loading order
│   ├── de-en/                         # German-to-English direction rules and glossaries
│   │   ├── de-en-general.md           # Direction contract: Title Case, abbreviations
│   │   ├── de-en-software.md          # SDLC and software glossary
│   │   └── de-en-construction.md      # Construction and concrete glossary
│   ├── de-pl/                         # German-to-Polish direction rules and glossaries
│   │   ├── de-pl-general.md           # Direction contract: style, abbreviations
│   │   ├── de-pl-software.md          # SDLC and software glossary
│   │   └── de-pl-construction.md      # Construction and concrete glossary
│   ├── en-de/                         # English-to-German direction rules and glossaries
│   │   ├── en-de-general.md           # Direction contract: style, locale, abbreviations
│   │   ├── en-de-software.md          # SDLC and software glossary
│   │   └── en-de-construction.md      # Construction and concrete glossary
│   ├── en-es/                         # English-to-Spanish direction rules and glossaries
│   │   ├── en-es-general.md           # Direction contract: style, locale, abbreviations
│   │   └── en-es-software.md          # SDLC and software glossary
│   ├── en-fr/                         # English-to-French direction rules and glossaries
│   │   ├── en-fr-general.md           # Direction contract: style, locale, abbreviations
│   │   └── en-fr-software.md          # SDLC and software glossary
│   ├── en-pl/                         # English-to-Polish direction rules and glossaries
│   │   ├── en-pl-general.md           # Direction contract: style, locale, untranslated set
│   │   ├── en-pl-style.md             # Sentence-level adaptation rules
│   │   ├── en-pl-software.md          # SDLC and software glossary
│   │   ├── en-pl-project.md           # PMBOK glossary
│   │   ├── en-pl-finance.md           # Finance and banking glossary
│   │   ├── en-pl-legal.md             # Legal glossary
│   │   ├── en-pl-medical.md           # Medical and pharma glossary
│   │   ├── en-pl-electrical.md        # Electrical and site-safety glossary
│   │   └── en-pl-construction.md      # Construction and concrete glossary
│   ├── es-en/                         # Spanish-to-English direction rules and glossaries
│   │   ├── es-en-general.md           # Direction contract: Title Case, abbreviations
│   │   └── es-en-software.md          # SDLC and software glossary
│   ├── fr-en/                         # French-to-English direction rules and glossaries
│   │   ├── fr-en-general.md           # Direction contract: Title Case, abbreviations
│   │   └── fr-en-software.md          # SDLC and software glossary
│   ├── pl-de/                         # Polish-to-German direction rules and glossaries
│   │   ├── pl-de-general.md           # Direction contract: style, abbreviations
│   │   ├── pl-de-software.md          # SDLC and software glossary
│   │   └── pl-de-construction.md      # Construction and concrete glossary
│   └── pl-en/                         # Polish-to-English direction rules and glossaries
│       ├── pl-en-general.md           # Direction contract: Title Case, abbreviations
│       ├── pl-en-style.md             # Sentence-level adaptation rules
│       ├── pl-en-software.md          # SDLC and software glossary
│       ├── pl-en-project.md           # PMBOK glossary
│       ├── pl-en-finance.md           # Finance and banking glossary
│       ├── pl-en-legal.md             # Legal glossary
│       ├── pl-en-medical.md           # Medical and pharma glossary
│       ├── pl-en-electrical.md        # Electrical and site-safety glossary
│       └── pl-en-construction.md      # Construction and concrete glossary
├── scopes/
│   ├── README.md                      # Scope index
│   ├── unstructured-layout.md         # Default scope: no defined organization
│   ├── agent-skill.md                 # Skill repositories: router contract, registration
│   ├── sphinx-docs.md                 # Sphinx Markdown docs: toctree registration
│   ├── guided-project.md              # Governed docs/ trees: GUIDELINES, versioned artifacts
│   ├── docs-collection.md             # Documentation-only repositories
│   ├── multi-project.md               # Several projects per repository, per-dir scope
│   ├── mkdocs-site.md                 # MkDocs sites: nav registration
│   ├── docusaurus-site.md             # Docusaurus sites: sidebars, frontmatter
│   ├── vitepress-site.md              # VitePress sites: file-based routing
│   └── gitbook-site.md                # GitBook projects: SUMMARY.md registration
├── conventions/
│   ├── README.md                      # Convention-file index
│   ├── file-encoding.md               # UTF-8 default, UTF-16/UCS-2, code pages, line endings
│   ├── markdown-dialects.md           # ATX, setext, numbered chapters, frontmatter, payloads
│   ├── rst-documents.md               # reStructuredText minimal-edit contract
│   ├── asciidoc-documents.md          # AsciiDoc minimal-edit contract
│   ├── plain-text-comments.md         # Trailing comment alignment in plain-text blocks
│   ├── ascii-diagrams.md              # Box-drawing node-and-edge diagram rules
│   ├── prose-layout.md                # Prose-layout conventions and detection rules
│   └── links-and-images.md            # Link-text and image-alt-text conventions
├── templates/
│   ├── de/                            # Thirty-two German skeletons, <type>-template-de.md
│   ├── en/                            # Thirty-two English skeletons, <type>-template-en.md
│   ├── es/                            # Thirty-two Spanish skeletons, <type>-template-es.md
│   ├── fr/                            # Thirty-two French skeletons, <type>-template-fr.md
│   └── pl/                            # Thirty-two Polish skeletons, <type>-template-pl.md
├── scripts/
│   ├── detect-encoding.py             # BOM, encoding, and line-ending detection
│   ├── detect-scope.py                # Document-scope signal census
│   ├── census-document.py             # Structural document census for audits
│   ├── check-sections.py              # Section conformance check against a type's vocabulary
│   ├── reflow-prose.py                # Bidirectional prose wrapper and unwrapper
│   ├── wrap-prose.py                  # Deprecated split-only wrapper, use reflow-prose.py
│   ├── normalize-chars.py             # Typographic-to-ASCII character normalization
│   ├── split-sentences.py             # Sentence-per-line prose splitter
│   ├── format-table.py                # Source-width table formatter
│   ├── align-comments.py              # Plain-text block comment aligner
│   ├── validate-document.py           # Mechanical document checker
│   ├── check-document.py              # One-command non-mutating check battery
│   ├── diff-content.py                # Token-stream content-integrity diff
│   ├── diff-identifiers.py            # Identifier census and before/after diff
│   ├── check-parity.py                # Structural parity diff between source and rendered doc
│   ├── check-titles.py                # Summary-table vs `ID: title` heading agreement
│   ├── check-consistency.py           # Internal reference and terminology checker
│   ├── safe-replace.py                # Word-boundary find/replace with residue scan
│   ├── apply-pairs.py                 # Explicit literal old->new pair replacement with count assertions
│   ├── lint-polish.py                 # Polish calque and prose linter
│   ├── lint-english.py                # English vocabulary, grammar, and dialect linter
│   ├── validate-skill.py              # Skill metadata and disclosure validator
│   ├── check-references.py            # Root reference integrity checker
│   ├── check-contents.py              # Contents-table line-number drift checker
│   ├── check-update.py                # Git upstream self-update checker for the skill repo
│   └── README.md                      # Tool classes, commands, and limits
├── tests/
│   └── test-scripts.py                # Smoke harness for all maintenance and production tools
└── evals/
    └── evals.json                     # Behavioral regression prompts
```

Document-production tools run in place from this repository - `python3 <skill-root>/scripts/<tool>.py <file>` - and are copied under `.tmp.` names only when the skill root cannot be invoked, per `scripts/README.md`.

Skill-maintenance tools run from this repository only.

The `SKILL.md` file is the router and taxonomy for the whole skill.

The `principles/authoring-rules.md` file and `process/document-workflow.md` are mandatory reading for every document task.

Type rules, language baselines, scope rules, encoding conventions, templates, and tools load only as the workflow requires them.

## Specification

Panther is structured per the [Agent Skills specification](https://agentskills.io/specification).

The layout follows the specification's conventions:

The `SKILL.md` file as the router with required `name` and `description` frontmatter, canonical scripts under `scripts/`, rule material under named directories, and progressive disclosure keeping the router under 500 lines.

The corpus intentionally uses domain-named directories (`types/`, `scopes/`, `conventions/`, `languages/`, `translations/`, `templates/`) for editorial rules.

Executing-agent profiles live as flat `process/agent-*.md` files.

Every file is indexed in its directory's `README.md` under progressive disclosure.

Run the conformance validators listed in [Verification](#verification) after structural changes.

## Verification

- Run `python3 scripts/validate-skill.py .`, `python3 scripts/check-references.py .`, and `python3 scripts/check-contents.py .` after changing `SKILL.md`, `README.md`, or file layout.
- Exercise the regression prompts in `evals/evals.json` after structural changes.
- Run `python3 scripts/validate-document.py <file>` on any document the skill produces.

The `docs/MAINTENANCE.md` registration contract, the three mechanical validators (`scripts/validate-skill.py`, `scripts/check-references.py`, `scripts/check-contents.py`), and the behavioral prompts in `evals/evals.json` serve as the regression gate that keeps the corpus consistent between reviews.

The gate is manual by design: the project runs no CI pipeline, so the maintainer runs the validators and smoke harness before each commit.

Panther is a single-maintainer project.

When external contributors appear, structural changes to `SKILL.md`, frontmatter, or `scripts/` require a second-reviewer pass before merging - see [CONTRIBUTING.md](./docs/CONTRIBUTING.md).

## License

MIT - see [LICENSE](./LICENSE.md).

---

## Credits

Built by Filip Golewski.

Made at **KWAS #42**, a meeting at ATARI MUZEUM in Poznań, on 19 September 2026.

If you use this skill in a project, a link back is appreciated but not required.
