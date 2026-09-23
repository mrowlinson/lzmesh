# ENC-BATT-R12 -- QM-GAP3 census + PAD-L5/L9 census + T2 multi-parse (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R11 (COMPLETE:
47,740 cells, 3,957 ENC_DIFF, FIXED-1 vs R10, REGRESSED-0; FIX-L/FIX-M
landed; T2 NEGATIVE final; QM-RIVAL decided for mf6>=9).

STATUS: COMPLETE (R12 battery: 47,740 cells, 3,957 ENC_DIFF, zero
every other bucket; vs R11: FIXED 0 / REGRESSED 0 / 0 moves).

## 1. RESULT (headline)

- R11 READ FULL; verdict ADOPTED (COMPLETE) + R11 section 7 taken as orders.
- R12-INTERIM-1 READ FULL (76L) + dead-session census pickles ADOPTED:
  r12work/gap3census.pkl (92 recs, seeds 117..196) + pad59-e05.pkl (996)
  + pad59-e09.pkl (1,003). Scripts r12gap3*.py + r12pad59.py re-run clean.
- Baseline: R11 47,740 cells, 3,957 ENC_DIFF (e00 137 / e01 1,821 /
  e05 996 / e09 1,003); zero every other bucket. Pass 91.71%.
- R12 legs (R11 §7 order): R11-QM-GAP3 (wider alphabet census for
  gap>=3-DN population, then fit) + R11-PAD-L5/L9 (1-byte-diff census
  on e05/e09 fails) + R11-T2 (optional bounded frame-parse of oracle
  multis for layout signal, else accept) + R11-SUB (WONTFIX stands,
  record-only) + spec-lane R3-A1/R2 (record-only, not this lane).
- Offline-first: no landing without offline preservation proof. Battery
  into `results/encbatt-r12/`.
- `make unit` green required (m30-E XFAIL KEPT). Failset diff vs R11:
  FIXED / REGRESSED / same-key moves, exact counts.
- RESULT: NO LAND on any leg (triple-negative round). QM-GAP3 census
  85 gap>=3 cells (32 DN / 53 UP) — threshold search NEGATIVE (best 1D
  err 15/85, no 2D <8), table-bytes argmin REFUTED (51/85), range-bound
  untestable (1/85 unambiguous). PAD-L5/L9 census ZERO candidates both
  selectors (CLOSED as zero). T2 multi-parse NEGATIVE (5/5 nonconv
  follow single-block rule). Battery identical to R11: 3,957, FIXED 0,
  REGRESSED 0, 0 moves.
- Pass%: 43,783/47,740 = 91.71% (R11: 91.71%).

## 2. FIXES APPLIED (this round: NONE — all legs negative)

### QM-GAP3: NO LAND (85-cell census, no separator)

- Census (adopted r12gap3.py output, seeds 117..196 fresh out-of-battery,
  alphabet k x sizes sweep, 6,080 inputs): 92 nonconv 4v5 blocks, of
  which 85 gap>=3 (32 oracle-DN / 53 oracle-UP). Gap>=3-DN population
  is LARGE (32 fresh + 2 battery residue), all k=256, sizes 1000..4097,
  mf pattern [~95-102,0,0,0,0,~1,~12-18,~50-73,~51-85,~11-26,0-8].
  UP same k/sizes — no trivial split (k all-256 both sides; nz=7 leans
  DN 12/15 but overlaps; size/bs overlap fully).
- Fit 1 (threshold 1D/2D over 46 mf/gap/meta feats, r12gap3fit.py):
  best 1D err=15/85 (gap>=9→UP); no 2D combo err<8. NEGATIVE.
- Fit 2 (counterfactual table-bytes argmin, r12gap3cost.py): correct
  51/85. Every DN miss has c4-c5 in 0..2 (rung-5 table smaller-or-tied
  yet oracle stays 4); UP cells at c4==c5 pick 5. REFUTED.
