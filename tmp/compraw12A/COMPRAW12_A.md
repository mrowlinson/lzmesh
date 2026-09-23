# COMPRAW12_A — lattice P-grid probe, 13 cells S40 TOTAL8192 E05. Predictions-first.
Style: terse fragments. Depth max. Checkpoint every 3 cells.
Rule src: sibling OURS COMPRAW11.md ONLY (lattice rule + recipe). No other reads.
Harness: own build compraw12a_enc.c (dlopen /usr/lib/libcompression.dylib + dlsym encode only, NULL scratch, no compression.h). Black-box encoder ONLY.
Input: TOTAL8192, P×S40, island 0x41 [P:P+40), sea random.Random(400).getrandbits(8) FRESH per cell (same sea all cells).
Status: PREDICTIONS COMMITTED. Measured pending. Disk-first: this section written before any encode.

## Lattice rule (from COMPRAW11.md)
- m=round(P/250): 250->1,750->3,3000->12,3500->14,4000->16. Spacing grows with P.
- prefix(P+1)=prefix(P)-1 mod m (1..m). Wrap 1->m at lattice. Match start L=P+pre fixed lattice spacing m.
- Phase-0 baseline: L=k*m (multiples of m), pre=(-P mod m), 0->m. B1/B2 fit phase0; P3500 off -1; B3 off -4; P5000 off +1. OPEN.
- C=8214+pre+ln (TOTAL8192). ln=7 if P+pre<259 else 11. T2=C-S. Gate T2<=8193 COMP else RAW8198. pre+ln<=19 COMP.
- Single-block to 16K. m0000 bs0 tok2 c7c0 dist0 expected. Seed/S/TOTAL-indep (1 glitch P2958).

## Predicted (phase-0, pre=m all 13 since P mod m==0)
| P | m | pre | P+pre | ln | C | T2 | verdict | size |
|---|--|-----|-------|----|----|----|---------|------|
| 100 | 1 | 1 | 101 | 7 | 8222 | 8182 | COMP | 8182 |
| 400 | 2 | 2 | 402 | 11 | 8227 | 8187 | COMP | 8187 |
| 600 | 2 | 2 | 602 | 11 | 8227 | 8187 | COMP | 8187 |
| 900 | 4 | 4 | 904 | 11 | 8229 | 8189 | COMP | 8189 |
| 1250 | 5 | 5 | 1255 | 11 | 8230 | 8190 | COMP | 8190 |
| 1750 | 7 | 7 | 1757 | 11 | 8232 | 8192 | COMP | 8192 |
| 2250 | 9 | 9 | 2259 | 11 | 8234 | 8194 | RAW | 8198 |
| 2750 | 11 | 11 | 2761 | 11 | 8236 | 8196 | RAW | 8198 |
| 3250 | 13 | 13 | 3263 | 11 | 8238 | 8198 | RAW | 8198 |
| 3750 | 15 | 15 | 3765 | 11 | 8240 | 8200 | RAW | 8198 |
| 4500 | 18 | 18 | 4518 | 11 | 8243 | 8203 | RAW | 8198 |
| 5500 | 22 | 22 | 5522 | 11 | 8247 | 8207 | RAW | 8198 |
| 6500 | 26 | 26 | 6526 | 11 | 8251 | 8211 | RAW | 8198 |
Pred: 6 COMP + 7 RAW. Edge: P1750 T2 8192 (1 below), P2250 T2 8194 (1 above). P3250 T2 8198 == RAW len.
C-TOTAL: 30,35,35,37,38,40,42,44,46,48,51,55,59.
Note: all pre=m (max) since P mod m==0. True phase offset flips verdict if |T2-8193|<=offset. B1 ceil-vs-round caveat P400/600 m=2 assumed.

