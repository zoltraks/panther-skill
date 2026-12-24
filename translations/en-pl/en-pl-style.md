# English To Polish Sentence Style

## Purpose

> **Scope:** Sentence-level adaptation rules for rendering a document from English into Polish

> **Key items:** aspect and voice, actor verbs, report-register verb choice, fixed idioms, correlative frames, enumeration punctuation, hedged verdicts, meaning over word order, metaphors resolved to function, modality, conditions, enumeration logic, imperative voice, verbs before nominalizations, participial openers

This file governs how English sentences reshape into natural Polish at the clause level.

`translations/en-pl/en-pl-general.md` covers document-level style adaptation - this file covers how a single sentence is built.

## Contents

| Section                         | Line | What it covers                           |
|---------------------------------|------|------------------------------------------|
| When To Load                    | 37   | Loading order inside translate and audit |
| Aspect And Voice                | 43   | Resultative versus stative passive       |
| Actor And Verb Choice           | 55   | Personification and actor verbs          |
| Fixed Idioms                    | 81   | Idiom-to-phrase mappings                 |
| Correlative Frames              | 90   | Paired conjunctions                      |
| Enumeration Punctuation         | 96   | Comma use inside enumerations            |
| Dash Splices                    | 104  | Clause splices that read as calques      |
| Hedged Verdicts                 | 121  | Report hedging constructions             |
| Meaning Over Word Order         | 127  | Meaning priority over surface order      |
| Metaphors Translate By Function | 143  | Resolving metaphors to their function    |
| Modality                        | 153  | Obligation, permission, recommendation   |
| Conditions And Exceptions       | 168  | Conditional and exception markers        |
| Enumeration Logic               | 174  | Shared-verdict enumeration rules         |
| Imperative Voice                | 189  | Command mood rendering                   |
| Verbs Before Nominalizations    | 205  | Verb preference over noun forms          |
| Calque Classes                  | 219  | Systematic literal-translation defects   |
| Example                         | 230  | Correct and incorrect sample             |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## When To Load

Load this file on every English to Polish translate task, after `translations/en-pl/en-pl-general.md` and before the matching industry glossaries, per `process/translate-document.md`.

Load it on English to Polish translation audits as well, per `process/translation-audit.md`.

## Aspect And Voice

An English present passive that reports a completed outcome renders as the Polish perfective resultative - `the variant is rated the weakest` becomes `wariant został oceniony jako najsłabszy`, not `wariant jest oceniony`.

The stative `jest` + passive participle is reserved for standing or recurring conditions - `jest wymagany`, `jest zachowana`, `jest opisana` - where the source describes a state that holds now rather than a finished verdict.

When the English source is ambiguous, the document's frame decides - a report delivering an evaluation uses the resultative, a specification stating a continuing rule uses the stative.

The same rule covers other completed outcomes the passive reports - `the file was removed` and `the entry was added` render `plik został usunięty` and `wpis został dodany`.

A source passive that assigns the informing or acting role stays passive in Polish - `you will be told X` renders `zostaniesz poinformowany o X`, never `powiesz X`, which swaps the actor and the recipient and changes the meaning.

## Actor And Verb Choice

The personification rule in `translations/en-pl/en-pl-general.md` applies - artifacts do not act, persons and tools do.

An artifact as subject carries only a state verb - `zawiera`, `obejmuje`, `wykazuje`, `wymaga`, `dostarcza`, `nazywa` - or the passive of a true action.

Verbs that make an artifact an actor are always wrong - `reguły rządzą plikami`, `plik orkiestruje proces`, `dowody wygrywają`, `blok wtóruje nawigacji` - render them as `reguły obowiązują w tych plikach`, `plik określa przebieg procesu`, `pierwszeństwo mają informacje ustalone na podstawie repozytorium`, and `blok powtarza odnośniki nawigacyjne`.

Report-register verbs map by meaning, not by word shape:

| English verb                 | Polish rendering          |
|------------------------------|---------------------------|
| shows / demonstrates         | `wykazuje`                |
| records / registers an entry | `rejestruje`              |
| notes / remarks              | `odnotowuje` / `zauważa`  |
| documents                    | `dokumentuje`             |
| recommends                   | `zaleca`                  |
| flags / marks                | `oznacza` / `sygnalizuje` |
| classifies                   | `klasyfikuje`             |

`rejestruje` is reserved for writing an entry into a register or a log.

A claim of conformance or a reported result renders `wykazuje` - `the variant records conformance with the specification` becomes `wariant wykazuje zgodność ze specyfikacją`, never `rejestruje zgodność`, because nothing is entered into a register.

A document's stated purpose renders as a function description, not a service verb - `this document serves two audiences` becomes `dokument jest przeznaczony dla dwóch grup odbiorców` or `dokument stanowi przewodnik dla`, never `dokument obsługuje odbiorców`.

## Fixed Idioms

Several `pod` phrases are fixed Polish idioms that are never rewritten under the calque rule - `pod opieką`, `pod kątem`, `pod względem`, `pod warunkiem`, `pod presją`, `pod kontrolą`, `pod adresem`, `pod hasłem`, `pod nazwą`, `pod postacią`.

