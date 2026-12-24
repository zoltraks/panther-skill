# Software Engineering Glossary (English-Polish)

## Purpose

> **Scope:** English-Polish terminology for software engineering, the software development lifecycle, and security operations

> **Key items:** domain signals, terminology table, context forms, calque traps, untranslated terms

Load this glossary for translate tasks on software and software-documentation subjects.

Apply it for English to Polish translate tasks, per `process/translate-document.md`.

## Contents

| Section        | Line | What it covers                                      |
|----------------|------|-----------------------------------------------------|
| Domain Signals | 25   | Activation conditions for this glossary             |
| Terminology    | 35   | Recurring English terms and preferred Polish forms  |
| Context Forms  | 430  | Context-dependent renderings                        |
| Calque Traps   | 555  | Forbidden literal renderings and their replacements |
| Untranslated   | 725  | Loanwords and identifiers kept in English form      |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## Domain Signals

Apply this glossary when:

- The request names a software, IT, or SDLC subject.
- The document type is technical, specification, README, contributing, changelog, agent instruction, format specification, or rules document for a software project.
- The document's terminology is dominated by code, API, build, deploy, test, or infrastructure vocabulary.
- The document's terminology is dominated by AI-agent, agentic-SDLC, or assistant-orchestration vocabulary.
- The document's terminology is dominated by cybersecurity, incident-response, or digital-forensics vocabulary (incident, compromise, persistence, IOC, forensic artifacts).

## Terminology

The dictionary maps recurring English terms to their preferred Polish forms.

Entries with `/` offer context-dependent forms - pick the form that fits the sentence.

A resolved format contract may pin a register-specific form that diverges from the general gloss - record the pinned form beside the general one with its register named, for example `postanowienie` in defect registers beside `dyspozycja`.

