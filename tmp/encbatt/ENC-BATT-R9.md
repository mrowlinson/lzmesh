# ENC-BATT-R9 -- ties Huffman+clamp + treemiss refit + qm separator (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R8 (COMPLETE:
R8b 47,740 cells, 3,999 ENC_DIFF, FIXED-37 vs R7, REGRESSED-0; FIX-H in
tree).

STATUS: COMPLETE (R9 battery: 47,740 cells, 3,963 ENC_DIFF, zero
every other bucket; vs R8b: FIXED 36 / REGRESSED 0 / 75 same-key
moves, all e00 except 2 e01).

## 1. RESULT (headline)

- R8 READ FULL; verdict ADOPTED (COMPLETE) + R8 section 7 taken as orders.
- R7 READ FULL (baseline context: R6b=R7=R8 triple-identical failset).
- Baseline: R8b 47,740 cells, 3,999 ENC_DIFF (e00 178 / e01 1,822 /
  e05 996 / e09 1,003); zero every other bucket.
- R9 legs (priority order): R8-T1 ties (37 blocks, hypothesis #1:
  oracle = Huffman + limit clamp, deflate-style overflow correction)
  + R8-T2 tree-miss (18 textlike-small, corpus refit v3 thresholds)
  + R8-A4b qm separator hunt (3 cells IDENTICAL mfreq [27,0,1,2,3,5,10]
  vs 138 gap-2->4 population) + R8-SUB sparse (record WONTFIX) +
  R8-K1 (1 cell) + R8-PAD-L1 (open) + spec-lane R3-A1/R2 (record-only).
- Datasets on disk: `results/encbatt-r8foren/r9ties.json` (37 blocks:
  tag/blk/bs/kind/freq/olens/plens/omlens/pmlens) +
  `r9treemiss.json` (18 blocks: tag/blk/bs/freq/olens/plens).
- Offline-first: no landing without offline preservation proof vs
  datasets + non-tie cells. Battery into `results/encbatt-r9/`.
- `make unit` green required (m30-E XFAIL KEPT). Failset diff vs R8b:
  FIXED / REGRESSED / same-key moves, exact counts.
- RESULT: FIX-I (T1) LANDED, battery 3,963 (-36: e00 178->142;
  e01/e05/e09 unchanged). FIXED 36 == offline-predicted set exactly
  (35 tie cells + K1); REGRESSED 0; 75 same-key moves (73 e00 +
  2 e01, oracle side byte-stable everywhere). T2 NEGATIVE, A4b
  residue accepted, SUB WONTFIX recorded.
- Pass%: 43,777/47,740 = 91.70% (R8b: 91.62%).

## 2. FIXES APPLIED (this round: FIX-I = T1 oracle tie-break)

### FIX-I: PM tie-break (weight, construction order) — 37/37 ties

- Hypothesis #1 REFINED + PROVEN. Plain-Huffman screening: leaf-first
  Huffman matched 33/37 olens exactly (others 0-2/37); the 3 misses
  were overflow cases where oracle matched PORT (PM-optimal), not
  deflate-clamp — so oracle = package-merge with a Huffman-like
  tie-break, not Huffman+clamp.
- Python PM replica (port-exact incl C-uint32 w23) validated: port
  comparator reproduces plens on all 55 blocks (rungs recovered).
  Tie-break search: (weight, pool-index) = stable sort by weight =
  37/37 olens EXACT. 3 rival keys ((w,leaf-first,idx), (w,leaf-
  count)x2) also 37/37 and agree 800/800 fuzz — same rule in
  practice; shipped simplest.
- Preservation proof (offline, pre-landing): candidate vs port-PM
  differ ONLY on equal-cost ties — 800 sym fuzz (256-sym + 20-sym)
  + 2000 meta fuzz (11-sym q3-5) + 18 treemiss: ZERO non-tie
  divergence. rdata/qm/tree inputs invariant (costs identical);
  u invariant (zero-pattern untouched); qm ladder costs identical.
- Landing: `lzmesh_pack1_pm_cmp` body replaced (weight, pool-index);
  header comment updated. ~15 lines net-negative in
  `tmp/portrepo/src/lzmesh_enc.c` (ONLY file edited).
- Direct repro (port_cli vs oracle_probe on r8b e00 vectors):
  35/37 tie cells byte-identical (incl multi-block s00-n100000);
  treemiss-18 + qm-3 all still diff as expected; K1 RESOLVED
  (s58-n1000-alphabet 1001B identical — gate flipped downstream).
