# ENC-BATT-R11 -- T2 bit-lane replica + PAD-L1 census + QM-RIVAL watch (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R10 (COMPLETE:
47,740 cells, 3,958 ENC_DIFF, FIXED-5 vs R9, REGRESSED-0; FIX-J/K landed;
T2 NEGATIVE; PAD-L1 first fire).

STATUS: COMPLETE (R11 battery: 47,740 cells, 3,957 ENC_DIFF, zero
every other bucket; vs R10: FIXED 1 / REGRESSED 0 / 1 same-key move).

## 1. RESULT (headline)

- R10 READ FULL; verdict ADOPTED (COMPLETE) + R10 section 7 taken as orders.
- R9 READ FULL (baseline context: FIX-I PM tie-break; T2 freq-side refit
  NEGATIVE; A4b/qm residue; K1 gate flip).
- Baseline: R10 47,740 cells, 3,958 ENC_DIFF (e00 137 / e01 1,822 /
  e05 996 / e09 1,003); zero every other bucket. Pass 91.71%.
- R11 legs (R10 §7 order): R10-T2 (tree-miss 18 oUpD + 6 oDpU single-block
  + multis; full bit-lane layout replica per-lane bitc from input order,
  OR bigger corpus new seeds, OR accept residue; dataset r10work/t2tot.pkl
  355 labeled singles) + R10-PAD-L1 (e01 pad-candidate census — regen 1,822
  fails, count 1-byte-diff same-structure cells, then fit key/coverage) +
  R10-SUB (WONTFIX stands, record-only) + R10-QM-RIVAL (mf6>=9 vs landed
  mf3>=2 both perfect; WATCH for gap2 cell splitting them) + spec-lane
  R3-A1/R2 (record-only, not this lane).
- Offline-first: no landing without offline preservation proof. Battery
  into `results/encbatt-r11/`.
- `make unit` green required (m30-E XFAIL KEPT). Failset diff vs R10:
  FIXED / REGRESSED / same-key moves, exact counts.
- RESULT: FIX-L (L1 B-TAB pads) + FIX-M (qm mf6>=9 swap) LANDED,
  battery 3,957 (-1: e01 1,822->1,821; e00/e05/e09 unchanged). FIXED 1 ==
  offline-predicted (s58 e01); REGRESSED 0; 1 same-key move (s58-n257 e00,
  oracle side byte-stable). T2 NEGATIVE on all options (bit-lane replica +
  new-seed corpus + movers; residue accepted). QM-RIVAL DECIDED for rival
  by new-seed splitter s112.
- Pass%: 43,783/47,740 = 91.71% (R10: 91.71%).

## 2. FIXES APPLIED (this round: FIX-L = L1 pads, FIX-M = qm rival swap)

### FIX-L: L1 litonly B-TAB pads (PAD-L1 closed for L1)

- e01 census (regen all 1,822 R10 fails): exactly 1 same-length 1-byte-diff
  same-schedule cell = known s58-n1000-alphabet (pos 981, 0xC0 vs 0x00);
  1,819 lendiff, 1 ndiff-6 (s61 period), 1 ndiff-956 (s63 sym-side).
- Key verified: diff = last byte of lane7 (file[863,982)); tables identical
  both sides; lastL7=7 (src[999]=171), k7=7 → B-TAB=96; 96<<1=0xC0 ✓.
  All 7 other lanes (lastL,k) correctly quiet under L0 key.
- Landing: `if (l0)` → `if (l0 || level == 1)` in u35_emit_inner pad block
  (L1-only blast radius; L0 paths already fire; L5/L9 never enter u35).
- Preservation (offline, pre-landing): full-corpus e01 port scan — 2
  litonly cells in 11,935 inputs (s58 fire (7,7,7,96) + s63 gap-12 nofire);
  ZERO agree cells in path → zero regress possible. Post-land regen:
  FIXED={s58} exactly, 1,821 still.
- Direct repro: s58 byte-identical post-fix (1001B).

### FIX-M: qm gap2 mfreq[6]>=9 replaces mfreq[3]>=2 (QM-RIVAL decided)

- R10-census rescan (455 4v5-nonconv, 102 gap2): 0 splitters (reproduces R10).
- New-seed census (seeds 77..116, 111 4v5-nonconv, 21 gap2): 1 SPLITTER
  s112-n100-textlike (mf3=4, mf6=6, gap2, oracle qm4) — landed rule predicts
  UP(5) WRONG, rival mf6>=9 predicts DN(4) RIGHT.
- Full 566-cell confusion: rival misses 2 (both gap6/7 alphabet oracle-DN,
  shared — new R11-QM-GAP3 residue); landed misses those 2 + s112.