| English                           | Polish                                                                |
|-----------------------------------|-----------------------------------------------------------------------|
| acceptance                        | odbiór / akceptacja                                                   |
| acceptance criteria               | kryteria akceptacji                                                   |
| access key                        | klucz dostępu                                                         |
| access token                      | token dostępu                                                         |
| accountability                    | rozliczalność                                                         |
| actionable                        | pozwalający podjąć działanie                                          |
| advisory                          | zalecenie                                                             |
| agent entry point                 | punkt wejścia dla agenta                                              |
| agent skill                       | umiejętność agenta                                                    |
| agentic                           | agentowy                                                              |
| AI agent                          | agent AI                                                              |
| AI assistant                      | asystent AI                                                           |
| alignment                         | uzgodnienie                                                           |
| analyst                           | analityk                                                              |
| API contract                      | kontrakt API                                                          |
| API surface                       | zakres publicznego API / udostępniane interfejsy                      |
| application                       | aplikacja                                                             |
| architecture decision record      | rejestr decyzji architektonicznych                                    |
| artifact                          | artefakt                                                              |
| assessment                        | ocena                                                                 |
| attack surface                    | powierzchnia ataku                                                    |
| attribution                       | przypisanie autorstwa                                                 |
| audit finding                     | ustalenie audytowe                                                    |
| audit log                         | zapis audytowy                                                        |
| audit trail                       | ślad audytowy                                                         |
| authoritative                     | wiążący                                                               |
| authority                         | uprawnienie                                                           |
| auto-loading                      | automatyczne wczytywanie                                              |
| availability                      | dostępność                                                            |
| backlog                           | backlog                                                               |
| baseline                          | linia odniesienia / wartość bazowa                                    |
| baseline verification             | weryfikacja stanu wyjściowego                                         |
| beachhead                         | przyczółek                                                            |
| bloatware                         | balast OEM / balast producenta                                        |
| boot code                         | kod rozruchowy                                                        |
| branch                            | gałąź                                                                 |
| breadcrumb                        | nawigacja okruszkowa                                                  |
| breaking change                   | zmiana niezgodna wstecz                                               |
| bug                               | błąd                                                                  |
| build                             | proces budowania                                                      |
| build artifact                    | artefakt budowania / artefakt wynikowy                                |
| buildable                         | możliwy do zbudowania                                                 |
| bus factor                        | bus factor (ryzyko koncentracji wiedzy)                               |
| bypass                            | obejście                                                              |
| cache                             | pamięć podręczna                                                      |
| calibration                       | kalibracja                                                            |
| callback                          | połączenie zwrotne                                                    |
| changelog                         | dziennik zmian                                                        |
| characterisation tests            | testy utrwalające obecne zachowanie (testy charakteryzujące)          |
| check (executed)                  | kontrola                                                              |
| choice menu                       | menu wyboru                                                           |
| chore                             | prace porządkowe                                                      |
| claim                             | twierdzenie                                                           |
| clean build                       | budowanie zakończone bez błędów i ostrzeżeń                           |
| code health                       | jakość i kondycja kodu                                                |
| code review                       | przegląd kodu                                                         |
| code smell                        | problem kodu (code smell)                                             |
| codebase                          | baza kodu                                                             |
| coding agent / AI coding agent    | agent AI                                                              |
| coherent increment                | spójny przyrost / spójna partia zmian                                 |
| cold call                         | niezamówiona rozmowa telefoniczna                                     |
| collection                        | pozyskanie                                                            |
| command and control               | command and control (C2)                                              |
| community files                   | pliki dotyczące współpracy przy projekcie                             |
| compromise / compromised          | kompromitacja / skompromitowany                                       |
| concurrency                       | współbieżność                                                         |
| confidence                        | pewność                                                               |
| configuration                     | konfiguracja                                                          |
| conformance                       | zgodność                                                              |
| conformant                        | zgodny                                                                |
| container                         | kontener                                                              |
| context                           | kontekst                                                              |
| context window                    | okno kontekstu                                                        |
| continuous delivery               | ciągłe dostarczanie                                                   |
| continuous deployment             | ciągłe wdrażanie                                                      |
| continuous integration            | ciągła integracja                                                     |
| contribution                      | wkład / współpraca                                                    |
| contributor                       | osoba współtworząca projekt / współtwórca projektu                    |
| coverage                          | pokrycie                                                              |
| coverage matrix                   | macierz pokrycia                                                      |
| credential store                  | magazyn poświadczeń                                                   |
| credentials                       | poświadczenia                                                         |
| cross-cutting                     | przekrojowy                                                           |
| crosswalk                         | zestawienie / mapowanie                                               |
| crypto wallet / portfolio         | portfel / portfolio kryptowalut                                       |
| custom agent                      | agent niestandardowy                                                  |
| dashboard                         | panel                                                                 |
| data flow                         | przepływ danych                                                       |
| dead code                         | martwy kod                                                            |
| debt register                     | rejestr długu                                                         |
| decision point                    | punkt decyzyjny                                                       |
| default value                     | wartość domyślna                                                      |
| defect                            | wada / usterka                                                        |
| Definition of Done                | Definicja ukończenia                                                  |
| dependency                        | zależność                                                             |
| deploy / deployment               | wdrażać / wdrożenie                                                   |
| deprecated                        | wycofany / przestarzały                                               |
| design pattern                    | wzorzec projektowy                                                    |
| developer                         | programista                                                           |
| software developer                | programista                                                           |
| software engineer                 | inżynier oprogramowania                                               |
| development workflow              | proces wytwarzania oprogramowania / przebieg prac                     |
| diff                              | zestaw zmian (diff)                                                   |
| digital forensics                 | informatyka śledcza                                                   |
| disposition                       | dyspozycja                                                            |
| distillation                      | upraszczanie przez usuwanie powtórzeń                                 |
| document seed                     | szablon wyjściowy dokumentu                                           |
| document skeleton                 | szkielet dokumentu                                                    |
| documentation                     | dokumentacja                                                          |
| dormant                           | uśpiony / nieużywany                                                  |
| dossier                           | teczka                                                                |
| draft                             | wersja robocza                                                        |
| drift                             | narastająca rozbieżność / odchylenie                                  |
| drop (a file)                     | upuścić (plik)                                                        |
| duplicated                        | powielony                                                             |
| dynamic testing                   | testowanie dynamiczne                                                 |
| dynamic verification              | weryfikacja dynamiczna                                                |
| embedded repository               | dołączone repozytorium                                                |
| end-to-end                        | od początku do końca / testy całościowe (E2E)                         |
| endpoint                          | endpoint / punkt końcowy                                              |
| entry file                        | plik wejściowy                                                        |
| entry point                       | punkt wejścia                                                         |
| environment                       | środowisko                                                            |
| environment calibration           | kalibracja środowiska                                                 |
| ephemeral                         | tymczasowy                                                            |
| error handling                    | obsługa błędów                                                        |
| evaluation                        | analiza / ocena                                                       |
| equivalent                        | analogiczny / odpowiednik                                             |
| event log                         | dziennik zdarzeń                                                      |
| evidence                          | dowód                                                                 |
| evidence base                     | podstawa dowodowa                                                     |
| evidence register                 | rejestr dowodów                                                       |
| executable instruction            | instrukcja przeznaczona do wykonania                                  |
| execution artifact                | artefakt wykonania                                                    |
| executive summary                 | podsumowanie zarządcze                                                |
| exfiltration                      | ekfiltracja                                                           |
| exploitation                      | wykorzystanie (podatności)                                            |
| exposure                          | ekspozycja                                                            |
| external functionality            | działanie widoczne z zewnątrz                                         |
| fail-fast                         | natychmiastowe przerwanie (fail-fast)                                 |
| feature                           | funkcja                                                               |
| feature envy                      | metoda nadmiernie korzystająca z danych innego obiektu (Feature Envy) |
| file-based                        | oparty o pliki                                                        |
| filename                          | nazwa pliku                                                           |
| final candidate                   | ostateczna wersja zmian                                               |
| finding                           | ustalenie                                                             |
| finding register                  | rejestr ustaleń                                                       |
| findings appendix                 | załącznik ustaleń                                                     |
| fix                               | poprawka                                                              |
| fixture                           | mechanizm przygotowujący stan testowy (fixture)                       |
| floating promise                  | obiekt Promise pozostawiony bez oczekiwania na wynik                  |
| forensic                          | śledczy / materiałów dowodowych                                       |
| focused tests                     | testy dotyczące zmienionego zakresu                                   |
| fork                              | fork / rozwidlenie                                                    |
| forwarding rule                   | reguła przekierowywania                                               |
| frame budget                      | czas ramki                                                            |
| framework                         | framework / szkielet                                                  |
| fully automated                   | tryb w pełni automatyczny                                             |
| Git reference                     | referencja Git                                                        |
| god class                         | klasa o nadmiernej liczbie odpowiedzialności (God Class)              |
| governing documents               | dokumenty określające obowiązujące zasady                             |
| guard                             | mechanizm ochronny                                                    |
| guardrail                         | zabezpieczenie / guardrail                                            |
| guideline                         | wytyczna                                                              |
| guidelines discovery              | odnajdywanie wytycznych                                               |
| glossary                          | słownik pojęć                                                         |
| handoff                           | przekazanie                                                           |
| hardcoded                         | zakodowany na sztywno                                                 |
| hotfix                            | poprawka pilna                                                        |
| human entry point                 | punkt wejścia dla użytkownika                                         |
| human in the loop                 | tryb z udziałem człowieka (human in the loop)                         |
| idempotent                        | idempotentny                                                          |
| impact                            | wpływ                                                                 |
| incident                          | incydent                                                              |
| incident report                   | raport incydentu                                                      |
| incident response                 | reagowanie na incydenty                                               |
| increment                         | przyrost / partia zmian                                               |
| incremental loop                  | pętla weryfikacji przyrostu                                           |
| infrastructure                    | infrastruktura                                                        |
| intake                            | przyjęcie / pobór                                                     |
| immediate actions                 | działania natychmiastowe                                              |
| integration baseline              | bazowa wersja integracyjna                                            |
| invariant                         | niezmiennik                                                           |
| inventory                         | inwentarz / wykaz                                                     |
| investigation                     | dochodzenie                                                           |
| issue                             | problem / zgłoszenie                                                  |
| journey                           | przebieg                                                              |
| jump list                         | lista skoków                                                          |
| keylogger                         | keylogger                                                             |
| known-good baseline               | sprawdzony stan wyjściowy                                             |
| lateral movement                  | ruch poprzeczny                                                       |
| library                           | biblioteka                                                            |
| license                           | licencja                                                              |
| likelihood                        | prawdopodobieństwo                                                    |
| lockfile                          | plik blokady wersji zależności                                        |
| logging                           | rejestrowanie zdarzeń / logowanie                                     |
| lure                              | przynęta                                                              |
| maintainability                   | łatwość utrzymania / utrzymywalność                                   |
| maintainer                        | opiekun projektu                                                      |
| maintainer entry                  | punkt wejścia do utrzymania repozytorium                              |
| malware                           | złośliwe oprogramowanie (malware)                                     |
| maturity                          | dojrzałość                                                            |
| membership                        | członkostwo                                                           |
| merge base                        | wspólny przodek (merge base)                                          |
| merge request                     | żądanie scalenia (merge request, MR)                                  |
| MFA                               | uwierzytelnianie wieloskładnikowe (MFA)                               |
| middleware                        | middleware / oprogramowanie pośredniczące                             |
| migration                         | migracja                                                              |
| mirror                            | kopia struktury                                                       |
| mitigating factor                 | czynnik łagodzący                                                     |
| module                            | moduł                                                                 |
| monitoring                        | monitorowanie                                                         |
| multi-implementation              | wielość implementacji                                                 |
| negative path / negative scenario | ścieżka negatywna / scenariusz negatywny                              |
| nested instruction file           | zagnieżdżony plik instrukcji                                          |
| next steps                        | dalsze kroki                                                          |
| non-null assertion                | asercja wartości nie-null                                             |
| object store                      | magazyn obiektów                                                      |
| observability                     | obserwowalność                                                        |
| observation                       | obserwacja                                                            |
| onboarding                        | wdrażanie nowych osób / wprowadzenie do projektu                      |
| online banking                    | bankowość internetowa                                                 |
| open questions                    | otwarte pytania                                                       |
| open-source grant                 | udzielenie uprawnień na zasadach licencji open source                 |
| orchestrator                      | orkiestrator                                                          |
| output fidelity                   | zgodność wyników                                                      |
| overlay                           | nakładka                                                              |
| owner                             | właściciel                                                            |
| parity                            | zgodność / równoważność                                               |
| pass/fail                         | zakończony powodzeniem / zakończony niepowodzeniem                    |
| payload                           | dane użyteczne / zawartość / dostarczany zestaw                       |
| penetration test                  | test penetracyjny                                                     |
| perimeter                         | perymetr                                                              |
| persistence                       | utrwalenie                                                            |
| persona                           | osoba / rola                                                          |
| phishing                          | phishing / wiadomość phishingowa                                      |
| pipeline / CI pipeline            | proces / proces CI / proces CI/CD                                     |
| place of definition               | dokument nadrzędny / wskazane źródło                                  |
| placeholder                       | wartość zastępcza                                                     |
| policy gate                       | punkt kontrolny wymagany przez politykę wykonania                     |
| positive observation              | obserwacja pozytywna                                                  |
| pre-existing                      | istniejący wcześniej / odziedziczony                                  |
| preview                           | podgląd                                                               |
| privilege escalation              | eskalacja uprawnień                                                   |
| produced outputs                  | generowane wyniki / pliki wynikowe                                    |
| production                        | środowisko produkcyjne                                                |
| progressive disclosure            | stopniowe ujawnianie / stopniowe ładowanie kontekstu                  |
| prompt                            | prompt                                                                |
| prompt template                   | szablon promptu                                                       |
| proposed disposition              | proponowana dyspozycja                                                |
| provenance                        | pochodzenie                                                           |
| provisioning                      | inicjalizacja                                                         |
| pull request                      | pull request                                                          |
| quality gate                      | punkt kontrolny / warunek przejścia                                   |
| ransomware                        | ransomware                                                            |
| RAT (remote access trojan)        | RAT (trojan zdalnego dostępu)                                         |
| rate limiting                     | ograniczenie częstotliwości żądań                                     |
| reachability                      | osiągalność                                                           |
| read order / reading order        | kolejność czytania                                                    |
| readiness                         | gotowość                                                              |
| recent items                      | ostatnio używane elementy                                             |
| recommendation                    | zalecenie                                                             |
| reconciliation                    | uzgadnianie / uzgodnienie                                             |
| redacted                          | zredagowany                                                           |
| refactoring                       | refaktoryzacja                                                        |
| register                          | rejestr                                                               |
| release                           | wydanie                                                               |
| release candidate                 | kandydat do wydania / wersja kandydująca do wydania                   |
| release lifecycle                 | cykl wydaniowy                                                        |
| remediation                       | naprawa / działania naprawcze                                         |
| remediation roadmap               | Działania naprawcze (nazwa sekcji raportu)                            |
| remnant                           | pozostałość                                                           |
| remote access tool / RMM          | narzędzie zdalnego dostępu / RMM (zdalny monitoring i zarządzanie)    |
| repository                        | repozytorium                                                          |
| repository discovery              | rozpoznanie repozytorium                                              |
| reproducibility                   | odtwarzalność                                                         |
| reproduction                      | reprodukcja / odtworzenie                                             |
| requirement                       | wymaganie                                                             |
| residual risk                     | ryzyko rezydualne                                                     |
| resolved location                 | ustalona lokalizacja                                                  |
| retest                            | ponowny test / retest                                                 |
| reusable                          | wielokrotnego użytku                                                  |
| review                            | przegląd                                                              |
| revocation                        | unieważnienie                                                         |
| ring buffer                       | bufor cykliczny                                                       |
| risk register                     | rejestr ryzyk                                                         |
| rollback                          | wycofanie wdrożenia / przywrócenie poprzedniej wersji                 |
| root cause                        | pierwotna przyczyna                                                   |
| routing                           | kierowanie / routing                                                  |
| routing block                     | blok kierujący                                                        |
| routing file                      | plik kierujący                                                        |
| routing pointer                   | odnośnik kierowania                                                   |
| rubric                            | rubryka                                                               |
| run (noun)                        | uruchomienie / wykonanie / przebieg                                   |
| runtime                           | środowisko uruchomieniowe                                             |
| sandbox                           | piaskownica                                                           |
| scaffolding                       | szkielet projektu                                                     |
| scalability                       | skalowalność                                                          |
| scam                              | oszustwo                                                              |
| scammer                           | oszust                                                                |
| scheduled task                    | zadanie zaplanowane                                                   |
| scope creep                       | niekontrolowane rozszerzanie zakresu                                  |
| scoped rules                      | reguły obowiązujące w określonym zakresie                             |
| scorecard                         | scorecard                                                             |
| screenshot                        | zrzut ekranu                                                          |
| security                          | bezpieczeństwo                                                        |
| seed                              | szablon początkowy                                                    |
| self-verification                 | samoweryfikacja                                                       |
| session                           | sesja                                                                 |
| session review                    | przegląd sesji                                                        |
| severity                          | waga / stopień istotności                                             |
| shadow copy                       | kopia w tle                                                           |
| shell                             | wygląd / powłoka                                                      |
| sibling                           | pozostały / sąsiedni                                                  |
| sidecar                           | kontener pomocniczy (sidecar)                                         |
| skill package                     | pakiet umiejętności                                                   |
| skill set                         | zestaw umiejętności                                                   |
| smoke test / smoke check          | podstawowy test działania (smoke test)                                |
| social engineering                | inżynieria społeczna                                                  |
| software development lifecycle    | cykl wytwarzania oprogramowania                                       |
| source-only                       | source-only / analiza źródeł                                          |
| sources of truth                  | źródła prawdy                                                         |
| specification                     | specyfikacja                                                          |
| sprint                            | sprint                                                                |
| staging                           | środowisko przejściowe / staging                                      |
| stale                             | nieaktualny                                                           |
| standard library                  | biblioteka standardów / biblioteka standardowa                        |
| stakeholder                       | interesariusz                                                         |
| standby                           | stan gotowości                                                        |
| standing orders                   | zlecenia stałe                                                        |
| stealer / infostealer             | program kradnący dane / infostealer                                   |
| step granularity                  | szczegółowość kroków                                                  |
| strengths and weaknesses          | mocne strony i słabości (zalety i wady)                               |
| subagent                          | subagent / agent podrzędny                                            |
| supply chain                      | łańcuch dostaw                                                        |
| table of contents                 | spis treści                                                           |
| tag                               | tag / znacznik                                                        |
| target                            | cel / obiekt docelowy                                                 |
| task entry                        | punkt wejścia do realizacji zadań                                     |
| tech-support scam                 | oszustwo na pomoc techniczną                                          |
| technical debt                    | dług techniczny                                                       |
| template                          | szablon                                                               |
| test coverage                     | pokrycie testami                                                      |
| test harness                      | środowisko testowe (harness)                                          |
| testability                       | testowalność                                                          |
| thin coverage                     | niewystarczające pokrycie testami                                     |
| thread                            | wątek                                                                 |
| threat model                      | model zagrożeń                                                        |
| timeline                          | oś czasu                                                              |
| token                             | token                                                                 |
| tool call                         | wywołanie narzędzia                                                   |
| toolchain                         | łańcuch narzędzi                                                      |
| tooltip                           | podpowiedź                                                            |
| topic owner                       | dokument nadrzędny dla danego zagadnienia                             |
| topic ownership                   | przypisanie zagadnień do dokumentów nadrzędnych                       |
| topology                          | topologia                                                             |
| traceability                      | śledzalność                                                           |
| trade-off                         | kompromis                                                             |
| triage                            | przegląd i klasyfikacja                                               |
| trigger                           | wyzwalacz                                                             |
| trunk-based development           | rozwój oparty na głównej gałęzi (trunk-based development)             |
| trust boundary                    | granica zaufania                                                      |
| unattended                        | bez nadzoru                                                           |
| unfiled                           | nieujęty w rejestrze                                                  |
| untrusted                         | niezaufany                                                            |
| use case                          | przypadek użycia                                                      |
| user story                        | historyjka użytkownika                                                |
| validation                        | sprawdzenie poprawności                                               |
| vendored                          | dołączony do repozytorium                                             |
| verdict                           | ocena / werdykt                                                       |
| verification machinery            | mechanizmy weryfikacji                                                |
| verification loop                 | pętla weryfikacji                                                     |
| version bump                      | zwiększenie numeru wersji                                             |
| version pinning                   | zamrożenie wersji                                                     |
| versioning                        | wersjonowanie                                                         |
| vulnerability                     | podatność                                                             |
| weaponized                        | użyte jako broń / wykorzystane jako broń                              |
| wizard                            | kreator                                                               |
| workflow                          | przepływ pracy / proces                                               |
| working agreement                 | uzgodnienie robocze                                                   |
| working tree                      | stan roboczy                                                          |
| workload                          | obciążenie robocze                                                    |
| workspace                         | obszar roboczy                                                        |
| workspace file                    | plik obszaru roboczego                                                |

