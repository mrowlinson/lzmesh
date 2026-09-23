# ENC-BATT-R15 -- QM-GAP3 boundary hunt + enrich230 refit + UP-neighbor (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R14 (COMPLETE
182L: 47,740 cells, 3,957 ENC_DIFF, FIXED-0 vs R13, REGRESSED-0; TRUE-argmin
REFUTED; combined fit 1D27/2D18/3D17; xfam +7 DN; T2 parked).

STATUS: COMPLETE (R15 battery: 47,740 cells, 3,957 ENC_DIFF, zero
every other bucket; vs R14: FIXED 0 / REGRESSED 0 / 0 moves).

## 1. RESULT (headline)

- R14 READ FULL; verdict ADOPTED (COMPLETE-182L) + R14 section 7 taken as
  orders. R13 READ FULL (172L) for baseline context. (Verdict-file
  cross-cite not checked: outside lane read-allow; restraint, not gap.)
- R14-verify: 182L, STATUS COMPLETE, closed tail (ARTIFACTS); covers
  FORCE TRUE-argmin + OCC model + XFAM census + FIT 3D/2D + T2-new.
  No R14-retry needed. R15 target was ABSENT at dispatch: fresh R15,
  no duplicate number.
- Baseline: R14 47,740 cells, 3,957 ENC_DIFF (e00 137 / e01 1,821 /
  e05 996 / e09 1,003); zero every other bucket. Pass 91.71%.
- R15 legs (R14 section 7 order): QM-GAP3 BOUNDARY local-sensitivity
  hunt + ENRICH 10 new cells + refit 230 + nearest-UP-neighbor per DN
  if boundary flops + T2 parked (byproduct watch only) + SUB WONTFIX
  record-only + spec R3-A1/R2 record-only. PAD all CLOSED, no legs.
- Offline-first: no landing without offline preservation proof. Battery
  into `results/encbatt-r15/`.
- `make unit` green required (m30-E XFAIL KEPT). Failset diff vs R14:
  FIXED / REGRESSED / same-key moves, exact counts.
- RESULT: NO LAND on any leg (triple-negative round). BOUNDARY
  maps local flips (697/46/0) but local rules anti-generalize
  (148/220); FIT230 31/23/20 dead; NEIGHBOR diagnostic only
  (0 collisions, d=4 closest). Battery identical: 3,957, 0/0/0.
- Pass%: 43,783/47,740 = 91.71% (R14: 91.71%).

## 2. FIXES APPLIED (this round: NONE — all legs negative)

### BOUNDARY: NO LAND (local maps, no global rule; a130 stubborn)

- 3 DN bases regen exact (gaps 9/3/41 DN). 1541 variants each
  (size +-20 + 1500 single-byte subs): a137 flips 697 (45%)
  DN->UP; z330 flips 46 (3% sub, 44% size); a130 ZERO flips
  (1060 gap>=3, all DN; mean gap 3.1, stubborn region).
- Flip splits are LOCAL: a137 mf9>=15 err 29/1541 (1.9%), z330
  gap>=43 err 12/1541 — but mf9>=15 global err=148/220
  (ANTI-generalizes: UP mostly LOW mf9). Boundary exists per
  neighborhood; no global separator from it (r15boundary.py +
  r15bflip.py).

### ENRICH+FIT230: NO LAND (31/23/20, worse with diversity)

- 10/10 new cells enriched (7 xfam + 3 t2new, regen asserts
  pass) -> g3all 230 rows, 75 DN. Combined 47 feats: 1D best
  31 (gap45>=9), greedy 2D 23, 3D 20 (TP154 FP19 FN1 TN56).
  New cells add diversity, err rises. No separator
  (r15enrich.py + r15fit230.py).

### NEIGHBOR: NO LAND (diagnostic: near-twins split, no collision)

- 0 exact-mf DN/UP collisions (mf-insufficiency unproven).
  Closest pair d=4 (gaps 7/9); 16 DN within d<=6 of a UP twin;
  median 10; 7 runs-family DN far (d 152..192, alien mf shape).
  mf-space near-twins split DN/UP — consistent with gap-driven
  + unknown factor, not landable (r15neighbor.py).

### T2: PARKED (no byproduct; residue stands)

- No dedicated probe per R14 orders. Boundary variants are
  single-block (no nonfirst data). Residue ACCEPTED stands.

### Not landed / record-only

- R14-SUB sparse (WONTFIX stands).
- R15-QM-GAP3 residue (2 battery + 75 fresh-seed gap>=3-DN;
  boundary-local rules anti-generalize; 230-fit dead).
- R3-A1/R2 (spec lane): record-only, not this lane.

## 3. VERIFICATION BEFORE BATTERY

- `make port_cli`: up to date, zero warnings (no source change).
- `make unit`: exit 0; 943 PASS; 6 XPASS; fail=0 all 35 suites; m30-E
  XFAIL KEPT (shaper12cd-L0 E n=315; matches R14 baseline exactly).
