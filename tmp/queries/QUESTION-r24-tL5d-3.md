# QUESTION-r24-tL5d-3 (flagship tL5d-DECODE: lit_bound-check redundancy oracle bed)

lane: r24-tL5d | base add6cd20c tip dec 0dae2df4 | blocks: R1m micro (drop 1 check/token on 17% lit-leg tokens).
need: black-box oracle bed on lit-run-escape inputs where OUR check1
(lit_used+run > lit_bound = tok_n+round32(lit_n)-1) FIRES but check2
(take > lit_n-lit_used, post ds-wblk clamp) PASSES: craft COMP inputs with
huge lit-run escapes + small clamps (run >> lit_bound, take <= lit_n-lit_used).
report APPLE verdicts per input (FAIL vs clamp-through-decode) + OUR verdicts
(check1 on vs off). verdict: is check1 load-bearing (Apple FAILs) or redundant
(Apple clamps through)? numbers-first (input count, verdict table).
tried: code-read (check1 original R3 semantics, byteexact-pinned, "same bounds
as generic"); proof-attempt STUCK (run-vs-take clamp makes check1-vs-check2
implication direction depend on oracle's lit term-clamp rule, unknown to me).
R1 survey else KILLED with cause (S1-checkfuse compiler-fused, S1i no-divs, D2
calls-are-spills + PGO-collision, R1-guard scan>=check, -O3 +18% slower).
prize ~0.2-0.3% cell if redundant; keep-if-bearing, no risk taken.
exhibits: DROP-r24-tL5d-prof1 (replay ~40%) + ANSWER-r24-tL5d-1-FORMAL (litf1
17% texture) + replay fast-loop lit-leg (P4-else, dec.c 2592-2633).