## Context Forms

Some English terms render differently by context.

Do not force one form everywhere:

- `weakness` renders `błąd bezpieczeństwa` or `podatność bezpieczeństwa` in security text.
- `drift` renders `rozbieżność` for configuration, `narastająca rozbieżność` for contracts and conventions evolving over time, and `dezaktualizacja` for documentation.
- `parity` renders `zgodność` or `równoważność` - never `parzystość` or `paritet`.
- `baseline` renders `wartość bazowa` for measurements, `zbiór bazowy` for document sets, `stan wyjściowy` for a verified starting state, `stan bazowy` for a codebase or release state (`which baseline ships in a release`), and `lista zaakceptowanych odchyleń` where it means accepted deviations.
- `reserved decision` renders `decyzja wymagająca odrębnego ustalenia` for a decision kept for a human - `zastrzeżona` or `zarezerwowana decyzja` reads like a legal reservation.
- `uncommitted` renders `niezatwierdzone` for git work - `niezacommitowane` is an anglicized spelling and `niecommitowane` is also a misspelling.
- `triage` renders `przegląd i klasyfikacja` - `triaż` only where a document already established it.
- `gate` renders `punkt kontrolny` or `warunek przejścia` for a blocking check, `kontrola nieblokująca` or `kontrola informacyjna` for a non-blocking one - never `brama`.
- `workflow` renders `przepływ pracy` for user processes, `proces` for automation, and `przebieg prac` where the term names the course of development work.
- `fallback` renders `mechanizm awaryjny` or `obsługa zastępcza`.
- `fail-closed` renders `odmowa dostępu` or `zamknięcie w przypadku błędu`.
- `deploy` compounds translate in full - `środowisko wdrożeniowe`, `zadanie wdrożeniowe`.
- `prompt` renders `prompt` throughout a document - do not split between `prompt` and `polecenie` inside one document.
  A project that already established `polecenie` keeps it per the precedence rule in `en-pl-general.md`.
