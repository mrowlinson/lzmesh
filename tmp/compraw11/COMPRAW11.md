# COMPRAW11 — lattice quantization KILLS piecewise; m=P/250; absolute-P; seed/S/TOTAL-indep. V 150, framing 150/150
Style: terse fragments. Depth max. Checkpointed.
Harness: compraw11_enc.c (dlopen /usr/lib/libcompression.dylib + dlsym encode only, NULL scratch, own build, no compression.h). Black-box encoder ONLY.
Input: TOTAL {4096,8192,16384}, P×S, island 0x41 [P:P+S), sea random.Random(400).getrandbits(8) FRESH per cell (seed401 control 11 cells). 150 encodes +3 det.
Sea clean: det 3x stable P2958 (3/3 same sha6fc0b988). Framing 150/150 walk-exact endFF dec==TOTAL. S40 gate T2<=8193 COMP else RAW8198/4102/16390.

## (a) prefix-cost: NO, slope 1.0 not +0.0044. 6 cells S40 TOTAL8192 + prefix-only
Full: all single COMP except P3500 RAW. All m0000 (all RAW), bs0 empty, tok2 (c7c0 always), dist0, ln7/11, lit=(TOTAL-S)+prefix.
P250 len8182 C8222 pre1 ln7 lit8153 br8162. pre-only 256 RAW (P+6).
P750 len8188 C8228 pre3 ln11 lit8155 br8168. pre-only 756 RAW.
P1500 len8189 C8229 pre4 ln11 lit8156 br8169. pre-only 1506 RAW.
P2500 len8192 C8232 pre7 ln11 lit8159 br8172. pre-only 2506 RAW.
P3500 len8198 RAW (infer pre13 via S80). pre-only 3506 RAW.
P5000 len8186 C8226 pre1 ln11 lit8153 br8166. pre-only 5006 RAW.
Prefix-only: all RAW, len=P+6 exact, slope 1.0 B/B. Full C(P) slope ~0 sawtooth, not +0.0044. +0.0044 artifact sparse-sample aliasing lattice.
Dumps: toks c7c0 all P (tok0 litEsc rep0 lenEsc, tok1 litEsc rep0 len0 term2). Lens: P250 f7 1e ff db1e0000 (7B); P750 ff ed020000 1c ff e71c0000 (11B); etc. Lit_run0=P+pre-1, match0=S-pre, lit_run1=v2. Lits first_diff=P+pre (251,753,1504,2507,5001). Lit 0x41 counts 39-45 (island+S bg). Replay overrun +2 (term2 extra, systematic, all cells).
Verdict (a): prefix-region bytes cost 1.0, NOT +0.0044. C(P) var = prefix(P) extra island lits 1..16, NOT prefix bytes.

## (b) joints: NO joints at 500/3000/4000. Lattice -1/P with wrap. 33 step10 + 21 step5 + 22 step1 + reveals
B1 450..550 step10 S40: 450:1,460:1,470:1,480:1,490:1,500:1,510:1,520:2,530:1,540:3,550:2. All COMP C8226-8228. Flat, no joint at 500.
B2 2950..3050 step10 S40: 2950:2,2960:4,2970:6,2980:8,2990:RAW(10),3000:RAW(12),3010:2,3020:4,3030:6,3040:8,3050:RAW(10). No joint at 3000, continuous sawtooth period60.
Step5 full 2950..3050 (21pts S40+S80): 2,9,4,11,6,1,8,3,10,5,12,7,2,9,4,11,6,1,8,3,10. Step5 +7 mod12. Step1 2950..2960: 2,1,12,11,10,9,8,7,5*,5,4 (*P2958 S40 5 vs S80 6, det-stable 3x, S-dep +1 glitch, else -1/P).
Rule B2: prefix(P+1)=prefix(P)-1 mod12 (1..12). Match start fixed lattice 2952,2964,2976... spacing12. m=12=P/250.
B3 3950..4050 step10 S40+S80: 3950:14,3960:4,3970:10,3980:16,3990:6,4000:12,4010:2,4020:8,4030:14,4040:4,4050:10. No joint at 4000, continuous mod16 period80.
Step1 3950..3965 S40+S80: 14,13,12,11,10,9,8,7,6,5,4,3,2,1,16,15. Perfect -1/P, wrap 1->16. Match start 3964,3980... spacing16. m=16=P/250.
Verdict (b): sharp wraps YES at lattice (spacing m), smooth -1/P within teeth. NO joints at claimed 500/3000/4000. True joints: B2 2952,2964...; B3 3964,3980...; P3500 3499,3513... (spacing14).

## (c) TOTAL-dependence: absolute-P, NOT scaled. 4 cells + 2 reveals
T4096 P750 len4092 C4132 pre3 (lit4059). C-TOTAL=36. Same as T8192 P750 pre3 C-TOTAL36.
T4096 P3500 RAW (same as T8192 P3500 RAW). S80 reveal pre13 C4142 C-TOTAL46. Same as T8192 P3500 S80 pre13 C-TOTAL46.
T16384 P750 len16380 C16420 pre3 (lit16347). C-TOTAL36. Same.
T16384 P3500 RAW. S80 reveal pre13 C16430 C-TOTAL46. Same.
All single-block (even T16384 single COMP, len16380 br16360 bs0). Pre-only same across TOTAL (756,3506 RAW).
Verdict (c): absolute-P. Prefix(P) + C-TOTAL identical across TOTAL. No scaling. No multi-block to 16K.