- Landing: both qm-5 branches swapped to mfreq[6]>=9 (nz<=5 M==5 clause
  zero-sample, kept symmetric). Blast radius (port-side scan of ALL e00
  census blocks + e01 litonly): exactly 1 in-battery flip, s58-n257 e00
  (fail→fail qm5→qm4 move; rung miss stands). e01: s58 gap-12, s63
  converged → 0 flips. e05/e09: no u35 path → 0.
- Direct repro: s58-n257 p171→p170, still diff as predicted.

### T2: NO LAND (negative — bit-lane replica + new seeds + movers all fail)

- Trystats experiment binary (TRYSTATS per rung: data/ctot/tot/bo/fo/idxsz/
  bitc[8]/laneb[8]/qm; tree untouched, builds from r11work copy): 355/355
  both-rungs; labels reproduce R10 (18 oUpD + 6 oDpU + 25 oDpD + 306 oUpU).
- min-total REFUTED again on current tree (err24=16; all oU misses olen==
  totU, tgap in -2..0); min-data err24=6; min-maxlane<= err24=6.
- Exhaustive 1D/2D over 30+ lane feats: best 2D err=25 (nonsense OR, worse
  than port-R6b err=24). No fit.
- New-seed corpus (seeds 77..116, 6,200 inputs → 192 labeled singles, 9
  oUpD + 13 oDpU): combined 547-cell 1D/2D incl mover patterns (nmove,
  maxfplus/minus, sumabs): best 1D err=42 (sumabs>=11), best 2D err=45.
  oD dgap all >=1 (53 cells, 1..6); oU dgap<=2 66 cells — full overlap.
- Residue accepted per orders (all three options exhausted).

### Not landed / record-only

- R10-SUB sparse (WONTFIX stands).
- R11-QM-GAP3 (2 gap6/7 alphabet oracle-DN cells; n=2, no fit forced).
- R3-A1/R2 (spec lane): record-only, not this lane.

## 3. VERIFICATION BEFORE BATTERY

- `make port_cli`: rebuilt, zero warnings (cc -O2 -Wall -Wextra).
- `make unit`: exit 0; 943 PASS; 6 XPASS; fail=0 all suites; log identical
  to R10-baseline run line-for-line (m30-E XFAIL KEPT).
- FIX-L direct repro: s58 e01 byte-identical; offline e01 regen FIXED={s58},
  1,821 still, moves 0.
- FIX-M direct repro: s58-n257 p171→170 still-diff; port-side blast scan =
  1 flip exactly; s112 new-seed recorded (rung still missed).
- Tree diff vs R11 baseline (enc.R11.c): FIX-L gate + FIX-M 2 clauses +
  comments only (largest hunk = comments).

## 4. FIX-VS-SPEC LEDGER (rev R10 section 4)

| Item | R10 disposition | R11 disposition (interim-2) |
| R4-A4 (Huffman limit rule) | R1 CLOSED by FIX-J; A4b CLOSED by FIX-K; T2 NEGATIVE again (s-aware) | T2 NEGATIVE final (bit-lane/new-seed/movers); A4b rule CORRECTED by FIX-M (mf6>=9, splitter s112); new R11-QM-GAP3 residue (2 cells) |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | open (1 confirmed L1 lane, s58 e01) | L1 CLOSED by FIX-L (s58 fixed; full-corpus proof); L5/L9 still open |
| R3-A1 (L1 P0-insert model) | open (spec lane) | unchanged (record-only, not this lane) |
| R2 L3-L9 / e01-e09 general COMP | architectural | unchanged |
| R10-SUB sparse-subopt (~106 cells) | WONTFIX stands | record-only this round |
| R10-QM-RIVAL (mf3>=2 vs mf6>=9) | NEW (watch) | DECIDED for mf6>=9 (FIX-M landed; new-seed census) |

## 5. RESIDUAL NOTES (R11 interim)

- T2 population: 18 oUpD + 6 oDpU single-block splits + 25 oDpD + 306 oUpU
  (R10 fresh census); t2tot.pkl 355 labeled singles with force-rung totals
  (totU/totD/tgap). All prior separators NEGATIVE (freq-side, byte-total,
  data+meta, 25k-pair 2D over 9 feats best err=11).
- T2 leg plan: (a) per-lane bitc replica from input order — rebuild lane
  bit assignment per block from input bytes, derive index/pad structure
  per rung, test oracle-choice correlation on 24 splits; (b) if no fit,
  new-seed bigger corpus census; (c) else accept residue.