- Fit 3 (pad-uncertainty range bound, r12gap3rng.py): 1/85 cells sign-
  unambiguous (1/1 correct), 84 ambiguous. Hypothesis UNTESTABLE via
  this bound — and point estimate already refuted. NEGATIVE.
- No land: nothing approaches landable (best 15/85 err). Residue grows
  2→34 counting fresh-seed; in-battery residue still 2 cells.

### PAD-L5/L9: NO LAND (zero candidates — CLOSED as zero)

- Census (adopted r12pad59.py outputs, regen of ALL R11 e05+e09 fails):
  e05 996 cells = 994 lendiff + 1 nd11 + 1 nd20, ZERO 1-byte-diff
  same-structure; e09 1,003 cells = 1,001 lendiff + 1 nd11 + 1 nd20,
  ZERO 1-byte-diff same-structure. sched_same 125 each, endok all.
- Matches E-B2 prediction (likely 0 pad cells). L5/L9 never enter u35
  path — consistent. CLOSED as zero-sample zero-population. NO LAND.

### T2: NO LAND (multi-parse negative — residue ACCEPTED stands)

- Bounded probe r12t2multi.py (fresh seeds 200..219, k=256, sizes
  4097/9999/20000/65536, 80 inputs): 40 multi-HUF oracle frames, but
  only 5 nonconv 4v5 blocks (3 first + 2 non-first; rest converged).
  ALL 5 follow the single-block FIX-M rule (gaps 16/24/25/28 → UP).
- No layout signal outside single blocks in this probe. T2 residue
  ACCEPTED (stands from R11; all options exhausted).

### Not landed / record-only

- R11-SUB sparse (WONTFIX stands).
- R11-QM-GAP3 residue (2 in-battery + 32 fresh-seed gap>=3-DN; no fit).
- R3-A1/R2 (spec lane): record-only, not this lane.

## 3. VERIFICATION BEFORE BATTERY

- `make port_cli`: up to date, zero warnings (no source change).
- `make unit`: exit 0; 943 PASS; 6 XPASS; fail=0 all 35 suites; m30-E
  XFAIL KEPT (shaper12cd-L0 E n=315; matches R11 baseline exactly).
- Source state: FIX-L + FIX-M present in `tmp/portrepo/src/lzmesh_enc.c`
  (pad gate level==1, qm clauses mfreq[6]>=9). Diff vs R11 baseline
  copy (r11work/enc.R11.c, post-FIX-L pre-FIX-M) = 27 lines = FIX-M 2
  clauses + comments ONLY. Zero drift from R11-final.

## 4. FIX-VS-SPEC LEDGER (rev R11 section 4)

| Item | R11 disposition | R12 disposition |
| R4-A4 (Huffman limit rule) | T2 NEGATIVE final; A4b CORRECTED by FIX-M (mf6>=9); new R11-QM-GAP3 residue (2 cells) | T2 multi-parse NEGATIVE (5/5 on-rule); QM-GAP3 census 85 cells, no separator (threshold/cost/bound all negative); residue 2+32 |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | L1 CLOSED by FIX-L; L5/L9 still open | L5/L9 CLOSED as zero (0 candidates in 1,999 regen fails) |
| R3-A1 (L1 P0-insert model) | open (spec lane) | unchanged (record-only, not this lane) |
| R2 L3-L9 / e01-e09 general COMP | architectural | unchanged |
| R11-SUB sparse-subopt (~106 cells) | WONTFIX stands | record-only this round |
| R11-QM-GAP3 (gap6/7 alphabet oracle-DN) | NEW (2 cells, no fit) | census COMPLETE (85 gap>=3, 32 DN); NO FIT — triple negative |

## 5. RESIDUAL NOTES (R12)

- QM-GAP3 population: 2 in-battery (s80-n1025, s88-n1000 alphabet,
  gap6/7 oracle-DN) + 32 fresh-seed (k=256, sizes 1000..4097, gaps
  3..13). Port gap>=3 UP rule misses all 34. Threshold/cost/bound
  angles exhausted on mf/gap/meta + table-bytes features.
