# EXTERNAL SYSTEMS

```yaml
amendment: 0.76.0, 2026-12-05. first field case: an open-source emulator
           received as a zip from a third-party channel.
scope: a Matrix held by someone other than the System's authors, and any
       material taken from a System its holder does not own.
axiom: a dimension belongs to a Matrix, not to an object. the same object sits
       at different dimensions depending on whose Matrix reads it.
       example: a binary is D3 output in its authors' Matrix. its behaviour
       in use is their D4. in an external Matrix of the same System, both
       enter at D0 and are classified from there.
holder: authors (default) or external. one Matrix per Version and per holder
        (file-models/REPO-LAYOUT.md rule_one_per_holder). an external Matrix
        never has authority over the authors' one.
intake: external material enters D0, always. its audit IS the D1
        classification (D0-emergence.md audit_clause, HARD_RULE 6). once
        classified it lands in the D1, D2 or D3 of the external Matrix, with
        its Known status.
routing: external -> D0 -> D1 -> D2. a direct external -> D1/D2 path is out
         of canon, as D4 -> D1/D2 is (D0-emergence.md routing).
not_a_child: an external System is not a sub-system (SUB-SYSTEMS.md): no
             PASSPORT registration, no shared PROPAGATION scope.
```

## Exposure

What the authors expose decides what the external holder reads, and the
default Known status of what is classified from it.

```yaml
D1_published:      # rules, policies, specs
  read:   their conditions, stated. nothing to infer
  known:  VERIFIED
D2_published:      # design docs, contracts, API specs
  read:   their logic, stated. nothing to infer
  known:  VERIFIED
D3_published:      # source under a licence
  read:   the substrate. HOW is read, WHY is inferred
  known:  HOW VERIFIED, WHY PROBABLE
D4_only:           # closed binary, service, product
  read:   behaviour in use. D2/D1 inferred from observation
  known:  PROBABLE, TO PROBE
D3_reconstructed:  # decompiled or disassembled from D4
  read:   a hypothetical substrate. names and intent lost
  known:  PROBABLE, local VERIFIED
```

```yaml
reconstruction: decompiled code is never the authors' D3. it is a
                hypothetical artifact: names, comments, build journal and
                intent are absent.
known: every item of an external Matrix carries a PROBE status
       (DRAFT_tools/PROBE.md), in the FMBOA Known column or the BIOPGE Known
       row. an inferred D2 or D1 item is never VERIFIED unless its authors
       published it.
authors_too: an authors' Matrix may be partial too, a legacy System whose
             D2 was lost. its inferred items carry Known the same way.
```

## What the external holder does per dimension

```yaml
D0: intake, through the gate below. unchanged otherwise.
D1: the authors' rules, published or inferred. FMBOA as usual, Known owed.
D2: the authors' logic, published or inferred. BIOPGE as usual, Known owed.
D3: read only. a pointer to the published substrate (repository, tag,
    commit), or a reconstruction marked hypothetical. no fix, no build: the
    substrate is not the holder's.
D4: the holder's own observation of the System in use.
errors: errors of knowledge, never of the System
        (PROPAGATION.md external_holder).
versions: follow the authors' published versions. no ascension
          (DRAFT_tools/VERSION-ASCENSION.md external_holder).
```

## The D4 | D3 boundary

```yaml
definition: reverse engineering = forcing access to the D3 of a System whose
            authors expose only its D4. observing D4 is observation. reading
            a published D3 is reading.
gate: crossing D4 | D3 on a closed System requires a named frame: the
      authors' licence or terms, or a legal exception of the jurisdiction in
      force. no frame -> stop, the fact recorded BLOCKED.
reference: France, CPI art. L122-6-1. III: observe, study and test the
           functioning, for the lawful user (D4 side). IV: decompile, for
           interoperability only (D3 side). any other jurisdiction: PROBE
           the text itself, never a summary of it.
ethics: ethics/ETHICS.md prevails whatever the frame. never toward a System's
        flaws for exploitation, never to bypass its safeguards.
```

## Intake gate

```yaml
before: any D0 -> D1 classification of external material.
checks:
  provenance:     how, where and when the material was obtained, dated.
                  unknown -> stop. recorded in PASSPORT DRAFT-provenance
  lawful_holding: yes | no | unknown. unknown = no
  frame:          the licence or terms allowing the analysis, named (SPDX id
                  when one exists). recorded in PASSPORT DRAFT-frame
  exclusions:     parts the frame does not cover (third-party blobs, assets,
                  keys), listed and kept out of the Matrix
  exposure:       which of the authors' dimensions are exposed (Exposure)
  integrity:      material from a secondary channel is compared to the
                  authors' own publication before it is trusted. never run it
on_failure: quarantine, no analysis, the case recorded in D0.
output: what the Matrix republishes from an external System follows its
        frame: attribution, licence of derived parts (copyleft carries
        over), no excluded part.
```

## People

```yaml
allowed: the authors' stated intent, rules and governance, and the names or
         pseudonyms they publish, recorded as published.
never: infer the real identity behind a pseudonym, or profile a person, from
       a System. the people behind a System are outside its scope
       (ethics/ETHICS.md, personal-data law in force).
```
