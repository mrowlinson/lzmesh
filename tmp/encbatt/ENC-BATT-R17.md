# ENC-BATT-R17 -- ARCHITECTURAL batch 2: tier-gates + terminator + lazy-take (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R16 (COMPLETE
179L: 47,740 cells, 3,957 ENC_DIFF, FIXED-0 vs R15, REGRESSED-0; BLK/TAB/
PARSE triple-negative; MISS-708 shape-spec parked; residue ARCHITECTURAL).

STATUS: COMPLETE (R17 battery: 47,740 cells, 3,957 ENC_DIFF, zero
every other bucket; vs R16: FIXED 0 / REGRESSED 0 / 0 moves).

## 1. RESULT (headline)

- R16 READ FULL; verdict ADOPTED (COMPLETE-179L) + R16 section 9 taken as
  orders. R15 READ FULL (161L), R13 READ FULL (172L) for §legs avoid-list.
  GAP-RUN-2 READ FULL (decoder fix #1 landed, encoder untouched).
- R16-verify: 179L, STATUS COMPLETE, closed tail (ARTIFACTS §10); covers
  BLK sched + TAB hb + PARSE tokdec + unit + battery + diff. No retry.
  R17 target was ABSENT at dispatch: fresh R17, no duplicate number.
- Baseline: R16 47,740 cells, 3,957 ENC_DIFF (e00 137 / e01 1,821 /
  e05 996 / e09 1,003); zero every other bucket. Pass 91.71%.
- R17 legs (R16 §9 order, all NEW families): ARCH-TIER tier-1/2 margin
  census on failset COMP blocks; ARCH-TERM terminator-shape census
  (last-token decode both-COMP1); ARCH-LAZY first-take-pos vs
  lazy-decide probes (L5/L9 defect sweep). QM-GAP3 / schedule / hb /
  parser-shape families NOT repeated (R13-R16 refuted/parked).
- Offline-first: no landing without offline preservation proof. Battery
  into `results/encbatt-r17/`.
- `make unit` green required (m30-E XFAIL KEPT). Failset diff vs R16:
  FIXED / REGRESSED / same-key moves, exact counts.
- RESULT: NO LAND on any leg (triple-negative round 2). TIER gates
  hold both sides (m1 min 1/10, m2 min 0, 0 violations); keep-gap is
  content-driven (OVER-EMIT m2=0 x33). TERM census: oracle 0xC0-term
  479/1019 vs port (REP0,2,7) 633/1019. LAZY: take=8 stable 20/24,
  L5==L9 identical, model corroborated. Battery next.
- Pass%: 43,783/47,740 = 91.71% (R16: 91.71%). Battery identical:
  3,957, 0/0/0 moves.

## 2. FIXES APPLIED (this round: NONE — all legs negative)

### TIER: NO LAND (gates hold; keep-rule gap needs general model)

- Census (r17tier.py, R16-failset struct.jsonl): oracle COMP blocks
  4,991, m1=D-fo min=1 p1=10 med=948; port 1,519 blocks min=10.
  m1<=2: oracle 1, port 0 — TIER-1 boundary unpopulated.
- TIER-2 (single-block, outpos=fo+10 exact): oracle COMP1 3,218
  m2 min=0 med=99; port 1,261 min=0 med=21. m2<=2: 212/85.
  Zero violations either side (oracle m2<0: 0).
- OVER-EMIT 125: port keeps COMP at m2=0 x33 (TIER-2 says keep)
  where oracle goes RAW → oracle keep stricter than TIER-2,
  content-driven (small-n sparse). No landable rule (record).

### TERM: NO LAND (terminator-coverage gap is parse-driven)

- Census (r17term.py, both-COMP1 1,136, decoded 1,019 no-H):
  oracle last-tok 0xC0 x479 (R>=3 escape terminator) + NEW-esc
  family; port last-tok (REP0,2,7) x633 rep0-esc.
- Term-shaped last-tok (rep0/ml0): oracle 480 / port 75.
  Gap = general-parse trailing, beyond u29/u30/u32 rep-chain
  shapes. Record (heuristic: tok-byte shape only).

### LAZY: NO LAND (take pattern model-consistent, L5==L9)

- Probes (r17lazy.py, p=8 defect sweep d=0..46 n=64, 24/level):
  decoded 24/24 both levels, takes IDENTICAL L5==L9.
- take=8 (period match, NEW lit-esc) 20/24; shifts to 9/11 only
  when defect corrupts insert-0/query-8 heads (d=0,2,8,10).
  tok0 len_short tracks defect (0xe2→0xff esc at d>=40).
- Long-take corroborated (take=8 with ml>38); no lazy anomaly,
  no level split. Record.

### Not landed / record-only

- R16-SUB sparse (WONTFIX stands).
- R16-QM-GAP3 residue (no legs this round; stands).
- R16-PARSE shape-spec (parked; scheduler lane).
- R3-A1/R2 (spec lane): record-only, not this lane.

## 3. VERIFICATION BEFORE BATTERY

- `make port_cli`: up to date, zero warnings (no source change).
- `make unit`: exit 0; 950 PASS + 6 XPASS; fail=0 all 35 suites; m30-E
  XFAIL KEPT. Identical to R16 (956 PASS-lines, 13 XFAIL).
- Source state: FIX-L + FIX-M present in `tmp/portrepo/src/lzmesh_enc.c`.
  md5 b245de3e… identical to R16 base. Zero drift.

## 4. FIX-VS-SPEC LEDGER (rev R16 section 6)

| Item | R16 disposition | R17 disposition |
| R4-A4 (Huffman limit rule) | unchanged (no QM legs) | unchanged (no QM legs) |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | all CLOSED | unchanged (no legs) |
| R3-A1 (L1 P0-insert model) | open (spec lane) | unchanged (record-only) |
| R2 L3-L9 / e01-e09 general COMP | census: 2082 + 537 gap | tier/term/lazy census deepens; still architectural |
| R16-SUB sparse-subopt (~106) | WONTFIX stands | record-only this round |
| R16-QM-GAP3 (2+75) | unchanged (no legs) | unchanged (no legs) |
| R16-BLK/TAB/PARSE | all NO LAND | unchanged (no refits; avoid-list honored) |
| R17-TIER (tier margins) | — (new) | gates hold both sides; keep-gap content-driven; NO LAND |
| R17-TERM (terminator) | — (new) | oracle 0xC0 479 vs port rep0-esc 633; parse-driven; NO LAND |
| R17-LAZY (take-pos) | — (new) | take=8 stable, L5==L9; model corroborated; NO LAND |

## 5. RESIDUAL NOTES (R17)

- Failset unchanged (R16=R17 bit-identical): shape census stands
  (2082 + 1136 + 537 + 125 + 77 per R16 §7).
- TIER keep-rule gap: oracle stricter than TIER-2 (m2=0 RAW x33
  OVER-EMIT); needs oracle keep model = general COMP. No probe
  beyond census without scheduler.
- TERM gap: 0xC0-terminator coverage 479 vs 75; trailing-parse
  territory past rep-chain shapes. Parked with MISS-708 spec.
- LAZY: no anomaly, no level split — lazy-decide model lives.
  +1/+2 rep0 cost-duel angles still unprobed (need +1-live inputs).
- T2: PARKED (no byproduct; residue stands). PAD: CLOSED. SUB: WONTFIX.
- Tooling on disk: tmp/encbatt/r17*.py (tier, term, lazy, diff) +
  r17work/ (tier/term/lazy/diff/unit logs, shard_r17.sh + shards.txt).
- Plan order executed: (1) TIER census; (2) TERM census; (3) LAZY
  probes (HUF-regime miss → p=8 no-H rerun); (4) unit + battery +
  failset diff.

## 6. RE-RUN RESULTS (FINAL -- R17)

Command (same 10-shard layout as R2-R16):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r17/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent runner
tmp/encbatt/r17work/shard_r17.sh; all shard exit=1 = battery
FAIL-verdict code.)

