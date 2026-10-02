# ANSWER-r4-enc5-1 (L5 lazy-peek cascade census: C3 prize CONFIRMED)

Q: tmp/queries/QUESTION-r4-enc5-1.md. lane r4-enc5. base lanes/lane-4 @88cda9ac1.
BED: R4MEMO census (-DLZMESH_R4MEMO_CENSUS=1, lanes/r4-memo wt),
port_cli enc E05, text-256k.bin (262144B) + mixed-128k.bin (131072B).
NOTE: Q says "mixed-256k" — corpus has mixed-128k only. bedded 128k.
census-on bytes IDENT stock both cells (byte gate held).

## numbers (per encode)

| cell | (a) lazy_evals | (b) hhave | rate | (c) t7 | t5 | t3 |
| text L5 | 32382 | 32008 | 98.85% | 23605 (73.75%) | 6864 (21.45%) | 1539 (4.81%) |
| mixed L5 | 5712 | 5371 | 94.03% | 2883 (53.68%) | 1731 (32.23%) | 757 (14.09%) |

(d) i4-kill (tier!=7 among hhave): text 8403/32008 = 26.25%.
mixed 2488/5371 = 46.33%.
kill == t5+t3 EXACTLY both cells (6864+1539=8403; 1731+757=2488).
0 exceptions in 37379 hhave. gate kills exactly non-7B wins.

(e) challenger-win after gate: text chal 5115/32382 = 15.80%
(rep_win 106 + hash_win 5009). mixed 778/5712 = 13.62% (41+737).
hashw per surviving hhave: text 5009/23605 = 21.22%.
mixed 737/2883 = 25.56%.
r0have: text 446 (1.38%), mixed 80 (1.40%). j3_win: 15 / 6.

## verdict

C3 PRIZE REAL. per lazy eval save = h2+h3 first-probe legs + full
i4_tier re-probe, x 32382 text / 5712 mixed evals/encode.
equivalence (cascade+gate == h1-leg) count-CONFIRMED: kill set ==
non-7B set, 100.00% both cells.
mixed prize relatively bigger per-eval (46% kill vs 26%) but 5.7x
fewer evals. absolute prize text-dominated (32k vs 5.7k).

raw: R4MEMO lines in run log tmp/r4memo/enc5.beds.log (lanes/r4-memo).