- `record` renders `rejestruje` only for writing an entry into a register or a log - a verdict or conformance claim renders `wykazuje`, and `records conformance with X` becomes `wykazuje zgodność z X`.
- `note` renders `odnotowuje` in report register and `zauważa` for observations in prose.
- `finding` renders `ustalenie` for a review's or audit's output and `wykryty problem` for a check's result - `the check produced no findings` renders `kontrola nie wykazała problemów` - while `defect` renders `wada` in formal testing and quality text (ISTQB PL) and `usterka` in defect report registers and colloquially.
- `agreement` renders `uzgodnienie` - `ustalenie` is reserved for the audit `finding` mapping.
- `process` renders `proces` - `mechanizm` names machinery and never stands in for a lifecycle process.
- `ignore` renders `ignorowanie` for the mechanism and `wpis .gitignore` for countable entries.
- `bump` renders `zwiększenie numeru wersji` - `inkrementacja` and `podbicie` are calques.
- `resolve` renders `ustalić` for locations and values, `przypisać` for mapping a role to a path, `usunąć` for reported diagnostics, and `rozstrzygnąć` only for disputes and contradictions - `rozstrzygnięta lokalizacja` is a calque of `resolved location`, and `resolve a link` renders `sprawdź, czy odnośnik wskazuje właściwy cel` rather than a resolution verb.
- `diagnostics` renders by verb: `resolve diagnostics` is `usuń błędy i ostrzeżenia zgłoszone przez narzędzia`, while `temporary diagnostics` is `tymczasowy kod diagnostyczny` - the first removes reported problems, the second removes temporary instrumentation, so `diagnostyka` alone never stands for both.
- `evidence` renders `informacje ustalone na podstawie repozytorium` for repository evidence and keeps `dowody` only for confirmations of results.
- `derive` renders `opracować na podstawie` when content is produced from the repository - `wywieść` and `wyprowadzić` are reserved for formal derivation.
- `build` renders `budowanie` for the whole build process and `kompilacja` only for compilation itself - `czysta kompilacja` for a clean build is a false friend.
- A `build` as a result renders `zbudowana wersja` or `wynik budowania` - `promote the build` renders `przenieś zbudowaną wersję do kolejnego środowiska`, never a verb applied to `budowanie`.
- `axis` renders `cecha` or `wymiar` for repository characteristics - a literal `oś` is reserved for mathematics and diagrams.
- `routing` renders `kierowanie` for the process of directing work to the right instructions, `ścieżka nawigacji` for link pointers, and keeps `routing` only inside settled technical names.
- `owner` renders `właściciel` for a business owner, `opiekun` for a maintainer, and `dokument nadrzędny` or `dokument źródłowy` for the document that carries the governing rules for a topic - pick one form per document at the terminology lock, and remember `miejsce zdefiniowania` is a calque that names no superior role.
- `persona` in UX and product documentation renders `osoba` when it names the human archetype and `rola` when the entry names a business function or job type such as coordinator, field worker, customer, warehouse user, finance user, or administrator, with `rola` required for headings and tables whose rows are work roles.
- `shell` renders `wygląd` for the application shell - the frame carrying the header, navigation, and content regions - and `powłoka` for the command-line shell such as bash or PowerShell - assigning `powłoka` to the application frame borrows the command-line sense.
- `severity` renders `waga` or `stopień istotności` for problem ranking - `ważność` is reserved for validity periods.
- `frontmatter` stays untranslated - gloss it at first use as `blok metadanych YAML na początku pliku (frontmatter)`.
- `sources of truth` renders `Źródła prawdy` as a section name and `źródła prawdy` in prose.
- `Promise` stays untranslated in code discussion - `obietnica` is a calque, and a `floating promise` renders `obiekt Promise pozostawiony bez oczekiwania na wynik`, never `pływające obietnice` or `obietnica pływająca` - and `await` stays verbatim, never inflected as `awaituj`.
- `candidate` renders `kandydat` for a person and `kandydat do wydania` for a release candidate - a non-person item named by purpose takes `kandydat do <celu>`, as in `kandydat do sprawdzenia` for a discovery item, and a change set at its last verification stage renders `ostateczna wersja zmian` or `końcowa wersja` - a `final candidate` is a version, not a stage, so `końcowy etap` misstates it.
- `wound` renders `dolegliwość` for the deliberate session-review metaphor - `rana` stays reserved for a literal injury.
- `standby` renders `stan gotowości` for a waiting state or the instruction that sets it - `wstrzymanie` names an interruption, not the ready state.
- `land` renders `trafia` or `umieścić` when a rule or finding lands in a document.
- `validation` renders `sprawdzenie poprawności` for checking an artifact, setup, or hierarchy - the verb renders `sprawdzić poprawność` or `zweryfikować poprawność`, and `validate that X holds` renders `potwierdzić, że` - `walidacja` stays reserved for the settled code-domain sense (`walidacja wejścia`, `walidacja danych`)
  - `verification` renders `weryfikacja` and the pair stays distinct.
