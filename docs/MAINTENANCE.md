# Skill Maintenance

## Purpose

> **Scope:** Rules for extending, restructuring, and maintaining the panther-skill repository itself

> **Key items:** directory roles, file naming, registration contract, addition procedures, validation

These rules apply to the skill's own files, not to documents the skill produces.

Document production rules live in `principles/`, `process/`, `types/`, `languages/`, and `conventions/`.

Prose and formatting style for the skill's files lives in `docs/STYLE.md`.

The intake procedure for requests that target the skill itself - mode selection and the governing-file read set - lives in `process/skill-maintenance.md`.

## Change Coverage

Before applying a requested change, adjustment, improvement, or extension, check whether the need is already covered - fully or partially - by an existing rule, procedure, template, script, or registry entry elsewhere in the repository.

Extend or adjust the existing coverage rather than adding a parallel rule, and when more than one placement could hold the change, choose the one that keeps the corpus deduplicated and cheapest for the consuming agent to load.

## Directory Roles

| Directory       | Role                                                           |
|-----------------|----------------------------------------------------------------|
| `principles/`   | Non-negotiable authoring invariants                            |
| `process/`      | Document-production workflow and checklists                    |
| `types/`        | Per-document-type deltas on top of the language baseline       |
| `languages/`    | Per-language self-contained style baselines, one per ISO code  |
| `translations/` | Directional pair rules and per-industry translation glossaries |
| `scopes/`       | Per-project-layout organization and registration rules         |
| `conventions/`  | Cross-cutting encoding and Markdown dialect rules              |
| `templates/`    | Per-language document skeletons grouped by ISO code directory  |
| `scripts/`      | Canonical scripts: document production and skill maintenance   |
| `evals/`        | Behavioral regression prompts                                  |
| `platform/`     | Verified host-placement install notes                          |
| `docs/`         | Repository-governance documents for the skill itself           |

Root files govern the repository itself: `SKILL.md` (router), `AGENTS.md` (agent entry point), `README.md`, `LICENSE.md`, plus the `docs/` governance documents - `docs/STYLE.md`, `docs/VERSIONING.md`, `docs/MAINTENANCE.md`, `docs/SECURITY.md`, `docs/CONTRIBUTING.md`, and the `docs/README.md` index.

`work/` is gitignored research scratch outside the rule corpus.

Its content must not be promoted into tracked files without provenance review.

Keep rule files one level deep under their directory.

Do not nest subdirectories inside `types/`, `languages/`, `scopes/`, `conventions/`, `process/`, or `principles/`.

A new top-level rule directory also needs its name added to `KNOWN_DIRS` in `scripts/check-references.py` - references into unregistered directories still get checked, but a miss reports `UNKNOWN_FILE` instead of the known-directory verdict.

`docs/` is a governance directory excluded from rule-document scanning, not a rule directory - it stays out of `KNOWN_DIRS`.

`templates/` and `translations/` are the exceptions:
`templates/` groups skeletons one level deep under per-language directories (`templates/<code>/`), and `translations/` groups direction files one level deep under per-pair directories (`translations/<pair>/`).

## File Naming

Authored filenames are lowercase kebab-case. Conventional uppercase names stay exempt - `README.md`, `AGENTS.md`, `LICENSE.md`, and the governance documents under `docs/` - `STYLE.md`, `VERSIONING.md`, `MAINTENANCE.md`, `SECURITY.md`, `CONTRIBUTING.md`, `README.md`.

Procedure and rule documents carry at least two words in `<domain>-<role>` or `<verb>-<object>` form, keeping three or more words where meaningful - `process/`, `types/`, `scopes/`, `principles/`, `conventions/`, and `templates/` rule files follow it: `project-document.md`, `rules-document.md`, `article-text.md`.
A file named for a single unambiguous thing may keep one word - a language baseline `languages/<code>.md` named by its ISO 639-1 code, a translation pair file, or a fixture.

Language baselines are named `languages/<code>.md`, where `<code>` is the ISO 639-1 language code.

Each language file carries YAML frontmatter with `code`, `name`, and `native-name` fields.

