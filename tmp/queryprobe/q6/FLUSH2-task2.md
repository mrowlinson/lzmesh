# Q6 FLUSH2 — task2 (a) R-081 other selectors DONE

1049 decodes (this run), 0 crash/nondet. All emissions RT-OK.

## (a) per-u table at e01/e05/e09 — ANSWERED (NO, not same as e00)

Uniform-cycle-u texture (Q4a-identical, e00 parity CONFIRMED: u8 n65
RAW71 / n66 HUF67 m004a litc66 bo11 fo56).

e01 == e05 == e09 BYTE-IDENTICAL on all 24 cells (edges + shapes +
trails). L1==L5==L9 on periodic (S5.7.b holds here).

| u | last RAW n/B | first COMP n/B | first-COMP shape |
| 1 | 21/27 | 22/23 | m0049 tc1 lc1 lic1 dc0 bo12 fo12 (REPEAT) |
| 2 | 22/28 | 23/24 | m0208 tc1 lc0 lic2 dc1 bo13 fo13 |
| 4 | 25/31 | 26/27 | m0248 tc1 lc1 lic4 dc1 bo16 fo16 |
| 6 | 27/33 | 28/29 | m0248 ... lic6 bo18 fo18 |
| 8 | 29/35 | 30/31 | m0248 ... lic8 bo20 fo20 |
| 11 | 37/43 | 38/39 | m0248 ... lic11 bo23 fo28 |
| 14 | 40/46 | 41/42 | m0248 ... lic14 bo26 fo31 |
| 26 | 52/58 | 53/54 | m0248 ... lic26 bo38 fo43 |

Single-match parse (tc=1 dc=1 litc=u), lit-RAW (m1=0) throughout.
RAW->COMP edges SHARP (bisected 1-step).

first-HUF: NONE ≤4000 in ANY of 24 cells (coarse 8..608 + 800/1200/
2000/4000 extension, all COMP non-HUF). Periodic never reaches HUF
under L1/L5/L9 — match parse pins litc==u, counts frozen as n grows.
Extends Q4b-C3 (n60/100) to n≤4000, u≤26, 3 sels.

R-081 edge data: lit-RAW holds at litc=14 AND litc=26 in this family
(u14/u26 firstCOMP m1=0) — same litc=14 is HUF in Q4b-D2 family.
Texture-dependence of lit gating CONFIRMED again (counts alone never
gate lit-HUF; parse-family keys).

Rule: at e01/e05/e09 the per-u periodic table is RAW->COMP(non-HUF)
only; R-081 HUF edges there must be probed on match-defeating
textures (random/text) — see (b)/(c)/(e).

## Spend: smoke 13 + q6a 1049 = 1062. Remaining ~4938.
