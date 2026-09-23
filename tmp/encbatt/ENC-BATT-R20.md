# ENC-BATT-R20 -- ARCHITECTURAL batch 5: anchor + u35 + over (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R19 (COMPLETE
202L: 47,740 cells, 3,957 ENC_DIFF, FIXED-0 vs R18, REGRESSED-0; VIS/FLOOR/
KEEP triple-negative round 4; SHAPE-GATED arch identified).

STATUS: COMPLETE (R20 battery: 47,740 cells, 3,935 ENC_DIFF, zero
every other bucket; vs R19: FIXED 22 / REGRESSED 0 / 6 moves).

## 1. RESULT (headline)

- R19 READ FULL; verdict ADOPTED (COMPLETE-202L) + R19 section 7 taken as
  orders (ARCH batch 5: ANCHOR + U35 + OVER; PARK proposal NOT taken —
  parent brief orders architectural batch continues). R18 READ FULL
  (187L), R17/R16/R15/R14/R13 READ for §legs avoid-list (FINDER/TAKE/
  BACKEXT/COST, TIER/TERM/LAZY, BLK/TAB/PARSE, GAP3 fits/boundary/
  neighbor, FORCE/OCC/XFAM/FIT/T2 — no repeats). GAP-RUN-4 READ FULL
  (decoder proven, encoder untouched). RESUME.md READ (wall rules).
- R19-verify: 202L, STATUS COMPLETE, closed tail (ARTIFACTS §8); covers
  VIS gate + FLOOR + KEEP ladder + unit + battery + diff. No retry.
  R20 target was ABSENT at dispatch: fresh R20, no duplicate number.
- INFRA: tmp/portrepo/results/ found DELETED mid-round (~21:30, entire
  dir, all rounds + smoke). enc.c md5 intact (b245de3e), binaries fine,
  no cleaner process, disk 92%. R19 baseline RESTORED via deterministic
  battery re-run (r20work/restore_r19.sh): 47,740 cells, 3,957 ENC_DIFF
  (e00 137 / e01 1,821 / e05 996 / e09 1,003), keys == struct.jsonl
  EXACTLY (0/0 set-diff). Legs ran synthetic meanwhile.
- Baseline: restored R19 (above). Pass 91.71%.
- R20 legs (R19 §7 order, all NEW families): ARCH-ANCHOR (n>257 VIS
  anchor/stride takes: period n-sweep + rep0-head straddle + stride
  census) + ARCH-U35 (u35 SHAPE-H1 coverage/emit: O35 census + miss-gate
  breakdown + s63 anatomy) + ARCH-OVER (OVER-EMIT 125 gate calibration:
  rung-ID + failset-anchored 1D/2D fits).
- Offline-first: every land validated on tooling copies before touching
  the real .c (trace/force/bprime/cert/combo copies under r20work/;
  real enc.c edited ONLY for the landed fix).
- `make unit` green required (m30-E XFAIL KEPT). Failset diff vs
  restored R19: FIXED / REGRESSED / same-key moves, exact counts.
- RESULT: FIX-N LANDED (u35 cert no-triple -> no-fresh6; 22 anchored
  AGREE + 3 synthetic FIX + 0 synthetic regress). ANCHOR: Q28 chain
  CONFIRMED exactly + tail-min 6 (oracle-side, NO LAND — port lacks
  take-shape). OVER: u21 x125 rung-ID, calibration NEGATIVE (NO LAND).
  Battery final: 3,935 (e01 1,799 = 1821-22; others flat), 22/0/6.
- Pass%: 43,805/47,740 = 91.76% (R19: 91.71%).

## 2. FIXES APPLIED (this round: FIX-N landed; 2 legs negative)

### U35-CERT (FIX-N): LANDED in tmp/portrepo/src/lzmesh_enc.c

- Census (r16work/struct.jsonl): e01 O35-shape (o tok=1,dist=0,lit=n)
  = 30; P35 = 1; both = 1 (s63-n1024); O35-only = 29 (ALL alphabet,
  ALL port-RAW). r20want: all wants 0 on all 29; u35_emit=0.
