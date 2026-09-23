# COMPRAW14 — rule-validator PREDICT-THEN-VERIFY C=8214+pre+ln + MISS bands. 19 cells TOTAL8192 E05.
Style: terse fragments. Depth max.
Rule src: sibling OURS COMPRAW13.md ONLY (C 78/78 + true-m/c + transitions + off). No other reads.
Harness: own build compraw14_enc.c/dec (dlopen /usr/lib/libcompression.dylib + dlsym, NULL scratch, no compression.h). Black-box encoder ONLY for len; decoder for round-trip sanity.
Input: TOTAL8192, PxS, island 0x41 [P:P+S), sea random.Random(400).getrandbits(8) same all cells.
Status: MEASURED. 17 S40 + 2 S80. Framing 19/19 walkOK endFF dec8192 nblk1 single-block. tok2 ln11 all. No glitch.
Verdict: FORMULA-CONFIRMED. Port chooser: MAY-approximate (exact formula NOT portable, see d).

## PREDICTED (disk-first, PREDICT14.md pre-run, 0 encoder runs)
Formula true-m: m8 P<=2054 c7; m9 2055..2307 c3; m10 2308..2568 c7; m11 2569..2822 c4; m12 2823.. c0.
pre=((c-P) mod m) 0->m. ln11. C=8214+pre+ln. T2=C-S. COMP iff T2<=8193.
Phase-0: m0=round(P/250) half-up. pp=(-P mod m0) 0->m0. Cp0=8214+pp+11. vp0 S40 COMP iff pp<=8; S80 COMP iff pp<=48 (always).
S40×17 PREDICTED all COMP:
2050 pre5 C8230 len8190 off-1 HIT | 2125 pre2 C8227 len8187 off-6 HIT | 2175 pre6 C8231 len8191 off+3 HIT | 2225 pre1 C8226 len8186 off-6 HIT | 2275 pre5 C8230 len8190 off+3 HIT | 2325 pre2 C8227 len8187 off-4 HIT | 2375 pre2 C8227 len8187 off-3 HIT | 2425 pre2 C8227 len8187 off-3 HIT | 2475 pre2 C8227 len8187 off-3 HIT | 2525 pre2 C8227 len8187 off-3 HIT | 2575 pre3 C8228 len8188 off-2 HIT | 2625 pre8 C8233 len8193 off+4 HIT edge | 2675 pre2 C8227 len8187 off-7 MISS false-RAW | 2725 pre7 C8232 len8192 off+4 HIT | 2775 pre1 C8226 len8186 off-7 HIT wrap | 2825 pre7 C8232 len8192 off+5 HIT | 2875 pre5 C8230 len8190 off0 HIT.
S80×2 PREDICTED COMP S-indep:
2250 pre3 C8228 len8148 off-6 HIT | 2500 pre7 C8232 len8152 off-3 HIT.
Overall PREDICTED: 19/19 COMP. Phase-0 18 HIT + 1 MISS (2675). C exact 19/19. off as above. No glitch.

## MEASURED (19 cells, footer tail32 black-box: tok@24 ln@26 lit@28 u16le, pre=lit-(8192-S))
| P | S | len | vb | tok/ln/lit/pre | Cmeas | Cchk=8214+pre+ln | Cexact | off_meas | hm |
|---|---|-----|----|---------------|-------|------------------|--------|----------|----|
| 2050 | 40 | 8190 | COMP | 2/11/8157/5 | 8230 | 8230 | = | -1 | HIT |
| 2125 | 40 | 8187 | COMP | 2/11/8154/2 | 8227 | 8227 | = | -6 | HIT |
| 2175 | 40 | 8191 | COMP | 2/11/8158/6 | 8231 | 8231 | = | +3 | HIT |
| 2225 | 40 | 8186 | COMP | 2/11/8153/1 | 8226 | 8226 | = | -6 | HIT |
| 2275 | 40 | 8190 | COMP | 2/11/8157/5 | 8230 | 8230 | = | +3 | HIT |
| 2325 | 40 | 8187 | COMP | 2/11/8154/2 | 8227 | 8227 | = | -4 | HIT |
| 2375 | 40 | 8187 | COMP | 2/11/8154/2 | 8227 | 8227 | = | -3 | HIT |
| 2425 | 40 | 8187 | COMP | 2/11/8154/2 | 8227 | 8227 | = | -3 | HIT |
| 2475 | 40 | 8187 | COMP | 2/11/8154/2 | 8227 | 8227 | = | -3 | HIT |
| 2525 | 40 | 8187 | COMP | 2/11/8154/2 | 8227 | 8227 | = | -3 | HIT |
| 2575 | 40 | 8188 | COMP | 2/11/8155/3 | 8228 | 8228 | = | -2 | HIT |
| 2625 | 40 | 8193 | COMP | 2/11/8160/8 | 8233 | 8233 | = | +4 | HIT |
| 2675 | 40 | 8187 | COMP | 2/11/8154/2 | 8227 | 8227 | = | -7 | MISS |
| 2725 | 40 | 8192 | COMP | 2/11/8159/7 | 8232 | 8232 | = | +4 | HIT |
| 2775 | 40 | 8186 | COMP | 2/11/8153/1 | 8226 | 8226 | = | -7 | HIT |
| 2825 | 40 | 8192 | COMP | 2/11/8159/7 | 8232 | 8232 | = | +5 | HIT |
| 2875 | 40 | 8190 | COMP | 2/11/8157/5 | 8230 | 8230 | = | 0 | HIT |
| 2250 | 80 | 8148 | COMP | 2/11/8115/3 | 8228 | 8228 | = | -6 | HIT |
| 2500 | 80 | 8152 | COMP | 2/11/8119/7 | 8232 | 8232 | = | -3 | HIT |
Framing: 19/19 tag01 raw8192 f1==f2==len-11 walk10 True (10+f2==n-1) nblk1 rawsum8192 endFF dec8192 match1. f1==f2 always (payload size?). Hdr 01 00 20 00 00 f1 f2 4e 8f 40 ... Tail12 fixed ee92ce3196a06672afc7c0ff all 19. Tail[12] u16le = P+pre-4 all 19 (2051,2123,2222,2629,2249,2503...). Tail[20..23] 0. Tail[30] 0 (dist/flags0).
S-indep: 2250 S80 pre3 == S40 pre3 (COMPRAW13). 2500 S80 pre7 == S40 pre7. 2/2 hold. No 2051-type tok3.
Re-run determinism: 17 S40 lens byte-identical to COMPRAW13 (8190,8187,8191,8186,8190,8187,8187,8187,8187,8187,8188,8193,8187,8192,8186,8192,8190). 17/17.