- `pointer` renders `odnośnik` for a navigation reference to another document or a routing pointer - `wskaźnik` stays reserved for a raw code pointer.
- `skill package` renders `pakiet umiejętności` for a packaged unit and `skill set` renders `zestaw umiejętności` for the collection itself. The two are not interchangeable.
- `load` renders `wczytać` for reading a file, resource, or context into memory - when `load` names working out a sequence or resolving a set, render `określić` or `ustalić`, as in `load the read order` becoming `określ kolejność czytania`.
- `gate` renders `punkt kontrolny`, `warunek przejścia`, or `kontrola blokująca` in formal documents - `bramka` / `bramki` / `bramkę` stay calques, and bare `brama` stays a calque.
- `gate` in a release-readiness table renders `kryterium` when it names a concrete requirement the release must meet and `próg` when it names a threshold whose crossing enables progress - the distinction follows the role, not the source word.
- `severity` as a finding field label renders `Ważność` in report contexts per `en-pl-project.md` - `waga` / `stopień istotności` serve general severity discussion outside report registers, where `ważność` would read as a validity period.
- `check` renders `kontrola` for an executed check in an assessment or audit - `sprawdzenie` names the act of verifying - and `the check passes` renders `kontrola kończy się pomyślnie`, never `kontrola przechodzi` without naming what passes it.
- `disposition` renders `dyspozycja` for finding disposition in audit and review registers, and `postanowienie` in defect registers where the field carries a management decision (`Postanowienie: Zaplanowane`).
- `severity`, `likelihood`, `confidence`, and `priority` render `waga`, `prawdopodobieństwo`, `pewność`, and `priorytet` as concepts - a verbatim field label of the assessed tool (`Severity`, `Likelihood`) stays in English.
- `coverage` renders `pokrycie` as a concept - field labels such as `statement coverage` stay verbatim.
- `runtime` renders `środowisko uruchomieniowe` as a noun - the adjective stays verbatim (`runtime PoC`, `zasięg runtime`).
- `source-only` renders `analiza źródeł` when it names the review method and stays `source-only` when it names a tool mode.
- `acceptance` renders `odbiór` for fix acceptance and acceptance tests and `akceptacja` for criteria and statuses - `kryterium odbioru` and `kryteria akceptacji` are both established.
- `run` renders `uruchomienie` for one execution, `przebieg` for a pass through a scope, and `wykonanie` for the act of running.
- `invariant` renders `niezmiennik` in formal register - `inwariant` is accepted in expert register.
- `reproducible` renders `odtwarzalny` - `możliwy do powtórzenia` and `możliwy do powrotu` are reserved for `revisitable`.
- `route` renders `trasa` for URL and HTTP routes - `kierowanie` names the routing process, not a route.
- `drift` and `divergence` render `rozbieżność` in formal register - `rozjazd` is accepted in expert register for contract and state divergence.
- `lockfile` renders `plik blokady wersji zależności` with a first-use gloss - bare `lockfile` is accepted in expert register.
- `inventory` renders `inwentarz` for dependency and package inventories and `wykaz` for a produced listing.
- `owner` renders `właściciel` for a person-owner (technical owner, business owner)
  - `dokument nadrzędny` is reserved for the document carrying the governing rules.
- `tool-executed checks` renders `kontrole narzędziowe` in expert register.
- `commit` renders `zatwierdzenie` and `zatwierdzić` in prose - the English form stays verbatim only inside commands and code such as `git commit`.
- Settled technical loanwords decline normally in expert register - `hooka`, `guardów`, `scorecardy`, `handlery`, `timeoutu`, `runnera`, `blokery`, `builda` - the `pl.md` declension ban covers words with natural Polish equivalents (`ownerzy`, `maintainerzy`).
- `authority` renders `zakres uprawnień` where it names the scope of what may change - `an authority change` is `zmiana zakresu uprawnień` - and `wiążący` where it names binding status, as in `dowody uznania dokumentu za wiążący`.
- `surface` renders `zakres` or `interfejs` for `API surface` and `per-surface` contracts - `powierzchnia` stays bound to `attack surface`.
- `standard library` renders `biblioteka standardów` for a documentation standards collection and `biblioteka standardowa` for a language's runtime library - the two senses are not interchangeable.
- `discovery` renders `rozpoznanie` where it analyzes existing repository content and `odnajdywanie` where it locates a file or resource - `repository discovery` is `rozpoznanie repozytorium`, `guidelines discovery` is `odnajdywanie wytycznych`.
- `clean` compounds resolve by function - `clean seams` is `jasno określone punkty rozszerzeń`, `clean increment` is `partia zmian bez błędów i ostrzeżeń` - the criteria come from the document's own check instructions, never invented.
- `seed` renders `szablon początkowy` for a file that initializes a document and `scaffolding` renders `szkielet projektu` - `zalążek` is a calque.
- `reconciliation` renders `uzgadnianie` for the alignment of documents - `pojednanie` describes reconciling people, not documentation.
- `maintainability` renders `łatwość utrzymania` in plain technical register - `utrzymywalność` stays legal where a document establishes quality-taxonomy terminology.
- `serves <audience>` describes a document's purpose and renders `jest przeznaczony dla` or `stanowi` - `obsługuje odbiorców` personifies the document as a service.
- `execute` renders `wykonanie` for running a process, but `execute the steps literally` renders `postępować zgodnie z krokami` - `wykonać kroki dosłownie` hangs the adverb on the object, while `zgodnie z` already carries the literalness.
- `explicit` renders `wyraźny` / `wyraźnie` for what is marked or stated (`wyraźnie oznaczona`, `wyraźna instrukcja`), but a declared user choice or selection renders `jawny` / `jawnie` - `jawne wybory użytkownika`, `wybór musi być jawny`, `jawnie wybrany`.
- `evaluation` / `evaluate` renders `analiza` / `analizować` when it names examining artifacts or a documentation set (`evaluation and reconciliation` is `analiza i uzgadnianie`)
  - `ocena` / `oceniać` stays for assessing quality, as in a refactoring assessment or evaluating a result against a proposal.
- `equivalent` renders `analogiczny` for a thing serving the same role (`analogiczny dokument`, `analogiczny mechanizm`) and `odpowiednik` for the noun (`nie istnieje zapisany odpowiednik`)
  - `równoważny` and `równoważność` stay reserved for strict logical or behavioral equivalence.
