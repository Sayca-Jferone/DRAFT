# DIMENSIONS - overview and cost axis

```yaml
D0: {name: Emergence,   verb: Discover,   class: external, content: raw ideas, materials, questions, file: D0-emergence.md}
D1: {name: Condition,   verb: Register,   class: internal, content: the rules, source of truth, file: D1-condition.md}
D2: {name: Conception,  verb: Articulate, class: internal, content: the logic, one contract per unit, file: D2-conception.md}
D3: {name: Fabrication, verb: Fabricate,  class: internal, content: substrate + build journal, file: D3-fabrication.md}
D4: {name: Consumption, verb: Track,      class: external, content: real-use feedback, file: D4-consumption.md}

verbs: each verb names the transition INTO its dimension. Discover ? -> D0,
       Register D0 -> D1, Articulate D1 -> D2, Fabricate D2 -> D3, Track
       D3 -> D4: the acronym DRAFT spells the five entries. a sixth, Ascend,
       leaves D4 for the next Version or a fork
numbering: cost axis, NOT execution order.
cost: {D0: none, D1: minimal, D2: moderate, D3: high, D4: extreme}
entry_point: arbitrary. exit_point: arbitrary. bypass allowed.
over_engineering: do not run all 5 on a low-complexity System.
internal_dims: bounded by the System. they close: their exit gates
               (D1 exit_to_D2, D2 exit_to_D3) and their entries' STATE say
               where they stand. no figure, no percentage (removed in 0.76.0).
external_dims: float permanently, never close.
absolute_rule: no production without a D0 rich enough to feed a coherent D1.
               a too-vague System produces nothing, not a partial D1.
repair: descending the cost axis. going back is going cheaper, never a failure.
holder: the dimensions are the same whoever holds the Matrix, its authors or
        an external holder. what an external holder may do in each:
        draft-concept/EXTERNAL-SYSTEMS.md
```

Routing: load exactly the `D*.md` file matching the dimension in play. Each is
self-contained. Do not load more than one dimension file per inference unless a
PROPAGATION check (see `draft-concept/PROPAGATION.md`) explicitly requires it.
