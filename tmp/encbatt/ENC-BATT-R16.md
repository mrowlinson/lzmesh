# ENC-BATT-R16 -- ARCHITECTURAL batch 1: block-split + level-table + parser-shape census (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R15 (COMPLETE
161L: 47,740 cells, 3,957 ENC_DIFF, FIXED-0 vs R14, REGRESSED-0; boundary/
fit230/neighbor triple-negative; residue ARCHITECTURAL per gap analysis).

STATUS: COMPLETE (R16 battery: 47,740 cells, 3,957 ENC_DIFF, zero
every other bucket; vs R15: FIXED 0 / REGRESSED 0 / 0 moves).

## 1. RESULT (headline)

- R15 READ FULL; verdict ADOPTED (COMPLETE-161L) + REDIRECT orders (parent:
  ARCHITECTURAL-family hypotheses ONLY, new families, no refuted-leg repeats).
  R14 READ FULL (182L), R13 READ FULL (172L) for §legs avoid-list. GAP-RUN-2
  READ FULL (residue ARCHITECTURAL, no cheap gap). RESUME.md READ (wall rules).
- R15-verify: 161L, STATUS COMPLETE, closed tail (ARTIFACTS §8); covers
  BOUNDARY + FIT230 + NEIGHBOR + T2-parked. No R15-retry needed. R16 target
  was ABSENT at dispatch: fresh R16, no duplicate number.
- Baseline: R15 47,740 cells, 3,957 ENC_DIFF (e00 137 / e01 1,821 /
  e05 996 / e09 1,003); zero every other bucket. Pass 91.71%.
- R16 legs (REDIRECT order): ARCH-BLK block-split census + schedule probes;
  ARCH-TAB level-table (hb steps) census + boundary probes; ARCH-PARSE
  parser-shape (want_comp coverage) census. QM-GAP3 threshold/argmin/fit/
  boundary/neighbor families NOT repeated (R13-R15 refuted).
- Offline-first: no landing without offline preservation proof. Battery
  into `results/encbatt-r16/`.
- `make unit` green required (m30-E XFAIL KEPT). Failset diff vs R15:
  FIXED / REGRESSED / same-key moves, exact counts.
- RESULT: census+struct COMPLETE (numbers below); anatomy + TAB probes
  running. CLI cracked (`probe enc|dec eXX`, stdin/stdout); o27/p26 repro
  exact on s00-n28-sparse-e01.

## 2. CENSUS (R15 failset 3,957 re-encoded, frames parsed 3957/3957)

- T1 oracle-shape x port-shape: COMP1xRAW1 2082; COMP1xCOMP1 1136;
  MULTIxRAW1 537 (2:271/3:179/4:36/5:20/6:38/8:3/9:3); RAW1xCOMP1 125
  (over-emit); MULTIxMULTI 77 (all e00).
- T2 e00: 60 COMP1xCOMP1 + 77 MULTIxMULTI. e01: 826/739/185multi/71over.
  e05/e09: identical 125/668+675/176multi/27over.
- T3 shaper: sparse both-COMP1 1099; alphabet/textlike dominate COMP1xRAW1
  (765/702) + multi-gap (254/231).
- BLK-2 (e00 77 multi-multi): ds-seq+tags IDENTICAL 77/77 (u20 schedule
  CORRECT); block0 same tok/len/lit/dist, fo ±1..5 (HUF-byte residue).
  NO schedule land. Joins byte-program (record-only).
- BLK-1 (oracle-multi L1/5/9, 537): ds0=16385 only 36; ~30k cluster +
  content/level-dependent seqs (n=65536 alphabet: L1 19179/38322/8035,
  L5 24511/41025, L9 24472/41064). 23 small-n (<=16393) multis (L1
  COMP+RAW-tail; L5/L9 COMP+COMP). Splits parse-driven (S5.4 budget),
  not fixed-schedule. NO land without general parse (record).
- PARSE (both-COMP1 1136): identical footer only 61; oracle-dist>0 &
  port-dist==0: 708 (ZERO reverse); same bo+fo 31. Core = missed-match
  parses, NOT HUF bytes.