- `draft` renders `wersja robocza` - keep `wersja` written out unless the sentence already names it, so `robocza` never stands as a bare adjective.
- `duplicated` renders `powielony` in ordinary software prose - `powielony kod`, `powielone liczniki` - even when `zduplikowany` is grammatically correct.
- `duplicate` as a noun renders `duplikat` for a duplicate artifact.
- `test harness` renders `środowisko testowe` in software-engineering prose, with a first-use English gloss when recognition matters - `środowisko testowe (harness)` in citation form, inflected as `(harnessu)` when the gloss integrates with the Polish noun phrase.
- `jarzmo testowe` stays reserved for formal testing-standard register.
- `fixture` in pytest and test-framework prose renders by function rather than as a bare loanword - `mechanizm przygotowujący stan testowy` when setup is the function - with `(fixture)` as a first-use canonical gloss.
- The fixture description follows the mechanism's actual role instead of forcing one paraphrase.
- `boot code` in harness or runtime startup text renders `kod rozruchowy`, even when the work is initialization rather than literal machine booting.
- `kod inicjalizacji` stays reserved for initialization outside a boot or startup frame.
- `pass/fail` outcome vocabulary renders in full as `zakończony powodzeniem` / `zakończony niepowodzeniem`.
- A pass/fail counter renders `licznik testów zakończonych powodzeniem i niepowodzeniem`, never `wyniki pozytywne i negatywne`, because positive and negative testing are separate concepts.
- `hardcoded` renders `zakodowany na sztywno` in expert software prose.
- `zapisany na stałe` remains a plainer explanatory variant for hardcoded content.
- `stale` renders `nieaktualny` for comments and documentation whose content no longer matches reality.
- `przestarzały` stays reserved for deprecated or obsolete artifacts.
- `unfiled` renders `nieujęty w rejestrze` when the missing filing is a register entry.
- A missing issue-tracking surface renders with a functional phrase such as `bez zgłoszonego zadania` instead.
- `filename` renders `nazwa pliku`, while compounds about naming rules render through `nazewnictwo plików` - `filename standard` becomes `standard nazewnictwa plików`.
- `verification machinery` renders `mechanizmy weryfikacji` for scripts, harnesses, fixtures, and checks collectively.
- `infrastruktura weryfikacji` stays available when the source deliberately names infrastructure rather than machinery.

- `compromise` renders `kompromitacja` as the security-domain noun and `skompromitowany` as the adjective - the established CERT-Polska forms - while the verb `to compromise security` or `to compromise integrity` renders `naruszać` / `osłabiać` - the `kompromitować` ban in `languages/pl.md` covers the verb sense, and `kompromitacja` naming a security event is not a calque.
- `incident response` renders `reagowanie na incydenty` for the process and `obsługa incydentów` only where the document established that function name, matching CERT-Polska usage.
- `forensic` renders `śledczy` for the discipline adjective, `informatyka śledcza` for digital forensics, and `materiały dowodowe` for collected evidence - `informatyka sądowa` is a calque.
- `evidence` in forensic registers renders `materiał dowodowy` / `materiały dowodowe` for collected artifacts and keeps `dowód` for a single proof - `evidence inventory` is `wykaz materiałów dowodowych`, `forensic collection` is `pozyskanie materiałów dowodowych`.
- `payload` in security text renders `kod dostarczany` or `zawartość dostarczana` - `file-based payload` is `kod dostarczany w postaci plików` - `ładunek` stays banned.
- `surface` renders `mechanizm` for `persistence surface` - `powierzchnia` stays bound to `attack surface`.
- `third-party` renders `zewnętrzny dostawca` or `strona trzecia` by context.
- `rotate` for credentials renders `wymieniać` / `zmieniać` - `credential rotation` is `wymiana poświadczeń` - `rotować` is jargon.
- `drop` for files renders `upuścić` - the established jargon verb for a file an attack places on a system - `dostarczyć` for neutral delivery.
- `dormant` renders `uśpiony` or `nieużywany` for accounts and services - `drzemiący` is a calque.
- `provisioning` in remote-access context renders `inicjalizacja` - `prowizja` and `zaopatrywanie` are calques - `provisioning URL` is `adres URL inicjalizacji`.
- `negative findings` renders `ustalenia negatywne` - `negatywne wyniki` reads like failed tests.
- `unattended` renders `bez nadzoru` - `bezobsługowy` describes self-service, the opposite sense.
- `timeline` renders `oś czasu` - `oś chronologiczna` is acceptable in formal register.
- `weaponized` renders `użyte jako broń` or `wykorzystane jako broń` - `uzbrojone` stays reserved for literal arming.

## Calque Traps

