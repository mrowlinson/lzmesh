# ENC-BATT-R13 -- QM-GAP3 sym/deal/frame + bigger census + T2-seq (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R12 (COMPLETE
170L: 47,740 cells, 3,957 ENC_DIFF, FIXED-0 vs R11, REGRESSED-0; QM-GAP3
triple-negative; PAD-L5/L9 CLOSED as zero; T2 multi-parse NEGATIVE).

STATUS: COMPLETE (R13 battery: 47,740 cells, 3,957 ENC_DIFF, zero
every other bucket; vs R12: FIXED 0 / REGRESSED 0 / 0 moves).

## 1. RESULT (headline)

- R12 READ FULL; verdict ADOPTED (COMPLETE-170L) + R12 section 7 taken as
  orders. R11 READ FULL (195L) for baseline context. (Verdict-file
  cross-cite not checked: outside lane read-allow; restraint, not gap.)
- R12-verify: 170L, STATUS COMPLETE, closed tail (ARTIFACTS); covers
  QM-GAP3 census + PAD-L5/L9 census + T2 multi-parse. No R12-retry needed.
  R13 target was ABSENT at dispatch: fresh R13, no duplicate number.
- Baseline: R12 47,740 cells, 3,957 ENC_DIFF (e00 137 / e01 1,821 /
  e05 996 / e09 1,003); zero every other bucket. Pass 91.71%.
- R13 legs (R12 section 7 order): R12-QM-GAP3 next angles (sym-side lens
  features, vals-deal lane structure, full-frame byte totals per rung,
  bigger census seeds 197+ k=16/4 large-n) + R12-T2 new-idea-only probe
  (sequential dependence) + R12-SUB WONTFIX record-only + spec-lane
  R3-A1/R2 record-only. PAD all CLOSED, no legs.
- Offline-first: no landing without offline preservation proof. Battery
  into `results/encbatt-r13/`.
- `make unit` green required (m30-E XFAIL KEPT). Failset diff vs R12:
  FIXED / REGRESSED / same-key moves, exact counts.
- RESULT: NO LAND on any leg (quintuple-negative round). GAP3-BIG census
  135 gap>=3 cells (33 DN / 102 UP), ALL k=256 (k=16/4 angle exhausted
  empty). SYM best 1D err 49/220, no 2D <8. DEAL best 1D err 55/220, no
  2D <8, pad-waste 105/220. FRAME argmin best 162/220 (total-bits).
  T2-SEQ untestable (4 nonfirst blocks, all on-rule). Battery identical
  to R12: 3,957, FIXED 0, REGRESSED 0, 0 moves.
- Pass%: 43,783/47,740 = 91.71% (R12: 91.71%).

## 2. FIXES APPLIED (this round: NONE — all legs negative)

### GAP3-BIG: NO LAND (135-cell census, k=256-only population)

- Census (r13gap3big.py, fresh seeds 197..276, sizes to 20000, k=4/16/
  256, 2,160 inputs): 139 nonconv 4v5 blocks, of which 135 gap>=3
  (33 oracle-DN / 102 oracle-UP). Gaps to 36. k=16/4 produced ZERO
  gap>=3 cells at any size — the gap>=3-DN population is k=256-only
  in this family; the R12-ordered k=16/4 large-n angle is exhausted
  empty, not just negative.
- Combined with R12: 220 gap>=3 cells (65 DN / 155 UP), all enriched
  with sym-side parse (r13enrich.py, 220/220 regen asserts pass).

### SYM: NO LAND (sym-side lens features, no separator)

- Fit (r13symlens.py, 30 feats: symlens min/max/mean/var/distinct/
  entropy/tails, vals hist/entropy/runs): best 1D err=49/220
  (sfrac_max); no 2D combo err<8. NEGATIVE.

### DEAL: NO LAND (vals-deal lane structure, no separator)

- Fit (r13valsdeal.py, 43 feats: per-rung lane bit totals/imbalance/
  pad waste/ib/idxsz + cross-rung deltas): best 1D err=55/220
  (d_lbmin); no 2D combo err<8. Pad-waste argmin 105/220. NEGATIVE.

### FRAME: NO LAND (full-frame totals argmin, all variants refuted)

- Counterfactual totals (r13fullframe.py, 220 cells): table 146/220,
  data 155/220, total 158/220, total-bits 162/220. Table-replica exact
  0/220 — reproduces R12's own 0/85 with identical first-miss rows, so
  the replica limitation is inherited, not a regression; argmin is
  REFUTED on all 4 variants regardless. NEGATIVE.

### T2-SEQ: NO LAND (sequential dependence untestable — residue stands)

- Bounded probe (r13t2seq.py, fresh seeds 220..239, k=256, 80 inputs):
  40 multi-HUF oracle frames but only 9 nonconv 4v5 blocks (4
  nonfirst), all (prev5,oqm5) on-rule. No conditional split testable.
  T2 residue ACCEPTED (stands from R11/R12).

### Not landed / record-only

- R12-SUB sparse (WONTFIX stands).
- R13-QM-GAP3 residue (2 in-battery + 65 fresh-seed gap>=3-DN; no fit).
- R3-A1/R2 (spec lane): record-only, not this lane.

## 3. VERIFICATION BEFORE BATTERY

- `make port_cli`: up to date, zero warnings (no source change).
- `make unit`: exit 0; 943 PASS; 6 XPASS; fail=0 all 35 suites; m30-E
  XFAIL KEPT (shaper12cd-L0 E n=315; matches R12 baseline exactly).
