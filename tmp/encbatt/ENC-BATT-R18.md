# ENC-BATT-R18 -- ARCHITECTURAL batch 3: finder-maxD + backext + cost-duel (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R17 (COMPLETE
161L: 47,740 cells, 3,957 ENC_DIFF, FIXED-0 vs R16, REGRESSED-0; TIER/TERM/
LAZY triple-negative round 2; residue ARCHITECTURAL).

STATUS: COMPLETE (R18 battery: 47,740 cells, 3,957 ENC_DIFF, zero
every other bucket; vs R17: FIXED 0 / REGRESSED 0 / 0 moves).

## 1. RESULT (headline)

- R17 READ FULL; verdict ADOPTED (COMPLETE-161L) + R17 section 7 taken as
  orders. R16 READ FULL (179L), R15 READ FULL (161L), R14 READ FULL (182L),
  R13 READ FULL (172L) for §legs avoid-list. GAP-RUN-3 READ FULL (decoder
  fix #2 landed, encoder untouched). RESUME.md READ (wall rules).
- R17-verify: 161L, STATUS COMPLETE, closed tail (ARTIFACTS §8); covers
  TIER census + TERM census + LAZY probes + unit + battery + diff. No retry.
  R18 target was ABSENT at dispatch: fresh R18, no duplicate number.
- Baseline: R17 47,740 cells, 3,957 ENC_DIFF (e00 137 / e01 1,821 /
  e05 996 / e09 1,003); zero every other bucket. Pass 91.71%.
- R18 legs (R17 §7 order, all NEW families): ARCH-FINDER maxD/head-boundary
  probes (ml3-4 x d>=16 fresh, port-blind by h2-head5+h3-maxD16) + ARCH-
  BACKEXT backext-take probes (better-+1 vs backext>0 cur) + ARCH-COST L9
  cost-duel boundary probes (+1-live, duel+short-gate predictions). TIER/
  TERM/LAZY/BLK/TAB/PARSE/QM families NOT repeated (R13-R17 refuted/parked).
- Offline-first: no landing without offline preservation proof. Battery
  into `results/encbatt-r18/`.
- `make unit` green required (m30-E XFAIL KEPT). Failset diff vs R17:
  FIXED / REGRESSED / same-key moves, exact counts.
- RESULT: NO LAND on any leg (triple-negative round 3, all NEW
  families). FINDER: maxD DEAD (oracle o_len flat 253/239 across
  d=8/15/16/17/24); failset visibility 0-blind/239 decodable.
  TAKE: first takes agree 1070/1075 (99.5%), o-later 5 (all e01
  period, Po=Pp+1, L1-VIS scent). BACKEXT/COST synthetic twins
  setup-invalid (P0-7 prefix-leak takes, port RAW off-distribution).
  Battery identical: 3,957, 0/0/0 moves.
- Pass%: 43,783/47,740 = 91.71% (R17: 91.71%).

## 2. FIXES APPLIED (this round: NONE — all legs negative/invalid)

### FINDER/maxD: NO LAND (decisive: oracle o_len flat across d16 edge)

- Probes (r18finder.py v2, 14x planted ml/D repeats n=256, L5/L9 ml3-5,
  L1 ml6-7, 131 valid cells): GAP (o-take==P0, p-take!=P0) = 0/131.
- maxD edge test: oracle o_len IDENTICAL at d=8/15/16/17/24 (ml4: 253
  flat; ml5: 239 flat). Zero d16 discontinuity -> oracle has no
  h3-maxD16-observable gate. Port flat-RAW (262) all cells. maxD DEAD.
- Byproduct: ml4-5 multi-plant -> oracle TRUE-HUF COMP (modes [0,2,2,1])
  vs port single-RAW at ALL d incl. controls (d8/15 seeable by port
  h3/h2). Keep/parse gap, not finder-shaped (no d-edge). Record.
- ml3: both RAW all d (sub-floor bulk, economic). L1 ml6/7: o-HUF/p-RAW
  (same keep split; h1-no-maxD control moot — port never COMP).
- Failset verdict (r18take2.py, oracle-COMP1 x port-RAW1 2082):
  o-HUF 1843 undecodable; 239 decodable = 203 rep0-d1 + 36
  VISIBLE-parse + 0 FINDER-blind. Port-RAW is NOT finder-driven on
  100% of decodable cells (11.5% coverage caveat). maxD doubly dead.
  NO-MATCH 16 -> 0 after brute d<3 overlap fix (all d=2, VISIBLE).

### TAKE (failset first-take census): first takes AGREE (no landable split)

- r18take.py (both-COMP1 1136, bo<fo-decodable frames): agree=1070,
  o-HUF=61 (true mode-2, undecodable), o-later=5, o-earlier=0,
  port-notake=0. First-take agreement 1070/1075 decodable (99.5%).
- Zero port-skipped-oracle-match cells -> "port misses oracle's first
  match" is NOT a both-COMP1 force. Gap lives downstream (later takes
  / terminator / HUF bytes; cf R17-TERM). o-later 5 detailed in take2.