| Instead of                                                                                                             | Use                                                                   |
|------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| deployować                                                                                                             | wdrażać                                                               |
| requestować                                                                                                            | zgłaszać                                                              |
| update'ować                                                                                                            | aktualizować                                                          |
| fixować                                                                                                                | poprawiać                                                             |
| kastomizacja                                                                                                           | dostosowanie                                                          |
| performance                                                                                                            | wydajność                                                             |
| paczka                                                                                                                 | pakiet                                                                |
| potok                                                                                                                  | proces / proces CI                                                    |
| triaż podatności                                                                                                       | weryfikacja i klasyfikacja podatności                                 |
| joiny                                                                                                                  | łączenia                                                              |
| lookupy                                                                                                                | wyszukiwania                                                          |
| brama / bramę / bramie / bramy / bramom / bramami / bramach / bramą / bramkujące / bramkowanie                         | warunek / kontrola                                                    |
| bramy weryfikacji                                                                                                      | warunki weryfikacyjne                                                 |
| rozjazd (drift)                                                                                                        | rozbieżność                                                           |
| dryf dokumentacji                                                                                                      | dezaktualizacja dokumentacji                                          |
| designer wizualny                                                                                                      | projektowanie wizualne                                                |
| stakeholderzy                                                                                                          | interesariusze                                                        |
| ownerzy biznesowi                                                                                                      | właściciele biznesowi                                                 |
| status report                                                                                                          | raport o statusie                                                     |
| meeting minutes                                                                                                        | protokół zebrania                                                     |
| dane skrapane                                                                                                          | dane skrapowane                                                       |
| commitowany                                                                                                            | zatwierdzony                                                          |
| commit / commity / commitów / commitu                                                                                  | zatwierdzenie                                                         |
| commitować / commituj / zacommituj / zacommitowany / niezacommitowany                                                  | zatwierdzić / zatwierdzony                                            |
| multi-agentowy                                                                                                         | wieloagentowy                                                         |
| onboardowanie                                                                                                          | wdrażanie nowych osób                                                 |
| prozatorski                                                                                                            | opisowy                                                               |
| cykl wydawniczy                                                                                                        | cykl wydaniowy                                                        |
| siostrzana gałąź                                                                                                       | pozostała gałąź                                                       |
| parzystość                                                                                                             | zgodność / równoważność                                               |
| zmaterializowane ryzyko                                                                                                | ryzyko się zrealizowało                                               |
| re-audyt                                                                                                               | ponowny audyt / ponowny względem, gdy podmiotem jest już audyt        |
| kontrola wykonawcza                                                                                                    | kontrola dynamiczna                                                   |
| strażnik                                                                                                               | mechanizm ochronny                                                    |
| serwujący                                                                                                              | udostępniający                                                        |
| zastany                                                                                                                | odziedziczony / istniejący wcześniej                                  |
| przypięty / przypięta / przypięte / przypięciem / przypięcia / przypiąć / przypinanie / przypinają / przypinany        | ograniczony / przywiązany                                             |
| realna baza                                                                                                            | rzeczywista baza danych                                               |
| realne dane (real data)                                                                                                | rzeczywiste dane                                                      |
| konsumowane                                                                                                            | obsługiwane / wykorzystywane                                          |
| rekursują                                                                                                              | są rozwijane rekurencyjnie                                            |
| celują w                                                                                                               | przyjmują jako cel                                                    |
| kosztuje kontekst                                                                                                      | zajmuje miejsce w oknie kontekstu                                     |
| per endpoint                                                                                                           | dla każdego endpointu                                                 |
| progresywne ujawnianie                                                                                                 | stopniowe ujawnianie                                                  |
| rozdzielczy (rzeczownik)                                                                                               | plik kierujący                                                        |
| plus (jako spójnik)                                                                                                    | oraz / wraz z                                                         |
| niesie / niosą / niesione / niesiony / niesiona / niesiono / niósł                                                     | zawiera / obejmuje                                                    |
| dotyka                                                                                                                 | zmienia / obejmuje                                                    |
| zyskuje                                                                                                                | otrzymuje                                                             |
| lustro                                                                                                                 | kopia struktury                                                       |
| ładunek / ładunki / ładunku / ładunka / ładunkiem / ładunków / ładunkami                                               | zawartość zmiany / zakres zmian                                       |
| rejestruje zgodność                                                                                                    | wykazuje zgodność / deklaruje zgodność                                |
| zaadaptowany / zaadaptowana / zaadaptowane                                                                             | dostosowany                                                           |
| audytowalny / audytowalna / audytowalne                                                                                | audytowy                                                              |
| wykonaniowy / wykonaniowa / wykonaniowe                                                                                | dynamiczny / wykonawczy                                               |
| podbicie                                                                                                               | inkrementacja                                                         |
| trasa (routing)                                                                                                        | kierowanie / ścieżka nawigacji                                        |
| narzędziowy (tool-driven) / narzędziowa / narzędziowe                                                                  | przez narzędzia / obsługiwane                                         |
| ustalenia robocze / ustalenie robocze / ustaleń roboczych                                                              | uzgodnienia robocze                                                   |
| baza scalenia / bazę scalenia                                                                                          | wspólny przodek (merge base)                                          |
| mechanizm wytwarzania                                                                                                  | proces wytwarzania                                                    |
| mechanizm procesowy                                                                                                    | proces                                                                |
| agent kodujący AI / agent kodowania AI                                                                                 | agent AI                                                              |
| maintainer / maintainerzy                                                                                              | opiekun projektu                                                      |
| człowiek w pętli                                                                                                       | tryb z udziałem człowieka                                             |
| obietnica (Promise)                                                                                                    | Promise                                                               |
| obietnica pływająca                                                                                                    | obiekt Promise pozostawiony bez obsługi                               |
| miejsce zdefiniowania / miejsca zdefiniowania                                                                          | dokument nadrzędny / wskazane źródło                                  |
| miejscu zdefiniowania / miejsc zdefiniowania                                                                           | dokument nadrzędny / wskazane źródło                                  |
| miejscem zdefiniowania / miejscami zdefiniowania                                                                       | dokument nadrzędny / wskazane źródło                                  |
| inkrement / inkrementacja                                                                                              | przyrost / zwiększenie                                                |
| inkrementacyjny / inkrementacyjna / inkrementacyjne                                                                    | przyrostowy                                                           |
| pętla inkrementacyjna                                                                                                  | pętla weryfikacji przyrostu                                           |
| pętla weryfikacyjna                                                                                                    | pętla weryfikacji                                                     |
| rozmieszczanie zakresu                                                                                                 | niekontrolowane rozszerzanie zakresu                                  |
| testy ukierunkowane                                                                                                    | testy dotyczące zmienionego zakresu                                   |
| usuń diagnostykę                                                                                                       | usuń błędy i ostrzeżenia zgłoszone przez narzędzia                    |
| tymczasowa diagnostyka                                                                                                 | tymczasowy kod diagnostyczny                                          |
| powtarzaj do czystości                                                                                                 | powtarzaj aż kontrole zakończą się bez błędów i ostrzeżeń             |
| budowalny / budowalna / budowalne                                                                                      | możliwy do zbudowania                                                 |
| weryfikacja bazowa                                                                                                     | weryfikacja stanu wyjściowego                                         |
| znana dobra baza                                                                                                       | sprawdzony stan wyjściowy                                             |
| ostrzeżenia bazowe                                                                                                     | ostrzeżenia występujące w stanie wyjściowym                           |
| cienkie pokrycie                                                                                                       | niewystarczające pokrycie testami                                     |
| kontrola dymna                                                                                                         | podstawowy test działania (smoke test)                                |
| wierność wyjścia                                                                                                       | zgodność wyników                                                      |
| od końca do końca                                                                                                      | od początku do końca                                                  |
| walidacja / walidować / zwalidować / walidowany (validate)                                                             | sprawdzenie poprawności / sprawdzić poprawność / potwierdzić          |
| równoważny / równoważna / równoważnik (equivalent)                                                                     | analogiczny / odpowiednik                                             |
| kandydat wydania                                                                                                       | kandydat do wydania                                                   |
| końcowy kandydat / końcowym kandydacie                                                                                 | ostateczna wersja zmian                                               |
| końcowy etap (final candidate)                                                                                         | ostateczna wersja zmian                                               |
| kandydat rozpoznania / kandydaci rozpoznania                                                                           | kandydat do sprawdzenia / kandydaci do sprawdzenia                    |
| kandydat do odkrycia / kandydaci do odkrycia / kandydatami do odkrycia                                                 | kandydat do sprawdzenia / kandydaci do sprawdzenia                    |
| inkrementacja wersji                                                                                                   | zwiększenie numeru wersji                                             |
| granularność                                                                                                           | szczegółowość                                                         |
| zapach kodu                                                                                                            | symptom problemu projektowego (code smell)                            |
| klasa boska                                                                                                            | klasa o nadmiernej liczbie odpowiedzialności (God Class)              |
| zazdrość funkcji                                                                                                       | metoda nadmiernie korzystająca z danych innego obiektu (Feature Envy) |
| grant open source                                                                                                      | udzielenie uprawnień na zasadach licencji open source                 |
| ziarno dokumentu                                                                                                       | szablon wyjściowy dokumentu                                           |
| pliki społecznościowe                                                                                                  | pliki dotyczące współpracy przy projekcie                             |
| oś ortogonalna / oś wielu implementacji                                                                                | cecha niezależna / wielość implementacji                              |
| zdrowie kodu                                                                                                           | jakość i kondycja kodu                                                |
| goły odnośnik                                                                                                          | sam odnośnik                                                          |
| postać zagęszczona                                                                                                     | postać skrócona                                                       |
| wolne wejście / wolny tekst                                                                                            | odpowiedź w dowolnej formie tekstowej                                 |
| pusta selekcja                                                                                                         | brak wybranych opcji                                                  |
| kontrole przechodzą                                                                                                    | kontrole kończą się pomyślnie                                         |
| krzyżowe skażenie                                                                                                      | stosowanie reguł jednego projektu w innym                             |
| przepływ pracy wytwarzania                                                                                             | proces wytwarzania oprogramowania                                     |
| trasa wejścia                                                                                                          | ścieżka nawigacji                                                     |
| współpracownik (contributor)                                                                                           | osoba współtworząca projekt                                           |
| atrybucja                                                                                                              | przypisanie autorstwa                                                 |
| selekcja                                                                                                               | wybór                                                                 |
| destylacja (dokumentacji)                                                                                              | upraszczanie przez usuwanie powtórzeń                                 |
| odtwarzalny (revisitable) / odtwarzalna / odtwarzalne                                                                  | możliwy do powtórzenia / do powrotu                                   |
| rozstrzygnięta lokalizacja                                                                                             | ustalona lokalizacja                                                  |
| wykonalne i użyteczne                                                                                                  | użyteczne i wskazujące działania                                      |
| zaspokaja rolę / zaspokoić rolę                                                                                        | pełni rolę / spełnia wymagania roli                                   |
| dopychany                                                                                                              | wydłużany na siłę                                                     |
| rządzi (reguły)                                                                                                        | obowiązuje w                                                          |
| orkiestruje proces                                                                                                     | określa przebieg procesu                                              |
| wtóruje                                                                                                                | powtarza                                                              |
| wyprodukuj (inwentaryzację)                                                                                            | sporządź wykaz                                                        |
| nazwany po                                                                                                             | o nazwie odpowiadającej                                               |
| wąska (definicja) / wąską / wąskie / wąskiej                                                                           | ograniczona do konkretnej roli                                        |
| rany (wounds)                                                                                                          | dolegliwości                                                          |
| wstrzymanie (standby)                                                                                                  | stan gotowości                                                        |
| pływające obietnice / pływająca obietnica                                                                              | obiekty Promise pozostawione bez oczekiwania na wynik                 |
| awaituj / awaitować                                                                                                    | używaj `await`                                                        |
| asercja niepustości                                                                                                    | asercja wartości nie-null                                             |
| czyste szwy                                                                                                            | jasno określone punkty rozszerzeń                                     |
| budżet ramki / budżecie ramki                                                                                          | czas jednej ramki                                                     |
| oparte na pień / oparte na pniu                                                                                        | oparte na głównej gałęzi (trunk-based)                                |
| obsługuje odbiorców / obsługuje dwóch odbiorców                                                                        | jest przeznaczony dla                                                 |
| pojednanie (dokumentów) / pojednywanie (dokumentów)                                                                    | uzgadnianie                                                           |
| funkcjonalność zewnętrzna                                                                                              | działanie widoczne z zewnątrz                                         |
| zbiór bazowy integracji                                                                                                | bazowa wersja integracyjna                                            |
| rozstrzyga się do                                                                                                      | jest przypisana do / wskazuje na                                      |
| rozstrzyga się na                                                                                                      | wskazuje na / odnosi się do                                           |
| biblioteka standardowa (dokumentów)                                                                                    | biblioteka standardów                                                 |
| przyczyna źródłowa / przyczyny źródłowej (root cause)                                                                  | pierwotna przyczyna                                                   |
| instrukcja wykonywalna                                                                                                 | instrukcja przeznaczona do wykonania                                  |
| kontrola przechodzi                                                                                                    | kontrola kończy się pomyślnie                                         |
| wykonalne (actionable)                                                                                                 | pozwalające podjąć działanie                                          |
| zalążek (dokumentu) / zalążki (dokumentów)                                                                             | szablon początkowy                                                    |
| autorytet (zakres uprawnień)                                                                                           | zakres uprawnień                                                      |
| powierzchnia API                                                                                                       | zakres publicznego API                                                |
| kształty poleceń (command shapes)                                                                                      | postać poleceń                                                        |
| wyciszenie / wyciszenia / wyciszeniu / wyciszeniem / wyciszone / wyciszona / wyciszony / wyciszeni (suppressed)        | pominięcie / pominięte                                                |
| zwolnienie / zwolnienia / zwolnieniu / zwolnieniem / zwolnione / zwolniona / zwolniony / zwolnieni (exemption)         | pominięcie / pominięty                                                |
| utwardzenie / utwardzenia / utwardzaniu / utwardzeniem / utwardzanie / utwardzania (hardening)                         | zabezpieczenia                                                        |
| utwardzony / utwardzona / utwardzone / utwardzeni (hardened)                                                           | wzmocniony / wzmocniona / wzmocnione                                  |
| wzmocnienie / wzmocnienia / wzmocnieniu / wzmocnieniem (hardening)                                                     | zabezpieczenia                                                        |
| warstwowość / warstwowości (layering)                                                                                  | podział na warstwy                                                    |
| inwentarz / inwentarza / inwentarzu / inwentarze / inwentarzy (produced listing)                                       | wykaz                                                                 |
| członek / członka / członkowi / członkiem / członkowie / członków / członkom / członkami / członkach (instance member) | składnik                                                              |
| członkostwo / członkostwa / członkostwu / członkostwem / członkostwie (instance membership)                            | przynależność                                                         |
| koniec API (endpoint)                                                                                                  | punkt końcowy                                                         |
| informatyka sądowa                                                                                                     | informatyka śledcza                                                   |
| dostęp bezobsługowy                                                                                                    | dostęp bez nadzoru                                                    |
| dzwoni do domu / telefonuje do domu                                                                                    | łączy się z powrotem / wywołuje połączenie zwrotne                    |
| wirus (jako określenie malware)                                                                                        | złośliwe oprogramowanie                                               |

