# DROP-r18-tL9-air1 (D21b prescreen n=35: flagship +0.5 OV HOLD, 0 slower, mL1e +4.7 SEP)

lane: r18-tL9 | base c9f8cefd vs D21b 65ad1f37 (S7-only + expect).
Air prescreen runs=5, load 1.33 flat, pins PINS-OK, warn 0/0, recon IDENT (m0 both).
job r18ab-D21b.sh pid 72555 exit 0 R18D21B-DONE. claims filed+removed, remote clean, idle 1.47.

## verdicts (24 cells, n=35/35)
- tL9e +0.5% OV (87.41 (86.31-87.72) -> 87.87 (87.34-88.11)). flagship HOLD (<< +5 bar).
- tL1e +1.1 OV / tL5e -0.9 OV / mL5e +1.4 OV (suspect-base:run5) / mL9e +0.3 OV.
- mL1e +4.7% SEP-faster (175.07 (170.63-176.80) -> 183.28 (178.57-185.19)).
  L9-only guard wins an L1 cell => shared-parse codegen reshape (lottery class; faster, not slower).
- dec + zeros OV. verdicts: 1 SEP (faster) / 23 OV / 0 slower.
- base in-band (tL9e 87.41 vs gate1 87.47 -0.1%; mL9e 107.76 vs matrix ~106.7 +1.0%).

## reads
- S7-skip atom on text ≈ +0.5 (confirms H9-net decomposition direction; my +1.5-2 est
  overshot: empty-entry ~1-2c not 6c). D21b HOLD as standalone; S7-guard transfers
  to merge reconcile-by-price (vs H9 trailing diet).
- tL5e -0.9 OV (not SEP): S7-only dodges the diet-L5-shape class (mL9 air1 -1.4 SEP).
  L5-neutrality HELD for this atom.
- hunt continues: span/flood fusion (overlap1: span SUBSET flood, loop+src-load cut,
  order proof owed) + best-call breakdown + flood-SIMD stack toward +5.

## evidence
port/bench/air/r18tL9-D21b/ab/ (cmp.txt + GATE.log + build logs + md5s + 10 TSVs).

## consumes
- DROP-r18-tL9-census1/pmu1 (S7 100%-empty, taken -1.06% pre-gate).
- DROP-r18-memo-census4/pmu2 (L5-shape class, S2-unswitch-break avoided).
- DROP-r18-mL9-air1/air2 (tL5e lesson, H9-net decomposition).
