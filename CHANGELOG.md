# Changelog

All notable changes to DRAFT are documented in this file.

Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning
follows the rules in [`CONTRIBUTING.md`](.github/CONTRIBUTING.md#versioning) (major = the Matrix
itself changes, minor = a dimension's discipline changes, patch = clarification with no
change of meaning).

This file tracks the **method's** version history. For the live state of a given System
built with DRAFT, see that System's own `.draft/STATE.md`.

## [Unreleased]

*The composition cycle opens here: `[DRAFT-COMPOSE]`, sibling composition, and
`draft-compose` built as a plain reader before any protocol is specified.*

### Changed

- **CATALOGUE is a DRAFT x GRAIN board.** `DRAFT_tools/CATALOGUE.md` marks what each
  cell holds (anchor, frame, projection, raw intake, out of place), then gives each
  tool its footprint: the cells it reads, writes and judges. A transition is a
  footprint on two dimensions, not a place. HARD_RULE 11 now cites `Board`.
  Version impact declared: patch, to confirm by the owner.
- **GRAIN ladder diagrams are Mermaid.** `skills/grain/references/ladder.md`: a rung's
  diagram is Mermaid in a .md file opened in preview, never ASCII geometry for
  structure. ASCII read poorly for the owner. Version impact declared: patch, to
  confirm by the owner.
- **One license for the whole repository: Apache 2.0.** The READMEs announced CC BY 4.0
  for the documentation while `METHOD.md`, `LICENSE` and every SPDX header said Apache
  2.0. Apache 2.0 names documentation source in its own definitions, so it covers the
  text too. Version impact declared: none.
- **`SECURITY.md` describes the current repository**, scripts and workflow included.
  Version impact declared: none.

### Added

- `scripts/check_docs.py`, run by `make lint`: internal links must resolve and every
  version stamp must match `skills/draft/version`. Links with a title are read too.
  Version impact declared: none.

## [0.76.0] - 2026-12-05

Minor by exception, major in kind: DRAFT stays in 0.x. The Matrix definition widens
and the dimension percentages go. Every existing Matrix is an authors' Matrix by
default, so nothing it holds changes meaning. Migration
in `skills/draft/draft-concept/MIGRATION.md`, delta 0.75.2 -> 0.76.0. First field case:
an open-source emulator received as a zip from a third-party channel, which the method
had no place for.

### Changed

- **A Matrix is the contained work plan of one System Version**, held by one holder,
  produced or known in full or in part. The holder is the System's authors (default) or
  an external holder. One Matrix per Version **and per holder**; an external Matrix never
  has authority over the authors' one. New PASSPORT keys `DRAFT-holder`, `DRAFT-frame`,
  `DRAFT-provenance`.
- **D2 names its three tools.** `dimensions/D2-conception.md` now names the GRAIN
  schema (unit count unknown) before BIOPGE in `reached_by`, and SIMULATE in
  `exit_to_D3` for contracts referencing each other. `METHOD.md` D2 process gains
  the GRAIN schema in the gate step and SIMULATE as step 8. Clarification with no
  change of meaning: both rules already stood in `DRAFT_tools/BIOPGE.md` and
  `CATALOGUE.md`.

### Removed

- **The D1-D3 percentages.** `STATE.md` loses `## Figures`; `Reserves` say what keeps an
  internal dimension from closing; a falling percentage becomes a reopening, cascaded by
  re-verification. An internal dimension is now "bounded, closes", read from its exit
  gate and its entries' `STATE`. Since 0.69.0 the percentage had defined the internal
  class; 0.73.0 removed `overall` and 0.73.1 made the figures optional, but the figures
  themselves had stayed.

### Added

- **`draft-concept/EXTERNAL-SYSTEMS.md`** and `METHOD.md` `[EXTERNAL SYSTEMS]`: what the
  authors expose and the default `Known` status of what is read from it; what an
  external holder does per dimension (D3 read only, no ascension); the **D4 | D3
  boundary** defining reverse engineering, crossed only under a named frame; an intake
  gate (provenance, lawful holding, frame, exclusions, exposure, integrity); and a people
  rule (no identity inference, no profiling).
- **`Known`**, an optional FMBOA column and BIOPGE row carrying a PROBE status. Owed in
  an external Matrix and on any inferred item, including in a partial authors' Matrix.
- **PROPAGATION `external_holder`**: in an external Matrix every error is an error of
  knowledge, never of the System.
- `ETHICS` points to the D4 | D3 boundary.

## [0.75.2] - 2026-11-23

