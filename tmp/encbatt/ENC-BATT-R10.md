# ENC-BATT-R10 -- R1 same-tables + T2 s-aware + A4b qm census + PAD-L1 (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R9 (COMPLETE:
47,740 cells, 3,963 ENC_DIFF, FIXED-36 vs R8b, REGRESSED-0; FIX-I landed;
T2 NEGATIVE).

STATUS: COMPLETE (R10 battery: 47,740 cells, 3,958 ENC_DIFF, zero
every other bucket; vs R9: FIXED 5 / REGRESSED 0 / 3 same-key
moves, all e00).

## 1. RESULT (headline)

- R9 READ FULL; verdict ADOPTED (COMPLETE) + R9 section 7 taken as orders.
- R8 READ FULL (baseline context: FIX-H L0 pads; forensics + frame parser
  + r9ties/r9treemiss datasets).
- Baseline: R9 47,740 cells, 3,963 ENC_DIFF (e00 142 / e01 1,822 /
  e05 996 / e09 1,003); zero every other bucket. Pass 91.70%.
- R10 legs (R9 §7 order): R9-R1 (same-tables ±1B, 2 cells
  s08-n128/s22-n100; tables oracle-identical, bytes diverge at byte 8;
  frame-parse R9 outputs; rung flip via layout ok/fail vs pads) +
  R9-T2 (tree-miss 18 textlike-small; s-aware total-cost test with
  input bytes from shard vectors/; re-parse R9 outputs — 5 treemiss
  cells moved) + R9-A4b (qm 3-cell residue; agree-cell input access
  for 138 population, or oracle-qm census from parsed outputs) +
  R9-SUB (WONTFIX stands, record-only) + R9-PAD-L1 (open; FIX-I
  moved 2 e01 cells) + spec-lane R3-A1/R2 (record-only, not this lane).
- Offline-first: no landing without offline preservation proof. Battery
  into `results/encbatt-r10/`.
- `make unit` green required (m30-E XFAIL KEPT). Failset diff vs R9:
  FIXED / REGRESSED / same-key moves, exact counts.
- RESULT: FIX-J (R1) + FIX-K (A4b) LANDED, battery 3,958 (-5:
  e00 142->137; e01/e05/e09 unchanged). FIXED 5 == offline-
  predicted set exactly (s08/s22 + s19/s48/s71); REGRESSED 0;
  3 same-key moves (s42/s58-n257/s60-n255, oracle side byte-
  stable everywhere). T2 NEGATIVE (s-aware totals fail),
  PAD-L1 first fire CONFIRMED (1 lane, no land), SUB WONTFIX.
- Pass%: 43,782/47,740 = 91.71% (R9: 91.70%).

## 2. FIXES APPLIED (this round: FIX-J = qm M==4 rule, FIX-K = qm gap2 rule)

### FIX-J: qm M==4 UP(4) iff gap>=1 (R1 root cause — qm rung, not packing)

- R1 frame-parse: s08/s22 sym tables equal, META differs
  (oracle [1,0,0,4,2,4,3] vs port [1,0,0,3,3,3,3]); R9's
  "tables oracle-identical" was wrong (compared same-rung cands,
  not chosen rungs). Oracle qm4 (cost 77/89), port qm3 (78/90).