The `pod (katalogiem)` row in the `languages/pl.md` vocabulary table covers locative placement only.
The `under the directory` rendering `pod katalogiem` is the calque the rule forbids.

An idiom keeps `pod` even where a different preposition would also be legal - `assessed under the aspect of` correctly renders `oceniona pod kątem`.

## Correlative Frames

A correlative frame opening a content clause takes a comma before the clause word - `polega na tym, gdzie`, `sprowadza się do tego, że`, `wynika z tego, który` - never `polega na tym gdzie`.

The comma belongs after the frame word `tym` or `tego`, not before it.

## Enumeration Punctuation

A comma-separated enumeration of noun phrases is legal Polish - the bare-comma ban in `languages/pl.md` targets independent clauses only.

An enumeration longer than four members or carrying nested items moves into a bullet list only when the requested fidelity permits structural adaptation.

A faithful translation keeps a source inline enumeration inline - the baseline's bullet-list preference never overrides one-to-one structure by itself.

## Dash Splices

A spaced hyphen joining two independent clauses in the English source does not transfer - split the pair into two sentences.

`The file must exist - a missing file stops the run` splits into `Plik musi istnieć.` and `Brak pliku przerywa uruchomienie.` - never `Plik musi istnieć - brak pliku przerywa uruchomienie`.

The same split applies when the second half is an imperative or an apposition the reader must act on.
For example, `check the marker - it carries the date` splits into `Sprawdź znacznik.` and `Znacznik zawiera datę.`

The spaced hyphen stays legal for the functions `languages/pl.md` assigns it - an apposition or enumeration introducer, a paired parenthetical, a label definition in the `- **Term** - value` pattern, a cross-reference such as `- zobacz "Rozdział 4"`, and table cells.

A standalone second clause after ` - ` is never one of those.

When in doubt, read the right half aloud as a sentence and split on the period.

In a structural translation the split adds a target line the source does not have and breaks line-count parity. Prefer a single-sentence restructuring with a conjunction (`przy czym`, `a`, `natomiast`) when it stays natural, and split only when no one-sentence form preserves the meaning.

## Hedged Verdicts

Preserve the hedging level of the source - `the strongest candidate` renders `najmocniejszy wariant`, `arguably` renders `prawdopodobnie` or `można uznać`, and a hedged claim is never upgraded into a plain claim.

A comparative verdict keeps its comparative frame - `the fallback option` renders `wariant zapasowy` or `wariant awaryjny`, not `jedyny wariant`.

## Meaning Over Word Order

Translate the meaning of the whole sentence, not the English syntax.

English word order carried into Polish produces calques like `rozstrzygnij rolę do ścieżki` or `nazwany po zapisie zmiany`.

Render the intent instead - `przypisz rolę do rzeczywistej ścieżki`, `o nazwie odpowiadającej dokumentowi zmiany`.

An English adjective is not a Polish adjective guarantee - `phases are revisitable` renders `do poszczególnych faz można powracać`, not `fazy są odtwarzalne`, and `stretched to target length` renders `nie wydłużaj pliku na siłę`, not `plik jest dopychany do docelowej długości`.

An English `for` does not always render `dla` - `rules for testing` renders `zasady testowania` or `reguły dotyczące testów`, matching the relation the noun carries.

An English `with` resolves the same way - `complete the run with zero warnings` renders `zakończ przebieg bez ostrzeżeń`, not `z zerową liczbą ostrzeżeń`.

After replacing a noun with a different Polish term, propagate gender, number, and case through the whole phrase - swapping `przyrost` for `partia` re-genders every adjective and pronoun that refers to it (`spójna partia`, not `spójny partia`).

## Metaphors Translate By Function

An English metaphor renders its Polish function, not its image - `clean seams` becomes `jasno określone punkty rozszerzeń`, `thin router` becomes `krótki plik kierujący do zasad`, and `frame budget` becomes `czas jednej ramki`.

Where a metaphor names the result a check requires, take the criteria from the document's own instructions - `until the increment is clean` renders `aż dana partia zmian nie będzie powodowała błędów ani ostrzeżeń` when the document defines clean as zero errors and warnings.

Never invent criteria the source does not state.

A named technical pattern keeps its canonical name with a Polish gloss - `god classes` renders `klasy skupiające zbyt wiele zadań (God Class)` and `feature envy` renders `metody nadmiernie korzystające z danych innych klas (Feature Envy)` - a literal image such as `klasy boskie` erases the recognized name.

## Modality

Preserve the strength of normative language exactly:

| English  | Polish            |
|----------|-------------------|
| must     | `musi` / `należy` |
| must not | `nie wolno`       |
| should   | `powinien`        |
| may      | `może`            |

Never upgrade a recommendation into an obligation, a permission into a requirement, or a ban into a suggestion.

Word order follows Polish grammar, not the English model - `the document must not be used` renders `nie wolno wykorzystywać tego dokumentu`, not `dokument ten nie wolno wykorzystywać`.

## Conditions And Exceptions

Conditions and exceptions map one-to-one - `only` renders `tylko` or `wyłącznie`, `unless` renders `chyba że`, `when` renders `gdy`, `if` renders `jeśli`, and `otherwise` renders `w przeciwnym razie`.