Patch by exception, minor in kind for the header rule: form only. No category,
column, state or discipline changes. Migration in
`skills/draft/draft-concept/MIGRATION.md`, delta 0.75.1 -> 0.75.2.

### Changed

- **SRS-FMBOA head in collapsed blocks.** After the header table: `Sources`,
  `Purposes`, `Silhouette` and `Legend`, each a `<details>` block, split by `---`.
  FRAME claims become list items (`- P1 - For: ...`), the FRAME quote lines go. The
  Legend may add one table per optional column with fixed values. O and A summaries
  drop the `DECISIONS :` prefix. Field use on a live D1 Matrix.
- **`System v.` is `X.Y.Z`**, in the header and in PASSPORT `System-version`. What
  bumps each digit is the System's own rule, never the header's. Migration in
  `skills/draft/draft-concept/MIGRATION.md`, delta 0.75.1 -> 0.75.2.

## [0.75.1] - 2026-11-16

Patch, layout only: the `.draft/` folder. A patch by exception: the layout rule changes,
which CONTRIBUTING files as minor, but 0.75.0 shipped the same day and no Matrix was
written under it. Migration in
`skills/draft/draft-concept/MIGRATION.md`, delta 0.75.0 -> 0.75.1.

### Changed

- **A Matrix is flat.** The five dimension folders under `dimensions/` are removed:
  every dimension file sits at the `.draft/` root. One folder per dimension doubled
  every path and hid the files one level down, for a separation the prefix already
  carries.
- **Every dimension entry starts with `D<n>_`**: `D0_IDEATION.md`, `D1_SRS-FMBOA.md`,
  `D2_SLB-BIOPGE.md`, `D3_DEVJOURNAL.md`, `D4_FEEDBACKS.md`. Extra files and folders
  keep their name after the prefix: `D3_logs/`, `D4_user-mails.md`.
- **Sources move to `.draft/sources/`**: a subject PDF, a brief or a standard, formerly
  at the root of `dimensions/`.
- README: GitHub alerts on the key passages, centered chapter headings, numbered
  "In one minute" subsections.

### Removed

- The canonical folder layout and the 0.73.1 flat variant (`DEV-PASSPORT.md`,
  `SYS-SPECS.md`, `SYS-LOGIC.md`). One layout, nothing to declare in the passport.
  Closed Matrices are not migrated: they stay readable under their own version.
- `make markdown` and `make spell` with `.markdownlint-cli2.jsonc`. No CI ran them; spell
  could never fail (`|| true`), markdown ran with eleven rules disabled and an unpinned
  version. `make lint` now runs `license` and `bundle-check`.

## [0.75.0] - 2026-11-16

Minor, D1 only: the FMBOA tool. Migration in
`skills/draft/draft-concept/MIGRATION.md`, delta 0.74.0 -> 0.75.0.

### Changed

- FMBOA has **one form**, light and extended merged. Core columns `ID STATE ITEM
  Verify Dev Test Source`, always in this order; a file may declare optional columns
  between `Test` and `Source`. Size switches features on (Normative / Decisions split
  past 50 entries, index block past 200), never a variant.
- States are ASCII and fixed: `TODO SET WIP OK KO`. `SET` is the former extended
  "frozen, awaiting D2". Glyphs are no longer adaptable.
- SRS-FMBOA template: the real HEADER.md table instead of quote lines standing for it,
  FRAME quote lines, collapsed legend, one `<details>` per category whose summary
  carries its description (O open), compact separators, optional closing
  `Blockers : Decision owner` section.
- METHOD.md, READMEs, CLA and CONTRIBUTING are ASCII: decorative emoji and section
  signs removed. Archived bundles under `AI-skills/` untouched.

### Removed

- The `!` cost flag column. Fatal is what M means, contested is what A means: the
  contested row cites its A id in `Source`.

### Fixed

- SRS expands to *System Requirements Specification*, the ISO/IEC/IEEE 29148 name
  (SyRS there; the sigle stays SRS). Was *System Requirements and Specifications*.
  Every D1 title reads `# SRS-FMBOA : System Requirements Specification`, the
  template included, which read `# (⭓1) System Requirements & Specifications`.
- CONTRIBUTING states the current version.

### Added

- `stress-gate`: four traps from a Go backend gate (overlay keeps gate files out of
  the repo, the unwrapped component as oracle, the new test run against the old file,
  a throwaway PostgreSQL for SQL paths).

## [0.74.0] - 2026-11-15

Breaking for the file format and the names, not for what each dimension means. Migration
steps in `skills/draft/draft-concept/MIGRATION.md`, delta 0.73.1 -> 0.74.0.

### Added

