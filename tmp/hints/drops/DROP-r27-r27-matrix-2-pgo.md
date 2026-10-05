# DROP-r27-r27-matrix-2-pgo (PGO reprice 6 SEP/18 OV, mL5e flip-back SEP +5.4 with T3-flag, tL5d arm in-band, 0 slower x18)

lane: r27-r27-matrix | job2 exit 0 on-box 78s (07:32:36Z->07:33:54Z, gap 197s after matrix) | try-0 load1 1.23
gates: enc_base ABSENT, build-port rc0/warn0, build-pgo rc0/warn2 (log md5 2227c2df == R21-R26 byte-identical), PGO-IDENT 12/12, pgoab rc0, pin uniform, load1 1.34-1.37 flat.
EXACT: PGO values+verdicts 24/24 + uplifts 24/24 (shim + verbatim recompute + checker pair).

## headline: R26 5 SEP + mL5e = 6 SEP. uplifts: tL1e +10.2 / tL5e +4.8 / tL9e +3.8 / tL5d +9.2 / tL9d +7.7 / mL5e +5.4. 0 slower = 18th straight.
- tL5d SEP +9.2 (was +7.9; base 827.81, opt 904.16). tL9d SEP +7.7 (was +8.2; base 827.81, opt 891.27).
- mL5e SEP +5.4 FLIP-BACK (R25 SEP +5.4 -> R26 OV +5.1 -> R27 SEP +5.4; opt lo 143.51 > base hi 142.05, gap 1.46).
- rest OV: mL9e +3.8 / mL1e +4.5 (suspect-opt:run2; R26 run1) / tL1d +4.5 / mL9d +7.7 / mL5d +10.0 / mL1d +6.0. L0 PGO ~0 15th round (tL0e -1.4 / mL0e -2.8 OV). zeros encs +0.0 OV.

## mL5e tripwire adjudication (Q1 PRELIM + t3watch1 extension), review conducted first-hand
- (i) drop-1 agrees: mL5e drop-1 SEP +5.4 (opt 148.63 (145.98-149.70) vs base 141.08 (139.65-142.06)) = SIGNAL not tail -> TRIPPED -> review required; review below.
- (ii) run5 recurs as low-tail (R26 + R27 bnew run5 med 144.01 vs pack 148.1-149.2, min 126.65) BUT as drag not driver: SEP holds WITH run5 in (opt-lo 143.51 > base-hi 142.05); ex-run5 separation cleaner. run7 CLEAN this wave (148.63; R26's bigger offender gone). single-index 2x = FLAG per T3 (promotion needs drop-1 SEP-SLOWER or SEP-slower primary: neither). third recurrence (R28) = pattern.
- (iii) SEP-slower: none. base side clean all 10 runs (140.5-141.6).
- VERDICT: mL5e SEP +5.4 STANDS (pack-driven 9/10 clean, robust to rep-1 removal), disclosed with run5-recurrence flag. noise-mirror null REJECTED for this flip (drop-1 agreement); T3 watch carried.
- memo: Q1-FORMAL due with this data (QUESTION-r27-r27-matrix-1; see Q2 trigger).

## SHIP-CONFIRM tL5d PGO arm (R24 +8.2 pure-PGO): 904.16 (841.75-925.93) vs gate 896.06 (842.89-924.56): median INSIDE, rel +0.9%, gap-share +0.5pp (R27 apple 1515.15). CONFIRMED (in-band; R26 arm was 896.06 EXACT).
## drop-1: 7 SEP / 17 OV (std 6 + mL1e +4.2). tL0e drop-1 -1.3 OV (R26 SEP-slower limitation NOT reproduced; std primary clean both waves). matrix drop-1: 0 flips (23/1 both).
## plateau re-derived: mL9e opt rep-ramp 113.84 117.21 117.87 115.05 117.76 118.88 119.16, top-2 avg 119.02 (~119.0; R26 119.31, R25 119.53). base tops ~114. mechanism intact.
consumes: ANSWER-r27-r27-matrix-1-PRELIM (tripwire i-iii) + DROP-r27-mL9-t3watch1 (run5+run7 two-run method; run7 clean here) + RANKING-R26 PGO + DROP-r26-matrix-2-pgo.