- Miss-gate breakdown (anchored vectors): 26/29 triple-fail (max fresh
  ml 3-5 VERIFIED per cell, maxrep<=2), 3/29 NCAP (n=4097 x2, 9999).
  Oracle tok=1 on all 26 (no takes — floor-lawful litonly).
- Root cause: u35 cert no-triple (max ml<=2) is stricter than the L1
  fresh floor 6 (R19-probed: ml6-10 take, ml3-5 skip). Triples with ml
  3-5 are untakeable at L1 yet vetoed the litonly shape. Rep side
  (no_rep_take) left UNTOUCHED (3B runs takeable per B2; tail-gated
  per B4 — needs chain+tail precision, R21 candidate).
- Fix: no_triple -> no_fresh6 (no fresh dist>=2 match with ml>=6
  anywhere; superset of oracle takes which need P-VIS+S-VIS too).
  O(n^2 x 6), NCAP kept. Rep veto, BTAB decline, lengths, keep: intact.
- Copy validation: cert-copy 22/26 anchored AGREE byte-identical
  (19 + s07/s47/s31; s02-n59 rep-veto + s20/s12/s60 BTAB-double-gate
  excluded by design); synthetic 3 FIX / 0 REGRESS / 72 neutral;
  control (anchorB2) unchanged. s63 unaffected (true lengths bug).
- Landed as FIX-N (2 edits: func + caller). Battery decides.

### ANCHOR (L1 VIS-step boundary): NO LAND (oracle-side confirmation)

- FamA (period p=8 n=240..280 + 300/400/512/600; p=4/16 @256-259):
  33/33 first-take AGREE (take@p, tokc=1); lenc 2->6 @n=300 both;
  hb 12->13 @255, 13->14 @511 crossed silently. NO 257 boundary in
  period-parse. FamC: single COMP tok=1 both, lens equal (32/36);
  NO stride takes to n=600.
- FamB (rep0-head straddle, random bg): setup-invalid (both RAW).
- FamB2 (A=8 compressible cert-clean bg): P<=257 oracle tok=2 TAKE
  vs port RAW (SPLIT — port has no take-shape); P=258/260/262/264
  AGREE tok=1 (MISS); P=259/261 SPLIT (oracle TAKES — port model
  "P>=258 always MISS" REFUTED); P=263/265 AGREE (tail effect).
- FamB3 (n=620 x2 seeds): oracle TAKES = 256,257, odds 259..299,
  505,509,511,513,516,519,522,600 — Q28 chain EXACT (1..257 step1,
  odds to 513, +3 from 516; evens miss). Both seeds identical.
- FamB4 (tail-min): take needs tail>=6 (tail<=5 miss, >=6-7 take;
  7 n-values x 4 P, consistent across 2 bg families).
- NO LAND: vetoing more (259/261/odds) changes port tok=1-COMP to
  RAW vs oracle take-COMP — still DIFF (veto != fix; needs take
  shape = scheduler lane). Full chain map + tail-min recorded for
  spec R3-A1 / u34. MISS n-cap 257 (0/708 MISS above) corroborates.

### U35-BTAB (B-TAB decline exactness): NO LAND this round (R21 staged)

- Tracer (tooling copy): cert-pass SPLITs decline at T7610 (U35-BTAB
  (L,kk) legacy decline). Force-emit (decline removed) agrees
  byte-identical (P=0 all lanes — decline purely spurious there).
- (b'') exact decline (legacy AND any-btab(lastL,kk)): synthetic 4
  FIX / 0 REGRESS / 71 neutral; combo (cert+btab) 22/23 available
  + 3/3 pending AGREE (only s02-n59 rep-veto left).
- Staged for R21 (one fix per round for attribution; promises +3:
  s20-n100, s12-n128, s60-n128). s58-safe by construction (decline
  only ADDS fires on all-P0 cells, never removes).

### U35-S63 (both-u35 byte-diff): NO LAND (lengths divergence)

- s63: olen=flen=1021, 956B differ from off 18 (lane region), P=0
  all lanes -> HUF table/lengths (qm-rung?) divergence, not pads.
  Unaffected by cert/btab copies. R21 ARCH-S63 leg (specimen for
  pack1/qm root-cause).

### OVER (u21 over-fire gate): NO LAND (no clean separator)