`chyba że` and `jeśli` are not interchangeable - `chyba że` introduces the sole exception that flips the rule, `jeśli` introduces a condition.

## Enumeration Logic

An `or` enumeration under no negation renders `lub` - `ani` is legal only where the source already negates the scope (`nie ... ani`, `neither ... nor`).

`A source, configuration, test, or toolchain change invalidates the result` renders `zmiana kodu źródłowego, konfiguracji, testów lub zestawu narzędzi unieważnia wynik` - never `zmiana ... testów, zależności ani łańcucha narzędzi`, where the stray `ani` reads as if the last item were exempted or the list were under negation.

The Polish rendering never gains a negation the source lacks and never loses one the source carries.
Check every `nie` and `ani` in the output against the source's polarity.

A named entity keeps its kind.

A `file` renders `plik`, never `katalog`, and a `directory` renders `katalog`, never `plik` - substituting the container kind changes what the instruction tells the reader to produce or inspect.

Quantifier scope is preserved - `each` and `every` render `każdy`, `all` renders `wszystkie`, `at least` / `at most` render `co najmniej` / `co najwyżej` - a dropped or weakened quantifier silently widens or narrows the rule.

## Imperative Voice

Instruction sentences use the imperative mood consistently - `przeczytaj`, `utwórz`, `sprawdź`, `zapisz`.

Description sentences use the indicative.

A step or stage label names the step rather than instructing, so it takes the nominal form - `Spójny przyrost`, not `Zrealizuj spójny przyrost` - while the instruction sentences inside the step keep the imperative.

Never alternate between the infinitive, the imperative, and impersonal constructions inside one instruction set.

Prefer verb-first imperative order, mirroring the English `verb + object` flow - `Zapisuj skonfigurowane szczegóły w dokumencie nadrzędnym` over the object-fronted `Skonfigurowane szczegóły zapisuj w dokumencie nadrzędnym`.

Object fronting stays acceptable when it gives deliberate emphasis or marks a topic shift.

Second-person pronouns stay lowercase inside a sentence - `cię`, `tobie`, `twój`, never `Cię` or `Twój`.

## Verbs Before Nominalizations

Prefer a verb over a stacked nominalization - `ustal lokalizację`, `przypisz rolę`, `zapisz wynik`, `sprawdź zgodność`, not `dokonaj ustalenia lokalizacji` or `zestaw określony wstępnie przez wybory`.

An English `the set determined by X` renders `zestaw wynikający z X`.

The same preference covers copula nominalizations - `X is not proof that Y` renders `X nie dowodzi tego, że Y`, not `X nie jest dowodem, że Y`.

Prefer explicit `nie` negation over a heavier negative adjective where both work - `weryfikacja nie jest potrzebna` reads cleaner than `weryfikacja jest zbędna` and keeps the source's negation visible.

A clause opened by an adverbial participle takes a comma after it - `Wnosząc wkład, zgadzasz się`, `Odwołując się do standardu, utwórz sekcję`.

The comma belongs after the participle clause, before the main clause verb.

## Calque Classes

Machine and literal translations produce the same defect classes in every document - a review or a self-check sweeps for every class, not only for forms a glossary row names.

- **Wrong-sense noun** - a polysemous English term rendered by its wrong Polish sense: an `endpoint` is a `punkt końcowy` or the loanword `endpoint`, never `koniec`, which means the end of a thing, and a suppressed item or exemption renders `pominięte` / `pominięcie`, never `wyciszenie` / `zwolnienie`.
- **Calqued compound** - an English compound glued into a Polish lookalike: `hardening` renders `zabezpieczenia` as a noun and `wzmocniony` / `wzmocniona` as a participle, never `utwardzenie` or `wzmocnienie`, and `layering` renders `podział na warstwy`, never `warstwowość`.
- **Physical verb on abstract content** - `carries`, `ships`, or `contains` naming what an artifact holds renders `zawiera` or `ma`, never `niesie`, which describes physical carrying.
- **Elided copula** - a predicate keeps its `jest` / `nie jest` in prose and in titled lines: `dostęp nie jest ograniczony`, never the headline-style `dostęp nie ograniczony`.
- **Case governance** - an adjective keeps its idiomatic case frame: `czytelny` takes `dla` + genitive (`czytelny dla składników`), never a bare dative (`czytelny składnikom`).
- **Register-foreign noun** - the Polish word belongs to the document's register: a file or component `inventory` renders `wykaz`, never `inwentarz` (livestock or warehouse stock), and a `member` of an instance or workspace renders `składnik`, never `członek` (a person's role).

## Example

### Correct

```markdown
Wariant eksportu został oceniony jako najmocniejszy kandydat bazowy.

Konfiguracja wykazuje zgodność ze specyfikacją wydania.

Raport ocenia wariant pod kątem ryzyka.
```

### Incorrect

```markdown
Wariant eksportu jest oceniony jako najmocniejszy kandydat bazowy.

Konfiguracja rejestruje zgodność ze specyfikacją wydania.

Raport ocenia wariant w kącie ryzyka.
```