- PAD-L1: 1 confirmed lane (s58-n1000-alphabet e01, P=96 lastL7/k7 pad at
  lane7 end, lane byte-len 119; sym-len key consistent, byte-len key
  refuted). s63-n1024-alphabet e01 = sym-side residue, not pads.
- PAD-L1 leg plan: (a) regen all 1,822 e01 fails via port_cli/oracle_probe
  on shard vectors; (b) count 1-byte-diff same-structure (same tables?)
  cells; (c) fit pad key/coverage from census; land only with preservation.
- QM-RIVAL: mf3>=2 landed (FIX-K); mf6>=9 rival perfect on same 102 gap2 +
  455 global. Watch: any gap2 cell with mf3>=2 xor mf6>=9 splits them.
- Tooling on disk: tmp/encbatt/r10*.py (R1 parse, e00 census, qm/T2/A4b
  analyses, force experiments, diff) + r10work/ (e00census.jsonl 11,935
  rows, t2tot.pkl, gap2singles.pkl, port_forceUP/DOWN/5 binaries,
  shard_r10.sh) + r8walk.py frame parser.
- Plan order: (1) T2 bit-lane replica; (2) PAD-L1 e01 census; (3) QM-RIVAL
  watch scan; (4) land/record per leg; (5) unit + battery + failset diff.
  (All executed.)

## 6. RE-RUN RESULTS (FINAL -- R11)

Command (same 10-shard layout as R2-R10):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r11/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent runner
tmp/encbatt/r11work/shard_r11.sh; all shard exit=1 = battery
FAIL-verdict code.)

- Cells: 47,740. ENC_DIFF: 3,957 (R10: 3,958; -1). Every other
  bucket zero (single-bucket findings files).
- By selector: e00 137, e01 1,821 (R10: 1,822), e05 996, e09 1,003
  (all else equal R10).
- vs R10 failset: FIXED 1 (s58-n1000-alphabet e01, FIX-L — the
  offline-predicted cell) / REGRESSED 0 / SAMEKEY-DIFFBYTES 1
  (s58-n257-textlike e00 p171->p170, FIX-M qm5->qm4; o_len/o_sha
  unchanged — oracle side byte-stable, port side only).
- e00 residual 137 = sparse 106 + textlike 30 + alphabet 1 (same as R10).

## 7. REMAINING CLASSES + NEXT LEGS (R12 orders)

- R11-T2 (tree-miss, residue ACCEPTED): freq-side, s-aware totals,
  byte-total (2x), data+meta, 25k-pair 2D, bit-lane layout replica
  (per-lane bitc/laneb/idx/max-lane), new-seed corpus (547 cells, 46
  splits), mover patterns — all NEGATIVE. Next: accept, or frame-parse
  oracle multis for a layout signal outside single blocks. Datasets:
  r11work/t2lane.pkl (355 + lane stats), t2newstats.pkl (192 new-seed).
- R11-PAD-L1 (L1 pads CLOSED by FIX-L): e01 has no further pad-only
  cells (1,819/1,822 lendiff). Next: L5/L9 pads (unvalidated; zero
  samples — needs L5/L9 1-byte-diff census, likely 0 given E-B2).
- R11-SUB (sparse oracle-subopt, ~106 cells): WONTFIX stands (record;
  fixing = oracle-mimicry).
- R11-QM-GAP3 (NEW, 2 cells s80-n1025/s88-n1000 alphabet): gap6/7
  oracle-DN misses gap>=3 UP rule (both qm rules). n=2, no fit forced.
  Next: wider alphabet census for gap>=3-DN population, then fit.
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP;
  nz<=5 M==5 qm clause still zero-sample (kept symmetric, either rule
  unvalidated there).

## 8. ARTIFACTS

- Report: this file (INTERIM §1-5 flushed pre-battery, INTERIM-2
  on FIX-L/FIX-M + negatives, FULL on R11 completion; single file
  updated in place).
- Battery: `tmp/portrepo/results/encbatt-r11/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R10 dir untouched.
- Source: FIX-L + FIX-M in `tmp/portrepo/src/lzmesh_enc.c`
  (uncommitted, pad gate + 2 qm clauses + comments); R11 baseline
  copy `tmp/encbatt/r11work/enc.R11.c` (post-FIX-L, pre-FIX-M).
- Tooling `tmp/encbatt/r11*.py` (pad1 census, pad1b agree scan, t2
  trystats, t2b/t2c searches, t2n new-seed census, diff) + `r11work/`
  (pad1census.pkl 1,822 rows, pad1b.pkl, t2lane.pkl, t2new.jsonl/
  t2newstats.pkl 192 rows, port_trystats + port_force experiment
  binaries, enc_try.c/enc.R11.c, unit logs, shard_r11.sh).
