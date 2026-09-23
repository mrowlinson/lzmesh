# ENC-BATT-R19 -- ARCHITECTURAL batch 4: L1-VIS/P0 + floor + keep-edge (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R18 (COMPLETE
187L: 47,740 cells, 3,957 ENC_DIFF, FIXED-0 vs R17, REGRESSED-0; maxD DEAD
probe+failset; first-takes agree 1070/1075; o-later 5 e01-period VIS scent;
BACKEXT/COST twins setup-invalid).

STATUS: COMPLETE (R19 battery: 47,740 cells, 3,957 ENC_DIFF, zero
every other bucket; vs R18: FIXED 0 / REGRESSED 0 / 0 moves).

## 1. RESULT (headline)

- R18 READ FULL; verdict ADOPTED (COMPLETE-187L) + R18 section 7 taken as
  orders. R17 READ FULL (161L), R16 READ FULL (179L) for §legs avoid-list
  (R13-R15 legs: QM-GAP3 x7 angles + T2 + boundary/fit/neighbor — no
  refits; R16: BLK/TAB/PARSE; R17: TIER/TERM/LAZY; R18: FINDER/TAKE/
  BACKEXT/COST). GAP-RUN-3 READ FULL (decoder fix #2, encoder untouched).
- R18-verify: 187L, STATUS COMPLETE, closed tail (ARTIFACTS §8); covers
  FINDER edge + TAKE census + BACKEXT/COST twins + unit + battery + diff.
  No retry. R19 target was ABSENT at dispatch: fresh R19, no duplicate.
- Baseline: R18 47,740 cells, 3,957 ENC_DIFF (e00 137 / e01 1,821 /
  e05 996 / e09 1,003); zero every other bucket. Pass 91.71%.
- R19 legs (R18 §7 order, all NEW families): ARCH-VIS L1 P0-insert
  probes (period-p sweep p=1..24: port@p vs oracle@p+1 predicted by
  oracle-skips-pos0; R3-A1-adjacent, land iff FIXED>0/REGRESSED=0) +
  ARCH-FLOOR L1 fresh-floor boundary (ml 3..10 capped, floor-6 vs
  (3,7]-window upper edge incl. ml8+) + ARCH-KEEP causal keep-edge
  sweep (fixed bulk + prefix-lits 0..64, keep flip oracle vs port).
- Offline-first: no landing without offline preservation proof. Battery
  into `results/encbatt-r19/`.
- `make unit` green required (m30-E XFAIL KEPT). Failset diff vs R18:
  FIXED / REGRESSED / same-key moves, exact counts.
- RESULT: NO LAND on any leg (triple-negative round 4, all NEW
  families). VIS: o-later-5 gate hunt bounded out (P0/pow2/3p/
  collision dead; window ⊆[0,14]∋7; 0/24 separators). FLOOR: oracle
  L1 floor-6 corroborated, (3,7]-window dead both edges. KEEP: port
  edge exactly L=0->1 -> SHAPE-GATED ARCHITECTURE IDENTIFIED
  (u4_want_comp ladder, no general scheduler; residue re-framed).
  Battery identical: 3,957, 0/0/0 moves.
- Pass%: 43,783/47,740 = 91.71% (R18: 91.71%).

## 2. FIXES APPLIED (this round: NONE — all legs negative)

### VIS (L1 take/insert gate): NO LAND (rule unidentified; bounded hunt)

- o-later 5 reproduce first-hand (Po=Pp+1, p=4/8/16, L1 stride-1 zone).
- P0-unconditional DEAD: clean-period p=19..24 (n=46..56 COMP): BOTH
  take at p (source-0 found by oracle). POW2 DEAD (p-sweep n=64: all
  24 agree@p). 3P (n>=3p) DEAD (n=64 all agree; p=16 x n=40..60 all
  agree). Seed-variation: agree (rule, not content, within family).
- Base collider census (h1/C1, exact hb): ZERO colliders on all 5 ->
  oracle's miss is NOT slot-collision (r19vis3 slots + /tmp/slots.py).
- Template-mutation (s36 64 + s45 32 cells): ALL flip oracle to take@p
  (o=9->8, o=5->4). pos-7 mutants flip with head@0/8 + slot@8
  UNCHANGED (slot 689 both) -> gate reads beyond head@0.
- Bisection (vis4 single-byte): mut@7 flips (o=8), mut@15/23/31/39/47
  stay (o=9) -> gate window SUBSET[0,14] CONTAINS 7. mut@7/ml7-taken
  vs mut@15/ml7-skipped vs base/ml40-skipped -> NOT length-driven.
- Feature scan (vis5, 24 feats, no encodes): ZERO single-feature
  separators; parities coin-flip. Joint/content-dependent gate.
- Shape: oracle FINDS (ml40,d8, coll=[]) but REJECTS take on base
  (take-gate/VIS-predicate scent; insert-vs-take needs n>257 anchor
  test — out of scope). 5 cells. Record for spec R3-A1/scheduler.
- L5/L9 capped-ml7 rows: oracle COMP take@p (source-0 found) vs port
  RAW -> P0 DEAD at lazy levels too; keep-split byproduct.
- Side datum: single-defect period -> port RAW (all 6 vis4 mutants):
  port keep fragile; quantified in KEEP leg.

### FLOOR (L1 fresh floor): NO LAND (oracle floor-6 corroborated; no diverg)

- Probes (r19floor.py, period-p head + bulk-switch cap + 128B bulk,
  ml 3..10 x p {5,8,12}, 24 cells): oracle takes@p iff ml>=6 (ml3-5
  -> later bulk takes at 16..25; ml6-10 -> take@p). Port RAW all 24
  (bulk-switch breaks SHAPE-P; port side void).
- (3,7]-window as floor rule DEAD both edges (ml4-5 skipped, ml8-10
  taken by oracle). Port floor boundary untestable (keep/shape gap).
  Oracle-side fact stands; zero divergence to land.

### KEEP (keep edge): NO LAND (edge = SHAPE gate, not keep rule)

- Sweep (r19keep.py, 128B period-8 bulk + random prefix L=0..64 step 2,
  99 cells x L1/L5/L9): L=0 agree-COMP (32B both); L>=2 ALL levels:
  oracle COMP (o_len=32+L, absorbs prefix at 1B/lit) vs port single
  RAW (p_len=n+6). NO interior edge either side.
- L=1 razor check: port edge EXACTLY L=0->1 (all levels). Single lit
  flips port COMP->RAW: structural, not economic.
- Root cause IDENTIFIED (enc.c read): port is SHAPE-GATED, no general
  scheduler. `lzmesh_encode` (L1312) dispatches `u4_want_comp` ladder
  (L1196: u9 run -> u12 P -> u15 P-LONG -> u18 P-SUF -> u19/u21/u23/
  u27/u29/u30/u32 rep-chains -> u33 E5 -> u35 H1-or-0) else single
  RAW (L1402+). u3 budget/stop/lazy helpers have ZERO call sites in
  the encode path ("General COMP still blocked (scheduler/R-100/
  R-002/HDRBIT)"). L>=1 breaks u12 SHAPE-P periodicity -> RAW.
- Residue re-framed: COMP1xRAW1 2082 = shape-coverage gap (no shape
  matched; needs scheduler-lane construction, not encbatt rules);
  both-COMP1 1136 = shape-emitter generality gaps (MISS-708 NEW-d7,
  TERM coverage: shapes can't general-parse); OVER-EMIT 125 =
  shape over-eager (content-driven, no clean gate per R17).
- R18/R19 synthetic port-RAW (finder/backext/cost/floor twins) all
  retrospectively explained: shape miss, not finder/keep. Oracle-side
  measurements (maxD flat, floor-6) stand.

### Not landed / record-only

- R18-FINDER/TAKE/BACKEXT/COST (stand; no refits).
- R16-SUB sparse (WONTFIX stands).
- R16-QM-GAP3 residue (no legs this round; stands).
- R3-A1/R2 (spec lane): R3-A1 now has VIS-gate scent data (5 cells +
  window ⊆[0,14]∋7 + 0/24 separators); general COMP = scheduler lane.

## 3. VERIFICATION BEFORE BATTERY

- `make port_cli`: up to date, zero warnings (no source change).
- `make unit`: exit 0; 950 PASS + 6 XPASS; fail=0; 13 XFAIL; m30-E
  XFAIL KEPT. Identical to R18 (unit-r19.log).
- Source state: FIX-L + FIX-M present in `tmp/portrepo/src/lzmesh_enc.c`.
  md5 b245de3e… identical to R18 base. Zero drift.

## 4. FIX-VS-SPEC LEDGER (rev R18 section 4)

| Item | R18 disposition | R19 disposition |
| R4-A4 (Huffman limit rule) | unchanged (no QM legs) | unchanged (no QM legs) |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | all CLOSED | unchanged (no legs) |
| R3-A1 (L1 P0-insert model) | o-later 5 scent (spec lane) | VIS-gate data delivered (window, 0/24 sep); open (spec lane) |
| R2 L3-L9 / e01-e09 general COMP | finder/take census deepens; keep-driven | SHAPE-GATED arch identified; scheduler-lane construction |
| R16-SUB sparse-subopt (~106) | WONTFIX stands | record-only this round |
| R16-QM-GAP3 (2+75) | unchanged (no legs) | unchanged (no legs) |
| R18-FINDER/TAKE/BACKEXT/COST | all NO LAND | unchanged (no refits; avoid-list honored) |
| R19-VIS (L1 take gate) | — (new) | P0/pow2/3p/coll dead; joint gate; NO LAND |
| R19-FLOOR (L1 floor-6) | — (new) | oracle floor-6 corroborated; window dead; NO LAND |
| R19-KEEP (keep edge) | — (new) | edge L=0->1 = u12 gate; arch identified; NO LAND |

## 5. RESIDUAL NOTES (R19)

- Failset unchanged (R18=R19 bit-identical): shape census stands
  (2082 + 1136 + 537 + 125 + 77 per R16 §7).
- Architecture (READ from enc.c, first-hand): `lzmesh_encode` L1312
  shape ladder via `u4_want_comp` L1196 (u9/u12/u15/u18/u19/u21/u23/
  u27/u29/u30/u32/u33/u35) else single RAW L1402. u3 budget/stop/
  lazy helpers UNCALLED in encode path. General COMP = scheduler
  lane (R-002/R-100/HDRBIT-blocked), not encbatt rules.
- Residue map: 2082 shape-coverage (scheduler shapes) + 1136
  shape-emitter generality (needs general parse) + 537 splits
  (S5.4 budget scheduler) + 125 shape-over-eager (content-driven)
  + 77 e00 HUF-byte (fo residue). No encbatt-landable remainder
  identified in R13-R19 (7 negative rounds over 20+ families).
- Recommendation: PARK encbatt rule-hunting until scheduler lands
  general COMP (or a new shape); future rounds re-census only.
  Park proposal, not unilateral: parent decides.
- T2: PARKED (no byproduct; residue stands). PAD: CLOSED. SUB: WONTFIX.
- Tooling on disk: tmp/encbatt/r19*.py (vis, vis2..vis5, floor,
  keep, diff) + r19work/ (8 logs, shard_r19.sh + shards.txt).
- Plan order executed: (1) VIS P0/pow2/3p/coll/mutation/bisection/
  scan; (2) FLOOR ml sweep; (3) KEEP edge + L=1 razor + ladder read;
  (4) unit + battery + failset diff.

## 6. RE-RUN RESULTS (FINAL -- R19)

Command (same 10-shard layout as R2-R18):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r19/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent runner
tmp/encbatt/r19work/shard_r19.sh; all shard exit=1 = battery
FAIL-verdict code.)

- Cells: 47,740. ENC_DIFF: 3,957 (R18: 3,957; +0). Every other
  bucket zero (single-bucket findings files).
- By selector: e00 137, e01 1,821, e05 996, e09 1,003
  (all equal R18).
- vs R18 failset: FIXED 0 / REGRESSED 0 / SAMEKEY-DIFFBYTES 0
  (bit-identical failset; expected — zero source changes).
- e00 residual 137 = sparse 106 + textlike 30 + alphabet 1 (same).

## 7. REMAINING CLASSES + NEXT LEGS (R20 orders)

- R19-VIS (L1 gate): bounded out (joint gate, 0/24 sep). Next: spec
  R3-A1 / scheduler lane (n>257 anchor test), not encbatt.
- R19-FLOOR (floor-6): oracle fact corroborated. Next: none.
- R19-KEEP (shape gate): arch identified. Next: scheduler shapes.
- R19-T2 (residue ACCEPTED): PARKED. R19-SUB: WONTFIX. PAD: CLOSED.
- R20 = verdict-dependent: if parent accepts PARK proposal, R20 =
  re-census only (battery + failset diff, no legs). Else ARCH batch
  5 leftovers (all new, all long shots): ARCH-ANCHOR (n>257 VIS
  anchor/stride takes) + ARCH-U35 (u35 SHAPE-H1 coverage/emit probe)
  + ARCH-OVER (OVER-EMIT 125 gate calibration attempts). Datasets:
  r19work/*.log + r16work/struct.jsonl.
- R3-A1 P0-hunt (spec lane, has VIS data); R2 L3-L9 (scheduler);
  e01/e05/e09 general COMP (scheduler); nz<=5 M==5 qm clause still
  zero-sample (kept symmetric).

## 8. ARTIFACTS

- Report: this file (PARTIAL-1..3, FULL on R19 completion; single
  file updated in place).
- Battery: `tmp/portrepo/results/encbatt-r19/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R18 dir untouched.
- Source: UNCHANGED from R18-final (FIX-L + FIX-M; zero diff).
- Tooling: `tmp/encbatt/r19*.py` (8 scripts) + `r19work/`
  (8 logs, shard_r19.sh + shards.txt).