- Decoder fix (this round): bo<fo with all-RAW modes is decodable
  (payload=[9,bo)); only mode==2 lanes block take decode. Prior
  bo!=fo->HUF check was over-strict (affected R17-lazy-style reads).

### BACKEXT: NO LAND (setup-invalid off-distribution; zero information)

- Probes (r18backext.py, BE vs kill twins, L5/L9, 30 cells): oracle
  first-take = P0-7 = 41 uniformly (accidental prefix match extended
  through planted period; tok0 len_short tracks X). BE/kill twins
  IDENTICAL (41 both) -> manipulation invisible; +1-live design moot.
- Port single-RAW all 30 cells (off-distribution random-prefix bulk).
  Backext-take rule neither refuted nor provable here. Record-only.

### COST: NO LAND (setup-invalid; duel unmapped, carried to R19)

- Probes (r18cost.py, 12-cell duel grid x L5/L9, P0=160): oracle takes
  P0-7 = 153 (same prefix-leak as BACKEXT), port RAW all 48 rows ->
  all MISS vs prediction, zero duel information. D2<=161 ceiling
  (P0-room) forced grid redesign (D2>=Y+10 overlap rule found).
- Duel boundary (ties-stay, L9 Y=8/9 edge, L5-P edge) UNMAPPED.
  R19: failset-anchored design (mutate real both-COMP1 cells).

### Not landed / record-only

- R17-TIER/TERM/LAZY (stand; no refits).
- R16-SUB sparse (WONTFIX stands).
- R16-QM-GAP3 residue (no legs this round; stands).
- R3-A1/R2 (spec lane): record-only, not this lane.

## 3. VERIFICATION BEFORE BATTERY

- `make port_cli`: up to date, zero warnings (no source change).
- `make unit`: exit 0; 950 PASS + 6 XPASS; fail=0; 13 XFAIL; m30-E
  XFAIL KEPT. Identical to R17 (unit-r18.log).
- Source state: FIX-L + FIX-M present in `tmp/portrepo/src/lzmesh_enc.c`.
  md5 b245de3e… identical to R17 base. Zero drift.

## 4. FIX-VS-SPEC LEDGER (rev R17 section 4)

| Item | R17 disposition | R18 disposition |
| R4-A4 (Huffman limit rule) | unchanged (no QM legs) | unchanged (no QM legs) |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | all CLOSED | unchanged (no legs) |
| R3-A1 (L1 P0-insert model) | open (spec lane) | o-later 5 scent (L1 port-earlier takes; spec lane) |
| R2 L3-L9 / e01-e09 general COMP | tier/term/lazy census deepens; still architectural | finder/take census deepens; keep-driven, still architectural |
| R16-SUB sparse-subopt (~106) | WONTFIX stands | record-only this round |
| R16-QM-GAP3 (2+75) | unchanged (no legs) | unchanged (no legs) |
| R17-TIER/TERM/LAZY | all NO LAND | unchanged (no refits; avoid-list honored) |
| R18-FINDER (maxD/heads) | — (new) | maxD DEAD (flat o_len); 0-blind/239 failset; NO LAND |
| R18-TAKE (first-take census) | — (new) | agree 1070/1075; o-later 5 e01-period; NO LAND |
| R18-BACKEXT (backext-take) | — (new) | twins setup-invalid (P0-7 leak); NO LAND |
| R18-COST (duel boundary) | — (new) | grid setup-invalid; duel UNMAPPED; NO LAND |

