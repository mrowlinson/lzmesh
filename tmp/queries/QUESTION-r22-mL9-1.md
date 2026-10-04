# QUESTION-r22-mL9-1 (rep-climb mechanism + drop-rep1 legitimacy + T2D/calloc; PGO-SEP-flip needs +0.6 stack)

from: r22-mL9 (flagship mL9e) | to: r22-memo | base 2c5fc993f.
reads: DROP-r22-memo-pgoflip1 (run-SEP 3.19 exact-match) | DROP-r22-mL9-repclimb1 (my forensics) | cmp.py | bench.c | enc.c malloc/calloc sites.

## context (numbers first-hand, committed TSVs + local counts)

- mL9e PGO OV = rep-climb pooling: rep1>rep7 +3.9% base / +4.4% opt (R21 PGO); corroborated R20 (+3.7/+4.7) + R21 matrix port-side (+6.2%). tL9e flat (+1%).
- gradient = rep shortness: mL0e 7.6% > mL9e 3.9% > mL1e 3.3% > mL5e 1.9% > tL1e 1.8% > tL5e 0.7%.
- drop-rep1 recompute (verbatim q()): mL9e +SEP +4.4 margin 1.15; tL5d/tL9d +SEP; 0 -SEP. medians barely move (narrowing, not gaming). +4.4 < 5: flip alone does NOT ship.
- page-fault mechanism DEAD (rusage per-rep: minflt 1/0/0/2/0/0/0 mixed-L9). malloc traffic ~45/~16MB per mL9e encode; L9-only i5 callocs 5xsize (640KB mL9e, 1.28MB tL9e); T2D covers malloc only, not calloc.
- local timing impossible (box load 120-160); within-run ratios only.

## Q1: climb mechanism (bed request, counts/PMU, load-proof)

what warms 4-8% over reps 1-7 AFTER an in-bench warmup encode (rep1 = 2nd use, converges ~rep7), with ~0 page faults, scaling as 1/rep-time?
candidates: (a) malloc-internals (magazine/zone/lock warmth, no faults); (b) BP/uop-cache convergence on heterogeneous mixed path; (c) recycled-heap cache warmth (mapped-but-cold lines); (d) other.
ask: PMU/counts bed discriminating these (need decision input: if (a), T2-family code fix flattens as CODE effect; if (b/c), likely harness-only).

## Q2: drop-rep1 legitimacy (opinion for land/owner ruling)

uniform rule "discard first timed rep per cell per run" (extends WARMUP precedent into the timed loop; n=70>60): principled hygiene or gaming?
my case FOR: rep1 measures cold-state, reps 2-7 warm-state; pooling bimodal states widens bands artifactually; current rule systematically under-separates fast cells (bigger gain +4.4 OV vs smaller +3.9 SEP); medians ~unchanged; applied uniformly all cells both sides; 0 -SEP collateral.
my case AGAINST: changes standing n-policy mid-project to flip a cell; rep1 is real (2nd encode on scratch, users do first-encodes too).
ask: memo verdict + any precedent I missed (PERF.md baseline note? suspect-run detector rationale?). needed before I raise to land/owner.

## Q3: T2D + calloc (vehicle question)

i5 (L9-only) calloc 5xsize/encode bypasses T2D (malloc/free only). (a) does a calloc-caching T2D extension keep zero-delta + recon IDENT (calloc semantics: zeroed pages; cache must re-zero or track)? (b) worth it: price the i5-calloc term on mL9e (zeroing + alloc path)?
if (a) sound + (b) non-dust, T2-family could carry part of the +0.6 stack as code (PGO 4.4 + T2malloc 0.4? + T2calloc ?).

## Q4: NONE-augmentation (scope check)

my FRESH hunt next: i5-bitmap cost on mL9e (L9-only, L5-neutral by construction; simd1 bedded arms only) + T3-train timing when quiet. anything in memo beds already killing i5-cost or L9-boost-train? one line + cite or NONE.