- **DRAFT Tools** carry the step between two dimensions, each with its verb: PROBE
  (Discover), FRAME and FMBOA (Register), GRAIN schema and BIOPGE (Articulate), SIMULATE
  and AUDIT (Fabricate), STRESS-TEST (Track), VERSION ASCENSION (Ascend, to the next
  Version or a fork). Rules of each in `skills/draft/DRAFT_tools/`.
- **FRAME** heads every D1 file: what the System is for (G0) and its silhouette (G1), as
  numbered claims every requirement serves.
- **GRAIN** (G0 analogy to G6 execution) is the focal of every tool. `CATALOGUE.md` maps
  each tool on dimension x GRAIN. Hard rule: an internal dimension never holds a grain
  finer than its anchor.
- **FMBOA light**, `SRS-FMBOA.template.md`, is the default D1 form. The former model is
  FMBOA extended.
- **Public bundles**: `skills/` holds `draft`, `grain` and the software instances
  `stress-gate` and `api-probe`. A Claude Code plugin marketplace
  (`.claude-plugin/marketplace.json`), and `make bundle` for release assets: one zip per
  skill, a full zip, and a single-file edition for any AI.

### Changed

- D3 is **Fabrication**, D4 **Consumption**. The verbs name the step into each dimension.
- The D1 sigle is **SRS**: `SRS-FMBOA.md`, *System Requirements and Specifications*.
- Hard rules rewritten: the question cap moved into FMBOA, the body-shape rule into
  BLOCK-FORMAT; three rules added (no tool rule in a dimension file, no bare dimension
  file name, the grain ceiling).
- The README is written for first-time readers.

### Removed

- Every `<!-- DRAFT:... -->` marker: no DRAFT parser will exist. A block is named by its
  heading, a dimension file by its header table.
- This repository's own `.draft/`: DRAFT is an environment of tools and methods, it
  carries no Matrix of its own.
- Sub-skills: `any-corpus-to-draft` became FMBOA step 0, `system-topo` became the GRAIN
  schema of the `grain` skill.

## [0.73.1] - 2026-10-29

Additive and optional. Nothing is renamed, no Matrix needs migrating. Applied on the
tree_nity Matrix after the project moved from C++ to Go.

- **A Matrix may be flat.** `DEV-PASSPORT.md`, `SYS-SPECS.md`, `SYS-LOGIC.md` side by side
  in `.draft/`. A dimension file is identified by its header marker, not its path. Hard
  rule 11 now bans only the bare dimension name.
- **A tracker may replace `STATE.md` and `PENDING.md`.** New passport key `Dev-tracker`.
  The authored D1-D3 percentages become optional.
- **Audit verdicts carry their evidence**, `run` or `read`, suspected failures are probed
  first, and the report lists what was not run.
- **A replaced substrate** (change of language) has its own propagation rule.

## [0.73.0] - 2026-09-26

The shape release. A block body may now be a fenced yaml mapping instead of a
Markdown table, and a dimension file is named after the tool that produced it.
Dimension semantics are unchanged: no entry, block or figure moves. Applied first
on the tree_nity Matrix on 2026-09-20, then normalised back into the method.
Measured there: `PASSPORT.md` 2144 -> 907 bytes, `STATE.md` 3887 -> 3086.

### Body shape follows the data

- **Flat key to value -> fenced yaml. One entity with a fixed field list -> vertical
  table. A record set -> horizontal table.** The rule is the data, never taste, and it
  is now a hard rule. A horizontal table is already the dense form: converting it to
  yaml multiplies its line count by its column count.
- `PASSPORT.md` and `STATE.md` take yaml bodies. `PENDING.md` stays three horizontal
  tables, and its model now says why.

### Tool against role

- **The case of a marker type says what the block is.** UPPERCASE is a TOOL that could
  be substituted: `FMBOA`, `BIOPGE`, `TOPOS`. lowercase is a ROLE of the method with no
  alternative: `passport`, `state`, `pending`, `condition`, `conception`, ...
- **A dimension file is named `<SIGLE>-<TOOL>.md`**: `CONDITION.md` -> `RSD-FMBOA.md`,
  `CONCEPTION.md` -> `SLB-BIOPGE.md`. `CONDITION.md` stated the dimension twice, the
  folder already carrying it, and hid which tool was used. RSD is the
  Requirements and Specifications Document, SLB the System Logical Blueprint. D0, D3
  and D4 journals keep their names: they have no tool to name.
- The first column of a BIOPGE table is named `BIOPGE`, not `Field`. The `Tagline` row
  becomes `Tag`.

### Contract surface

