# Glossary

> Version: `DRAFT v0.76.0`

> Source of truth: [`METHOD.md`](METHOD.md). Every entry below is extracted from it (or
> from [`skills/draft/`](skills/draft/) where METHOD.md has no
> equivalently condensed form). On any discrepancy, `METHOD.md` prevails - this file is a
> lookup aid, not a second source of definitions.

> **Maintenance:** this file is a projection of `METHOD.md`, under the same rule as the
> derived-value rule - it creates no information, and a divergence from METHOD.md is a
> bug in this file, never in METHOD.md. Re-check it at every method version bump.

This glossary does not reinterpret the method. Where a term is defined verbatim in
`METHOD.md`, that definition is quoted, with its anchor linked. Where a definition is
assembled from several METHOD.md passages, it says so.

---

## DRAFT

> DRAFT is a 5-dimensional invariant matrix.
>
> It tracks any System across its 5 dimensions: emergence, condition, conception,
> incarnation, experience.
> It replaces ad-hoc documentation with a single traceable contract, auditable by humans
> or AI without loss of logical content.
>
> Within DRAFT, you can create ; audit ; build ; retro-engineer... everything. Any real or
> future "System".

Source: [`METHOD.md`](METHOD.md), `### a) "DRAFT" definition`.

---

## DRAFT Matrix (of a System)

> DRAFT is the method : one, invariant, versioned in its own right.
> The DRAFT Matrix of a System is the contained work plan of one System Version : an
> instance of the method, held by one holder, and materialised by that holder's .draft/
> folder. It may be produced or known in full, or only in part.
>
> The holder is the System's authors, by default, or anyone outside them : an external
> holder. One Matrix per Version and per holder. An external Matrix never has authority
> over the authors' one. See [EXTERNAL SYSTEMS].
>
> The method contains ; the Matrix is possessed.

Source: [`METHOD.md`](METHOD.md), `### a-bis) "DRAFT" vs "DRAFT Matrix"`.

The test is grammatical: if the phrase takes a possessive or a complement - *its* Matrix,
the Matrix *of Pan Bagnat v2* - the word is **Matrix**. Otherwise it is **DRAFT**: a DRAFT
repository, the DRAFT method, the DRAFT protocol.

