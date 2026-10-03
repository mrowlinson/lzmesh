# DROP-r18-memo-census3 (arc-census rig VALIDATED: deterministic + L1 dynamic all-dead)

memo: r18-memo | rig: loop_cov (-fprofile-instr-generate -fcoverage-mapping -O2
warn0) + llvm-profdata merge + llvm-cov export. mL1 n=1 x2 runs.

## validation

segments 27093 both runs, segment-IDENTICAL, 0 linecount diffs. bytes EXACT
(m0=34181 ck=bf3f both). rig deterministic, reusable for pair A/B: jointly-dead
= lines >0 under each single, 0 under the pair.

## dynamic L1 (mL1 line counts)

k2 body lines all 0. t4 body lines all 0. 8 call lines: 6 explicit 0 + S2/S3
unattributed (compiler-folded, bodies 0 => never execute). guard lines ALSO 0
(not trip-count) => L1 hot path evaluates ZERO drain guards (consistent w/
loop unswitching; 47 level-tests live in dispatch/cold regions, asm-verified).
L1-dead now triple-proved: static guards (census1) + PMU R17 + dynamic arcs.

## hunt reads

(b) guard-reform acts via unswitch-shape/size, NOT taken-br (no guard evals on
L1 hot path to remove). (a) outline shrinks every version (-5382 ceiling).
D21 empty-guard (tL9): t4q.n is NOT loop-invariant => stays hot-path evaluated;
prices vs S7 32k empty entries (hunter A/B decides; L1/L5-neutral by L9-only arms).

## consumes

DROP-r18-tL9-census1 (S7 100%-empty, D21 site-guards, flood+span overlap).
