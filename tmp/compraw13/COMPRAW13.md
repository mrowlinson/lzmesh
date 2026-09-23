# COMPRAW13 — miss-autopsy lattice 7/13. offs + MISS region + EXCEEDS600. 85 cells S40 TOTAL8192 E05.
Style: terse fragments. Depth max. Checkpoint every 3.
Rule src: sibling OURS COMPRAW11.md + COMPRAW12_A.md ONLY (lattice + C formula). No other reads.
Harness: own build compraw13_enc.c (dlopen /usr/lib/libcompression.dylib + dlsym encode only, NULL scratch, no compression.h). Black-box encoder ONLY.
Input: TOTAL8192, PxS40, island 0x41 [P:P+40), sea random.Random(400).getrandbits(8) FRESH per cell (same sea all cells).
Status: MEASURED. 85 S40 + 5 S80 reveals + 2 S40 det-rep. Framing 90/90 walkOK endFF dec8192 nblk1. Single-block all. C=8214+pre+ln holds 78/78 tok2 COMP. tok3 anomaly 1 cell.
Pred base: m=round(P/250) min1 half-up, pp=(-P mod m) 0->m, ln_pred11, Cp=8214+pp+11, T2p=Cp-40, vp=COMP iff T2p<=8193 (pp<=8). off=pre_meas-pp. Cmeas=len+40 COMP else N/A. pre=lit-8152, ln=length_count from footer. EXCEEDS=pre>m.