- Cells: 47,740. ENC_DIFF: 3,957 (R16: 3,957; +0). Every other
  bucket zero (single-bucket findings files).
- By selector: e00 137, e01 1,821, e05 996, e09 1,003
  (all equal R16).
- vs R16 failset: FIXED 0 / REGRESSED 0 / SAMEKEY-DIFFBYTES 0
  (bit-identical failset; expected — zero source changes).
- e00 residual 137 = sparse 106 + textlike 30 + alphabet 1 (same).

## 7. REMAINING CLASSES + NEXT LEGS (R18 orders)

- R17-TIER (keep-rule): census CLOSED negative. Next: new families
  only (no margin refits).
- R17-TERM (0xC0 coverage): census recorded, parse-driven. Next:
  scheduler-lane trailing-parse work, not encbatt shapes.
- R17-LAZY (take-pos): corroborated, no anomaly. Next: +1/+2 rep0
  cost-duel probes (untried) or new families.
- R17-T2 (residue ACCEPTED): PARKED. R17-SUB: WONTFIX. PAD: CLOSED.
- R18 = ARCH batch 3 candidates (all new): ARCH-FINDER (maxD/rep
  floors, h1/h2/h3 slot-agreement census on oracle takes) +
  ARCH-BACKEXT (backext-take census) + ARCH-COST (lazy cost-duel
  +1-live probes). Datasets: r16work/struct.jsonl + r17work/*.log.
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP;
  nz<=5 M==5 qm clause still zero-sample (kept symmetric).

## 8. ARTIFACTS

- Report: this file (PARTIAL-1 scope+verify, PARTIAL-2 legs+unit,
  FULL on R17 completion; single file updated in place).
- Battery: `tmp/portrepo/results/encbatt-r17/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R16 dir untouched.
- Source: UNCHANGED from R16-final (FIX-L + FIX-M; zero diff).
- Tooling: `tmp/encbatt/r17*.py` (tier, term, lazy, diff) +
  `r17work/` (5 logs, shard_r17.sh + shards.txt).