- Source state: FIX-L + FIX-M present in `tmp/portrepo/src/lzmesh_enc.c`.
  Diff vs R11 baseline copy (r11work/enc.R11.c, post-FIX-L pre-FIX-M) =
  27 lines = FIX-M 2 clauses + comments ONLY. md5 identical to R14 base
  (b245de3e…). Zero drift from R14-final.

## 4. FIX-VS-SPEC LEDGER (rev R14 section 4)

| Item | R14 disposition | R15 disposition |
| R4-A4 (Huffman limit rule) | TRUE-argmin REFUTED; fit 1D27/2D18/3D17; residue 2+75 | boundary-local rules anti-generalize; 230-fit 31/23/20; neighbor 0-collision d=4; residue 2+75 |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | L1/L5/L9 all CLOSED | unchanged (no legs) |
| R3-A1 (L1 P0-insert model) | open (spec lane) | unchanged (record-only, not this lane) |
| R2 L3-L9 / e01-e09 general COMP | architectural | unchanged |
| R14-SUB sparse-subopt (~106 cells) | WONTFIX stands | record-only this round |
| R14-QM-GAP3 (gap>=3 oracle-DN) | census 230, argmin + fit dead | boundary mapped, local-only; global program exhausted to 3D |

## 5. RESIDUAL NOTES (R15)

- QM-GAP3 population: 2 in-battery + 75 fresh-seed gap>=3-DN.
  Port misses all 77. Global threshold program exhausted (47
  feats to 3D + local boundary maps that anti-generalize).
- QM-GAP3 next angles (untried): in-battery 2-cell deep dive
  (s80-n1025, s88-n1000 — only cells that move the failset;
  full anatomy + neighbor sweep around those exact inputs);
  d=4 closest-pair sym-side anatomy; runs-family far-DN
  sub-rule (d>150, alien mf shape); symbol-side (q) re-check.
- T2: PARKED (residue ACCEPTED stands; no byproduct this round).
- PAD-L1/L5/L9: CLOSED — no further legs. SUB: WONTFIX stands.
- Tooling on disk: tmp/encbatt/r15*.py (boundary, bflip,
  enrich, fit230, neighbor, diff) + r15work/ (boundary/g3x/
  g3all.pkl, 6 logs, shard_r15.sh + shards.txt).
- Plan order executed: (1) BOUNDARY hunt + flip analysis; (2)
  ENRICH 10 + FIT230 refit; (3) NEIGHBOR diagnostic; (4) unit
  + battery + failset diff.

## 6. RE-RUN RESULTS (FINAL -- R15)

Command (same 10-shard layout as R2-R14):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r15/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent runner
tmp/encbatt/r15work/shard_r15.sh; all shard exit=1 = battery
FAIL-verdict code.)

- Cells: 47,740. ENC_DIFF: 3,957 (R14: 3,957; +0). Every other
  bucket zero (single-bucket findings files).
- By selector: e00 137, e01 1,821, e05 996, e09 1,003
  (all equal R14).
- vs R14 failset: FIXED 0 / REGRESSED 0 / SAMEKEY-DIFFBYTES 0
  (bit-identical failset; expected — zero source changes).
- e00 residual 137 = sparse 106 + textlike 30 + alphabet 1 (same as R14).

## 7. REMAINING CLASSES + NEXT LEGS (R16 orders)

- R15-QM-GAP3 (77 cells: 2 battery + 75 fresh-seed gap>=3-DN):
  boundary, 230-fit, neighbor — all NEGATIVE. Next: in-battery
  2-cell deep dive FIRST (only failset-moving cells) + d=4 pair
  anatomy + runs-far-DN sub-rule test. Datasets: r15work/
  g3all.pkl (230), boundary.pkl, r14work/force.pkl + binaries.
- R15-PAD (L1/L5/L9 all CLOSED): no legs.
- R15-T2 (residue ACCEPTED, stands): PARKED. Next: new ideas
  only, no dedicated probe.
- R15-SUB (sparse oracle-subopt, ~106 cells): WONTFIX stands (record;
  fixing = oracle-mimicry).
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP;
  nz<=5 M==5 qm clause still zero-sample (kept symmetric, either rule
  unvalidated there).

## 8. ARTIFACTS

- Report: this file (PARTIAL-1 scope+verify, PARTIAL-2 legs+unit,
  FULL on R15 completion; single file updated in place).
- Battery: `tmp/portrepo/results/encbatt-r15/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R14 dir untouched.
- Source: UNCHANGED from R14-final (FIX-L + FIX-M; zero diff).
- Tooling: `tmp/encbatt/r15*.py` (boundary, bflip, enrich,
  fit230, neighbor, diff) + `r15work/` (3 pickles, 6 logs,
  shard_r15.sh + shards.txt).
