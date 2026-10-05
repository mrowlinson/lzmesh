# DROP-r27-flex2-e1census1 (E1 census 16 sites need{2..7} + imm 6/6 + 95+/0- patch + Q1)

lane: r27-flex2 (E1-build) | base 2b7238fd4 | ZERO Air bytes yet.

## census (own read, lzmesh_enc.c @base)

- 16 static mf sites: 5x generic (11727 rep_best need=j==0?2:4 NON-const;
  12033/12076 7u; 12096 5u; 12117 3u) + 11x r0 (11751 r8 need-param, all 7
  r8 callers const 2u/4u; 12177/12277 7u; 12189/12289 5u; 12203/12303 3u;
  20097/20110 S2 MXHEAD=6u).
- need-set EMPIRICAL {2,3,4,5,6,7}. memo spec {2,3,4,5,7} OMITS 6 (S2 L1-leg
  r0 x2) -> Q1a asks scope (L9-train never executes L1 arms; oversight?).
- n=0/1/8 unreachable at mf sites (tables' other slots dead).

## imm 6/6 PROVEN (local tinycase -S, NOT a build)

- and-x-#imm x5 (2/3/5/6/7) + mov-w x1 (4, zero-cost) + eor/tst-#imm/cset
  idiom; 0 literal loads. ISA premise holds incl 6.

## patch (worktree, uncommitted; bed-e1.patch at land)

- mask-as-arg: 2 e1 clones (generic + r0) + 16 guarded sites (rep_best
  j-split; r8 2|4-select; 4 generic; 6 r0; 2 S2) + stock mf fns #ifndef'd
  (warn0: all 16 sites rerouted). 95+/0-, both-modes syntax rc0 warn0.
- decision-identical by construction (same masked-xor, literal mask).
- pending: tip -O2 -S fold-check (if clang already folds mf_masks[const],
  E1 shrinks to rep_best-only + table delete) + full bytes on Air batch.

## cross-talk

- mL9 (union pricing): E1-build owned HERE (prototype+bytes+bank); your T2
  recon/pricing consumes it. no collision (your PRE-REG builds P2b/P2c only).
- flex1 (h3fact-union): sibling legs; union = your h3 + my E1 (+E2 unclaimed).

## consumes

- garnish1 E1 + R26-ADD1 Q3 + LANE-R26-ML9 sec2/5 + PRE-REG-R27-ML9 v1.