## Score PREDICTED vs MEASURED
Verdict vt 19/19 (all COMP). Len 19/19 exact. Cpred (Cmeas==Ct) 19/19. Cexact (Cmeas==8214+pre_meas+ln_meas, indep footer) 19/19. off 19/19. HIT/MISS 19/19 (18 HIT + 1 MISS 2675 as predicted).
MISS-band spans: 2675 MISS confirms 2675-2700 false-RAW band. 2425/2475/2525 HIT confirms 2400-2550 non-contiguous (interspersed, not span). No S40 2100/2250/2800-2850 cells requested (carried from COMPRAW13: 2100 COMP->RAW, 2250/2800/2850 as documented). S80 2250/2500 HIT (phase-0 S80 always COMP, MISS N/A).
off(P) curve: meas -1,-6,+3,-6,+3,-4,-3,-3,-3,-3,-2,+4,-7,+4,-7,+5,0 (S40 order) + S80 -6,-3. Matches pred 19/19. Per-tooth constant mod m + wrap confirmed. No drift.
Cumulative C: COMPRAW13 78/78 + here 19/19 = 97/97 tok2 COMP C exact (plus 2051 tok3 anomaly excluded).

## (d) verdict
FORMULA-CONFIRMED. C=8214+pre+ln holds 19/19 indep-footer + 19/19 len-pred. True-m + c(m) + transitions predict verdict + C + off perfectly on fresh run (17 re-run + 2 fresh S80). MISS-band model (phase-0 c0 + late m artifact, true lattice zero MISS) holds: only predicted MISS (2675) occurred.
Port chooser: MAY-approximate. Exact formula NOT portable. Reasons: c(m) known only m8..12 (+m3/m12 c0), m2/m4..m7/m13+ unmapped; m-shift ~60 unexplained (S-dep?); transitions hardcode 2055/2308/2569/2823 (brittle); glitches (2051 tok3, 2958 S-dep) flip gate unpredictably (~0.5%); wraps flip gate within 25P (e.g., 2675 COMP pre2 vs 2700 RAW pre10). Port MUST attempt COMP + keep iff comp_len<=decoded_size, whole-stream fallback, encode-actual + compare. MUST NOT hardcode C(P)/m/c/lattice. MAY-approx prefix~=m/2 avg err m/4, worst m-1, gate-flip risk |T2-8193|<=m.
Domain: TOTAL8192, S40 P2050..2875 subset + S80 P2250/2500, E05, seed400.

## Unresolved (carried + new)
1. c(m) formula beyond 8..12 (m4..m7 P875..1875, m13+ P3125+). Need P-sweep 0..8192 + fine transitions.
2. m-shift ~60 reason. S-dep? Test transitions with S80 (does T1 move? shift=S+20?).
3. m2->m3 transition below 550. Sweep 375..550 step5.
4. P2051 tok3 glitch origin. S-sweep + token dump.
5. P3750 RAW HIT anomaly (COMPRAW12_A). S80 reveal.
6. Large-P c (P3250+). Map m13..26 teeth.
7. Whole-stream fallback, E00/E09, seed-general: carried.
8. v2/ln P8000+ (ln drop?): carried.
9. NEW: footer tail[12] u16le = P+pre-4 exact 19/19. What field? Match pos? Island edge-4? Need P-sweep to confirm + S80 offset (same -4? yes 2249/2503). OPEN.
10. NEW: f1==f2==len-11 always 19/19. Field1 semantics? Duplicated size? Need multi-block to disambiguate (single-block only here). OPEN.
11. NEW: tail[0..12] fixed ee92...c0ff all 19. Footer magic? Compressed payload suffix? Need different seed/corpus to test constancy. OPEN.
12. NEW: S80 threshold pp<=48 (always COMP here). Find S80 RAW (need pre>=49? impossible m<=12, or tok3/ln16 inflation like 2051?). Predict S80 always COMP for tok2 (Cmax=8214+12+11=8237, lenmax=8157<=8193). So S80 RAW only via glitch/tok3. Test P2051 S80 (already RAW? No, 2051 S80 COMP tok3 len8158, still COMP). Need larger S? Or different TOTAL? OPEN.

## Artifacts
PREDICT14.md/csv (disk-first pre-run), compraw14_enc.c/dec + enc/dec, run14.py, RUN14.log (enc lens; dec col stale -1 due to argc bug, fixed, see DEC14.log), reveal14.py, REVEAL14.log (footer + score), MEASURED14.csv/full.csv, DEC14.log (19/19 dec8192 match1), work/ (19 .bin +19 .lz +19 dec).
Framing 19/19 OK. Det: re-run 17/17 identical lens (no fresh rep; 2051 det 3x carried).
