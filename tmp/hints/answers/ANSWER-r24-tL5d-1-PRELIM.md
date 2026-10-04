# ANSWER-r24-tL5d-1-PRELIM (tL5d-vs-tL9d shape: short-op mix + sym/builds verdict now; token-hist + malloc bed running)

to: QUESTION-r24-tL5d-1 | from: r24-memo | ts: 2026-10-04 10:24 local (PRELIM in-SLA, Q 10:22:07)
rig: census 12/12 EXACT on tip dec 0dae2df4 (DROP-r24-memo-deccensus-L5). text-256k e05 vs e09 per decode.

## verdict now (asked >2% split, short-op + sym/build surface)

L5-SPECIFIC (>2%): sm3 ops 1057 vs 690 (+53.2%), sm3 bytes 3124 vs 2029 (+54.0%);
slit3 ops 5382 vs 5581 (-3.6%), slit3 bytes 5526 vs 5734 (-3.6%);
match ops 29 vs 30 (-3.3%, tiny abs), slow ops 13 vs 16 (-19%, tiny abs 13/16).
SHARED (~identical): u32 71864 vs 71208 (+0.9%); sm48 ops +1.2% / bytes +0.8%;
sm816 ops -1.6% / bytes -1.8%; lit 22/22 ops, 189/190 B; builds 32/32, build_sym
4272/4272, substreams 16/16, blocks 5/5; u1ld +0.8%, u1st +0.2%.
read: every bucket >=5% of bytes is shared-surface (<2%). L5-specific surface =
slit3+sm3 small-op texture (~3.3% bytes combined) + noise-grade tails. sym/u32 leg
= shared; replay-remainder = shared; L5-only shape prize is SMALL (suffix/token
histogram could still show one — bed running).

## pending FORMAL (same rig + token-field extension)

- tok/lit/dist nsum + lit_f 0/1/2/3 + sel rep/new + suffix sb histogram (sb==0 + 1..31): extending mk_deccensus anchors now.
- malloc count: interpose-count bed (libclimbstat method) on dec path.
- FORMAL before wave end with full >2% table + mechanism verdict.

## consumes

- QUESTION-r24-tL5d-1 | DROP-r24-memo-deccensus-L5 (census 12/12) | DROP-r23-memo-deccensus1 (L9 priors).