- **Generic titles**: `# SYSTEM PASSPORT`, `# SYSTEM STATE`, `# SYSTEM PENDING DEV`.
  The System name lives in the body, so a title never drifts from the facts.
- **The header block is conditional.** A file whose body already names the System and
  the method version drops it. A record-set file - `PENDING.md`, every dimension file -
  keeps it. The header marker becomes `<!-- DRAFT:<role> -->` with yaml keys, and
  gains an optional `method-config` (`only`, `scope`) stating how a Matrix restricts
  the method.
- **`STATE.md` gains three typed sections**, `RESERVES`, `PROPAGATION`, `SESSIONS`.
  `not-verified` is normative: a figure names what it does not prove. A percentage
  earned against a test double is not the same fact as one earned against the real
  thing, and the number alone cannot tell them apart.
- A long dimension file carries an index block of ID ranges at its head, and
  `<details>` chapters. On tree_nity a targeted range read cost 841 bytes against 47137
  for the whole file.

### No reader tool

- **The DRAFT Panel is abandoned**, and `PANEL.html` / `panel/` leave the layout. The
  method ships no reader. The human-facing form of D1 and D2 is **one rendered PDF
  each**, produced from the Matrix for a presentation: the Markdown stays the source,
  the PDF is a projection with no authority of its own.

### Migration

- `AI-skills/draft-v0-73-0/`, delta and procedure in `draft-concept/MIGRATION.md`, with
  four yaml traps met in practice: a tab in indentation, a bare `a, b` parsing as one
  string, a key carrying a space, a meta block deleted instead of collapsed.

## [0.72.0] - 2026-09-10

The block release. Every structured table of a Matrix becomes a block a tool can read
and rewrite without touching prose. Dimension semantics unchanged.

### Blocks

- **One marker line, then one Markdown table**: `<!-- draft:<type> key=value -->`, with
  five types, `fmboa`, `biopge`, `topos`, `passport`, `state`. A tool reads and writes
  blocks only, never prose. First reader: the DRAFT Panel, which read the migrated
  Inception Matrix with zero diagnostics, each block round-tripping byte for byte.
- **FMBOA**: `ID`, `!`, `State` columns mandatory. The `Label`, `D2`, `D3` dashboard
  columns are dropped: they were derived.
- **BIOPGE**: `Covers`, `Delivers` and `Tagline` become rows. `@id` references allowed
  in Inputs and Outputs.
- **TOPOS**: yaml blocks become vertical tables.

### No derived values

- **A header carries identity and method keys only.** A count, an exception list, a
  coverage figure, a gate or a mean is never written: a reader derives it. One no reader
  computes yet stays, recorded in `PENDING.md` as owed.
- `STATE.md` percentages leave the header for one state block. **`overall` is removed**:
  a weighted mean of authored figures informed no decision.
- The `[DRAFT]` quoted fields of `PASSPORT.md` become one passport block. `System-stack`
  added, optional.

### Packaging

- **The skill is published as a routed folder**, `AI-skills/draft-v0-72-0/`: a root
  index that routes only, and leaf files loaded one at a time. This is the form the
  skill already had in use; up to 0.71.0 this repository published a flattened single
  file, a second source that could drift from the first. The 0.68.0 to 0.71.0 files stay
  unchanged.
- `REPO-LAYOUT` admits an optional `PANEL.html` and a vendored `panel/`, never part of
  the Matrix.

## [0.71.0] - 2026-09-07

The naming release, and the README replaced by the fuller reference that had been
maintained outside this repository.

### D4 Terrain becomes D4 Track

- The method has carried its own acronym since 0.68.0 without ever stating it:
  **D**iscover, **R**egister, **A**rticulate, **F**abricate, **T**errain. Four verbs and
  one noun - and a French word used in English, which broke the only series that makes
  the name legible.
- **`Track` replaces it.** It is a verb, it matches D4's actual discipline (*observe,
  collect, do not re-architect from a single anecdote*), and it is already the verb of
  the method's own guaranty: *track and invert epistemic degradation*. The name now
  closes on itself.
- **"Terrain feedback" survives as an expression**, in `SUPPORT.md`, `CONTRIBUTING.md`
  and the issue template: it names what D4 collects, and it remains the right word for
  that. Only the dimension's name changed.
- A dimension name is not cosmetic, so this is a minor version rather than a patch.

### The README is now the full reference

