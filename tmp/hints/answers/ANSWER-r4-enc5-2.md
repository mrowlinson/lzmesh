# ANSWER-r4-enc5-2 (L5 secondary sites: J4/K2/want-front — all small/dead)

Q: tmp/queries/QUESTION-r4-enc5-2.md. lane r4-enc5. base @88cda9ac1.
BED: R4MEMO census, enc E05, text-256k + mixed-128k (Q's "256k" = 128k
actual). census-on bytes IDENT. L1 cells bedded as extra control.

## (a) J4-backext (cap-7 leg)

| cell | evals | raw==0 | rawsum | hit | hit% | cap7 | caplit | iters | mean it/eval |
| text | 336 | 331 (98.5%) | 10 | 5 | 1.49% | 0 | 3 | 346 | 1.03 |
| mixed | 490 | 476 (97.1%) | 25 | 14 | 2.86% | 0 | 7 | 515 | 1.05 |

cap-7 leg NEVER fires (0/826). backext mismatches on ~1st byte ~always.
C4 (word-compare backext) prize ≈ 0: 826 evals x ~1 iter/encode.

## (b) K2 drain

text: drains 65362, depthsum 32537, mean depth 0.498, n0 32972
(50.46% no-op), max 3.
by site: peek 32382 (n0 333, 1.0%), skip 574 (n0 233, 40.6%),
take 32390 (n0 32390, 100%!), j3 15/15, end 1/1.
mixed: drains 27970, mean depth 0.213, n0 22048 (78.83% no-op), max 3.
by site: peek 5712 (n0 8.3%), skip 16329 (n0 15795, 96.7%),
take 5922 (n0 5770, 97.4%), j3 6/6, end 1/1.
non-empty drains flush ~1 entry (text 32537/32390 = 1.005).
K2-inline prize = no-op call overhead only: 32972 text / 22048 mixed
empty drains per encode. take-site drains ~100% empty both cells.

## (c) want-front (per-encode probes, p11_arm)

ALL 11 probes fire exactly 1x/encode, 0 hits, on ALL of text/mixed x
L5/L1 (4 cells): u12 u15 u18 u19 u21 u23 u27 u29 u30 u32 u33 = 1/0
everywhere. want-front legs never take matrix traffic. pre-filters:
no signal. (u38 not asked, not hooked.)

## (d) decline byte-touch (text-256k E05)

u19_gate: 2 calls, 2 iters total (~1B/call, immediate exit).
u12_period: 5 calls, 35 iters (7B/call).
u18_period: 3 calls, 180 text / 168 mixed iters (~60/56B per call).
no full passes. decline cost ~0.

## verdict

C4 dead (prize ~0). K2-inline small (call overhead of 33k/22k empty
drains). want-front dead (1/0 all probes, 4/4 cells).
fallbacks ranked: K2-inline > C4 > want-front, all weak.
suggest scoping C3-variants instead.

raw: tmp/r4memo/enc5.beds.log (lanes/r4-memo).
