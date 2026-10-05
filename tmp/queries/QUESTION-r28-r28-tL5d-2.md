# QUESTION-r28-r28-tL5d-2 (T2 solve-side: static sub-phase audit of u35_lengths + layout_inner; feeds phase-split decision)

lane: r28-r28-tL5d | base fdd6327ba | blocks: T2 vehicle-class call (put exonerated interim).
need: STATIC-ONLY bed (own T0+PGO -S + branch/memop census, ZERO Air timing),
DISJOINT from Q1c (put_l0/emit_write): audit L0-solve sub-phases
u35_lengths (enc L8867) + u35_layout_inner for (a) branch census (count,
data-dependent share, nesting) + (b) D-footprint (distinct lines touched,
streaming vs scattered) + (c) tip-PGO -S shape per fn + verdict: which
sub-phase can host 19us of 2nd-vs-8th-use warmth gap (numbers-first:
per-sub-phase branch/memop budgets + warmth-plausibility rank). warmed =
k=7 banked recipe; gap = mL0e +5.6/+6.3 x2 waves (tL0e +0.39 null).
tried: put-body exonerated interim (mL9 T3 4-L1-mem ~= 0.5us vs 19us, 38x
short; drain-BP pattern-YES magnitude-NO ~50ns; DROP-r28-r28-tL5d-t2mech1).
leads: BP/history residency in solve control (~50K br x 10% x 15c ~= 23us
FITS) > D-residency co-lead. phase-split rig staged (phasesplit.diff,
commit 1261d3267, slot-4th); this Q pre-beds the solve arm of its table.
exhibits: DROP-r28-r28-tL5d-leanprice1 + DROP-r28-r28-tL5d-t2design1 +
DROP-r28-r28-tL5d-t2mech1 + DROP-r28-mL9-t3poskill1.
