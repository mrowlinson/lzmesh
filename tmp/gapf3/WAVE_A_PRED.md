# WAVE A predictions (committed pre-run)

Level: E05 all cells. Basis: 02-S3.9.c (encoder min useful L=9), 02-S4.2.c
(window >=16M flat), 02-S5.1.a (deterministic).

A1 head-miss x seeds (8 cells, 4 take+kill pairs, L=200 D~2248):
P-A1: all 4 takes, Δenc(take,kill) > 150B each. No head-miss.
A2 lottery (4 cells, 2 bands x take+kill, 24 planted L=32 matches):
P-A2: take-rate 24/24 near(D~2K) and 24/24 far(D~4M). Odds 1.0 exact.
A3 short-query (6 cells, L=4/6/8/9/12/16 fixed body, absolute curve):
P-A3: enc flat L=4,6,8; step down at L=9; L=12,16 below L=8 by >=3B.
A4 N>64 (2 cells, 80 identical 64B candidates take+kill):
P-A4: Δenc > 1000B (finder handles >64 candidates, takes many).
A5 dist-values (2 cells, L=64 D=8 and D=16M):
P-A5: both take; D=8 and D=16M enc within 40B of each other (flat window).

Falsifiers: any kill beating take by >2B (nondeterminism/noise); A3 step
elsewhere than 8/9; A2 far-band take-rate <20/24.
