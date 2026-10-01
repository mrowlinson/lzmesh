# ANSWER-r2decode-1: B1 census CLOSED (mean bits/sym + lenhist + lanes, 6 cells)

VERDICT: B1 numbers bedded first-hand, oracle-transferred on the 3 DIV
cells (port census == oracle census to <=3 syms / <=8 bits). Refill-rate
inputs: mean main len 4.70-5.02 (text) / 6.17-6.88 (mixed); meta
1.78-2.02. u32-peek scope = unchecked share: 99.9% (L1/L5/L9), 42-54%
(L0 only). Lane skew ~0 (max-min <= 14/lane/decode).

BED: counter-instrumented COPY of dec.c (mkdec.py, 35 anchored edits,
0 warn) + census-dec CLI. Box local, ZERO timing. Gates: 12/12 census
out == corpus bytes; local oracle repro == matrix (text 4 IDENT, mixed
L1/L5/L9 DIV same sizes); cross-decode 3/3 (port decodes oracle bytes
to corpus bytes — first cross bed). Beds tmp/r2memo/{mkdec.py,
census-dec.c,census-port.tsv,census-orc.tsv,bytes/,out/} on
lanes/r2-memo (dec_census.c regenerable, not committed).

## 1. Main table (maxlen 10): syms/lane + len histogram + mean

lanes = per-lane main syms (8 lanes, round-robin). lenhist = counts at
len 1..10. mean = bits/sym.

text-L1: syms 79184, lanes 9908/9905/9901/9899/9896/9893/9891/9891,
  lenhist 342,20423,7330,6797,5713,21806,12514,3435,824,0, mean 4.701
text-L5: syms 70543, lanes 8823/8821/8821/8820/8818/8816/8813/8811,
  lenhist 18,7917,10307,8373,7806,23024,9008,3183,907,0, mean 5.020
text-L9: syms 69889, lanes 8745/8741/8739/8736/8734/8733/8731/8730,
  lenhist 21,7924,10572,7585,8147,22807,8669,3124,1040,0, mean 5.016
mixed-L1: syms 32400, lanes 4054/4054/4053/4052/4048/4047/4046/4046,
  lenhist 0,1994,1310,1255,2289,6693,3181,9602,6040,36, mean 6.739
mixed-L5: syms 18514, lanes 2318/2318/2317/2314/2313/2312/2311/2311,
  lenhist 0,522,2542,1171,1181,4214,2454,5284,1146,0, mean 6.174
mixed-L9: syms 29573, lanes 3702/3699/3699/3698/3694/3694/3694/3693,
  lenhist 0,330,2538,991,1447,4422,3489,14322,2034,0, mean 6.875
(L0 for HINT-R2-DEC: text 262144 syms mean 4.208; mixed 131072 syms
mean 5.341, len10 tail 27306. Full rows in census-port.tsv.)

SHAPE: text len mass at 2/6 (bimodal: 20k@2 + 22k@6); mixed len mass
at 6/8 (L9: 14.3k@8 = 48%). No len-1 on mixed (0 all three); text-L1
len-1 = 342 only. Skew-short claim: HALF-TRUE — mass is mid (5-8),
not short; unroll-friendly anyway (volume, not skew).

## 2. Meta table (maxlen 5): syms/lane + len histogram + mean

text-L1: 1392 syms, lanes 174x8, lenhist 675,309,208,157,43, mean 1.983
text-L5: 1376 syms, lanes 172x8, lenhist 464,633,132,88,59, mean 2.015
text-L9: 1368 syms, lanes 171x8, lenhist 457,632,129,89,61, mean 2.024
mixed-L1: 1888 syms, lanes 236x8, lenhist 868,741,67,158,54, mean 1.829
mixed-L5: 1504 syms, lanes 188x8, lenhist 609,655,128,71,41, mean 1.856
mixed-L9: 1752 syms, lanes 219x8, lenhist 824,667,134,82,45, mean 1.777
Meta = 2-10% of sym volume; lanes EXACT-uniform (used=8*popcount).

## 3. Bet sizing (counts only; lane prices)

(a) word-buffer refill (64b hold, mean m): syms/refill ~= 64/m =
text-L1 13.6 / L5 12.7 / L9 12.7; mixed-L1 9.5 / L5 10.4 / L9 9.3;
meta 32-36. Refill-branch cost ~= 1 branch / N syms (7-11% of syms
on main). Killed-guard math: unchecked path today = 1 len-branch +
call/round amortized; refill adds ~1 branch per 9-14 syms while
deleting 2 loads + shift/or/mask per sym.
(b) u32-peek win (3 loads -> 1): applies to unchecked syms =
99.86-99.93% on all 6 L1/L5/L9 cells (checked tails 23-56 syms).
L0 differs: 42.2% text / 53.6% mixed unchecked (fat single-stream
substreams, 5.4k syms/lane vs ~2.2k budget) — peek/hoist wins on L0
cover HALF the syms only. L0 guard-coverage gap filed in HINT-R2-DEC.

## 4. Oracle transfer (mixed DIV cells, oracle bytes via local probe)

L1: subcount 32400==32400, bits 218338 vs 218344 (d6).
L5: subcount 18511 vs 18514 (d3), bits 114299 vs 114307 (d8).
L9: subcount 29575 vs 29573 (d2), bits 203327 vs 203310 (d17).
Lane splits identical to <=2. Census transfers: bed on port bytes.

NEEDS: N1 lane holds FULL+FAIL-parity gate on any reader variant
(B4 non-negotiable). N2 Air medians adjudicate (no timing here).
Staged on ASK: per-substream (si,count,used,npre) table for
guard-hoist margin audit; L0 budget drill (why 5.4k/lane vs 2.2k).