- Rung-ID (r20want, all 125 vectors): u21 x125 (e01:71/e05:27/
  e09:27). Synthetic agrees (all OVER = u21 SHAPE-R12).
- Calibration (OVER 125 o-RAW vs CONTRAST 995 both-COMP1 same
  p-shape o-COMP; ALL single-spike): values uniform (no gate);
  1D best n<=29 err 52/1120; 2D (n<=31 & tail<=14) err 38;
  per-level L5/L9 n<=29 err 8, L1 2D err 20. Bar is <8 exact:
  NO clean gate (near-miss noted). Keep is content-driven (R17
  stands). R21: exhaustive single-spike (n,pos) keep-boundary map.

### Not landed / record-only

- R19-VIS/FLOOR/KEEP, R18-FINDER/TAKE/BACKEXT/COST (stand; no refits).
- R16-SUB sparse (WONTFIX stands). R16-QM-GAP3 residue (s63 scent
  for R21; no threshold refits). T2 PARKED. PAD CLOSED.
- R3-A1/R2 (spec lane): Q28 chain map + tail-min 6 + take-shape gap.

## 3. VERIFICATION BEFORE BATTERY

- `make port_cli`: rebuilt clean, zero warnings (FIX-N only change).
- `make unit`: exit 0; 956 PASS-lines (950 PASS + 6 XPASS); fail=0
  all suites; 13 XFAIL (== R19); m30-E XFAIL KEPT (identical line).
- Source state: FIX-L + FIX-M + FIX-N in tmp/portrepo/src/lzmesh_enc.c.
  md5 fe6b9203... (was b245de3e). Diff vs R19 base = FIX-N ONLY
  (no_triple -> no_fresh6 + caller + comment).

## 4. FIX-VS-SPEC LEDGER (rev R19 section 4)

| Item | R19 disposition | R20 disposition |
| R4-A4 (Huffman limit rule) | unchanged (no QM legs) | unchanged (s63 lengths scent to R21; no refits) |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | VIS-gate data delivered | BTAB-decline spuriousness PROVEN (force agrees); (b'') staged R21 |
| R3-A1 (L1 P0-insert model) | open (spec lane) | Q28 chain CONFIRMED exactly + tail-min 6 (spec data) |
| R2 L3-L9 / e01-e09 general COMP | scheduler-lane construction | -22 alphabet cells via FIX-N; take-shape still missing |
| R16-SUB sparse-subopt (~106) | WONTFIX stands | record-only this round |
| R16-QM-GAP3 (2+75) | unchanged (no legs) | unchanged (no legs) |
| R19-VIS/FLOOR/KEEP | all NO LAND | unchanged (no refits; avoid-list honored) |
| R20-ANCHOR (VIS-step map) | — (new) | Q28 exact + tail-min 6; oracle-side; NO LAND |
| R20-U35CERT (fresh6) | — (new) | FIX-N LANDED (22 anchored + 3 synth, 0 regress) |
| R20-U35BTAB (exact decline) | — (new) | (b'') validated, staged R21 (+3 promised) |
| R20-S63 (lengths bug) | — (new) | 956B table divergence, P=0; R21 leg |
| R20-OVER (u21 gate) | — (new) | u21 x125; no separator (2D err 38); NO LAND |

## 5. RESIDUAL NOTES (R20)

- Failset shape (pre-battery): COMP1xRAW1 2082 + both-COMP1 1136 +
  oracleMULTI-portRAW1 537 + OVER-EMIT 125 + e00 multi-multi 77
  (R16 §7 stands; battery re-counts post-FIX-N).
- FIX-N blast radius: u35-L1 cert only (want + emit_inner l0=0 via
  shared cert). L0/u36/u36m/tryq paths untouched (no_triple had no
  other callers). Keep/TIER/BTAB/lengths gates all still veto below.
- (b'') blast radius (staged): adds fires ONLY on all-P0 spurious
  cells; s58-class (listed+firing) untouched by construction.
- ANCHOR deliverables: chain (1..257, odds ..513, +3 from 516) x2
  seeds; tail-min 6 (2 bg families); MISS n-cap 257 consistent.
  Fresh S-side anchor map still open (R22).