- MISS-708: all sparse, 702 e01 (+3/+3 e05/e09), n=26..257 (622 <100).
  Oracle (3,2,2,len0/1/2) 527/708; second (3,5..10,1,2) ~114. Port
  (2,3,0,2/1) 641/708. Oracle o-modes 64/0/512; bo==fo 653/708 (no-H).
- OVER-EMIT 125 (all sparse, n=25..33, e01 71/e05 27/e09 27): port COMP
  blklen 25/26 kept by TIER-2, oracle RAW. Content-driven (same sizes
  as MISS cells) → WONTFIX-analog (record, no land).

## 3. FIXES APPLIED (this round: TBD)

- BLK-2: NO LAND (schedule exact; fo-level residue).
- BLK-1: NO LAND (parse-driven splits; needs scheduler).
- OVER-EMIT: NO LAND (WONTFIX-analog).
- MISS-708 token decode COMPLETE (r16tokdec.py, 653/708 no-H decoded):
  oracle (REP0,0,7)+(NEW,1,4)+(3rd) near-universal ((NEW,1,4) 649/653;
  dist d=7 x649 + d=6 x539); port (REP0,0,7)+(REP0,2,7) x528 rep0-only.
  Oracle takes NEW d=7/ml6 match port never takes (L1 fresh6+VIS).
  Shape-spec recorded (single-spike sparse), NO LAND (finder+parse).

## 4. LEGS DETAIL (all NO LAND)

### ARCH-BLK-2 (e00 multi-multi 77): NO LAND
- u20-schedule exact 77/77 (adopted ds-seq + r16sched.py: 77/77).
  Block0 same tok/len/lit/dist, fo ±0..5 HUF-byte residue (record).

### ARCH-BLK-1 (oracle-multi L1/5/9, 537): NO LAND
- u20-schedule exact 31/537; ds0==16385 36/537 (r16sched.py).
  Oracle last-ds<9: 0; mixed COMP/RAW multi 9/614 (L1 5).
  Splits parse-driven (S5.4 budget), not fixed-schedule. Record.

### ARCH-TAB (hb steps + boundary): NO LAND
- Steps: hb=6..18 at n=1,3,7,...,8191 (L1/L5); L9 +19/20/21 at
  16383/32767/65535 (r16tab.py).
- Boundary probes (spike+alpha, n->n+1): tag-seq flips 0/24 L1,
  0/24 L5, 0/30 L9; off-boundary controls also 0 (no discontinuity).
  fo continuity dfo=0 all bounds (small-n both-RAW). No hb effect.

### ARCH-PARSE (MISS-708 shape-spec): NO LAND
- Dominant oracle: (REP0,0,7),(NEW,1,4),(NEW,0,N)/(REP0,3,0);
  port: (REP0,0,7),(REP0,2,7). Gap = single NEW d=7 match take.
  L1 fresh-floor6 nominal + VIS predicates OPEN → no provable gate.
  Spec parked for scheduler lane (datasets: struct.jsonl+tokdec.log).

## 5. VERIFICATION BEFORE BATTERY
- `make port_cli`: up to date, zero warnings (no source change).
- `make unit`: exit 0; 950 PASS + 6 XPASS; fail=0 all 35 suites; m30-E
  XFAIL KEPT (shaper12cd-L0 E n=315). +7 PASS vs R15 (943+6): all b1
  decoder clamp/top-xfail XFAIL→PASS via portgap fix #1 (outside lane;
  adopted baseline move, XFAIL 20→13). Encoder untouched.
- Source state: FIX-L + FIX-M present in `tmp/portrepo/src/lzmesh_enc.c`.
  Diff vs R11 baseline copy = 27 lines = FIX-M ONLY. md5 b245de3e…
  identical to R15 base. Zero drift.

## 6. FIX-VS-SPEC LEDGER (rev R15 section 4)

