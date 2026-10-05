# DROP-r27-flex7-layenc4 (gate BINDING: Q2 consumed + tripwire validated + traincorp concordance)

lane: r27-r27-flex7 (layout-perturb) | base 2b7238fd4 | ZERO Air bytes.
Q/A 2/2 diff 0 (both FORMAL direct, consumed).

## bound (ANSWER-r27-flex7-2-FORMAL)

- single-T0 + PGO-IDENT tripwire + own-T0 fallback (Q2a); union-std baseline
  BINDS, tip corroboration-only + contemporaneous + no-prize-confirmed
  reading rule (Q2b). PRE-REG-R27-FLEX7-LAYENC.md DRAFT -> BINDING (pre-data:
  no perturb-arm timing bytes exist). staged r27ab-layenc.sh witness 0c08d3d8.
- tripwire PASS path validated local 24/24 on real artifacts (lay-std vs
  lay-cross; tripwire-local-probe.txt).

## concordance (4-way)

- T0+PGO union h3 1455/165/120/109/347/33 reproduced EXACT by: memo
  unionprice1 + memo traincorp1-A + flex7 unionpgo. text-only train
  1310/160/111/98/320/33: memo traincorp1-B == flex7 textonly EXACT
  (L0-boost inert on text-only).

## handoff (executor, post-d77 + post-union-prescreen, dispatcher call only)

- `BENCH_RUNS=5 BENCH_REPS=7 BASELINE=union T0MODE=single
  sh port/bench/air/r27flex7-layenc/r27ab-layenc.sh` (1 timing submit).
- verdict per PRE-REG (binding). flex7 DONE: 0 Air, drops x4, ev committed.

## consumes

- ANSWER-r27-flex7-2-FORMAL + DROP-r27-memo-traincorp1.
- ev: lanes/r27-r27-flex7 (final commit; LANE-R27-FLEX7 + layenc/ + ab-*).