- Full-e00 census (11,935 cells regen'd, 2,751 HUF blocks parsed):
  oracle NEVER takes qm3 non-converged (1,935 qm3 all converged;
  53/53 non-conv M==4 blocks UP(4), gaps 1..51). Port's R6b
  gap>=3/zf rule DOWNs only the 2 gap-1 cells.
- Landing: M==4 branch `qm = (gap>=1) ? 4 : 3` (minimal; gap-0
  ties keep 3). Preservation: port-side M==4 scan over ALL e00
  blocks → exactly 3 flips (s08/s22 fixes + s42 same-key move).
- Direct repro: s08/s22 byte-identical post-fix.

### FIX-K: qm UP(5) iff gap45>=3, or ==2 with mfreq[3]>=2 (A4b closed)

- Oracle-side 4v5 census (455 non-conv decisions): gap>=3 211/211
  UP; gap==1 142/142 DN; gap==2 splits 4 UP / 98 DN. Exhaustive
  stump search: 2 perfect singles (mf3>=2, mf6>=9); mf3>=2 picked
  (s58-port flips to match oracle's qm5; threshold-interaction
  reading: mf3>=2 lowers gap threshold 3->2; gap==1&mf3>=2 still
  DN on 7 blocks).
- Total-cost hypothesis REFUTED (force-qm5 experiment on 42
  singles: 3 UP byte-identical d=0; DN scatter d in -2..+2 with
  qm5-smaller cases oracle still DN — oracle not min-total).
- Landing: both qm-5 branches (nz<=5 M==5 + nz>5). Blast radius:
  5 port flips (s19/s48/s71 fixes + s58-n257/s60-n255 moves).
- Direct repro: 3/3 fixes byte-identical (force5-predicted).

### T2: NO LAND (negative — s-aware totals also fail)

- Fresh rung census (single-block nonconv): 18 oUpD (== R9's 18)
  + 6 oDpU (reverse splits) + 25 oDpD + 306 oUpU. Force-rung
  experiment: oracle-UP with DN-byte-smaller common (8/18
  splits; s22, s00-alphabet agree-UP) → min-total REFUTED.
  data+meta bits: DN-cheaper on nearly all splits incl oUpD
  (dTot to -10) → REFUTED. gap<=6 set (86 UP/31 DN): tgap
  overlaps fully; exhaustive 2D search (25,376 pairs over 9
  feats incl tgap) best err=11 → no fit. Negative recorded.

### PAD-L1: NO LAND (single-lane sample — probe + record)

- s58-n1000-alphabet e01: ndiff=1 at last byte of lane7
  (oracle 0xC0 vs port 0x00 = B-TAB P=96<<1, lastL7/k7;
  lane byte-len 119 ≠ 7 → consistent with FIX-H sym-len key,
  refutes byte-len key). First CONFIRMED L1 pad fire. 1 sample
  → no land; R11 needs e01 pad-candidate census.
- s63-n1024-alphabet e01: sym-side residue (tables differ,
  qm moot both sides), not pads.

### Not landed / record-only

- R9-SUB sparse (SUBOPT oracle, multi splits dataGap 31-141):
  WONTFIX stands.
- R3-A1/R2 (spec lane): record-only, not this lane.

## 3. VERIFICATION BEFORE BATTERY

- `make port_cli`: rebuilt, zero warnings (cc -O2 -Wall -Wextra).
- `make unit`: exit 0; 943 PASS; fail=0 all suites; 6 e00 XPASSes
  (== R9 unit state exactly); m30-E XFAIL KEPT.
- FIX-J/K direct repro: 5/5 predicted fixes byte-identical
  (s08/s22/s19/s48/s71); 3 predicted moves still diff
  (s42 p173->172, s58-n257, s60-n255); s70 unchanged-diff.
- Preservation (e00 exhaustive, not fuzz): port-side scans over
  ALL 2,751 HUF blocks → 8 flips, all in fail cells (3 FIX-J +
  5 FIX-K); zero agree-cell movement → zero e00 regress possible.
  L1+: battery is the proof (shared tryq code).

## 4. FIX-VS-SPEC LEDGER (rev R9 section 4)

| Item | R9 disposition | R10 disposition (interim) |
| R4-A4 (Huffman limit rule) | FIX-I LANDED (PM (w,idx) tie-break 37/37); T2 refit NEGATIVE; A4b 3-cell residue | R1 CLOSED by FIX-J (qm M==4 gap>=1); A4b CLOSED by FIX-K (gap2+mf3>=2); T2 NEGATIVE again (s-aware) |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | L0 pads LANDED (FIX-H); L1+ open | unchanged (open; PAD-L1 leg) |
| R3-A1 (L1 P0-insert model) | open (spec lane) | unchanged (record-only, not this lane) |
| R2 L3-L9 / e01-e09 general COMP | architectural | unchanged |
| R9-SUB sparse-subopt (~106 cells) | WONTFIX recommended | record-only this round |
| R9-R1 same-tables ±1B (2 cells) | NEW (residue) | CLOSED by FIX-J (was qm rung, not packing) |
| R9-PAD-L1 (L1+ pads) | open | first fire CONFIRMED (1 lane, s58 e01); still open (needs census) |

## 5. RESIDUAL NOTES (R10 interim)

- R1 cells: s08-n128 + s22-n100 (e00 textlike). Post-FIX-I sym+meta
  tables oracle-identical (ml4==ml5==omlens); o_len/p_len ±1B
  (s08 o109/p110, s22 o101/p100); bytes diverge at byte 8.
  Rung bit-budgets inconclusive (q6/q7 within 5 bits).
- T2 population: 18 textlike-small (r9treemiss.json) + 44 UP / 11 DN
  labeled rung decisions (r9rungs.pkl); s21-UP vs s08-DN identical
  movers = freq-side separator impossible. s-aware leg needs input
  bytes: shard vectors/ dirs hold per-cell .bin inputs.
- A4b: s19-n129/s48-n255/s71-n256 textlike; mfreq identical
  [27,0,1,2,3,5,10]; sym-side u10=21 textlike tops. Population
  inputs via shard vectors/ agree cells.
- Tooling on disk: tmp/encbatt/r8walk.py (frame parser + walk),
  r8repro.py/r9repro.py (CLI repro), r9*.py (PM replica, T2 feats),
  r8foren/ (215+215 R8b outputs), encbatt-r9/ shards (failset +
  vectors baseline).
- Plan order: (1) regen R1 cell outputs + frame-parse; (2) re-parse
  T2-18 R9 outputs + input-byte total-cost test; (3) A4b census;
  (4) PAD-L1 probe; (5) land/record per leg; (6) unit + battery +
  failset diff. (All executed.)

## 6. RE-RUN RESULTS (FINAL -- R10)

Command (same 10-shard layout as R2-R9):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r10/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent runner
tmp/encbatt/r10work/shard_r10.sh; all shard exit=1 = battery
FAIL-verdict code.)

- Cells: 47,740. ENC_DIFF: 3,958 (R9: 3,963; -5). Every other
  bucket zero (single-bucket findings files).
- By selector: e00 137 (R9: 142), e01 1,822, e05 996, e09 1,003
  (all equal R9 — zero L1+ movement).
- vs R9 failset: FIXED 5 (all e00 textlike: s08/s22 FIX-J +
  s19/s48/s71 FIX-K — exactly the offline-predicted set) /
  REGRESSED 0 / SAMEKEY-DIFFBYTES 3 (s42 p173->172, s58-n257
  p170->171, s60-n255 p170->171; o_len/o_sha unchanged on all
  3 — oracle side byte-stable, port side only).
- e00 residual 137 = sparse 106 + textlike 30 + alphabet 1
  (R9: 106/35/1).

## 7. REMAINING CLASSES + NEXT LEGS (R11 orders)

- R10-T2 (tree-miss, 18 oUpD + 6 oDpU single-block + multis):
  freq-side, byte-total, data+meta, and 25k-pair 2D search all
  NEGATIVE. Next: full bit-lane layout replica (per-lane bitc
  from input order → index/pad structure) or bigger corpus
  (new seeds) or accept residue. Dataset: r10work/t2tot.pkl
  (355 labeled singles with force-rung totals).
- R10-PAD-L1 (L1 pads, 1 confirmed lane s58-n1000-alphabet e01):
  P=96 lastL7/k7 pad at lane7 end; sym-len key consistent.
  Next: e01 pad-candidate census (regen 1,822 fails, count
  1-byte-diff same-structure cells) then fit key/coverage.
- R10-SUB (sparse oracle-subopt, ~106 cells + multi oDpU with
  dataGap 31-141): WONTFIX stands (record; fixing =
  oracle-mimicry).
- R10-QM-RIVAL (mf6>=9 vs landed mf3>=2): both perfect on 102
  gap2 + 455 global; s58-port qm-match picked mf3. Watch: any
  future gap2 cell with mf3>=2 xor mf6>=9 splits them — battery
  regress or new-seed census decides.
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP
  (l1b s63 = L1 sym-side residue example).

## 8. ARTIFACTS

- Report: this file (INTERIM §1-5 flushed pre-battery, INTERIM-2
  on FIX-J/K + negatives, FULL on R10 completion; single file
  updated in place).
- Battery: `tmp/portrepo/results/encbatt-r10/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R9 dir untouched.
- Source: FIX-J + FIX-K in `tmp/portrepo/src/lzmesh_enc.c`
  (uncommitted, qm branches + comments); R9 baseline copy
  `tmp/encbatt/r10work/enc.R9.c`.
- Tooling `tmp/encbatt/r10*.py` (R1 parse, e00 census, qm/T2/A4b
  analyses, force experiments, diff) + `r10work/` (e00census.
  jsonl 11,935 rows, t2tot.pkl, gap2singles.pkl, unit.log,
  port_force5/UP/DOWN experiment binaries, shard_r10.sh).
