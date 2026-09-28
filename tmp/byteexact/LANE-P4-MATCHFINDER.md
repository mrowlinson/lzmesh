# LANE-P4-MATCHFINDER — algorithmic match-finding probe (BED-ONLY, honest negative)

STYLE: caveman. base dd4517a1. branch lanes/p4-matchfinder. worktree tmp/wt-p4-matchfinder.

## 0. verdict

- DESIGN + PROTOTYPE, bed-only. NO SHIP: n=35 shows no uplift (all cells
  inside +-30% box noise; estimators disagree sign-by-sign). Honest negative.
- Work reduction is REAL (counters): text-L5 loads -64% (5.50M->1.96M),
  head-verifies -33% (626k->419k), match decisions IDENTICAL (ext 393426,
  out bytes equal). Loads were L1/ILP-hidden: work saved, wall not (this box).
- Killed with data: D1 word-hash switch (REGRESSED L9 -20%, reverted),
  D4 L1 chain cap (chains <=1 link 99.7%, nothing to cap).
- Correctness: 60-cell ON==OFF ident + 12-cell base==ON==OFF triple ident +
  unit fail-sum 0 BOTH modes + smoke tier (below). No full/hold/fresh (bed-only).

## 1. measured structures (probe counters + sample, dd4517a1 + MF probe)

Method: -DLZMESH_MF_PROBE counter build (77 counters, env-dumped),
bench corpus text-256k/mixed-128k x L1/L5/L9 + sample(1) 8s self-profiles.
Tables = text-256k (n=262144) unless noted.

### L1: MX hash chains, 1 link, store-bound

- queries 261936 (~1/byte); chain links 213654 (0.82/query); depth hist:
  261276 x 0-1 links, 654 x 2, 0 deeper. Walk = 1 head check. NO chain problem.
- extends 207774, avg len 7.3B (el 6-8: 167898, 9-15: 39720). NEON (N1) path.
- stores 1.57M mx_link = 6.0/byte via catchup spans (cu_span 1.31M).
  D3-shadow stops 5856, K5 fallback 0, hidden-skips 654.
- rep: 612 hits / 262548 probes (0.2%). No n1 leg (F4).
- CPU self: parse-loop(stores inlined) ~38% + mx_best ~11% + extend ~2% =
  ~50% matchfinder; rest = owned/h3/u4 classifier scans + emit.

### L5: G6 cascade x2/pos + i4 redo + 6 stores/byte

- cur 197766 + n1 194292 queries (~1.5/pos; lazy nearly always runs).
- tiers: 7:284544 / 5:81000 / 3:20826 / miss 4122 (match-rich textlike).
- i4_tier recomputes cascade after EVERY n1 hit: 192048 calls = pure redo.
- extends 393426, avg 7.3B; len>=16 only 414 (0.1%) — N1 wins via per-call
  collapse (1 NEON iter vs 7 scalar), not long-match throughput.
- stores 1.57M g6 (6.0/byte); k2 drains 392172 calls / 195222 entries.
- load_n 5.50M calls (28.6M bytes), head_eq 625566 calls.
- CPU self: parse 22% + slot_best 18% + g6_store 13% + k2_drain 11% +
  extend 3% = ~65% matchfinder. (h3_huf_block now 3%, post-P2-bitio.)

### L9: L5 queries + flood/span store machine, ~85% matchfinder

- queries like L5 (sl_cur 194916, sl_n1 191688). W9 walk fires 0x on
  bench corpus (kept: battery behavior, cheap gate).
- flood 1.57M positions (6.0/byte) + span 1.38M + direct 386850.
- load_n 10.52M (53.3M bytes); veb_tc_skip+nostore ~9% self (call overhead,
  default-off predicates not inlined).
- CPU self: parse 37% + i5_catchup 26% + slot_best 12% + veb 9% + direct 4%.

Miss-heavy (mixed-128k): same store rates (6/byte all levels); L5/L9
sl_miss 59%; L1 mx_hid 23016 (I3 gap0), shadow 7266.

## 2. alternatives (complexity + expected gain)

- D1 word load_n/head_eq switch (scalar-micro). SAME O(1), fewer ops/call.
  Exp: L5/L9 +8-12%. MEASURED: L9 -20% (gate+switch overhead; compiler
  already emits ldr/ldrh/ldrb at all live const-width sites, otool-proven;
  only variable-width sites are in dead u2_query). REVERTED.
- D2 i4_tier fuse (L5): slot_best returns winning tier; n1 site reuses
  instead of recomputing cascade. Kills 192k recomputes/encode (text L5).
  ZERO-risk by construction (same tables, no stores between; L5-only so
  no YF/W9 interaction). Exp: L5 +2-4% match-rich.
- D3 drain gating (skip k2/t4 drains when q empty). Saves ~200k near-empty
  calls. Exp ~1%. SKIPPED (below noise; drain frequency is bedded L3/T4).
