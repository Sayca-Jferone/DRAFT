# PROPAGATION

```yaml
axiom: the 5 dimensions are one entangled Version, not a pipeline.
trigger: ANY injection or modification at ANY dimension, published or not.
kinds: [correction, addition, external input (customer request, consumption
        observation, audit or stress-test finding)]
optional: no. deferred to "next version": no. applies to the current Version
          until that Version is explicitly closed, in STATE.md or in the declared tracker.
error_driven:
  D3 formal error:          fix in place
  D3 logic error:           D2 amend block -> re-validate -> resume D3
  D3 contract contradicted: D2 amend D2_SLB-BIOPGE.md -> resume D3
  D3 requirement misread:   D1 amend D1_SRS-FMBOA.md -> cascade D2 -> resume D3
  D3 systemic incoherence:  full D1 -> full D2 -> D3
  D2 SIMULATE defect:       D2 amend before any D3 work
  D3 AUDIT or STRESS-TEST finding: as a D3 error, by its classification
  D4 consumption feedback:  D0, for current-version fixes or the next iteration
addition_driven:
  D0 addition:  recheck D1 -> D2 -> D3 -> D4
  D4 feedback:  recheck D0 -> D1 -> D2 -> D3   # full cascade
  D1 amendment: recheck D2 -> D3
  D2 amendment: recheck D3
stop_condition: all 5 re-synchronised, or Version explicitly closed.
```

```yaml
external_holder:
  amendment: 0.76.0, 2026-12-05.
  nature: every error found in an external Matrix is an error of KNOWLEDGE.
          the System is not at fault: the holder's inference is.
  D3 contradicts an inferred D2: reclassify the D2 item, lower its Known
          status, record the evidence. never "amend the System"
  D3 contradicts an inferred D1: same, at D1, then recheck D2
  authors publish a D1 or D2 fact: the inferred item becomes VERIFIED or is
          replaced by the published one. recheck what rested on it
  new published version: not a mutation of this Matrix. a new Matrix
          (DRAFT_tools/VERSION-ASCENSION.md external_holder)
```

```yaml
substrate_replaced:
  amendment: 0.73.1, 2026-10-29, from tree_nity (C++ to Go, the whole code).
  trigger: the language or the stack of the substrate changes.
  D1: one O row records the decision, with date and who decided. rows tied to the
      old stack are marked void under it (a C++ standard, a test framework).
      every state resting on a run falls back to settled: the run was against
      the old substrate.
  D2: the contracts stay when the behaviour stays. the substrate pointers
      (unit names, paths), the library names and the process steps are rewritten. a unit with no
      counterpart in the new substrate stays, and its AUDIT line says absent.
  D3: the audit is replayed in full on the new substrate, and its annex
      rewritten, not appended.
  old Matrix: stays in git history. do not keep a parallel copy in the tree.
```