## Extra: m=P/250 universal; seed-indep; S-indep (1 glitch)
P745-755 S80: 2,1,3,2,1,3,2,1,3,2,1. Period3. m=3=750/250.
P3495-3505 S80: 4,3,2,1,14,13,12,11,10,9,8. -1/P wrap1->14. m=14=3500/250.
P250 pre1 m=1=250/250. P5000 pre1 m=20?=5000/250 (1 of 1..20, plaus).
m=round(P/250): 250->1,750->3,3000->12,3500->14,4000->16. Spacing grows with P. Lit_run0 const within tooth, jumps +m at wrap. Match start quantized mod m.
Seed401 B2 step10 11/11 identical C/pre/RAW as seed400 (sha differs, counts same). Prefix sea-indep. Rules OUT hash warmup / sea-coupling.
S-indep: S40 vs S80 same pre 30/31 (P2958 5 vs 6 sole glitch, det-stable, +1). C=S-indep (C=T2+S) holds else.
TOTAL-indep: above.

## (d) verdict: mechanism + port rule
Mechanism: LATTICE QUANTIZATION, NOT piecewise, NOT prefix-cost, NOT hash warmup, NOT blockerxmax (single-block, budget unbound).
- First match start = fixed lattice L=k*m (m≈P/250). Prefix=L-P. So prefix(P+1)=prefix(P)-1, wrap +m at L.
- Why lattice? OPEN. P-only arithmetic, seed/S/TOTAL-indep. NOT content hash (seed-indep). NOT prefix bytes (slope1.0). NOT budget (remaining ~8-13K, unbound). Candidates left: cost model with div/mod 250? parser step quantization? Tie-break (P mod m)? 250=256-6? (u8 - overhead)? Unknown.
- Piecewise +0.0044/-0.0015/flat12 all REJECT: sparse-sample alias of sawtooth. True slope -1 within tooth, +m jumps, mean 0.
Port rule (MUST): per-block attempt COMP, keep COMP iff comp_block_len <= decoded_size (allow equal; single-block equiv T2<=TOTAL+1), else RAW. Whole-stream fallback per S5.3s4 if sum>input. MUST encode actual + compare. MUST NOT hardcode C(P), 8232-S, prefix table, m=P/250, lattice points (m shifts with P, wraps flip gate: e.g., P2951 COMP vs P2952 RAW, P3963 COMP vs P3964 RAW, P3500 S47 RAW vs S80 COMP pattern persists).
MAY-approximate: use prefix≈1 (min) or ≈m/2 (avg) or ≈C-TOTAL-11-ln? Byte-cost = |true_pre - approx| in T2/C (since C=8214+pre+ln T8192, T2=C-S). m=12-16 => worst err 11-15B, avg err m/4≈3-4B (uniform). Gate-flip risk when |T2-8193|<=m (within 12-16 of thresh): approx may flip COMP<->RAW (e.g., B2 2980 T2 8193 edge, B3 4020 T2 8193 edge). NEVER byte-identity. Correctness (decode ok) unaffected (both forms valid), size +0..15B, gate flips change bytes fully (RAW vs COMP different bytes, same decode).
Domain: TOTAL 4096..16384, P 0..5000, S 40..80, E05 (E09 same per COMPRAW10, E00 separate), seed400/401 (seed-general OPEN beyond 401).

## Artifacts
compraw11_enc.c/enc, run11.py, dump11.py, sea11.py, reveal11.py, MEASURED11.csv (150 rows), RUN11*.log (a,b1,b2,b3,c,e,f,g,n,r,r2,s401), DUMP11a.log, SEA11.log, work/ (150 .bin +150 .lz + prefix-only).
Framing 150/150 OK. Det 3/3 P2958. S401 11/11 counts-identical.

## Unresolved
1. Lattice origin: why m=P/250? What divides by 250? Cost model? Parser step? Need P-sweep 0..8192 step250 to map m(P) fully + P8000+ (v2<255 ln drops?).
2. P2958 S-dep glitch (S40 5 vs S80 6, det-stable): S-coupling at single P? Need S-sweep 40..80 step5 at P2958 + neighbors 2957/2959.
3. B1 m=2-3 aliasing: step1 450..560 to resolve m=2 vs 3 + wrap positions (ceil vs round).
4. P5000+ m=20?: step1 4990..5020 S80 to confirm m=20 + wrap.
5. Replay +2 overrun (term2 extra): systematic all cells, TOTAL+2 vs dec. Decoder clamp? Terminator ignored? Need replay sim vs Apple decode (decode harness, allowed? encoder-only here).
6. Whole-stream fallback exact (multi-block >16K?): TOTAL 32K/64K probe for 2+ blocks + S5.3s4 sum>input trigger.
7. E00 COMP thresh + E09==E05 beyond COMPRAW10 (level rule carried, not re-probed here except E05).