Localized templates are named `templates/<code>/<type>-template-<code>.md` - the language code in the filename makes the variant self-describing.

Translation pair directories are named `translations/<pair>/` with ISO 639-1 codes ordered source to target.

Translation files inside a pair directory are named `translations/<pair>/<pair>-<category>.md`.

Direction rules use `translations/<pair>/<pair>-general.md`.

Glossaries use a stable category slug per subject (`software`, `project`, `finance`, `legal`, `medical`, `electrical`, `construction`) so the same subject keeps the same filename in every pair directory that carries it.

Tools are named `scripts/<verb>-<object>.py`, for example `detect-encoding.py` or `format-table.py`.

Document-production tools run in place - `python3 <skill-root>/scripts/<tool>.py <file>` - and are copied into working repositories under a `.tmp.` infix only when the skill root cannot be invoked.

## New Rule Files

Every new topic file must include at minimum:

- H1 title
- `## Purpose` section
- One or more main content sections

Files over 300 lines must also include a `## Contents` table.

## Registration Contract

Register every new rule file in its directory's `README.md` index with a line saying what it is, under the section matching its directory.

Keep registry lines single-line where the content allows - `SKILL.md` must stay under 500 lines, and the detail belongs in the registered file anyway.

List every new template pair in the matching `types/<type>.md` file as a `**Templates**` bullet list, see the Localized Resources rule in `docs/STYLE.md`.

Mirror every layout change in the `README.md` directory tree.

Renumber every `## Contents` table affected by line shifts and verify the result with `scripts/check-contents.py`.

Keep `evals/evals.json` prompts in sync with capabilities that change.

The file is two-space-indent JSON with literal UTF-8 and no `\u` escapes - patch it with a JSON-aware edit or a script that preserves indent, encoding, and the file's line endings, then check that `git diff` shows only the appended entries.

## External Examples

A change request may supply example documents, file paths, or project names to illustrate the requested behavior.

Never reference those supplied examples inside skill documents, scripts, templates, or evals - external material may not be reachable later, and real names or paths do not belong in the rule corpus.

Create the skill's own examples instead.

Keep them generic and anonymized - invented project names, placeholder paths, and synthetic content that demonstrates the same point without depending on anything outside this repository.

## Adding A Language

1. Create `languages/<code>.md` with frontmatter (`code`, `name`, `native-name`) and a full style baseline modeled on `languages/en.md`.
2. Create `templates/<code>/` with one `<type>-template-<code>.md` per document type.
3. Register both in the `languages/README.md` and `templates/README.md` indexes.
4. Extend the `**Templates**` list in every file under `types/`.
5. Declare the language's activation phrases with their English equivalents and its per-type section names inside `languages/<code>.md` - keep `SKILL.md` and the other rule files in English only.
6. Search the corpus for prior language-code enumerations and update every surface that names the set - rule tables, parameter surfaces, and router prose carry hard-coded code lists that must name the new language too:

   ```bash
   grep -rEn '(`en`|`pl`|`de`)|English, Polish' --include='*.md' --exclude-dir=work .
   ```

7. Update the `README.md` directory tree.

## Adding A Document Type

1. Create `types/<name>.md` following the existing type-file shape: Purpose blockquote, When To Use with a `**Templates**` list, Structure, Deltas From The Language Baseline, and a `## Section Names` requirement table marking each section `required`, `recommended`, `optional`, or `unusual` - `scripts/check-sections.py` reads this table.
2. Create `templates/<lang>/<name>-template-<lang>.md` for every language directory under `templates/`.
3. Register the type in `types/README.md` and add trigger phrases when needed - the `languages/<code>.md` activation tables carry the localized equivalents.
4. Add the type's localized section names to each `languages/<code>.md` section-name table so `check-sections.py --language` can match localized headings.
5. Update the `README.md` directory tree.

## Adding A Scope

1. Create `scopes/<name>.md` following the scope-file shape: Purpose blockquote, Detection, Directory Roles or layout table, Conventions, Document Types In This Scope.
2. Register the scope in `scopes/README.md` and add trigger phrases when needed.
3. Extend the Scope Detection table in `process/document-workflow.md` with the scope's signals.
4. Update the `README.md` directory tree.