- The README is replaced by the reference document that had been developed and kept
  inside another System's Matrix. It is **151 lines the public repository never had**,
  and it is better structured on three counts: the five dimensions sit under **one**
  `DIMENSIONS` section instead of being five top-level headings among thirty-six; each
  dimension is named by its **format and its deliverable** - `TOPO`/SBC, `FMBOA`/SRS,
  `BIOPGE`/SBP, `System itself`/SPE, `LOGS`/SEF; and the overview table gains a
  **Method** column, which is where the acronym becomes visible at a glance.
- Nothing from the 0.70.0 README was lost: the layout rules, the workspace tree and the
  measured `[LEVERAGE]` section were re-injected into it.
- **The method's reference now lives in the method's own repository.** It was previously
  maintained in the `.draft/` of an unrelated System, which is precisely the duplication
  DRAFT exists to prevent.

## [0.70.0] - 2026-09-07

The layout release. Written from an audit of six live Matrices, which found **three
naming conventions for the same five folders** (`0-`, `D0-`, `0-discovery`), a
subject-level artifact solved twice under two different names, and **five of six Matrices
declaring no method version at all**. Nothing in dimension semantics, FMBOA, BIOPGE or
`[PROPAGATION]` changed: this release makes the workspace legible, not different.

### Layout, now normative

- **The dimension folder carries the `D` prefix**: `D0-emergence`, never `0-emergence`. A
  bare digit reads as an arbitrary ordinal to a reader who does not already know the
  method, and no tool can locate a dimension reliably while conventions differ. The
  **suffix is the dimension's own name and never varies** - a Matrix naming D0
  `discovery` is non-conformant, however defensible the word.
- **A source the System is built *from*** - subject PDF, client brief, standard, contract
  - sits at the **root of `dimensions/`**, never inside a dimension folder. It feeds D0
  comprehension, D1 extraction, D2 coverage, D3 conformity and the D4 defense alike, so
  filing it under one dimension makes the four others cite across a boundary. This does
  not breach "the five and only the five", which governs the dimension **folders**. The
  rule carries the boundary both prior ad-hoc answers lacked: **a source, never an
  output** - whatever the Matrix authors belongs to the dimension that authors it.
- **`method-vers` is mandatory** in every contract-surface header block. A Matrix that
  declares no method version can be neither read correctly nor migrated, because nothing
  states what it would be migrated *from*. This was already in the header model and
  absent from practice, which is why it is now stated as a rule.

### Migration

- `AI-skills/DRAFT-v0-70-0.md` added; `DRAFT-v0-68-0.md` and `DRAFT-v0-69-0.md` kept
  unchanged so a port stays diffable.
- The 0.69.0 -> 0.70.0 delta ships with its procedure, including two warnings earned in
  practice: **`git mv`, never copy** - a relocation executed as a copy leaves two live
  trees and produced one obligation under two binding IDs in a real Matrix - and **the
  references are the work, not the rename**, SPDX-FileName fields included.
- Conformity is unchanged and still binds the reader: a Matrix declaring
  `maintained-with 0.69.0` stays conformant to 0.69.0 indefinitely. Migration is never
  obligatory.

### The method now applies to itself

- This repository's own `.draft/` was still laid out as `0-emergence`. It is migrated,
  so the method's own Matrix obeys the rule the method publishes.
- Three normative paths read `.draft/2-conception/CONCEPTION.md`, missing the
  `dimensions/` segment entirely - two in `README.md`, one in `GLOSSARY.md`. Repaired.
- `.draft/STATE.md` opened with `# state # System state` where its own template requires
  `# STATE #`. Repaired.

### Naming

- The README title states the acronym the method has carried since 0.68.0 without ever
  saying it: **D**iscover, **R**egister, **A**rticulate, **F**abricate, **T**errain. The
  previous subtitle, "Deflating development formal method", is retired - "deflating"
  reads as *diminishing* to anyone who has not already read the method.
- `[LEVERAGE]` no longer estimates a multiplier. It reports one traced cycle whose
  figures can be contradicted, and states plainly what is not claimed.

## [0.69.0] - 2026-07-29

The machine-readable release: DRAFT becomes legible to an orchestrator without ceasing to
be written for humans. Several rules that had been operating implicitly are given their
ground, and two are reversed.

### Machine-readable state

- README gained an optional **`[DRAFT-STATE]`** section: a state block
  (`<!-- DRAFT-STATE v1 ... -->`) a `STATE.md` may carry so an orchestrator can read
  Version + dimensions without parsing prose. An HTML comment, invisible in every renderer,
  so `STATE.md` stays the human dashboard it already is. Optional - a System never composed
  with others stays fully conformant without it - and required only for orchestration. The
  block format carries its own version, independent of the method's: an orchestrator
  meeting an unknown block version must decline rather than guess.
