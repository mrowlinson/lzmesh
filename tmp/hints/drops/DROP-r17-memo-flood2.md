# DROP-r17-memo-flood2 (leg precision-stack KILL + NT inapplicable + fusion moots)

memo: r17-memo | beds: flood_leg (FLL_OFF gates, off0 neutral ck-verified) +
flood_nt (6 builtin sites) + flood_ov (range census). tip c5ed7082.

## leg-skip KILLED (diverges on FLAGSHIP, not just battery)

text-256k L9: noh1-flood ck c2e9c919 (vs b022 stock) DIV; noh2-flood m0 79167
(2B smaller!) ck e0b514e2 DIV; h3only SAME (b022). off0 neutral (b022 x5).
mechanism: precision stack — h1 (7B) flood writes CORRECT h2 (5B) flood
leads in big[]; removing one leg exposes the other's misleading leads
(collision interaction). div-2/35/3 (D8/D9/D10) are battery-only; flagship
diverges on ANY single-leg removal. leg-conditional skips DEAD.
subset note: own 439-cell leg sweeps (alphabet x seeds 0-16): noh1 div=1
(s16-n9999) / noh2 div=4 (s01/s12/s13/s16) / h3only div=3 (s01/s12/s16).
s13: noh2 DIV but h3only SAME (removing MORE fixes it — collision interaction).

## nontemporal-flood KILLED (ISA inapplicable)

6 big[] flood stores -> __builtin_nontemporal_store: bytes div=0/442 (exact,
trivially) BUT -S shows ZERO stnp emitted (clang scalarizes; arm64 has no
scalar-NT-store, stnp is pair-only; random 4B slots unpairable). no-op bed.
NT path DEAD with cause.

## Q3 fusions: skipback MOOT, direct ~0, span OPEN

skipback: S=0 calls on text-256k (step==1 always) => flood+skipback fusion
saves NOTHING on flagship. direct: single-pos (2-3 slots/call); fusing saves
only flood's stores to direct-touched slots (~0/call). span: ranges unbedded
(bed design: span-range census + per-slot last-writer order proof) — OPEN.

## Q2 micro: exhausted except SIMD

clean arm already: C2 fused-u64 loads, e7/e5/e3 range-split (no-op [e3,ins)
unlooped), C1 pos0 snapshot (per-call, trivial), h1-tail trimmed. remaining
exact path: SIMD hash vectorization (4-wide mults; scatter stores stay scalar)
~1-2% est (hunter beds + prices via -S + Air).

## consumes

QUESTION-r17-tL9-1 (Q2/Q3) | DROP-r17-memo-flood1 (maps) | DROP-r17-tL9-drill1/census1.
WITHDRAWS: ANSWER-r17-tL9-1 PRELIM h1-skip-first (corrected to tL9 direct).