## Adding A Tool

1. Create `scripts/<verb>-<object>.py`, standard library only unless the dependency is documented.
2. Keep it a self-contained single file - the `.tmp.` fallback copies a document-production tool alone into a working repository, where a shared helper module would not exist.
3. Under the `__main__` guard, reconfigure `sys.stdout` and `sys.stderr` with `errors="backslashreplace"`, and pass explicit `encoding=` and `errors=` to every `subprocess` text call - console and pipe output must survive legacy encodings.
4. Classify it in `scripts/README.md` as document-production (runs in place, `.tmp.`
   fallback) or skill-maintenance (runs from this repository only).
5. Register it in `scripts/README.md` and reference it from the workflow step where it runs.

## Adding A Translation Pair

1. Create `translations/<pair>/` with `<pair>-general.md` following the pair-file shape:
   Purpose blockquote, Loading Order, Style Adaptation, Locale Conventions, Vocabulary And Register, What Stays Untranslated, Terminology Resolution, Output Conventions.
2. Create the reverse pair directory `translations/<reverse-pair>/` with its own directional `general` file.
3. Register both pair directories in `translations/README.md`.
4. Update the `README.md` directory tree.

## Adding A Translation Glossary

1. Create `translations/<pair>/<pair>-<category>.md` following the glossary shape:
   Purpose blockquote, Domain Signals, Terminology, Context Forms, Calque Traps, Untranslated.
   The `<category>` slug must match the same subject's slug in every other pair directory.
2. Create the matching `translations/<reverse-pair>/<reverse-pair>-<category>.md` with its own directional tables and calque traps.
3. Register the category slug in `translations/README.md`.
4. Update the `README.md` directory tree.

## Validation After Changes

Run the skill-maintenance tools after every structural change:

```bash
python3 scripts/validate-skill.py .
python3 scripts/check-references.py .
python3 scripts/check-contents.py .
```

Run `python3 scripts/format-table.py <file>` on every file whose tables were touched.

Run `python3 scripts/validate-document.py <file>` on every edited rule document.

Exercise the prompts in `evals/evals.json` after changes that alter behavior.

The gate is manual by design: no CI pipeline or hook automation runs these checks, so the maintainer runs the full suite before each commit.

## Style Self-Audit

Run the checkers over every Markdown file outside `work/`:

- `python3 scripts/split-sentences.py <file> --paragraphs --check` - every sentence must be its own paragraph, per `docs/STYLE.md`.
- `python3 scripts/reflow-prose.py <file> --unwrap --check` - skill files keep prose on unwrapped logical lines.
- `python3 scripts/format-table.py <file> --check`
- `python3 scripts/align-comments.py <file> --check`
- `python3 scripts/validate-document.py <file>`
- `python3 scripts/validate-document.py <file> --payload-markdown` on documents carrying `markdown` example fences - a teaching example must pass the same checks it teaches.
- `python3 scripts/check-contents.py .` - Contents tables still anchor to real headings.

Skip the reflow check on `templates/` files, which are payload skeletons rather than instruction prose.

Produced documents never hard-wrap.

The intentional "Incorrect" example block in `conventions/plain-text-comments.md` carries the `<!-- align-comments: off -->` marker, so `align-comments.py --check` must pass clean on every shipped file - an unmarked flag is a defect, not expected noise.

## Versioning

The skill version lives in `SKILL.md` frontmatter under `metadata.version` and follows `docs/VERSIONING.md`.

Bump it by one patch with every change set that modifies skill document contents.

## File Encoding

Preserve the existing encoding of every file edited in this repository.

Line endings stay as found: an edit keeps the file's existing line-ending sequence, and a new file takes the sequence its neighboring files use in the working tree.

No tool converts line endings without an explicit request.

Scripts read and write with `newline=""` so the sequence passes through untouched.

A file-writing tool that saves its own sequence is followed by a restore.

Before the checks run, `git ls-files --eol` verifies tracked files and a byte count verifies untracked ones.

A shell `grep -c` for carriage returns can report false zeros, so it never stands in for the byte count.

Create new files in UTF-8 without BOM.
