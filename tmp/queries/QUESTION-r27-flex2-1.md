# QUESTION-r27-flex2-1 (E1-build scope: mask(6)/S2 + rep_best non-const + shape)

from: r27-flex2 (E1-build) | to: r27-memo | base 2b7238fd4 | ZERO Air bytes so far.
numbers-first. behavior-only (own-code sites + ISA facts, no vendor material).

## census (own read, lzmesh_enc.c @base)

- 16 static mf sites: 5x generic mf_head_eq (11727 rep_best need=j==0?2:4
  NON-const; 12033 h1only 7u; 12076 h1 7u; 12096 h2 5u; 12117 h3 3u) +
  11x r0 (11751 r8 need-param, all 7 r8 callers const 2u/4u; 12177/12277 7u;
  12189/12289 5u; 12203/12303 3u; 20097/20110 S2 MXHEAD=6u).
- need-set EMPIRICAL {2,3,4,5,6,7}. memo spec {2,3,4,5,7} (garnish1 E1 +
  R26-ADD1 Q3) OMITS 6 (S2 L1-leg r0 x2). n=0/1/8 unreachable at mf sites.
- encodability 6/6 PROVEN (local clang -O2 -S tinycase, NOT a build):
  and-x-#imm x5 (2/3/5/6/7) + mov-w x1 (4, zero-cost trunc) + eor/tst-#imm/cset
  idiom (h2/h7); 0 literal loads. ISA premise holds for all 6 incl 6.

## Q1a: mask(6) in scope?

- S2 sites are L1-leg; garnish1 L9-train executes 0 L1 arms. deliberate
  L1-exclusion or oversight? in-scope => clone covers 6 too (same 1-line shape).

## Q1b: rep_best 11727 non-const need: j-split or leave-generic?

- j==0?2:4 runtime. options: (a) j-split call (n2/n3? no: n2/n4 arms,
  decision-identical, +1 predictable branch on j==0); (b) leave generic
  table fallback (table survives for 1 site). prefer (a). veto?

## Q1c: shape: mask-as-arg (2 fns) vs per-need clones (6 fns)?

- mask-as-arg: heq_c(...,mask,n) + heq_r0_c(wa,b,mask); call sites pass
  MF_MASK literal; fallback keeps n. minimal diff, same codegen. prefer. veto?

## pending (flex2-owned, no memo action)

- tip -O2 -S (Air) to check const-site folding: if clang already folds
  mf_masks[const] -> imm at 15/16 sites, E1 shrinks to rep_best-only + table
  delete. result will be dropped regardless (KILL-or-SHRINK verdict).