- Residue in tie cells: s08-n128 (o109/p110), s22-n100 (o101/p100):
  sym+meta tables now match oracle (ml4==ml5==omlens), bytes diverge
  at byte 8, ±1B — same-tables packing/layout class (R9-R1, needs
  frame parse; rung bit-budgets inconclusive: q6/q7 within 5 bits).

### T2: NO LAND (negative — no freq-side separator)

- 44 oracle-UP + 11 oracle-DN labeled rung decisions (all 55 with
  movers; rungs oracle-certain via olens==cand(port-q)).
- dD>=1 subset: 44 UP vs 3 DN (s08 dD1, s50 dD2, s02-alpha dD2).
  Exhaustive stump + AND-pair search over 24 features (dD/dH/tot/
  n/u10/n1/n2/umax/w/L/movers/upm/dnm/hists/at-limit/qm/nz):
  best pair still 1 UP false-positive; 24,310 pairs fit 3 samples
  = pure overfit. s21-UP vs s08-DN have IDENTICAL movers —
  discriminator outside {freq, movers, header, qm} (likely
  s-order/layout true-total or bigger corpus needed). Per protocol:
  negative = data, no fit forced.

### A4b: NO LAND (3-cell residue accepted per orders)

- Separator must live outside mfreq (identical [27,0,1,2,3,5,10]).
  Sym-side profiles extracted from r8b vectors (all u10=21,
  textlike tops e/sp): s19-n129 (n=129), s48-n255 (n=255),
  s71-n256 (n=256). Population (138 gap-2->4, mostly agree cells)
  inputs not stored in vectors/ → comparison blocked offline.
  R10 needs agree-cell input access.

### K1: RESOLVED by FIX-I (no separate fix)

- K1 = s58-n1000-alphabet (unique alphabet fail with p_len>n:
  1006>1000; oracle COMP 1001 vs port RAW). Post-T1 port emits
  1001B byte-identical: tie-break changed COMP estimate → gate
  keeps COMP. No gate edit needed.

### Not landed / record-only

- R8-SUB sparse (287 blocks): WONTFIX recorded (port PM-optimal
  beats oracle; fixing = oracle-mimicry).
- R8-PAD-L1 (L1+ pads): open, no new data.
- R3-A1/R2 (spec lane): record-only, not this lane.

## 3. VERIFICATION BEFORE BATTERY

- `make port_cli`: rebuilt, zero warnings (cc -O2 -Wall -Wextra).
- `make unit`: exit 0; 943 PASS; fail=0 all suites; 6 e00 XPASSes
  (same as R8); m30-E XFAIL KEPT (`shaper12cd-L0 E n=315`).
  (Two transient `grep -c XPASS`=0 pipe flakes during the run;
  clean re-run verified 943/6/0 == R8 unit state exactly.)
- PM reimpl validated: port comparator reproduces plens 55/55
  (37 ties + 18 treemiss); rungs recovered (`r9rungs.pkl`).
- FIX-I direct repro: 35/37 tie cells byte-identical; K1 identical;
  treemiss-18 + qm-3 still diff (expected); s08/s22 ±1B residue.
- Preservation fuzz pre-landing: 0 non-tie divergences (800 sym +
  2000 meta + 18 treemiss).

## 4. FIX-VS-SPEC LEDGER (rev R8 section 4)

| Item | R8 disposition | R9 disposition (interim-2) |
| R4-A4 (Huffman limit rule) | A4e simple-key NEGATIVE; A4b 3-cell class; A4c 18 crisp samples; ties 37 samples + Huffman+clamp hypothesis | T1 RULE FOUND + LANDED (FIX-I: PM (w,idx) tie-break, 37/37); T2 refit NEGATIVE (no freq-side separator); A4b 3-cell residue accepted |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | L0 pads LANDED (FIX-H); L1+ open | unchanged (open) |
| R3-A1 (L1 P0-insert model) | open (spec lane) | unchanged (record-only, not this lane) |
| R2 L3-L9 / e01-e09 general COMP | architectural | unchanged |
| R8-SUB sparse-subopt (287 blocks) | WONTFIX recommended | record-only this round |
| R8-K1 KIND COMP/HUF>RAW (1 cell) | open | planned |
| R8-PAD-L1 (L1+ pads) | open | unchanged (open) |

## 5. RESIDUAL NOTES (R9 interim)

- Tie signature (R8): oracle {L,L,L} vs port {L-1,L+1,L+1}, f1=f2+f3
  (14x at L=5). First dataset sample (s00-n100000-textlike blk0):
  oracle and port differ on a handful of syms; meta tables differ
  (omlens [1,0,5,5,4,2,3,...] vs pmlens [1,0,4,4,3,3,3,...]).