- D4 L1 chain cap. KILLED by data (sec1: chains <=1). No prototype.
- D5 store-count reduction (6/byte -> fewer). Timing-visible (lagbed beds);
  memo-grade bedding needed, out of probe scope. Filed with numbers only.
- D6 always_inline cold-default gates (veb/i5_tr/f2/f3, L9). Attribute-only,
  zero behavior change. veb self 9% -> ~3% (nostore frame gone). In bundle.
- D7 prefix-load reuse: ONE 7B load feeds h1/h2/h3 (LE prefix masks) at
  6 sites (g6_store, g6_store_big, slot_best, i5_direct/flood/skipback/
  span). SAME O(1), 1 load vs 3 per store/query. ZERO-risk (mask algebra).
  Measured work: loadn -64% (sec0). Exp: L5 +3-6%, L9 +4-8%.

Shipped prototype bundle = D2 + D6 + D7 behind LZMESH_MF_FAST (default ON,
=0 restores stock, P3-N1 pattern). D1 reverted, D3/D4/D5 not in bundle.

## 3. prototype numbers (measured, this box = unresolvable noise)

n=35 (5 runs x -n 7, interleaved base/new, P3 method verbatim):
TSVs tmp/p4-matchfinder/bench/{bbase,bnew}/run{1..5}.tsv, cmp
tmp/p4-matchfinder/bench_cmp.txt. Box load 170-290 all runs.

Pooled medians (enc): text L0 -1.8 / L1 +11.6 / L5 -2.0 / L9 +2.3;
mixed L0 +3.6 / L1 +2.1 / L5 +12.3 / L9 -1.3. ALL bands overlap.
Noise floor proof: UNTOUCHED dec cells swing +-30% (text-L9-dec +30.1%,
mixed-L9-dec +22.4%). Paired per-run signs: best 4/5, none 5/5, swings
to +218% within pairs. Min-estimator: -6.1%..+3.8%, signs inconsistent
across corpora (mixed-L5 median +12.3% but min -6.1%).

Conclusion: effect (if any) <= ~5%, below this box's resolution. Bed-only.

Work counters (FAST=1 vs 0, text-L5, identical decisions):
loadn 5.50M->1.96M (-64%), heq 626k->419k (-33%), ext 393426==393426,
out bytes equal. L9/mixed shapes same direction (full .mf in scratch).

## 4. correctness evidence (bed tier)

- 60-cell ON==OFF ident (bench 3 + p1-profile 12 files x 4 levels).
- 12-cell base==ON==stock triple ident (pristine dd4517a1 enc.c binary).
- unit: fail-sum 0 BOTH modes (default + LZMESH_MF_FAST=0), 6 XFAIL
  identical sets. logs tmp/p4-matchfinder/unit-{default,stock}.log.
- smoke tier all selectors (this binary, default ON): see sec5.
- build: 0 warnings. No full/hold/fresh (ship-gate only, not run).

## 5. smoke result

- 4928 cells (77 seeds x 4 selectors, smoke tier), 0 fail, PASS (377s).
  summary+findings under tmp/p4-matchfinder/smoke/ (scratch, uncommitted).

## 6. repro (worktree)

```
git worktree add tmp/wt-p4-matchfinder -b lanes/p4-matchfinder dd4517a1
# build: make -C port liblzmesh.a port_cli bench   (0 warnings)
LZMESH_MF_FAST=0 ./port/port_cli enc 0xE05 < in > stock; ./port/port_cli enc 0xE05 < in > fast; cmp stock fast
make -C port unit && LZMESH_MF_FAST=0 make -C port unit   # fail-sum 0 both
# probe: cc -DLZMESH_MF_PROBE ... (tmp/p4-matchfinder/probe/), mfprobe.c harness
# bench: stage bbase/bnew + run_bench.sh (5x -n7 interleaved) + cmp.py
```

## 7. files

- port/src/lzmesh_enc.c: MF probe block (ifdef, off in ship) + mf_fast
  gate + D2 tier out-param + D7 preloads (6 sites) + D6 inline x7.
- tmp/p4-matchfinder/: mfprobe.c, mfloop.c, *.mf counters, s{1,5,9}.txt
  samples, bench TSVs + bench_cmp.txt, unit logs, smoke/, basecheck/.
- tmp/byteexact/LANE-P4-MATCHFINDER.md: this file.

## 8. parent options

1. Take bed-only (recommended on this evidence): designs + distributions
   + negative filed; no merge. Re-bench bundle on quiet box (work -64%
   may convert where loadavg < 20); ship threshold = separated bands.
2. Merge as exact-micro (P3-N2 precedent): byte-identical + hook, ~0
   measured. Requires full/hold/fresh first (not run).
3. Next algorithmic bet (needs memo bedding, not probe): D5 store-timing
   restructure (6/byte is THE structural cost at all levels) or L1/L5
   classifier-scan fusion (owned/h3/u4 = 30-50% enc outside matchfinder).

## 9. APPLIED-HINTS

- none (black-box counters/timing + own source reads only).