- QM-GAP3 next angles (untried): sym-side lens features (symlens dist,
  not just mfreq), vals-deal lane structure per rung, full-frame byte
  totals per rung (data+meta, not table-only), bigger census (seeds
  197+, k=16/4 at large n — current census DN all k=256).
- PAD-L5/L9: CLOSED — no further legs (zero population proven over
  full 1,999-cell regen; E-B2 consistent).
- T2: residue ACCEPTED (stands). Multi-parse angle closed by this
  probe (5/5 on-rule); further angles need new ideas, not reruns.
- Tooling on disk: tmp/encbatt/r12*.py (gap3 census/fit/cost/rng,
  pad59 census) + r12work/ (gap3census.pkl 92 rows, pad59-e05.pkl 996
  rows, pad59-e09.pkl 1,003 rows) + wt-lane-4/ (r12t2multi.py +
  r12t2multi.pkl 5 rows, fit/cost/rng/unit logs, shard_r12.sh).
- Plan order executed: (1) QM-GAP3 census+fit ✓; (2) PAD-L5/L9
  census ✓; (3) T2 multi-parse bounded ✓; (4) land/record per leg
  (all record) ✓; (5) unit + battery + failset diff ✓.

## 6. RE-RUN RESULTS (FINAL -- R12)

Command (same 10-shard layout as R2-R11):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r12/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent runner
tmp/wt-lane-4/shard_r12.sh; all shard exit=1 = battery
FAIL-verdict code.)

- Cells: 47,740. ENC_DIFF: 3,957 (R11: 3,957; +0). Every other
  bucket zero (single-bucket findings files).
- By selector: e00 137, e01 1,821, e05 996, e09 1,003
  (all equal R11).
- vs R11 failset: FIXED 0 / REGRESSED 0 / SAMEKEY-DIFFBYTES 0
  (bit-identical failset; expected — zero source changes).
- e00 residual 137 = sparse 106 + textlike 30 + alphabet 1 (same as R11).

## 7. REMAINING CLASSES + NEXT LEGS (R13 orders)

- R12-QM-GAP3 (34 cells: 2 battery + 32 fresh-seed gap>=3-DN):
  threshold 1D/2D, table-bytes argmin, pad-range bound — all NEGATIVE.
  Next: sym-side lens features, vals-deal lane structure, full-frame
  byte totals per rung, bigger census (seeds 197+, k=16/4 large-n).
  Dataset: r12work/gap3census.pkl (92 rows).
- R12-PAD (L1/L5/L9 all CLOSED): L1 by FIX-L, L5/L9 as zero. No legs.
- R12-T2 (residue ACCEPTED, stands): single-block angles + multi-parse
  all NEGATIVE. Next: new ideas only. Datasets: r11work/t2lane.pkl
  (355), t2newstats.pkl (192), wt-lane-4/r12t2multi.pkl (5).
- R12-SUB (sparse oracle-subopt, ~106 cells): WONTFIX stands (record;
  fixing = oracle-mimicry).
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP;
  nz<=5 M==5 qm clause still zero-sample (kept symmetric, either rule
  unvalidated there).

## 8. ARTIFACTS

- Report: this file (INTERIM §1-5 flushed pre-battery by dead session,
  adopted + completed in place by lane-4; single file updated in place).
- Battery: `tmp/portrepo/results/encbatt-r12/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R11 dir untouched.
- Source: UNCHANGED from R11-final (FIX-L + FIX-M; zero diff).
- Tooling: adopted `tmp/encbatt/r12*.py` + `r12work/` (3 pickles, see
  §5); new `tmp/wt-lane-4/` (r12t2multi.py + .pkl, r12gap3{fit,cost,
  rng}.log, r12t2multi.log, unit-r12.log, shard_r12.sh + shards.txt).