The distinction is load-bearing for [mutation](#mutation): DRAFT does not change when a
System moves from v1 to v2 - that System's own Matrix does.

See [External System, holder, Known](#external-system-holder-known) (since v0.76.0).

---

## Mutation

> MUTATION is the state of a Matrix under revision : opened by a change at any dimension,
> closed when all five are re-synchronised. Internal to one System, under a constant
> method.
>
> It is a state, not an event. The version bump is its outcome, not the mutation itself.

Source: [`METHOD.md`](METHOD.md), `### a-ter) "Mutation" vs "Migration"`.

Not to be confused with [migration](#migration), which crosses method versions.

Restated: the state of a Matrix under revision - opened by a change at any dimension, closed when all
five are re-synchronised. It is a state, not an event - the version bump is its outcome,
not the mutation itself. See [PROPAGATION](#propagation), which holds "until the Version is
explicitly closed": that open interval is the mutation.

---

## Migration

> MIGRATION is a Matrix moving from one DRAFT version to another. The System may not
> change at all ; the method underneath it did.
>
> A migration is a JUDGEMENT TASK, not a mechanical transformation : no algorithm produces
> it, only a LLM or a human with a great deal of time.

Source: [`METHOD.md`](METHOD.md), `### a-ter) "Mutation" vs "Migration"`.

Two rules make it safe: **additive** - the source Matrix stays at `.draft-<old-version>/`,
deleted only once the migration is trusted - and **reported** - every item classified as
transported, transformed, abandoned (with reason) or created. The risk being guarded
against is silent loss, not mistranslation. Distinct from [mutation](#mutation).

**Never obligatory.** A Matrix is conformant to the version it declares in
`maintained-with`, indefinitely; a newer DRAFT does not invalidate it retroactively. The
counterpart is that such a Matrix must be *read* under the version it declares - a reader
applying newer rules to an older Matrix is the one at fault.

---

## Internal and external dimensions

> D1, D2, D3 are internal: bounded by the System, therefore they can be closed. Where
> one stands is read from its exit gate and from the `STATE` of its entries.
> D0 and D4 are external: incoming matter and lived experience, outside the System's
> control. They float permanently and never close.
>
> No dimension carries a percentage (removed in v0.76.0).

Source: [`METHOD.md`](METHOD.md), `#### b) Internal (D1/2/3) and external (D0/4) dimensions`.

---

## Cost axis (why D0 to D4)

> The numbering is not an order of execution. It is the cost of creating, modifying or
> refactoring at that dimension: D0 none, D1 minimal, D2 moderate, D3 high, D4 extreme -
> a fault reaching your clients costs the supplier's credibility.

Source: [`METHOD.md`](METHOD.md), `### Why 0 to 4 : the cost axis`.

Two consequences: [PROPAGATION](#propagation) repairs at the dimension a fault belongs to
because **repairing is descending the cost axis**. The weighted `overall` once derived
from it was removed in v0.72.0: a mean of authored figures informed no decision.

---

## System (/ Version)

> Within DRAFT, your project is called a "System", or a "Version". It is your any-domain
> versionned object to dev within DRAFT.
>
> - A living Business, or an original one to create ?
> - A customer blur idea, an existant system to fork ?
> - A Software project ? An exotic domain System, or retro-engineered, maybe a simply
>   audited one ?
>
> Every System can be injected into the DRAFT Matrix... even DRAFT has its own DRAFT
> Passport.

Source: [`METHOD.md`](METHOD.md), `### b) "System" definition`.

---

## The five dimensions (D0-D4)

Source: [`METHOD.md`](METHOD.md) `[OVERVIEW]` table.

| Dimension | State | Content | Format |
| --- | --- | --- | --- |
| **D0** Emergence | Emergent | Raw ideas, materials and perpetual questions | Any-format notes/schemas/docs |
| **D1** Condition | Conditional | System's rules, single source of truth | Markdown FMBOA journal |
| **D2** Conception | Conceptual | System's specification, logic phase | Markdown BIOPGE schema |
| **D3** Fabrication | Functional | System's substrate, build, while dev/fix phases | Markdown Journal + System itself |
| **D4** Consumption | Empirical | System's living state, perpetual usage feedback | Any-format feedbacks for next version |

> You can start from any starting dimension, spread to all others and bypass any
> unnecessary dimension -> caution to over-engineering low complexity Systems.

Source: [`METHOD.md`](METHOD.md), `[OVERVIEW]`.

### D0 - Discover : System emergence

- Collect. Do not filter.
- Note. Do not commit.
- No structured file is required at this stage.
- Zero classification. Zero FMBOA. Zero BIOPGE.

> D0 is a permanent floating plane, not a gate. It is where raw creativity and
> intellectual matter come from, mostly human intuition. Same plane as D4 (real, lived
> experience), but without the System yet in place.
>
> D0 is invoked only for non-existent Systems, or brainstorms for upgrades.

Source: [`METHOD.md`](METHOD.md), `[D0] Discover : System emergence`.

### D1 - Register : System condition

- Decompose. Do not architect.
- Classify. Do not resolve.
- Flag ambiguities. Do not resolve them silently.
- Zero code (D3). Zero file structure (D3). Zero BIOPGE (D2).

Produces `D1_SRS-FMBOA.md`, organized into the five [FMBOA](#fmboa) categories.

Source: [`METHOD.md`](METHOD.md), `[D1] Register : System condition`.

### D2 - Articulate : System conception

- Specify. Do not implement.
- Validate logical consistency. Do not explore.
- Zero code. Zero language syntax. Zero idioms.

Produces `D2_SLB-BIOPGE.md`, one [BIOPGE](#biopge) block per logical unit.

Source: [`METHOD.md`](METHOD.md), `[D2] Articulate : System conception`.

### D3 - Fabricate : System fabrication

- Translate the contract into the target substrate. Do not redesign it.
- Fix form in place. Do not refactor architecture on the fly.
- Flag logic errors -> return to D2.
- Flag systemic incoherence -> escalate to D1.

> The substrate is whatever the System is made of: source code, a physical build, an
> organizational rollout, a manual process. D3 is where the D2 contract stops being an
> abstract plan and starts existing.

Governed by the [formal / logic / systemic incoherence](#formal-error--logic-error--systemic-incoherence)
distinction.

Source: [`METHOD.md`](METHOD.md), `[D3] Fabricate : System incarnation`.

### D4 - Track : System consumption

- Observe. Do not re-architect from a single anecdote.
- Collect friction and feedback from real use. Do not filter it into D1 yet.
- Zero code. Zero BIOPGE. This layer feeds D0 for the next cycle, it does not bypass
  D1/D2 directly.

> D4 is the System alive, seen as something lived-in or used rather than as an open
> machine. Same plane as D0, but with the System now in place.

Source: [`METHOD.md`](METHOD.md), `D4 Track : System experience`.

---

## DRAFT Tool

An instrument carrying one **step** between two dimensions, replaceable by another
instrument doing the same step: PROBE (Discover, ? -> D0), FRAME and FMBOA (Register,
D0 -> D1), GRAIN schema and BIOPGE (Articulate, D1 -> D2), SIMULATE and AUDIT
(Fabricate, D2 -> D3), STRESS-TEST (Track, D3 -> D4), VERSION ASCENSION (Ascend, D4 ->
next Version or fork). Since v0.74.0.

Source: [`METHOD.md`](METHOD.md), `DRAFT TOOLS`; every tool in
[`skills/draft/DRAFT_tools/`](skills/draft/DRAFT_tools/).

---

## GRAIN

The level of detail of a description of one System: G0 analogy, G1 silhouette, G2
topology, G3 requirement, G4 contract, G5 substrate, G6 execution. Each internal
dimension has an **anchor** grain (D1 G3, D2 G4, D3 G5-G6) and never holds anything
finer. D0 and D4 accept every grain, raw. Since v0.74.0.

Source: [`skills/grain/`](skills/grain/).

---

## Transition

The step into a dimension, named by its verb: the acronym DRAFT spells the five entries
(Discover, Register, Articulate, Fabricate, Track). A sixth, Ascend, leaves D4. Since
v0.74.0.

---

## FMBOA

The five fixed categories used to structure `D1_SRS-FMBOA.md` at D1.

Source: [`METHOD.md`](METHOD.md), `[D1] Register : System condition` -> `### The 5 FMBOA categories`.

| ID | Category | Definition |
| --- | --- | --- |
| **F-XX** | Formats | Language, version, norms, constraints, deliverables, repo structure, CLI. |
| **M-XX** | Mandatory | Explicitly required. Project invalid without them. |
| **B-XX** | Bonus | Optional. Indicate if targeted / skipped + rationale. |
| **O-XX** | Open Points | Choices left to the developer. Decision + rationale mandatory. |
| **A-XX** | Ambiguities | Grey areas. Resolve via QR or mark `[ASSUMED]` + rationale. |

**D0/D1 audit clause:** an artifact injected at D0 is hypothetical by nature. Its "audit"
is the D1 classification itself: FMBOA extraction IS the audit act. No separate Audit
mode applies before D2/D3 exist. (Source: same section.)

---

## BIOPGE

The six fixed fields used to structure each logical unit in `D2_SLB-BIOPGE.md` at D2. The
block is a vertical table whose first column is named `BIOPGE`.

Source: [`METHOD.md`](METHOD.md), `[D2] Articulate : System conception` -> `### The "BIOPGE" block`.

| BIOPGE | Content |
| --- | --- |
| **Boundary** | Name, kind of object (file, folder, ...), optional author, scope. What the unit owns AND what it does NOT own. |
| **Inputs** | Typed parameters. Name, type, valid range/format. Zero ambiguity. |
| **Outputs** | Typed returns or side effects. |
| **Process** | Numbered steps: `1. step -> 2. step -> 3. step`. No prose. |
| **Guaranty** | Falsifiable post-conditions. Verifiable invariants after execution. |
| **Errors** | Each failure mode: trigger -> behavior. Exception names if applicable. |

Optional rows: `Tag` (2-4 word descriptor), `Covers` (the D1 IDs it satisfies, e.g.
`F1, M2 to M5`), `Delivers`. `@id` in Inputs or Outputs names another block.

Forbidden outside `.draft/D2_SLB-BIOPGE.md` (i.e. inside the substrate itself):
BIOPGE tables, `Boundary:`-style sections, `# BIOPGE block` tags. Any leak into the
substrate's own documentation is a documentary violation to flag.

Source: [`METHOD.md`](METHOD.md), `[D2]` and `[D3]` -> `### Critical rule : BIOPGE outside the substrate`.

---

## Formal error / Logic error / Systemic incoherence

The D3 diagnostic distinction for how to respond to a defect found while fabricating the
substrate.

Source: [`METHOD.md`](METHOD.md), `[D3] Fabricate : System incarnation` -> `### Critical rule : formal vs logic error`.

| Type | Definition | Response |
| --- | --- | --- |
| **Formal** | A defect in how the contract is expressed in the substrate: a typo, a wrong cast, a misapplied step order, a local execution slip. What the unit does is unaffected. | Fix in place. Stay in D3. |
| **Logic** | The substrate's behavior does not honor the D2 contract: wrong flow, impossible guarantee, missing case. | STOP. Return D2. Amend block. Re-validate. |
| **Systemic incoherence** | The entire architecture is untenable, multiple blocks need rewriting. | STOP. Escalate D1. Cascade D2. Resume D3 only when both upstream layers are clean. |

**Diagnostic checklist** (same section):

1. Does fixing this imply changing what the unit *does*? -> Logic -> D2.
2. Does fixing this only change *how* it is expressed in the substrate? -> Formal -> in place.
3. Did the error exist in the contract itself? -> Yes -> D2.
4. Does the fix cascade across multiple blocks? -> Systemic -> D1.

---

## PROPAGATION

> Entry point is arbitrary. Exit point is arbitrary. The 5 dimensions are one entangled
> Versioned System, not a pipeline.
>
> Any injection or modification at ANY dimension (D0, D1, D2, D3, or D4) triggers a
> propagation check across ALL other dimensions of that same Version - published or not.

This holds whether the change is a correction, an addition, or external (customer
request, terrain observation, audit finding). Propagation is not optional and not
deferred to "next version" by default.

**Error-driven propagation** (for existing D3 substrates):

```
D3 - formal error           -> fix in place
D3 - logic error            -> D2 : amend block -> re-validate -> resume D3
D3 - contract contradicted  -> D2 : amend D2_SLB-BIOPGE.md -> resume D3
D3 - requirement misread    -> D1 : amend D1_SRS-FMBOA.md -> cascade D2 -> resume D3
D3 - systemic incoherence   -> full D1 -> full D2 -> D3
D4 - terrain feedback       -> D0 : for actual version fixes, or for next versions/iterations
```

**Addition-driven propagation** (new material, any dimension):

```
D0 addition  -> re-check D1 (new FMBOA items?) -> D2 (new BIOPGE units?) -> D3 (build impact?) -> D4 (feedback loop closed?)
D4 feedback  -> re-check D0 (reinjection) -> D1 -> D2 -> D3 (full cascade)
D1 amendment -> re-check D2 (blocks still cover?) -> D3 (substrate still compliant?)
D2 amendment -> re-check D3 (substrate still compliant?)
```

> Propagation stops only when all 5 dimensions are re-synchronized, or when the Version is
> explicitly closed (see STATE.md).

Source: [`METHOD.md`](METHOD.md), `[PROPAGATION]`.

---

## HARD_RULES

> Humans or AIs, whatever : You must NEVER

- Build before the D2 contract exists (except an explicit bypass, or a D2 gate of <=1 interface)
- Write a D2 contract without a settled D1
- Resolve an ambiguity silently without flagging it
- Reclassify a logic error as formal to avoid friction
- Rephrase the human's subject without having done D1
- Ignore an injected artifact (checklist, schema, code, object) without auditing it
- Skip D1/D2 discipline on the ground that the object is not software. DRAFT is
  domain-agnostic; the gates apply identically.
- Update any single dimension (D0-D4) without triggering the [PROPAGATION](#propagation)
  check across the other 4, unless the Version is explicitly closed.
- Write a tool's rules inside a dimension file.
- Name a dimension file after its dimension alone (`D1.md`, `CONDITION.md`).
- Let an internal dimension hold a grain finer than its anchor (see [GRAIN](#grain)).

Source: [`METHOD.md`](METHOD.md), `[HARD_RULES]`.

---

## PASSPORT.md

> Identity record. What stays true for the whole version. If a fact changes without the
> version changing, it belongs in `STATE.md`, not here.

Static reference for a System: name, version, type, description, authors, contributors,
license, protocols followed, **visibility** (`GIT-visibility`, declared intent), the DRAFT
version the Matrix obeys (`DRAFT-version`) and, optionally, the one that first wrote it
(`DRAFT-created-with`), who holds the Matrix (`DRAFT-holder`, since v0.76.0, with
`DRAFT-frame` and `DRAFT-provenance` for an external holder), substrate (language,
package manager, invocation, entry points).
Since v0.73.0 a yaml body in three passport blocks, under the generic title
`# SYSTEM PASSPORT`. Structure defined in full in [`METHOD.md`](METHOD.md),
`PASSPORT.md System identity record`.

---

## Dimension file header

> One table under the title: `Dimension`, `Tool`, `System name`, `System v.`, `Author`,
> `DRAFT v.`, `File refresh`, optional `Scope`. No HTML comment since v0.74.0

Source: [`METHOD.md`](METHOD.md), `DRAFT files frontmatter`.

Carried by every record-set file - every dimension file and `PENDING.md` - because such a
file is read in isolation far more often than the passport beside it, and no row of it
says which System it belongs to. `DRAFT v.` is the fact a reader needs to know which
rules apply (see [migration](#migration)). A yaml-bodied `PASSPORT.md` or `STATE.md`
names itself and drops the header (since v0.73.0).

---

## Block

One structured body, named by the heading or `<details>` summary above it. Since v0.74.0
no marker line precedes it: no DRAFT parser exists, a Matrix is read by a human or an AI.
A **tool** could be substituted (`FMBOA`, `BIOPGE`, ...), a **role** of the method has no
alternative (`passport`, `state`, `pending`, the journals). The body is a table or a fenced yaml mapping,
chosen by the data (since v0.73.0): one flat entity -> yaml, one entity with a fixed field
list -> vertical table, many entities -> horizontal table.

**No derived value is written**: counts, exception lists, coverage, propagation columns.
A reader computes them. A stored projection drifts from its source.

Source: [`skills/draft/file-models/BLOCK-FORMAT.md`](skills/draft/file-models/BLOCK-FORMAT.md).

---

## Dimension file name

`D<n>_<SIGLE>-<TOOL>.md` for a tool-produced file: `D1_SRS-FMBOA.md` at D1 (System Requirements
Specification, ISO/IEC/IEEE 29148 SyRS), `D2_SLB-BIOPGE.md` at D2 (System Logical Blueprint). The D0, D3, D4 journals keep `D0_IDEATION.md`, `D3_DEVJOURNAL.md`, `D4_FEEDBACKS.md`.
Since v0.73.0, `D<n>_` prefix since v0.75.1.

---

## Traceability annex

An optional register, outside FMBOA, for statements that are neither hard requirements nor
bonus items yet bind real work - recommendations, study injunctions, mechanical
consequences of a mandatory rule. Permitted on one condition: **every entry names the
FMBOA item it binds, and the annex carries no authority of its own.** That condition is
what keeps it an annex rather than a sixth category - one able to stand alone would let a
System avoid deciding between Mandatory and Open Point, which [HARD_RULES](#hard_rules)
forbids. Promotion into `M-XX` or `O-XX` is a D1 amendment.

Source: [`METHOD.md`](METHOD.md), `### Traceability annex (optional)`.

---

## PENDING.md

Open-item register: what is decided but not done, and what is open and owed a decision.
Extracted from `STATE.md` so the state file stays a pure snapshot - state is rewritten
wholesale, open items accumulate, and the two no longer share a file. Rationale for each
item stays in the dimension that produced it; this file carries one line and a
back-reference.

---

## STATE.md

> This file MUST be updated before any commit+push and at the end of any work session.
> Lean dashboard, and a snapshot only: nothing accumulates here.

Living reference tracking, per System, in three typed state blocks under the generic
title `# SYSTEM STATE`: **reserves** (what keeps each internal dimension from closing, and
the normative `not-verified`: what the Matrix does not prove), **propagation** and
**sessions**, both keyed by date. The D1-D3 **figures** were removed in v0.76.0.
Open items live in [`PENDING.md`](#pendingmd), identity in [`PASSPORT.md`](#passportmd).
Structure defined in full in [`METHOD.md`](METHOD.md),
`STATE.md Living reference`. Replaces the optional `DRAFT-STATE` block and the derived
`overall` of v0.69.0 to v0.71.0.

---

## Workspace layout (Software System example)

Source: [`METHOD.md`](METHOD.md), collapsible section right after `[OVERVIEW]`.

```
v1/
  src/*              <- System's content if it's a Software [DRAFT Dimension D3]
  .draft/
    LICENSE          <- DRAFT's license
    PASSPORT.md      <- active system reference
    METHOD.md        <- DRAFT's reference
    STATE.md         <- active system up-to-date 5-axis state
    PENDING.md       <- open items : decided-but-not-done, open-and-owed-a-decision
    D0_IDEATION.md   <- raw notes, customer's requests, brainstorms, ...
    D1_SRS-FMBOA.md  <- source of truth : the problem readable in 60 seconds
    D2_SLB-BIOPGE.md <- logical contract : traceable, debuggable without touching the substrate
    D3_DEVJOURNAL.md <- build log : dev journal, in-progress news, refactors
    D4_FEEDBACKS.md  <- serves for actual version fixes or next versions
    sources/         <- what the System is built from : subject PDF, brief, standard
    extensions/      <- optional folder containing workflow extensions
      cognitions/*   <- DRAFT-related cognitive packs for artificial intelligences
      knowledge/*    <- artifacts and engineering claims to avoid system weakness
      habits/*       <- free folder addition
v2/
  (same structure for the next Version, Fork, Branch, ...)
```

This layout is an example for Software Systems specifically - other System types adapt
the `.draft/` contents to their own substrate (see [`METHOD.md`](METHOD.md) `[D3]`: "The
substrate is whatever the System is made of").



---

## HERITAGE

> DRAFT does not rely on any specific agent to remain readable. Any dimension (D0 to D4)
> can be transmitted to a third party, whether human or artificial, without any loss of
> logical content, provided the corresponding file exists.

Source: [`METHOD.md`](METHOD.md), `[HERITAGE]`.

---

## ETHICS

> DRAFT is a formal method. Neutral tool, not neutral usage.
>
> **DRAFT must NEVER be used to:**
>
> - Reverse-engineer a System's behavioral flaws for exploitation
> - Circumvent safety guardrails of any System, human or artificial
> - Support activities illegal or harmful under applicable jurisdiction
>
> Auditing a System's logic (D2/D3) to document, understand, or improve it within its
> provider's terms is legitimate use. Auditing it to bypass its safeguards is not,
> regardless of framing.

Source: [`METHOD.md`](METHOD.md), `[ETHICS]`.

---

## External System, holder, Known

Since v0.76.0. A Matrix is held by its System's **authors** (default) or by an
**external holder**: one Matrix per Version and per holder, and an external Matrix never
has authority over the authors' one. A dimension belongs to a Matrix, not to an object: a
binary is D3 output in its authors' Matrix, and enters an external Matrix at D0.

**Known** is how an item is known: an item its holder authored carries nothing, an
inferred item carries a PROBE status (`VERIFIED`, `PROBABLE`, `TO PROBE`, `BLOCKED`,
`EXCLUDED`). An inferred item is never `VERIFIED` unless its authors published it.

**Reverse engineering** is forcing access to the D3 of a System whose authors expose only
its D4. It requires a named frame (licence, terms, or a legal exception), else it stops.
External material passes an intake gate (provenance, lawful holding, frame, exclusions,
exposure, integrity). The people behind a System are outside its scope: no identity
inference, no profiling.

Source: [`METHOD.md`](METHOD.md), `[EXTERNAL SYSTEMS]`, and
[`skills/draft/draft-concept/EXTERNAL-SYSTEMS.md`](skills/draft/draft-concept/EXTERNAL-SYSTEMS.md).

---

## QR

Shorthand used at D1 for a clarifying-question exchange run against ambiguities that
could invalidate D2 downstream (see [FMBOA](#fmboa), `A-XX`). Bound by
[HARD_RULES](#hard_rules): never more than 3 consecutive questions in a QR. Not otherwise
expanded or separately defined in `METHOD.md`.

---

## Related, not defined in METHOD.md

The following terms appear in this repository's governance files
([`CONTRIBUTING.md`](.github/CONTRIBUTING.md), [`CLA.md`](.github/CLA.md)) but are process vocabulary, not
DRAFT method vocabulary - listed here only to avoid confusion:

- **Method amendment** - a Pull Request category in `CONTRIBUTING.md`: any change to the
  Matrix itself (dimensions, FMBOA, BIOPGE, propagation, hard rules).
- **DRAFT declaration** - the propagation-check block `CONTRIBUTING.md` requires in every
  non-trivial Pull Request, modeled directly on [PROPAGATION](#propagation).

---

## [LICENSE]

> SPDX-FileCopyrightText: 2026 Sayca Jason FERONE <legal@saycalabs.com>

> SPDX-License-Identifier: Apache-2.0

> SPDX-FileName: GLOSSARY.md

> SPDX-FileType: DOCUMENTATION

> SPDX-FileComment: Centralized glossary of DRAFT vocabulary, extracted verbatim from METHOD.md.

> SPDX-FileNotice: On any discrepancy, METHOD.md prevails.