| Item | R15 disposition | R16 disposition |
| R4-A4 (Huffman limit rule) | boundary-local anti-generalize; 230-fit dead; neighbor d=4 | unchanged (no QM legs this round; architectural batch) |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | all CLOSED | unchanged (no legs) |
| R3-A1 (L1 P0-insert model) | open (spec lane) | unchanged (record-only) |
| R2 L3-L9 / e01-e09 general COMP | architectural | census: COMP1xRAW1 2082 + multi-gap 537 = general gap |
| R15-SUB sparse-subopt (~106) | WONTFIX stands | record-only this round |
| R15-QM-GAP3 (2+75) | boundary/fit/neighbor negative | unchanged (no legs) |
| R16-BLK (block-split sched) | — (new) | e00 77/77 u20-exact; L1/5/9 31/537 parse-driven; NO LAND |
| R16-TAB (hb boundary) | — (new) | steps tabled; tag+fo continuous; NO LAND |
| R16-PARSE (MISS-708) | — (new) | NEW d=7 take vs rep0-only; shape-spec parked; NO LAND |

## 7. RESIDUAL NOTES (R16)

- Failset shape (R15= R16 bit-identical): COMP1xRAW1 2082 (general-COMP
  gap) + both-COMP1 1136 (parse gap) + oracleMULTI-portRAW1 537
  (split gap) + OVER-EMIT 125 (WONTFIX-analog) + e00 multi-multi 77
  (HUF-byte fo residue).
- MISS-708 shape-spec parked: single-spike sparse, oracle
  (REP0,0,7),(NEW,1,4),(3rd) d=7/ml6 take; needs finder+parse
  (L1 fresh6 nominal, VIS OPEN). Datasets: struct.jsonl, tokdec.log.
- T2: PARKED (no byproduct; residue stands). PAD: CLOSED. SUB: WONTFIX.
- Tooling on disk: tmp/encbatt/r16*.py (census, analyze, struct,
  struct_an, anatomy, tokdec, sched, tab, diff) + r16work/
  (census/struct.jsonl, tokdec/sched/tab/diff/unit logs,
  shard_r16.sh + shards.txt).
- Plan order executed: (1) adopt PARTIAL-1 + verify census; (2)
  tokdec + sched + tab probes; (3) unit + battery + failset diff.

## 8. RE-RUN RESULTS (FINAL -- R16)

Command (same 10-shard layout as R2-R15):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r16/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent runner
tmp/encbatt/r16work/shard_r16.sh; all shard exit=1 = battery
FAIL-verdict code.)

- Cells: 47,740. ENC_DIFF: 3,957 (R15: 3,957; +0). Every other
  bucket zero (single-bucket findings files).
- By selector: e00 137, e01 1,821, e05 996, e09 1,003
  (all equal R15).
- vs R15 failset: FIXED 0 / REGRESSED 0 / SAMEKEY-DIFFBYTES 0
  (bit-identical failset; expected — zero source changes).
- e00 residual 137 = sparse 106 + textlike 30 + alphabet 1 (same).

## 9. REMAINING CLASSES + NEXT LEGS (R17 orders)

- R16-BLK (L1/5/9 parse-driven splits): u20-schedule angle CLOSED
  negative. Next: new families only (no schedule refits).
- R16-TAB (hb steps): boundary angle CLOSED negative (tag+fo
  continuous). Next: new families only.
- R16-PARSE (MISS-708 shape-spec): parked for scheduler lane; no
  shape land without finder+parse proof (VIS/floor opens).
- R16-T2 (residue ACCEPTED): PARKED. R16-SUB: WONTFIX. PAD: CLOSED.
- R17 = ARCH batch 2 (new families): ARCH-TIER (tier-1/2 margin
  census) + ARCH-TERM (terminator-shape census) + ARCH-LAZY
  (first-take-pos vs lazy-decide probes). Datasets: r16work/
  struct.jsonl + census.jsonl. Scripts staged: r17tier/term/lazy.py.
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP;
  nz<=5 M==5 qm clause still zero-sample (kept symmetric).

## 10. ARTIFACTS

- Report: this file (PARTIAL-1 adopted 65L, PARTIAL-2 legs+unit,
  FULL on R16 completion; single file updated in place).
- Battery: `tmp/portrepo/results/encbatt-r16/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R15 dir untouched.
- Source: UNCHANGED from R15-final (FIX-L + FIX-M; zero diff).
- Tooling: `tmp/encbatt/r16*.py` (9 scripts) + `r16work/`
  (2 jsonl, 5 logs, shard_r16.sh + shards.txt).