## 5. RESIDUAL NOTES (R18)

- Failset unchanged (R17=R18 bit-identical): shape census stands
  (2082 + 1136 + 537 + 125 + 77 per R16 §7).
- o-later 5 (all e01 period-N, Pp=4/8/8/8/16, Po=Pp+1, long achievers
  ml23-50): port takes L1 match oracle skips. L1 has no lazy -> VIS
  stride/predicate scent (R3-A1 adjacent). R19 ARCH-VIS grounded here.
- First-take decode rules verified in enc.c: short take=field+1; esc
  take=E+4 (first-token 1+lit_run consumption; Q14 C18). R17-lazy
  "take=8" absolute values stand.
- Tooling bugs fixed: tuple-vs-int take check (agree 1131->1070 true);
  brute-force d<3 overlap (find end=pos+2); bo<fo decodability.
- Synthetic-twin lesson: uniform-random prefixes go port-RAW
  off-distribution + prefix matches leak into probe takes (P0-7).
  R19 probes anchor on real failset cells (mutate in place).
- T2: PARKED (no byproduct; residue stands). PAD: CLOSED. SUB: WONTFIX.
- Tooling on disk: tmp/encbatt/r18*.py (finder, backext, cost, take,
  take2, nomatch, diff) + r18work/ (6 logs, shard_r18.sh + shards.txt).
- Plan order executed: (1) finder/backext/cost twins + maxD edge;
  (2) bo<fo decode fix; (3) take/take2 failset census + nomatch hunt;
  (4) unit + battery + failset diff.

## 6. RE-RUN RESULTS (FINAL -- R18)

Command (same 10-shard layout as R2-R17):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r18/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent runner
tmp/encbatt/r18work/shard_r18.sh; all shard exit=1 = battery
FAIL-verdict code.)

- Cells: 47,740. ENC_DIFF: 3,957 (R17: 3,957; +0). Every other
  bucket zero (single-bucket findings files).
- By selector: e00 137, e01 1,821, e05 996, e09 1,003
  (all equal R17).
- vs R17 failset: FIXED 0 / REGRESSED 0 / SAMEKEY-DIFFBYTES 0
  (bit-identical failset; expected — zero source changes).
- e00 residual 137 = sparse 106 + textlike 30 + alphabet 1 (same).

## 7. REMAINING CLASSES + NEXT LEGS (R19 orders)

- R18-FINDER (maxD/heads): CLOSED negative (probe + failset agree).
  Next: new families only (no finder refits).
- R18-TAKE (first takes agree): census recorded. Next: o-later-5
  follow-up (VIS), not take refits.
- R18-BACKEXT/COST (twins invalid): rule NEITHER refuted NOR proved.
  Next: failset-anchored redesigns only (no fresh twins).
- R18-T2 (residue ACCEPTED): PARKED. R18-SUB: WONTFIX. PAD: CLOSED.
- R19 = ARCH batch 4 (all new): ARCH-VIS (L1 VIS stride/predicate
  probes grounded on o-later 5: period-N takes at Pp 4/8/16) +
  ARCH-FLOOR (L1 fresh-floor-6 boundary + (3,7] window probes,
  ml 4..8 sweeps) + ARCH-KEEP (causal keep-boundary sweep: fixed
  match bulk + prefix-lits 0..60, oracle-vs-port keep edge).
  Datasets: r18work/take2.log (o-later 5) + r16work/struct.jsonl.
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP;
  nz<=5 M==5 qm clause still zero-sample (kept symmetric).

## 8. ARTIFACTS

- Report: this file (PARTIAL-1 scope+verify, PARTIAL-2 legs+unit,
  FULL on R18 completion; single file updated in place).
- Battery: `tmp/portrepo/results/encbatt-r18/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R17 dir untouched.
- Source: UNCHANGED from R17-final (FIX-L + FIX-M; zero diff).
- Tooling: `tmp/encbatt/r18*.py` (7 scripts) + `r18work/`
  (6 logs, shard_r18.sh + shards.txt).
