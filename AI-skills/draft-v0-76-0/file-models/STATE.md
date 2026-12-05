# STATE.md

```yaml
STATE.md:
  role: living dashboard. lean. detail lives in linked files. identity lives
        in PASSPORT.
  update: before ANY commit+push, and at the end of ANY work session.
  naming: adaptable, e.g. STATE-<branch>.md
  title: "# SYSTEM STATE". generic since v0.73.0, like the PASSPORT title.
  body: fenced yaml since v0.73.0. the three sections are dated or keyed
        lists, which a table cannot hold without one row per sentence.
sections:
  "## Reserves":    yaml, keyed by dimension, plus `updated`
  "## Propagation": yaml, keyed by date
  "## Sessions":    yaml, keyed by date
reserves:
  role: what keeps each internal dimension from closing, keyed by dimension.
        where a dimension stands is read from its exit gate and its entries'
        STATE; the reserve says what is in the way.
  recognised: [verified-by, not-verified]
  not-verified: NORMATIVE since v0.73.0. name what the Matrix does NOT prove.
                a result earned against a test double, a stub or a sample is
                not the same fact as one earned against the real thing.
propagation:
  role: cross-dimension effects, keyed by date. HARD_RULE 8 made auditable.
sessions:
  role: what each session changed, keyed by date. thin, no narrative.
  recognised: [known-defect, commits]
header: none. the yaml body names the System (HEADER.md rule_header_conditional).
reopening: legitimate. injecting D0 or D4 material into D1 reopens D1, because
           the truth it must cover grew. enriching D0 alone changes nothing,
           injecting it does. the reopening cascades to D2/D3 BY
           RE-VERIFICATION of the entries' STATE, never by recomputation.
percentages: removed in v0.76.0. a figure authored once froze while the
             Matrix moved and was read with confidence because it was a number.
             `overall`, their weighted mean, went first, in v0.72.0.
maintenance: by hand. no tooling required inside
             the System's repository.
```

## Tracker instead of STATE.md

```yaml
amendment: 0.73.1, 2026-10-29, from tree_nity.
tracker: when a tracker already carries the progress and the decisions (GitHub
    issues, pull requests, a Project, an issue board), STATE.md and PENDING.md
    duplicate it and drift from it. do not create them. name the tracker in the
    passport, `Dev-tracker: "<where>"`, and PROPAGATION closes a Version there.
reserves: when no STATE.md exists, what keeps a dimension from closing lives
    where its evidence lives: the AUDIT annex of the D2 file, and the state
    column of the D1 rows.
migrating: a Matrix leaving STATE.md moves its open items to the tracker FIRST,
    then deletes the file. history stays in git. nothing is lost that git does
    not already hold, but an open item held only in STATE.md is lost.
```
