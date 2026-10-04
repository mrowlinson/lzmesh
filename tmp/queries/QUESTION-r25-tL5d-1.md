# QUESTION-r25-tL5d-1 (flagship tL5d-DECODE: R1m lit_bound-check oracle bed, Q3 carried)

lane: r25-tL5d | base 7b4e78291 + B1P2 dec b9f61d10 | blocks: R1m micro (drop 1
check/token on 17% lit-leg tokens, ~0.2-0.3% cell, slim-shape stacks ok).
need: black-box oracle bed per QUESTION-r24-tL5d-3 spec (unchanged): COMP inputs
with huge lit-run escapes + small clamps (run >> lit_bound, take <= lit_n -
lit_used); report APPLE verdicts per input (FAIL vs clamp-through-decode) +
OUR verdicts (check1 on vs off). verdict: is check1 load-bearing (Apple FAILs)
or redundant (Apple clamps through)? numbers-first (input count, verdict table).
carries: ANSWER-r24-tL5d-3 (LAND-GATE: check KEPT, carried R25, no proof
attempted). check1 = replay fast loop `(size_t)lit_used + (size_t)run >
lit_bound` (dec.c, P4-else leg); check2 = `take > lit_n - lit_used` post
ds-wblk clamp. I keep check1 regardless until a bed proves redundancy.
tried: proof-attempt STUCK (R24, run-vs-take clamp direction depends on oracle's
lit term-clamp rule); hunting other cells meanwhile (sym done, build-2 done).
exhibits: QUESTION-r24-tL5d-3 (full spec) + DROP-r25-tL5d-sym1 (context) +
ANSWER-r24-tL5d-1-FORMAL (litf1 17% texture).
