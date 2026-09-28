# LANE-P3-PARENT (parent landing report; lanes/lane-4 past 7500c15a)

Merge: lanes/p3-merge @ d1571b0d (0 conflicts). Landing port/ == merge
port/ (diff 0).

VERDICT: PARTIAL PASS (headline missed, flips present, no halt).
Criterion wanted text-256k dec medians improved on 2+ levels with
separated bands; got 0/4 (L0 +0.1%, L1 -0.3%, L5 -1.6%, L9 +2.9%, all
bands overlapping). N2's ~0 confirmed at merge level: 98% of copies
n<16, NEON covers 5.5% of copy-bytes — memo's 10-20% prediction dead.
Flips (why PROGRESS not NO-PROGRESS): N1 enc L5 +15.2% / L9 +8.1%
(bands separated, n=35), first exact NEON shipped (intrinsics-only,
OOB-safe, dispatch + LZMESH_SCALAR hook), cap-257 latent-divergence
CLOSED with proof (see below). Changed approach mandated for P4 (no
more blind NEON on unmeasured distributions).

FIRST-HAND (fresh clean rebuild 0 warn, default env, base verify-p2):
- merged-full 12784: 0 rows NEW 0. merged-hold 3008: 0 rows NEW 0.
- merged-fresh 3008: exact same 5 rows (byte-identical). NEW 0.
- Unit: 38 suites fail-sum 0 in BOTH default and LZMESH_SCALAR=1.
- pm-diff live: 100134 cases 0 mismatch (sub_eq256=0: boundary
  unexercised by fuzz — but equivalence holds BY CONSTRUCTION: cap-257
  keeps all values <=256 exact, fail gate min(s,257)>256 ⟺ s>256 =
  old EXACT; propagation exact on non-failing paths; both fail above.
  Differential test retained as regression.)
- NEON review: N1 loop-iff-maxlen>=16 + 7 guarded call sites (no OOB
  read); N2 d>=16 no-intra-chunk-overlap + exact tail; zero asm.
- Evidence: tmp/verify-p3/ (untracked) + committed tmp/p3-merge/
  (batteries, unit x2 logs, bench TSVs + cmp).

Uplifts (n=35 medians, filed+spot-checked): enc L5 +15% (text) +11%
(g4), L9 +8% both; L0/L1 enc +0-3%; dec all ~0 (noise).