- T2: PARKED (no byproduct; residue stands). PAD: CLOSED. SUB: WONTFIX.
- Tooling on disk: tmp/encbatt/r20*.py (census, u35, anchor, anchorB2/
  B3/B4, u35sweep, oversynth, overcal, trace, force, bprime, cert,
  combo, certval, bpval, diff) + r20want(.c) + r20work/ (19 logs,
  enc-{trace,force,bprime,cert,combo}.c + binaries, over.list,
  restore_r19.sh + shards-restore.txt, shard_r20.sh + shards.txt).
- Plan order executed: (1) verify R19 + restore baseline; (2) offline
  census + rung-ID; (3) ANCHOR fams A/C/B/B2/B3/B4; (4) U35 sweep +
  trace + force + bprime + cert + combo + s63; (5) OVER synth + cal;
  (6) land FIX-N + unit + battery + failset diff.

## 6. RE-RUN RESULTS (FINAL -- R20)

Command (same 10-shard layout as R2-R19):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r20/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent runner
tmp/encbatt/r20work/shard_r20.sh; all shard exit=1 = battery
FAIL-verdict code.)

- Cells: 47,740. ENC_DIFF: 3,935 (R19: 3,957; -22). Every other
  bucket zero (single-bucket findings files).
- By selector: e00 137, e01 1,799, e05 996, e09 1,003
  (e01 -22 exactly; others equal R19).
- vs R19 failset: FIXED 22 / REGRESSED 0 / SAMEKEY-DIFFBYTES 6
  (all 6 o-stable: s07-n4095, s69-n1024, s54-n512, s44-n1025,
  s06-n512, s61-n4095 — port RAW->litonly flavor moves vs oracle
  takes; correctly still DIFF, port lacks take-shape).
- FIXED set == predicted 22 EXACTLY (s00/s01/s06/s24/s30/s48-n4096,
  s13/s31/s49-n4095, s02-n1025, s19/s49-n511, s48-n512, s04/s46-n255,
  s21-n256, s47-n129, s07-n60, s22-n58, s48-n61, s75-n64;
  full list in r20work/diff.log: all e01 alphabet, oracle-tok=1).
- e00 residual 137 = sparse 106 + textlike 30 + alphabet 1 (same).
- O35-only remaining: 7 (s02-n59 rep-veto + s20/s12/s60 BTAB-gate
  + s17/s65-n4097/s40-n9999 NCAP).

## 7. REMAINING CLASSES + NEXT LEGS (R21 orders)

- R20-ANCHOR (chain/tail mapped): CLOSED as encbatt legs (scheduler/
  spec consume). Next: fresh S-side map (R22), not R21.
- R20-U35CERT (FIX-N): lands this round. Next: verify FIXED set ==
  predicted 22 (+moves audit); NCAP 3 + s02-n59 (rep/tail-aware
  veto) stay open.
- R20-U35BTAB (staged): R21 leg 1 — land (b'') (predict +3:
  s20/s12/s60; s58-safe; battery proves 0 regress).
- R20-S63 (lengths bug): R21 leg 2 — ARCH-S63 root-cause (table/
  qm-rung/lengths divergence; force-copy + mutation bisection).
- R20-OVER (no gate): R21 leg 3 — ARCH-OVERMAP exhaustive
  single-spike (n 25..64 x pos) keep-boundary map x L1/L5/L9
  (boundary-exact, then land-or-close).
- R20-T2 (residue ACCEPTED): PARKED. R20-SUB: WONTFIX. PAD: CLOSED.
- R3-A1 P0-hunt (spec lane, has chain map); R2 L3-L9 (scheduler);
  e01/e05/e09 general COMP (scheduler); nz<=5 M==5 qm clause still
  zero-sample (kept symmetric).

## 8. ARTIFACTS

- Report: this file (PARTIAL-1 scope, PARTIAL-2 legs+restore,
  PARTIAL-3 land+unit, FULL on R20 completion; updated in place).
- Battery: `tmp/portrepo/results/encbatt-r20/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R19 dir = restored baseline.
- Source: FIX-L + FIX-M + FIX-N (md5 fe6b9203...; FIX-N-only diff).
- Tooling: `tmp/encbatt/r20*.py` (16 scripts) + `r20want(.c)` +
  `r20work/` (19 logs, 5 enc-copy pairs, shard scripts).
