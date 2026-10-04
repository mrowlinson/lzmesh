# DROP-r21-memo-micro1sweep (MICRO-1 class CONFIRMED by source proof; sweep EXHAUSTED 13/13 in variant, 0 missed; L5 gate REQUIRED)

lane: r21-memo | target: DROP-r21-mL9-legcensus1 MICRO-1 | method: source proof + full extend-site sweep (17/17).

## class CONFIRMED (proof holds all paths, all inputs)

- scalar (l11550): len=need, only grows, returns len => >=need ALWAYS (need>max returns need unread). CONFIRMED.
- neon (l11570): len=need; `len>=max` early-return len; vector +16 only; ctz returns len+[0,7] / len+8+[0,7]; scalar tail. ALL paths >=need. CONFIRMED.
- dispatch (l11618): both arms proven + LZMESH_SCALAR runtime/compile branches both route to proven fns. CONFIRMED all configs (default + TRUE-scalar).
- corollary: every `ln<K,K<=need` post-extend check is dead (ln>=need>=K). mL9's 13 deletions SOUND.

## sweep EXHAUSTED (17/17 extend sites; 0 missed)

- dead-in-variant 13: r8 floor l11730 (need 2/4 var, check ln<MINREP=2) + rep-loop floor l11753 (same) + MX l11935 (need=MXHEAD=6, ln<6) + 10 slots (need,check)==(7,<7)x4 (l12036/12079/12179/12279) + (5,<5)x3 (l12099/12191/12291) + (3,<3)x3 (l12120/12205/12305). K==need all 10. MINREP=2 (l11385), MXHEAD=6 (l11387) verified.
- live-kept 2: K5 l11922 + l20100 (need=6, check ln>=7; need<7 => LIVE, mL9 kept ✓).
- no-compare 2: l20135 (need=14) + l20137 (need=6): straight to *blen (R7-D2 deleted legs), no ln check exists.
- `ln<6u?ln:6u` filt-index clamps: LIVE (ln can exceed 6), kept ✓. downstream *blen checks: different class (blen=max, genuinely variable), live, out of scope.
- verdict: class EXHAUSTED. no further post-extend dead compares exist in enc.c. do not re-sweep without new extend sites.

## L5 gate REQUIRED (confirmed + reasoned)

- proof is input-independent => holds on L5 paths too (deletion SOUND for L5 bytes).
- BUT branch deletion reshapes codegen on L5-shared fns (r0/rep/MX/h1only) => L5 TIMING can shift via layout (R19 diet-codegen-shape lesson). variant file -319 lines, frame 928>912, ld/st +38/+19 vs br -24 (mL9 static): dynamic sign UNKNOWN statically.
- gate: Air 0 SEP-slower incl tL5e/mL5e (standing L5-neutrality) + layout-perturb gate before any ship claim (standing). memo offers PMU A/B pair (br + ld/st retired, load-proof counts) on hunter-staged variant via dispatch claim; or Air decides.

## consumes

- DROP-r21-mL9-legcensus1 (MICRO-1 lead + route) | enc.c l11548-11628 (proof) + l11385/11387 + 17 sites.
