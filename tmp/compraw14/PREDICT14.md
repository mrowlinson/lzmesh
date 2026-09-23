# COMPRAW14 PREDICT — disk-first, no encoder runs yet
Style: terse fragments. Depth max.
Rule src: sibling OURS COMPRAW13.md ONLY (C 78/78 + true-m + c + transitions). No other reads.
Time: 2026-09-16 pre-run. Encoder runs: 0. Harness built: no.
Input: TOTAL8192, PxS40/S80, island 0x41 [P:P+S), sea random.Random(400).getrandbits(8) same all cells.
Formula (true-m): m8 P<=2054 c7; m9 2055..2307 c3; m10 2308..2568 c7; m11 2569..2822 c4; m12 2823.. c0.
pre=((c-P) mod m) 0->m. ln11 (P+pre>=259). C=8214+pre+ln. T2=C-S. COMP iff T2<=8193 (S40: pre<=8; S80: always COMP here).
Phase-0 (for MISS): m0=round(P/250) half-up min1. pp=(-P mod m0) 0->m0. Cp0=8214+pp+11. vp0=COMP iff Cp0-40<=8193 (pp<=8) for S40; for S80 vp0=COMP iff Cp0-80<=8193 (pp<=48, always COMP).
off_pred=pre-pp.

## S40 × 17 PREDICTED (verdict + C)
| P | m/c | pre | ln | Ct | T2=len | vt | m0/pp | Cp0 | vp0 | off | HIT/MISS vs phase-0 |
|---|---|-----|----|----|--------|----|-------|-----|-----|-----|---------------------|
| 2050 | 8/7 | 5 | 11 | 8230 | 8190 | COMP | 8/6 | 8231 | COMP | -1 | HIT |
| 2125 | 9/3 | 2 | 11 | 8227 | 8187 | COMP | 9/8 | 8233 | COMP | -6 | HIT |
| 2175 | 9/3 | 6 | 11 | 8231 | 8191 | COMP | 9/3 | 8228 | COMP | +3 | HIT |
| 2225 | 9/3 | 1 | 11 | 8226 | 8186 | COMP | 9/7 | 8232 | COMP | -6 | HIT |
| 2275 | 9/3 | 5 | 11 | 8230 | 8190 | COMP | 9/2 | 8227 | COMP | +3 | HIT |
| 2325 | 10/7 | 2 | 11 | 8227 | 8187 | COMP | 9/6 | 8231 | COMP | -4 | HIT |
| 2375 | 10/7 | 2 | 11 | 8227 | 8187 | COMP | 10/5 | 8230 | COMP | -3 | HIT |
| 2425 | 10/7 | 2 | 11 | 8227 | 8187 | COMP | 10/5 | 8230 | COMP | -3 | HIT |
| 2475 | 10/7 | 2 | 11 | 8227 | 8187 | COMP | 10/5 | 8230 | COMP | -3 | HIT |
| 2525 | 10/7 | 2 | 11 | 8227 | 8187 | COMP | 10/5 | 8230 | COMP | -3 | HIT |
| 2575 | 11/4 | 3 | 11 | 8228 | 8188 | COMP | 10/5 | 8230 | COMP | -2 | HIT |
| 2625 | 11/4 | 8 | 11 | 8233 | 8193 | COMP | 11/4 | 8229 | COMP | +4 | HIT edge T2=8193 |
| 2675 | 11/4 | 2 | 11 | 8227 | 8187 | COMP | 11/9 | 8234 | RAW | -7 | MISS false-RAW |
| 2725 | 11/4 | 7 | 11 | 8232 | 8192 | COMP | 11/3 | 8228 | COMP | +4 | HIT |
| 2775 | 11/4 | 1 | 11 | 8226 | 8186 | COMP | 11/8 | 8233 | COMP | -7 | HIT wrap-COMP |
| 2825 | 12/0 | 7 | 11 | 8232 | 8192 | COMP | 11/2 | 8227 | COMP | +5 | HIT |
| 2875 | 12/0 | 5 | 11 | 8230 | 8190 | COMP | 12/5 | 8230 | COMP | 0 | HIT |

S40 summary PREDICTED: 17/17 COMP via true-m. Phase-0: 16 COMP + 1 RAW (2675). So 16 HIT + 1 MISS. C exact: Cmeas==Ct (len+S). off curve: -1,-6,+3,-6,+3,-4,-3,-3,-3,-3,-2,+4,-7,+4,-7,+5,0.
MISS-band check: 2675 in 2675-2700 band. No 2100/2250/2400-2550/2800-2850 cells in this S40 grid (those P not requested). 2425/2475/2525 predicted HIT (interspersed, confirms non-contiguous).

## S80 × 2 PREDICTED (verdict + C)
| P | S | m/c | pre | ln | Ct | len=Ct-80 | vt | m0/pp | off | vp0 | HIT/MISS |
|---|---|-----|-----|----|----|-----------|----|-------|-----|-----|----------|
| 2250 | 80 | 9/3 | 3 | 11 | 8228 | 8148 | COMP | 9/9 | -6 | COMP (8154<=8193) | HIT |
| 2500 | 80 | 10/7 | 7 | 11 | 8232 | 8152 | COMP | 10/10 | -3 | COMP (8155<=8193) | HIT |

S80 notes: S-indep pre (same as S40 2250 pre3, 2500 pre7). tok2 ln11 dist0 flags0. No 2051-type glitch predicted. len 8148/8152.
Phase-0 S80 always COMP (pp<=48). So MISS-band N/A for S80 (no RAW predicted).

## Overall PREDICTED
19/19 COMP. True-m verdict 19/19 COMP. Phase-0 HIT 18/19 (only 2675 MISS). C exact 19/19 (Cmeas=len+S==Ct). off as above.
Framing: 19/19 walkOK endFF dec8192 nblk1 single-block.
Glitch risk: ~0.5% (2051/2958 precedent). Predict none here, but flag any tok3/ln16 as glitch, not formula fail.
Port chooser pre-commit: if 19/19 C exact + verdict 19/19 → FORMULA-CONFIRMED, still MAY-approximate for port (c(m) unmapped beyond 8..12, shift reason OPEN, glitches flip gate). Exact formula NOT portable (hardcodes c + transitions).