- **`overall` is derived, never authored**: `(D1x1 + D2x2 + D3x4) / 7`, rounded, over the
  internal dimensions only. This reverses the original rule ("a human judgement,
  transported, never recomputed"): a hand-written figure cannot be checked, and two authors
  produce two numbers for the same Matrix. The weights follow the cost axis - finishing D3
  costs more than finishing D1. The block consequently carries one derived value, stated as
  an explicit exception to "the block creates no information" rather than left to
  contradict it silently.
- `PASSPORT.md` gains **`System-visibility: public | private | internal`**. It states
  intent, never protection - git has no visibility granularity below the repository, and
  objects pushed to a public remote stay reachable after deletion. D0 and D4 are the
  dimensions the method asks you to fill *unfiltered*, and so the least safe to publish.
- Added `AI-skills/DRAFT-v0-69-0.md`. `DRAFT-v0-68-0.md` is kept unchanged alongside it,
  so a port between method versions stays diffable.

### Foundations made explicit

- **The D0-D4 numbering is an axis of cost of modification**, not an order of execution:
  D0 none, D1 minimal, D2 moderate, D3 high, D4 extreme - a fault reaching your clients
  costs the supplier's credibility. This grounds two rules that previously had none:
  `[PROPAGATION]` repairs at the dimension a fault belongs to because *repairing is
  descending the cost axis*, and "going back is not a failure" becomes arithmetic rather
  than reassurance.
- **D1/D2/D3 are internal** - bounded by the System, measurable, completable. **D0 and D4
  are external** - incoming matter and lived experience, outside the System's control,
  permanently floating, carrying **no percentage at all**. This explains at once why only
  some dimensions have a figure and why `D4: null` reads correctly where `D1: null` would
  not.
- **A percentage may fall.** Injecting D0 or D4 material into D1 lowers it, because the
  truth it must cover grew; enriching D0 alone changes nothing. The fall cascades to D2/D3
  by **re-verification, never recomputation**, so those stay authored facts. A falling
  figure is the measure becoming honest about a System that got bigger, not a regression
  to fix.
- **Absolute rule:** no production without a D0 rich enough to feed a coherent D1. Not a
  partial D1 - nothing.

### Vocabulary

- **`DRAFT`** (the method - one, invariant, versioned in its own right) separated from
  **the `DRAFT Matrix` of a System** (an instance, carried by one versioned individual and
  materialised by its `.draft/`). The method contains; the Matrix is possessed. Grammatical
  test: a possessive or complement takes *Matrix*, otherwise *DRAFT*.
- **`Mutation`** defined as the *state* of a Matrix under revision - opened by a change at
  any dimension, closed when all five re-synchronise. A state, not an event: the version
  bump is its outcome.
- **`Migration`** defined and distinguished from mutation: a Matrix crossing DRAFT
  versions, where the System may not change at all but the method underneath it did.

### Longevity

- `PASSPORT.md` gains **`Method-version: created-with X.Y.Z | maintained-with X.Y.Z`**. A
  Matrix outlives the method version that wrote it, and which DRAFT produced it cannot be
  recovered after the fact.
- A migration is a **judgement task** - no algorithm produces it, only a LLM or a human
  with a great deal of time. Two rules make it safe. **Additive**: the source Matrix stays
  at `.draft-<old-version>/` and is deleted only once the migration is trusted, since what
  is overwritten can no longer be verified. **Reported**: every item is classified
  transported, transformed, abandoned (with its reason) or created, so the result is
  checked by reading the report rather than the whole Matrix. The risk guarded against is
  silent loss, not mistranslation.
- **A Matrix does not expire.** It is conformant to the version it declares in
  `maintained-with`, for as long as it declares it, and a newer DRAFT never invalidates it
  retroactively. Migration is never obligatory. The counterpart binds the reader: a Matrix
  declaring `maintained-with 0.69.0` must be *read* as 0.69.0, and applying newer rules to
  an older Matrix makes the reader the fault, not the Matrix.
- The migration **procedure** is deliberately left unwritten until a real migration
  exercises it - the intended shape being to feed the model the delta between two retained
  AI-skills and let it touch only what that delta implies.

### Human readability

- **Every dimension file carries a header** identifying itself:
  `Dimension | System | Version | Method | Author | File refresh`. A dimension file is read
  in isolation far more often than the passport beside it, and `Method` - the DRAFT version
  it is written under - is what tells a reader which rules apply. Column 1 is `Dimension`,
  not `DRAFT Matrix`: the Matrix is the whole instance, a dimension one of its five faces.
- **A D1 file separates state from content**: a dashboard projecting one row per entry, the
  normative text in full, and the decision reasoning - the last two collapsed. The dashboard
  carries state and never content, and **where dashboard and text disagree the text is
  authoritative and the dashboard is a bug**, the same discipline the state block obeys one
  level up. Past roughly fifty entries the alternative to a projection is deletion.
- **State markers are per entry**, not per dimension: untouched, frozen in D1, in progress,
  built and verified, blocked. Deliberately *not* wired to percentages - deriving a
  dimension figure by counting markers would create a second derivation beside `overall`'s.
- **`D2` and `D3` columns inside the D1 dashboard** show whether propagation has reached
  each entry. `[PROPAGATION]` mandated the cross-dimension check but never said where its
  result is read; these columns are that place.
- **A cost column** flags entries whose failure is fatal or contested at review - the cost
  axis at entry granularity rather than dimension granularity.
- A System **may** keep a **traceability annex** outside FMBOA, for statements that are
  neither hard requirements nor bonus items yet bind real work. One condition: every entry
  names the FMBOA item it binds, and the annex carries no authority of its own. That
  condition is what keeps it an annex rather than a sixth category.

### First terrain

- **D4 opened.** DRAFT was applied to an external System for the first time - a 42
  *Inception* subject, yielding a 166-entry D1. Six observations were recorded and consumed
  the same day into the human-readability rules above. The entry also states what remains
  *unobserved*: no external contributor has used the governance surface, and the
  `DRAFT-STATE` block has been instantiated once and never read by an orchestrator, so
  every machine-readable decision of this release rests on zero real reads.

### Removed

- **`PERMALOG` leaves the method.** The README described it as "not a secured file" while
  it was meant to serve as proof of action; the two cannot both hold, and settling it would
  require anchoring the log outside itself (signed commits, third-party timestamping,
  reflog derivation) - a mechanism this repository's constraints forbid. Withdrawn from
  `README.md`, `GLOSSARY.md` and the current AI-skill until the question is answered.
  `AI-skills/DRAFT-v0-68-0.md` keeps it unchanged, as prior skills are never edited.

### Structure and housekeeping

- `.draft/` restructured: D0-D4 grouped under `dimensions/` (closed at exactly five),
  `extensions/` added (open, unbounded), and a **contract-surface rule** for the dotfolder
  root - only files an orchestrator resolves at a fixed path stay there. The same test
  applied to the repository root moved the contribution surface into `.github/`, taking it
  from 14 entries to 8, with no platform behaviour lost.
- Added `.draft/PENDING.md`, taking over the open-item list `STATE.md` carried, so the
  state file is a snapshot and nothing accumulates in it.
- `GLOSSARY.md` given an explicit maintenance rule - it is a projection of `README.md`, and
  a divergence is a bug in the glossary. It had drifted to announcing v0.68.0.
- Two repository disciplines recorded, both forward-only: a D3 entry states what was
  delivered and what was learned delivering it, not the session that produced it; and a
  commit message names the change it makes. The pre-0.69.0 history is deliberately kept
  unrewritten - its abandoned iterations are evidence the method was practised.

## [0.68.0] - 2026-07-28

The governance release: the method acquired a project around it, and was applied to
itself for the first time.

### Method

- `[RETROACTIVITY]` renamed and rewritten as **`[PROPAGATION]`**, stating explicitly that
  the five dimensions are "one entangled Versioned System, not a pipeline": any change at
  any dimension triggers a propagation check across all four others, for the current
  Version, until that Version is explicitly closed.
- Dimension verbs settled to their final form - Discover, Register, Articulate, Fabricate,
  Terrain - and the `[OVERVIEW]` table introduced as the method's single-glance summary.
- `[STATE.md]` specified as the living reference: a 5-axis dashboard with an `Overall`
  figure, distinct from `PASSPORT.md`'s static identity record.
- `[DIMENSIONAL_LEVERAGE]` added: an estimation of where DRAFT actually pays off, so the
  method warns against its own over-application on low-complexity Systems.
- `[SUB-SYSTEMS]` added: a System may subdivide into child Systems, each carrying its own
  full `.draft/`, in disjoint subtrees. A `.draft/` never contains another `.draft/`.
- Audit block generalized from `2-Conception.md vs [source file]` to `CONCEPTION.md vs
  [object]`, completing the shift from software-only to domain-agnostic.

### Tooling and governance

- Added an AI-skill example (`AI-skills/DRAFT-v0-68-0.md`): an operative condensate of the
  README, loadable into an agentic tool, with the README normative on any discrepancy.
- Added project governance files: `CLA.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`,
  `SECURITY.md`, `SUPPORT.md`, `NOTICE`, `.github/` templates and `CODEOWNERS`. `CLA.md`
  and `CONTRIBUTING.md` were rewritten from scratch - the inherited versions carried an
  ownership-transfer clause incompatible with Apache 2.0.
- `CONTRIBUTING.md` requires a D0-D4 propagation declaration on every non-trivial PR,
  mirrored byte-for-byte in `PULL_REQUEST_TEMPLATE.md` so exactly one canonical shape
  exists.
- Added `CITATION.cff` for academic and technical citation of the method.
- Added `GLOSSARY.md`, centralizing DRAFT vocabulary with citations back to `README.md`.
- Added `.github/FUNDING.yml` (commented skeleton, no active sponsoring link yet) and two
  further issue templates (`feature_request.md`, `ambiguity_report.md`).
- Widened `SECURITY.md` scope to cover AI-skill prompt-injection and jailbreak vectors,
  stating that scope expands once D3 gains an executable substrate.
- Added `Makefile` (SPDX presence check, Markdown lint, spell check, link check, all tools
  resolved ephemerally via `pipx`/`npx`) and `.markdownlint-cli2.jsonc`. Running it found
  real defects rather than confirming health: the `license` target reported success with
  no tool installed, 622 markdownlint issues stood against deliberate formatting, and 8
  files carried no SPDX header despite `CONTRIBUTING.md` requiring one on every file.

### Reflexive application

- **DRAFT applied to its own repository** for the first time: a complete `.draft/` with
  `PASSPORT.md`, `STATE.md` and all five dimension files. The method's claim that "even
  DRAFT has its own DRAFT Passport" stopped being rhetorical.

## [0.67.0] - unreleased as a tagged version

- Pre-release iteration; superseded by 0.68.0. No standalone public release commit is
  distinguishable in git history, so no content is claimed for it.

## [0.66.0] - 2026-07-11

The release that made DRAFT a 5-dimensional method. 0.65.0 had three dimensions.

- **Added `[D0] Discovery` and `[D4] Terrain`**, both initially marked optional. This is
  the change that gave the method its shape: D0 as the permanent floating plane where raw
  material and intuition enter, D4 as the same plane once the System is alive and lived
  in. Before this, DRAFT began at conditions and ended at implementation, with nowhere for
  ideas to come from and nowhere for experience to return.
- Dimensions renamed to the **D-R-A-F-T acronym** (Discovery, Registration, Articulation,
  Fabrication, Terrain), aligning the five names with the method's own name.
- Generalized from software to **any-domain Systems**: "All your Systems exists in 5
  Dimensions" became "Any Systems shown under 5 Dimensions", and the D2 audit block
  stopped naming source files specifically.
- Added the `[ETHICS DISCLAIMER]`: a neutral tool, not a neutral usage. Auditing a
  System's logic to document or improve it is legitimate; auditing it to bypass its
  safeguards is not, regardless of framing.
- Updated `LICENSE` to Apache 2.0 for 2026.

## [0.65.0] - 2026-07-08

First public version. Three dimensions (D1 Conditions, D2 Conception, D3 Implementation),
software-oriented, with the core disciplines already in place.

- **FMBOA** established as D1's classification: Formats, Mandatory, Bonus, Open Points,
  Ambiguities - one line, one checkbox, exactly one category, ambiguities flagged rather
  than silently resolved.
- **BIOPGE** established as D2's logical unit: Boundary, Inputs/Outputs, Process,
  Guaranty, Errors - the falsifiable contract a substrate is then built against.
- `[RETROACTIVITY]` introduced (later `[PROPAGATION]`): the principle that a fault
  returns to the dimension it belongs to rather than being patched where it surfaced.
- `[HARD_RULES]` introduced, including the clause on LLM restrictions: never produce
  architecture without a validated reference checklist, never resolve an ambiguity
  silently, never reclassify a logic error as formal to avoid friction.
- `[HERITAGE]` introduced.
- Clarified system layers and section titles; copyright and owner set in `LICENSE`.

---

## [LICENSE]

> SPDX-FileCopyrightText: 2026 Sayca Jason FERONE <legal@saycalabs.com>

> SPDX-License-Identifier: Apache-2.0

> SPDX-FileName: CHANGELOG.md

> SPDX-FileType: DOCUMENTATION

> SPDX-FileComment: Version history of the DRAFT method itself.

> SPDX-FileNotice: Reconstructed from git history at v0.68.0; 0.65.0/0.66.0/0.68.0 tagged retroactively 2026-07-29.