- Source state: FIX-L + FIX-M present in `tmp/portrepo/src/lzmesh_enc.c`
  (pad gate level==1, qm clauses mfreq[6]>=9). Diff vs R11 baseline
  copy (r11work/enc.R11.c, post-FIX-L pre-FIX-M) = 27 lines = FIX-M 2
  clauses + comments ONLY. Zero drift from R12-final.

## 4. FIX-VS-SPEC LEDGER (rev R12 section 4)

| Item | R12 disposition | R13 disposition |
| R4-A4 (Huffman limit rule) | T2 multi-parse NEGATIVE; QM-GAP3 85 cells no separator | T2-seq untestable (4 nonfirst, on-rule); QM-GAP3 220 cells, sym/deal/frame all negative; residue 2+65 |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | L1/L5/L9 all CLOSED | unchanged (no legs) |
| R3-A1 (L1 P0-insert model) | open (spec lane) | unchanged (record-only, not this lane) |
| R2 L3-L9 / e01-e09 general COMP | architectural | unchanged |
| R12-SUB sparse-subopt (~106 cells) | WONTFIX stands | record-only this round |
| R12-QM-GAP3 (gap>=3 oracle-DN) | census 85, triple negative | census 220, quintuple negative (big/sym/deal/frame/seq) |

## 5. RESIDUAL NOTES (R13)

- QM-GAP3 population: 2 in-battery (s80-n1025, s88-n1000 alphabet,
  gap6/7 oracle-DN) + 65 fresh-seed (ALL k=256, sizes 1000..20000,
  gaps 3..36). Port gap>=3 UP rule misses all 67. Sym/deal/frame
  angles exhausted on 220 cells; k=16/4 proven empty.
- QM-GAP3 next angles (untried): force-rung port binaries for TRUE
  counterfactual frame bytes (no replica); per-symbol occurrence x
  codelen data model from block bytes; cross-family census beyond
  alphabet gen; 3D fit on combined 220-cell set.
- T2: residue ACCEPTED (stands). Sequential angle closed by this
  probe (sample too thin AND on-rule); further angles need new ideas.
- PAD-L1/L5/L9: CLOSED — no further legs. SUB: WONTFIX stands.
- Tooling on disk: tmp/encbatt/r13*.py (gap3big census, enrich,
  symlens/deal/frame fits, t2seq probe, diff) + r13work/ (gap3big.pkl
  139 rows, g3enrich.pkl 220 rows, t2seq.pkl 9 rows, sym/deal/frame/
  gap3big/unit logs, shard_r13.sh + shards.txt).
- Plan order executed: (1) GAP3-BIG census + enrich; (2) SYM fit;
  (3) DEAL fit; (4) FRAME argmin; (5) T2-SEQ probe; (6) unit +
  battery + failset diff.

## 6. RE-RUN RESULTS (FINAL -- R13)

Command (same 10-shard layout as R2-R12):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r13/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent runner
tmp/encbatt/r13work/shard_r13.sh; all shard exit=1 = battery
FAIL-verdict code.)

- Cells: 47,740. ENC_DIFF: 3,957 (R12: 3,957; +0). Every other
  bucket zero (single-bucket findings files).
- By selector: e00 137, e01 1,821, e05 996, e09 1,003
  (all equal R12).
- vs R12 failset: FIXED 0 / REGRESSED 0 / SAMEKEY-DIFFBYTES 0
  (bit-identical failset; expected — zero source changes).
- e00 residual 137 = sparse 106 + textlike 30 + alphabet 1 (same as R12).

## 7. REMAINING CLASSES + NEXT LEGS (R14 orders)

- R13-QM-GAP3 (67 cells: 2 battery + 65 fresh-seed gap>=3-DN):
  threshold 1D/2D, table-bytes argmin, pad-range bound, sym-side,
  vals-deal, full-frame totals, bigger census — all NEGATIVE.
  Next: force-rung TRUE counterfactual bytes, occurrence x codelen
  data model, cross-family census, 3D fit.
  Dataset: r13work/g3enrich.pkl (220 rows, sym-side parse).
- R13-PAD (L1/L5/L9 all CLOSED): no legs.
- R13-T2 (residue ACCEPTED, stands): single-block angles +
  multi-parse + sequential all NEGATIVE/untestable. Next: new ideas
  only. Datasets: r11work/t2lane.pkl (355), t2newstats.pkl (192),
  wt-lane-4/r12t2multi.pkl (5), r13work/t2seq.pkl (9).
- R13-SUB (sparse oracle-subopt, ~106 cells): WONTFIX stands (record;
  fixing = oracle-mimicry).
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP;
  nz<=5 M==5 qm clause still zero-sample (kept symmetric, either rule
  unvalidated there).

## 8. ARTIFACTS

- Report: this file (PARTIAL-1 scope+verify, PARTIAL-2 legs+unit,
  FULL on R13 completion; single file updated in place).
- Battery: `tmp/portrepo/results/encbatt-r13/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R12 dir untouched.
- Source: UNCHANGED from R12-final (FIX-L + FIX-M; zero diff).
- Tooling: `tmp/encbatt/r13*.py` (gap3big, enrich, symlens, valsdeal,
  fullframe, t2seq, diff) + `r13work/` (3 pickles, 5 logs,
  shard_r13.sh + shards.txt).