## (a) off-correlate P2000..3000 step50 (21 cells)
| P | m | pp | Cp/T2p/vp | len/vb | Cmeas | pre/ln | off | verdict |
|---|---|----|-----------|--------|-------|--------|-----|---------|
|2000|8|8|8233/8193/COMP|8192/COMP|8232|7/11|-1|HIT|
|2050|8|6|8231/8191/COMP|8190/COMP|8230|5/11|-1|HIT|
|2100|8|4|8229/8189/COMP|8198/RAW|N/A|N/A|N/A|MISS|
|2150|9|1|8226/8186/COMP|8189/COMP|8229|4/11|+3|HIT|
|2200|9|5|8230/8190/COMP|8193/COMP|8233|8/11|+3|HIT|
|2250|9|9|8234/8194/RAW|8188/COMP|8228|3/11|-6|MISS|
|2300|9|4|8229/8189/COMP|8192/COMP|8232|7/11|+3|HIT|
|2350|9|8|8233/8193/COMP|8192/COMP|8232|7/11|-1|HIT|
|2400|10|10|8235/8195/RAW|8192/COMP|8232|7/11|-3|MISS|
|2450|10|10|8235/8195/RAW|8192/COMP|8232|7/11|-3|MISS|
|2500|10|10|8235/8195/RAW|8192/COMP|8232|7/11|-3|MISS|
|2550|10|10|8235/8195/RAW|8192/COMP|8232|7/11|-3|MISS|
|2600|10|10|8235/8195/RAW|8198/RAW|N/A|N/A|N/A|HIT|
|2650|11|1|8226/8186/COMP|8190/COMP|8230|5/11|+4|HIT|
|2700|11|6|8231/8191/COMP|8198/RAW|N/A|N/A|N/A|MISS|
|2750|11|11|8236/8196/RAW|8189/COMP|8229|4/11|-7|MISS|
|2800|11|5|8230/8190/COMP|8198/RAW|N/A|N/A|N/A|MISS|
|2850|11|10|8235/8195/RAW|8191/COMP|8231|6/11|-4|MISS|
|2900|12|4|8229/8189/COMP|8189/COMP|8229|4/11|0|HIT|
|2950|12|2|8227/8187/COMP|8187/COMP|8227|2/11|0|HIT|
|3000|12|12|8237/8197/RAW|8198/RAW|N/A|N/A|N/A|HIT|
Score (a): HIT 12/21 (8 COMP-HIT + 2 RAW-HIT 2600/3000 + 2 edge? actually 12: 2000,2050,2150,2200,2300,2350,2650,2900,2950 + RAW-HIT 2600,3000 =11? recount: HIT=2000,2050,2150,2200,2300,2350,2650,2900,2950,2600,3000=11. MISS=10: 2100,2250,2400,2450,2500,2550,2700,2750,2800,2850. So 11/21 HIT, 10/21 MISS.
off(P): -1,-1,RAW,+3,+3,-6,+3,-1,-3,-3,-3,-3,RAW,+4,RAW,-7,RAW,-4,0,0,RAW. NOT smooth drift. NOT step. NOT noise. Per-tooth constant mod m + wrap. See true-m analysis.
off vs ln: ln11 flat 16/16 COMP. Zero correlation. C exact 16/16 (Cmeas==8214+pre+11).
off vs pre: off=c or c-m per tooth (wrap). m9 c+3: off+3 pp<=6 else -6 pp>=7. m10 c-3: off-3 (pp5/10 no wrap in step50 sample). m11 c+4: off+4 pp<=7 else -7 pp>=8. m8 c-1: off-1. m12 c0: off0. So off correlates with pp (predicted pre), not meas pre magnitude. Large |off| (-6,-7) = wrap (pp+c>m). Small off (+3,+4,-1,-3,0) = no wrap.

## (b) MISS-region P2100..2900 step25 (33 cells)
Full order (17 step50 reused + 16 extras *):
2100 MISS COMP->RAW N/A | 2125* HIT COMP/COMP C8227 pre2 off-6 | 2150 HIT C8229 pre4 off+3 | 2175* HIT C8231 pre6 off+3 | 2200 HIT C8233 pre8 off+3 | 2225* HIT C8226 pre1 off-6 | 2250 MISS RAW->COMP C8228 pre3 off-6 | 2275* HIT C8230 pre5 off+3 | 2300 HIT C8232 pre7 off+3 | 2325* HIT C8227 pre2 off-4 (round) | 2350 HIT C8232 pre7 off-1 (round) | 2375* HIT C8227 pre2 off-3 | 2400 MISS RAW->COMP C8232 pre7 off-3 | 2425* HIT C8227 pre2 off-3 | 2450 MISS C8232 pre7 off-3 | 2475* HIT C8227 pre2 off-3 | 2500 MISS C8232 pre7 off-3 | 2525* HIT C8227 pre2 off-3 | 2550 MISS C8232 pre7 off-3 | 2575* HIT C8228 pre3 off-2 (round) | 2600 HIT RAW/RAW N/A | 2625* HIT C8233 pre8 off+4 | 2650 HIT C8230 pre5 off+4 | 2675* MISS RAW->COMP C8227 pre2 off-7 | 2700 MISS COMP->RAW N/A | 2725* HIT C8232 pre7 off+4 | 2750 MISS RAW->COMP C8229 pre4 off-7 | 2775* HIT C8226 pre1 off-7 (HIT despite -7, both COMP) | 2800 MISS COMP->RAW N/A | 2825* HIT C8232 pre7 off+5 (round) | 2850 MISS RAW->COMP C8231 pre6 off-4 (round) | 2875* HIT C8230 pre5 off0 | 2900 HIT C8229 pre4 off0.
Extras detail (* 16):
2125 m9 pp8 C8227 pre2 off-6 HIT | 2175 m9 pp3 C8231 pre6 off+3 HIT | 2225 m9 pp7 C8226 pre1 off-6 HIT | 2275 m9 pp2 C8230 pre5 off+3 HIT | 2325 m9 pp6 C8227 pre2 off-4 HIT | 2375 m10 pp5 C8227 pre2 off-3 HIT | 2425 m10 pp5 C8227 pre2 off-3 HIT | 2475 m10 pp5 C8227 pre2 off-3 HIT | 2525 m10 pp5 C8227 pre2 off-3 HIT | 2575 m10 pp5 C8228 pre3 off-2 HIT | 2625 m11 pp4 C8233 pre8 off+4 HIT | 2675 m11 pp9 C8227 pre2 off-7 MISS | 2725 m11 pp3 C8232 pre7 off+4 HIT | 2775 m11 pp8 C8226 pre1 off-7 HIT | 2825 m11 pp2 C8232 pre7 off+5 HIT | 2875 m12 pp5 C8230 pre5 off0 HIT.
MISS 11/33: 2100(COMP->RAW),2250(RAW->COMP),2400,2450,2500,2550(RAW->COMP),2675(RAW->COMP),2700(COMP->RAW),2750(RAW->COMP),2800(COMP->RAW),2850(RAW->COMP). NOT contiguous span. Interspersed HIT. NO single MISS interval. Pattern: MISS when pp vs pre_meas straddle 8/9 thresh (COMP<=8 RAW>=9) due to c-shift + wrap. False-RAW (pp>=9 -> pre<=8): 2250,2400,2450,2500,2550,2675,2750,2850. False-COMP (pp<=8 -> pre>=9): 2100,2700,2800. Both directions. So "2250+ MISS region" = artifact of phase-0 (c0) + late m. True lattice: zero MISS (except 2051 glitch).

## (c) EXCEEDS600 P550..650 step10 (11 cells)
| P | m_rnd | pp | len/vb | Cmeas | pre | off | verdict | exc |
|---|---|----|--------|-------|-----|-----|---------|-----|
|550|2|2|8187/COMP|8227|2|0|HIT||
|560|2|2|8186/COMP|8226|1|-1|HIT||
|570|2|2|8188/COMP|8228|3|+1|HIT|EXCEEDS|
|580|2|2|8187/COMP|8227|2|0|HIT||
|590|2|2|8186/COMP|8226|1|-1|HIT||
|600|2|2|8188/COMP|8228|3|+1|HIT|EXCEEDS|
|610|2|2|8187/COMP|8227|2|0|HIT||
|620|2|2|8186/COMP|8226|1|-1|HIT||
|630|3|3|8188/COMP|8228|3|0|HIT||
|640|3|2|8187/COMP|8227|2|0|HIT||
|650|3|1|8186/COMP|8226|1|0|HIT||
All COMP, ln11, tok2, C exact. EXCEEDS 2/11: 570,600 pre3>m2. Mechanism: true m=3 not 2. Meas pre sequence 2,1,3,2,1,3,2,1 (step10 -1 mod3, since -10 mod3=+2? actually +2? 2->1 -1, 1->3 -1 mod3, 3->2 -1. Yes -1/P with m3). Round m2 gives pp2 constant (all P even), so off cycles 0,-1,+1. True m3 c0 gives off0 all 11 (550: 550%3=1 pp2 meas2; 560%3=2 pp1 meas1; 570%3=0 pp3 meas3; etc. Perfect). So EXCEEDS = wrong-m artifact. Span in window: 570,600 (pre=3 when P mod3==0 and round-m2 i.e. P<625). Every 30 (3 steps). True transition m2->m3 below 550 (round predicts 625, true <=550, early >=75, consistent with ~60 early). Need sweep 375..550 to pin (OPEN).

## True-m + per-tooth c (33+ fine 37 cells)
Measured pre follows -1/P with m_true, L=P+pre lattice L=k*m+c.
m8: P<=2054, c7 (-1). 2000 pp8->7, 2050 pp6->5, 2052 pp4->3, 2053 pp3->2, 2054 pp2->1. All off-1 (no wrap except pp1->8 wrap would be +7, not observed in sample except 2055 transition).
m9: P2055..2307, c3 (+3). 2125 pp8->2, 2150 pp1->4, 2175 pp3->6, 2200 pp5->8, 2225 pp7->1, 2250 pp9->3, 2275 pp2->5, 2300 pp4->7, 2305 pp8->2, 2306 pp7->1, 2307 pp6->9RAW. All +3 mod9 (off+3 no-wrap pp<=6, off-6 wrap pp>=7). 2100 (round-m8) true-m9 pp6->9RAW fits (explains 2100 MISS). 2056 pp5->8, 2057 pp4->7, 2058 pp3->6, 2059 pp2->5, 2060 pp1->4, 2070 pp9->3, 2080 pp8->2, 2090 pp7->1 all fit.
m10: P2308..2568, c7 (-3). 2310 pp10->7, 2315 pp5->2, 2320 pp10->7, 2325 pp5->2, 2350 pp10->7, 2375 pp5->2, 2400 pp10->7, 2425 pp5->2, 2450 pp10->7, 2475 pp5->2, 2500 pp10->7, 2525 pp5->2, 2550 pp10->7, 2555 pp5->2, 2560 pp10->7, 2565 pp5->2, 2566 pp4->1, 2567 pp3->10RAW, 2568 pp2->9RAW. All -3 mod10 (off-3 no-wrap, wrap +7 would be pp1..3->8..10? Actually 2567 pp3->10RAW off+7? 10-3=+7, but round-off -? Wait round pp3? 2567 round-m10 pp3, measRAW (pre10 inferred). Off+7 (10-3). But we reported MISS offNone (RAW). With true-m, pre10, off+7 wrap. Similarly 2568 pp2->9 off+7 wrap. So wrap observed as RAW (pre9/10). Good.)
m11: P2569..2822, c4 (+4). 2569 pp5->9RAW, 2570 pp4->8, 2575 pp10->3, 2600 pp7->11RAW, 2625 pp4->8, 2650 pp1->5, 2675 pp9->2, 2700 pp6->10RAW, 2725 pp3->7, 2750 pp11->4, 2775 pp8->1, 2800 pp5->9RAW, 2805 pp11->4, 2810 pp6->10RAW, 2815 pp1->5, 2820 pp7->11RAW, 2821 pp6->10RAW, 2822 pp5->9RAW. All +4 mod11 (off+4 no-wrap pp<=7, off-7 wrap pp>=8, RAW when pre>=9).
m12: P2823.., c0. 2823 pp9->9RAW, 2824 pp8->8, 2825 pp7->7, 2850 pp6->6, 2875 pp5->5, 2900 pp4->4, 2950 pp2->2, 3000 pp12->12RAW. All off0.
Transitions exact (step1): T1 2054->2055 (last m8, first m9). T2 2307->2308. T3 2568->2569. T4 2822->2823. Round predicts 2125,2375,2625,2875. Early by 70,67,56,52 (avg61). So m=round((P+60)/250) approx (trans 2065,2315,2565,2815, err -10,-7,+4,+8). Exact formula OPEN (why 60?).
Widths: m9 253 (2055..2307), m10 261 (2308..2568), m11 254 (2569..2822). Avg256 ~250. Consistent.
C: 78/78 tok2 COMP Cmeas==8214+pre+ln. No v2-correction needed for C. Ln11 flat. Tok2 dist0 flags0.

## Anomaly P2051 (single-P glitch, det-stable 3x)
S40: len8198 RAW 3x same sha22948... Expected m8 pp5->4 COMP (C8229 T2189). Got RAW. Neighbors 2050 COMP pre5, 2052 COMP pre3, 2053 pre2, 2054 pre1 all m8 c-1 fit. So isolated spike.
S80: len8158 COMP tok3 ln16 lit8113 dist1 flags0x200 pre1 C8238 Cchk8231 (mismatch +7). Neighbors S80 tok2 ln11: 2050 pre5, 2052 pre3, 2054 pre1, 2055 pre9 all normal. So 2051 parse differs (extra token + new distance). S40 RAW consistent with same C8238 (T2_40=8198 RAW). So parser chose tok3 at 2051 only. Why? OPEN. Similar to COMPRAW11 P2958 S-dep glitch (S40 5 vs S80 6 det-stable) but larger (tok2->tok3, pre shift -3, C +9?). Second glitch in 400+ cells (2958 + 2051). Rate ~0.5%. Port MUST NOT hardcode (glitches flip gate).
Det: 3x S40 same sha. S-indep fails at 2051 only (30/31 in COMPRAW11, here 4/5 neighbors S-indep, 2051 fails).

## (d) verdict
Lattice HOLDS. CHAOS REFUTED (78/78 C exact, -1/P within tooth, +2/+5/+8 per 25 = -25 mod m, off constant mod m, transitions exact to 1P, 2051 only glitch).
Phase-0 (L=k*m, c0) REFUTED except m3/m12 (c0). True L=k*m+c(m): c8=7(-1), c9=3, c10=7(-3), c11=4, c12=0, c3=0. No global c. c(m) formula OPEN.
m=round(P/250) REFUTED (late 52..70). True m=round((P+~60)/250) approx, exact starts 2055,2308,2569,2823. Why 60 OPEN (S+20? hdr+foot+END=20? 40+20=60? speculation, need P-sweep 0..8192 + S-sweep to test S-dep of shift).
So: lattice+v2-correction? NO (C needs no correction, ln flat, no v2 effect except 2051 tok3). POS-SUBRULE? YES if subrule = per-tooth c(m) + early m-transition. State it: m_true(P)=9 for 2055..2307, 10 for 2308..2568, 11 for 2569..2822, 12 for 2823..(12 tooth end ~? 3075? need probe), 8 for ..2054, 3 for 550..(m3 end? need probe). Pre=((-P+c(m)) mod m) 0->m? Actually L smallest >P with L mod m=c(m), pre=L-P. C=8214+pre+ln, ln11 (P+pre>=259 else 7), T2=C-40, COMP iff T2<=8193.
But MUST NOT hardcode for port (glitches + c(m) unknown beyond 8..12 + shift reason unknown + m2/m4..m7 unmapped). Port chooser guidance (MUST): per-block attempt COMP, keep COMP iff comp_len<=decoded_size (single-block equiv T2<=TOTAL+1), else RAW. Whole-stream fallback per S5.3s4 if sum>input. MUST encode actual + compare. MUST NOT hardcode C(P), m, c, lattice points (wraps flip gate: e.g., 2307 COMP vs 2308 COMP? actually both COMP? Better e.g.s: 2050 COMP vs 2051 RAW, 2054 COMP vs 2055 RAW, 2306 COMP vs 2307 RAW, 2566 COMP vs 2567 RAW, 2822 RAW vs 2823 RAW? Hmm both RAW? Use: 2675 COMP vs 2700 RAW? Actually 2675 COMP pre2, 2700 RAW pre10. Yes gate flips within 25. Also 2550 COMP? No 2550 COMP pre7? Actually 2550 COMP, 2567 RAW. Flips.)
MAY-approximate (from COMPRAW11, still valid): prefix~=m/2 avg err m/4≈2..3B (m8..12), worst 5..6B? Actually m8..12 worst err 7..11? With c unknown, worst err m-1? Never byte-identity. Gate-flip risk when |T2-8193|<=m.
Domain: TOTAL8192, S40, P2000..3000 + 550..650, E05, seed400 (seed401 not re-probed, carried).

## Unresolved
1. c(m) formula: 7,3,7,4,0 for m8..12, 0 for m3/m12/m1? What gives c? Need m4..m7 (P875..1875) + m13.. (P3125..) sweeps to map c(m). P-sweep 0..8192 step250 + fine around transitions.
2. m-shift why ~60? S-dep? Need S-sweep 40..80 at transitions (does T shift with S? If shift=S+20, then S80 shift80? Test T1 with S80: does m8->m9 move to ~?).
3. m2->m3 true transition below 550 (round 625). Sweep 375..550 step5 to pin + confirm true m2 exists? Or m1->m3 directly?
4. P2051 tok3 glitch origin: why extra match at single P? Need dump tokens/distances/lengths (which match? distance value? sea self-match? island edge?). S-sweep 40..80 step5 at 2051 + neighbors 2050/2052 to map extent (single-P?).
5. P3750 RAW HIT (COMPRAW12_A) vs c-small expectation (should be COMP MISS like other large-P). Need S80 reveal P3750 to get pre (is pre>=9 large-c? Or tok3 like 2051?).
6. Large-P c: P3250 pre3, P4500 pre7, P5500 pre4, P6500 pre7 (COMPRAW12_A). Do these fit per-tooth c? Need m13..26 teeth mapping (P3125..6625) to confirm lattice holds beyond 3000.
7. Whole-stream fallback, E00/E09, seed-general: carried, not re-probed.
8. v2/ln: ln11 flat here, ln7 only P+pre<259. No v2-correction needed for C in this domain. Confirm P8000+ (v2<255 ln drops? per COMPRAW11 #1).

## Artifacts
compraw13_enc.c/enc, run13.py, reveal13.py, MEASURED13.csv (85 rows), RUN13.log (85 lines), REVEAL13.log (S80 5 + det 3x), work/ (92 .bin +92 .lz: 85 S40 +5 S80 +2 S40rep).
Framing 90/90 OK (85 S40 +5 S80). Det 3/3 P2051 S40. S-indep 4/5 (2051 fails).