## Measured (appended after runs, predictions above unchanged)
Framing 13/13 walkOK endFF dec8192 nblk1. Single-block all. S40 gate holds (COMP len<=8193, RAW 8198).
| P | pred ver/C/size | meas len/ver/Cmeas | match | infer pre (ln11 forced P>=400) |
|---|---|-------------------|-------|--------------------------------|
| 100 | COMP/8222/8182 | 8182/COMP/8222 | HIT | pre1/ln7 (101<259) |
| 400 | COMP/8227/8187 | 8186/COMP/8226 | VERDICT-HIT | pre1 (off -1) |
| 600 | COMP/8227/8187 | 8188/COMP/8228 | VERDICT-HIT | pre3 (off +1, EXCEEDS m=2) |
| 900 | COMP/8229/8189 | 8188/COMP/8228 | VERDICT-HIT | pre3 (off -1) |
| 1250 | COMP/8230/8190 | 8187/COMP/8227 | VERDICT-HIT | pre2 (off -3) |
| 1750 | COMP/8232/8192 | 8192/COMP/8232 | HIT | pre7 (off 0) |
| 2250 | RAW/8234/8198 | 8188/COMP/8228 | MISS | pre3 (off -6) |
| 2750 | RAW/8236/8198 | 8189/COMP/8229 | MISS | pre4 (off -7) |
| 3250 | RAW/8238/8198 | 8188/COMP/8228 | MISS | pre3 (off -10) |
| 3750 | RAW/8240/8198 | 8198/RAW/N/A | HIT (verdict) | N/A (RAW hides, pre>=9 impl) |
| 4500 | RAW/8243/8198 | 8192/COMP/8232 | MISS | pre7 (off -11) |
| 5500 | RAW/8247/8198 | 8189/COMP/8229 | MISS | pre4 (off -18) |
| 6500 | RAW/8251/8198 | 8192/COMP/8232 | MISS | pre7 (off -19) |
Log: RUN12A.log (checkpoints 3/6/9/12). CSV: MEASURED12A.csv. Work: work/p{P}.bin/.lz (13+13).

## Score
Verdicts 7/13: HIT 100,1750,3750 + VERDICT-HIT 400,600,900,1250. MISS 2250,2750,3250,4500,5500,6500 (6 predicted RAW got COMP).
C exact 2/12 COMP (100,1750). 0/6 large-P COMP C exact. RAW C N/A (1 cell).
Small-P (m<=7): 6/6 verdicts, 2/6 C exact. Large-P (m>=9): 1/7 verdicts, 0/6 C exact.
Verdict: PARTLY. Phase-0 (L=k*m) REFUTED large-P (systematic max-pre miss, off -6..-19). m=round REFUTED at P600 (pre3>m=2; ceil m=3 + phase0 gives pre3 exact). Range 1..m holds 12/13 (excl P600). Lattice spacing itself UNTESTED (needs -1/P sweeps, isolated points insufficient). 2 exact (100,1750) + 1 RAW HIT (3750) keep PARTLY not REFUTED.

## Unresolved
1. P600 m=2 vs 3: pre3 exceeds round-m. Ceil m=3 fits exact. Step1 590..610 S40+S80 to map m + wraps (resolves COMPRAW11 #3 B1 aliasing).
2. Large-P phase: measured pre small (3,4,3,7,4,7) vs predicted max (9,11,13,18,22,26). No single global offset (c=3,4,3,7,4,7 varies). Step1 ±20 around each large P to find true lattice L + spacing (confirm m=P/250?).
3. P3750 RAW pre unknown (need S80 reveal like COMPRAW11 P3500: S80 COMP to infer pre, test if pre15 max?).
4. P1250 off -3 (pre2 vs 5): offset -3, not -1. Neighbor sweep to check if lattice or glitch.
5. P400 off -1 (pre1 vs 2): offset -1 matches P3500 pattern? Sweep 390..410 to confirm.
6. ln rule assumed (7 if P+pre<259 else 11): holds for all COMP here (P100 ln7, rest ln11). No ln anomaly.
7. Whole-stream fallback, E00/E09, seed-general: carried from COMPRAW11, not re-probed (minimal 13 cells).