- Plan T1: (a) census tie triples across all 37 (L values, freq
  relations, sym-count deltas); (b) implement plain-Huffman +
  deflate-clamp offline, score exact-olens match rate; (c) if fit,
  locate port PM-solve divergence (pack1_solve key/order?) and gate
  minimal fix; (d) preservation: run candidate over non-tie agree
  cells (forensics .o/.p pairs) expecting zero change.
- Plan T2: extract (dD,dT,dC,dM,dP,n2,n,L,umax) per treemiss sample
  via port tryq both rungs; refit DOWN rule; check agree-cell
  preservation offline before landing.
- Plan A4b: pull mfreq/meta(4)/meta(5)/u/maxmf/zf for 3 outliers +
  138 population (need population source: forensics agree cells or
  R8 tooling census -- population features may require re-derive
  from battery agree cells; else accept 3-cell residue).
- Plan K1: identify 1 KIND cell from R8b failset (alphabet small,
  oracle COMP port RAW); port gate decline analysis.
- SUB: record WONTFIX recommendation (port PM-optimal beats oracle;
  fixing = oracle-mimicry, perverse).

## 6. RE-RUN RESULTS (FINAL -- R9)

Command (same 10-shard layout as R2-R8b):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r9/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent runner
/tmp/encbatt_shard_r9.sh; all shard exit=1 = battery FAIL-verdict code.)

- Cells: 47,740. ENC_DIFF: 3,963 (R8b: 3,999; -36). Every other
  bucket zero (single-bucket findings files).
- By selector: e00 142 (R8b: 178), e01 1,822, e05 996, e09 1,003
  (all equal R8b).
- vs R8b failset: FIXED 36 (all e00: 25 textlike + 7 alphabet +
  4 sparse — exactly the offline-predicted 35 tie cells + K1) /
  REGRESSED 0 / SAMEKEY-DIFFBYTES 75 (73 e00 + 2 e01; o_len/o_sha
  unchanged on all 75 — oracle side byte-stable, port side only).
- e00 residual 142 = sparse 106 + textlike 35 + alphabet 1
  (R8b: 110/60/8).
- Same-key moves detail (73 e00 = 65 sparse + 7 textlike +
  1 alphabet): sparse multis (tie blocks inside fixed,
  oracle-subopt blocks remain; p_len mostly shrinks toward o_len);
  textlike s08/s22 (tie fixed, R9-R1 remains) + 5 treemiss with
  co-resident ties (s27/s46/s58-n257/s60/s70-n257); alphabet
  s63-n1024 (p1022->1021=o_len, sha still differs). Plus 2 e01
  (s58-n1000-alphabet p1006->1001, s63-n1024-alphabet p1022->1021
  — FIX-I touches L1+ via shared solver, still diff, no
  fix/regress there).

## 7. REMAINING CLASSES + NEXT LEGS (R10 orders)

- R9-R1 (same-tables ±1B, 2 cells s08-n128/s22-n100): sym+meta
  tables now oracle-identical, bytes diverge at byte 8. Prime
  suspects: rung flip via layout ok/fail change, or pads. Needs
  frame-parse of R9 outputs to close.
- R9-T2 (tree-miss, 18 textlike-small, unchanged): no freq-side
  separator exists (s21/s08 identical-mover proof). Next: s-aware
  total-cost test (layout truth needs input bytes — available in
  vectors/) or bigger corpus. Re-parse R9 outputs (5 treemiss
  cells moved) before refit.
- R9-A4b (qm, 3 cells): residue; separator outside mfreq. Next:
  agree-cell input access for the 138 population, or oracle-qm
  census from parsed outputs.
- R9-SUB (sparse oracle-subopt, ~106 cells): WONTFIX stands
  (record; fixing = oracle-mimicry).
- R9-PAD-L1 (L1+ pads): open (FIX-I moved 2 e01 cells; L1+ firing
  still unvalidated).
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP;
  A4d ultra-skew (zero battery impact).

## 8. ARTIFACTS

- Report: this file (INTERIM §1-5 flushed pre-battery, INTERIM-2
  on FIX-I + negatives, FULL on R9 completion; single file updated
  in place).
- Battery: `tmp/portrepo/results/encbatt-r9/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R8b dir untouched.
- Source: FIX-I in `tmp/portrepo/src/lzmesh_enc.c` (uncommitted,
  pm_cmp body + comment); tooling `tmp/encbatt/r9*.py` +
  `r9rungs.pkl` (PM replica, tie search, fuzz, T2 features,
  repro/residue scripts).