## Untranslated

Settled loanwords and identifiers stay in English form in Polish output:

- `endpoint`, `frontend`, `backend`, `merge`, `pull request`, `lint`, `roadmapa`, `due diligence`, `copyleft`, `SBOM`, `open source`, `Promise`, `frontmatter`, `trunk-based development`, `await`
- `hook`, `guard`, `handler`, `scorecard`, `advisory`, `typecheck`, `governance`, `handoff`, `follow-up`, `self-check`, `control plane`, `read-only`, `offline`, `upload`, `timeout`, `runner`, `blocker`, `checklist`, `lookup`, `wildcard`, `step-up`, `auth`, `agent tooling`, `runbook`, `prefetch`, `tenant` - settled loanwords in expert register - they decline normally where Polish grammar requires it (`hooka`, `scorecardy`, `tenanta`, `ransomware`, `malware`, `keylogger`, `stealer`, `infostealer`, `RAT`, `C2`, `spam`, `phishing`, `host`)
- Acronyms: `API`, `SDK`, `CLI`, `UI`, `URL`, `HTTP`, `JSON`, `YAML`, `XML`, `SQL`, `REST`, `IDE`, `CI/CD`, `ASCII`, `UTF-8`, `CRLF`, `npm`, `git`, `ADR`, `NFR`, `OSS`, `CVE`, `CWE`, `JWT`, `RBAC`, `SSH`, `OWASP`, `ASVS`, `DORA`, `SOC 2`, `ISO/IEC`, `MR`, `CVSS`, `ATAM`, `RAG`, `PoC`, `TOTP`, `CSP`, `SCA`, `SLO`, `RPO`, `RTO`, `LOC`, `NIST`, `IEEE`, `FIRST`, `WSTG`, `MITRE`, `RDP`, `WMI`, `BITS`, `MSI`, `VSS`, `LSA`, `IFEO`, `MFA`, `AV`, `OEM`, `RMM`, `USN`, `WER`, `BAM`, `AMCACHE`, `SHIMCACHE`, `NGC`, `WoL`
- Product and technology names: `Docker`, `Kubernetes`, `Microsoft Fabric`, `Power BI`, `Git`, `SemVer`
