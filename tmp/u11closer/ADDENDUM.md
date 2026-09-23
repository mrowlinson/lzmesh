# ADDENDUM to PREDICT.md — committed BEFORE any B-cell runs (L0 included)

Reason: stride-gap isolation analysis (no Apple contact): any L=64 island creates
tail matches at later visited positions regardless of P-skipped status, so a pure
SKIP-vs-TAKE stride cell is unconstructable from MD-level mechanism. Same for ext
exact-reach (R-EXT-RULE reserved). Revision keeps blind discipline: NO B-cell has
run on ANY leg yet (H-cell lldb encodes excluded — different cells/purpose).

## Revised cells (behavior OBSERVED, cross-leg equality PREDICTED)

P-B3' ST-PATTERN (replaces P-B3): P ∈ {253..262}, N=2000, d=64, L=64, L5, xs-s7
  filler + no-island control. Observe per-P Δsize/blocks on L0; PREDICT identical
  per-P pattern + byte-identity on L1/L2 (follows from P-X1, committed blind).
P-B4' EXT-RUNWAY (replaces P-B4): island P=1000 (visited) d=64 L=64 with
  backward-runway k ∈ {0,2,4,6,7,8,10} (bytes [P-k,P) preset equal to
  src-tail). Observe first-difference k* on L0; PREDICT same k* + byte-identity
  L1/L2. Exact j-rule stays R-EXT-RULE.
P-B1/B2 unchanged (thresholds + directions committed). P-HB1/HB2 unchanged.
P-X1 (byte-identity EVERY cell) unchanged — primary verdict carrier.

## Matrix (all cells × L0/L1/L2 enc + MOK7 + walk)

MOK7 = host-decodes-all-3-enc + L0enc@L1,L2 + L1enc@L2 + L2enc@L1 (memcmp input).
- SMK: info/smoke/sel logs per leg (3 runs) + A/AB MOK.
- STP: 10 P-cells + 1 control (L5).
- ISL: zeros×4 + period4×4 + rand×4 (P∈{1K,5K,10K,21K}, N=P+4K, S(d64,L64), L5).
- EXT: 7 runway cells (L5).
- HBP: (8190,8191),(16382,16383),(32766,32767),(65534,65535) × L5/L9 = 16.
- HB5: L5 textlike scan 8191..69631 step 4096 (16) — first-split constant.
- HB9: L9 textlike scan 8191..69631 step 8192 (8) — flip-set per leg.
- DET: 1M textlike-s11 L5 ×3 reps.
Total ≈ 61 enc-cells + info. Spawn budget ≈ 61×2 enc + 61×4 MOK ≈ 366 + overhead.
