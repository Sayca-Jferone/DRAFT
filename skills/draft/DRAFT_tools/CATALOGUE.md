# DRAFT TOOLS CATALOGUE

DRAFT (where knowledge lives) x GRAIN (how fine it is, skill `grain`).
A cell is a state. A tool is a footprint: the cells it reads, writes, judges.
A transition (D0 -> D1) is not a place: it is a footprint on two dimensions.

## Board: what each cell holds

Read left to right, idea to use. Play from anywhere: columns rank cost, not order.

| G | D0 ideas | D1 rules | D2 logic | D3 thing | D4 use |
|---|---|---|---|---|---|
| G0 purpose | R ideas, analogies | F Purpose | P | P README first line | R perceived purpose |
| G1 silhouette | R sketches, outlines | F Silhouette | P global view | P role sentence per unit | R real uses |
| G2 topology | R block drafts | X topology | P block map, in extensions/ | P code map | R where it rubs |
| G3 requirement | R subject clauses | **A rules** | P Covers references | X rule hidden in code | R violated expectation |
| G4 contract | R existing contracts | X solution | **A contracts** | X contract leak | R contract failing in use |
| G5 substrate | R injected prior code | X code | X code | **A substrate** | R user patch, never applied |
| G6 execution | R probe findings, previous runs | X run | X run, thrown away | **A runs, tests** | **A feedback, logs** |

| Mark | Cell holds |
|---|---|
| A | anchor: the authoritative artefact |
| F | frame: the head of D1, written by FRAME |
| P | projection, no authority (skill `grain`) |
| R | raw intake, any grain (D0, D4) |
| X | out of place (HARD_RULE 11): finer than the anchor (D1 G4-G6, D2 G5-G6), or owned by another dimension (D1 G2, D3 G3-G4) |

## Footprints: what each tool covers

`r` reads, `W` writes, `V` judges. A tool may cover several G and several D.
`.` = not touched. World = outside the System.

| Tool | World | D0 | D1 | D2 | D3 | D4 |
|---|---|---|---|---|---|---|
| PROBE | r | W G6 | . | . | . | . |
| FRAME | . | r G0-G6 | W G0-G1 | . | . | . |
| FMBOA | . | r G0-G6 | r G0-G1, W G3 | . | . | . |
| GRAIN schema | . | r G0-G6 | r G0-G1, r G3 | W G1-G2 | . | . |
| BIOPGE | . | . | r G0-G1, r G3 | r G2, W G1, W G3-G4 | . | . |
| SIMULATE | . | . | r G3 | r G4, W G4, V G4 | . | . |
| AUDIT | . | . | . | r G1, r G3-G4 | r G5-G6, V G5-G6 | . |
| STRESS-TEST | r | . | . | r G4 | r G5, V G6 | . |
| VERSION ASCENSION | . | W G0-G1, next Version or fork | r G0-G1, V G0-G1 | . | r G6, optional | r G0-G6 |

A tool never writes an X cell. Where a finding is repaired:
draft-concept/PROPAGATION.md.

## Transitions

| Verb | Transition | Tool | Default | Defined in |
|---|---|---|---|---|
| Discover | ? -> D0 | PROBE | - | PROBE.md, software instance skill `api-probe` |
| Register | D0 -> D1 | FRAME | yes | FRAME.md, head of SRS-FMBOA.template.md |
| Register | D0 -> D1 | FMBOA | yes | FMBOA.md + SRS-FMBOA.template.md |
| Articulate | D1 -> D2 | GRAIN schema | - | skill `grain`, references/topology.md |
| Articulate | D1 -> D2 | BIOPGE | yes | BIOPGE.md |
| Fabricate | D2 -> D3 | the craft of the domain | - | no DRAFT tool: coding, welding, writing |
| Fabricate | D2 -> D3 | SIMULATE | - | SIMULATE.md |
| Fabricate | D2 -> D3 | AUDIT | yes | AUDIT.md |
| Track | D3 -> D4 | STRESS-TEST | yes | STRESS-TEST.md, software instance skill `stress-gate` |
| Ascend | D4 -> next Version or fork | VERSION ASCENSION | yes | VERSION-ASCENSION.md, first definition |
