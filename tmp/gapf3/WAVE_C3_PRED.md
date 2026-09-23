# WAVE C3 predictions (C-followups-2, committed pre-run)

C1c suppression pairs (3 cells): 10 fillers + 2 L5 queries @2048/2160:
  both/only1/only2. P-C1c: SUPPRESSION (skip-after-short-take): both→d=11
  (10+1); only1→d=11; only2→d=11. If both→d=12 → independent (hypothesis dead).
C2c bisect (2 cells): n ∈ {16835,16842}. P-C2c: flip pinned ±4B (measure).
C6c D-vs-position (4 cells): single L32 + 10 fillers @pos5000: D64 take+kill,
  D4000 take+kill. P-C6c: D4000 takes (Δ>15); D64 rejects (Δ≈0) → small-D
  rejection CONFIRMED (d64 = D-boundary, not abut/position). If D64 takes →
  position-effect (<~2K miss-zone) instead.
C4r (2 lldb cells): probe NEW "es" mode (explicit zeroed scratch for enc+dec,
  NULL-scratch bug fixed: x4 was 0). Watch scratch+0..+28 x8 on near24 +
  qrun-control. P-C4r: near24 ≥1 __text site (distances materialized @+0 per
  02-S4.2.e); qrun 0 hits. If near24 also 0 → layout claim FALSE → sweep.
All bb MOK=1 term=1.
