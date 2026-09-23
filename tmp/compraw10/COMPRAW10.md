# COMPRAW10 — form-fit REJECTED piecewise, LEVEL-SPLIT resolved E09==E05 E00-separate. V 15/16, framing 16/16
Style: terse fragments. Predictions disk-first (PREDICTED.md/csv 19:07:30/35 < enc 19:08:09 < RUN10.log 19:08:13, stat-proven). Depth max. Checkpointed.
Harness: compraw10_enc.c (dlopen /usr/lib/libcompression.dylib + dlsym encode only, NULL scratch, own build, no compression.h).
Input: TOTAL 8192, P×S per cell, island 0x41 overwrite [P:P+S), sea random.Random(400).getrandbits(8) FRESH per cell. 12 E05 (6P×2S) +4 level re-runs. 16 encodes +4 det (2×3x).
Sea clean: det 3x stable 2/2 (4/4 runs same). S-indep 6/6 (both S same C per P).

## Formula+gate predicted (from COMPRAW9 ONLY, before runs)
C(P)=8225+prefix(P) ln11. Prefix piecewise: 0..500 flat1; 500..3000 slope0.0044; 3000..4000 flat12; 4000..6000 slope-0.0015; >6000 extrapolate -0.0015.
Pred C: P250 8226, P750 8227, P1500 8230, P2500 8235, P5000 8235, P7000 8233. All COMP (S47/S80).
Level: E00 differs (no-match always RAW), E09==E05 (same C/gate/bytes). c01r RAW, c02r RAW, c03r RAW, c04r COMP8191.

## Results (piecewise REJECTED, level PERFECT)
New-P 6: C exact 0/6, CLOSE±1 2/6 (P750+1,P1500-1). V 11/12 (p7000a MISS). S 0/12.
Level 4/4 V, 4/4 S, sha-exact vs COMPRAW9 (a255b597,ef5df7c7,86f94667).
Framing 16/16 walk-exact endFF dec==TOTAL. COMP single+END 12/16, RAW single+END 4/16. Det 4/4.
Gate 16/16: all COMP n<=8193, all RAW n=8198. No COMP over thresh.
C(P) meas: P250 8222(2/2 ln7pre1), P750 8228(2/2 pre3), P1500 8229(2/2 pre4), P2500 8232(2/2 pre7), P5000 8226(2/2 pre1), P7000 8242(1 COMP+1 RAW infer, pre17).

## 16 evidence (pred -> meas; foot; v/s)
p250a P250S47 COMP8179 -> COMP8175 8861c32b t2ln7lit8146 VHIT SMISS-4 (C8222 vs 8226)
p250b P250S80 COMP8146 -> COMP8142 d2ae6870 t2ln7lit8113 VHIT SMISS-4 (C8222)
p750a P750S47 COMP8180 -> COMP8181 8c5b7f62 t2ln11lit8148 VHIT SMISS+1 (C8228 vs 8227 CLOSE)
p750b P750S80 COMP8147 -> COMP8148 403f104f t2ln11lit8115 VHIT SMISS+1 (C8228)
p1500a P1500S47 COMP8183 -> COMP8182 a1952423 t2ln11lit8149 VHIT SMISS-1 (C8229 vs 8230 CLOSE)
p1500b P1500S80 COMP8150 -> COMP8149 bcf038f4 t2ln11lit8116 VHIT SMISS-1 (C8229)
p2500a P2500S47 COMP8188 -> COMP8185 1b70bdf1 t2ln11lit8152 VHIT SMISS-3 (C8232 vs 8235)
p2500b P2500S80 COMP8155 -> COMP8152 4e991387 t2ln11lit8119 VHIT SMISS-3 (C8232)
p5000a P5000S47 COMP8188 -> COMP8179 6eca51a4 t2ln11lit8146 VHIT SMISS-9 (C8226 vs 8235 BIG)
p5000b P5000S80 COMP8155 -> COMP8146 e4a1a7f5 t2ln11lit8113 VHIT SMISS-9 (C8226)
p7000a P7000S47 COMP8186 -> RAW8198 e6e18e51 ID1 VMISS SMISS+12 (infer C8242, T2 8195>8193)
p7000b P7000S80 COMP8153 -> COMP8162 879249ad t2ln11lit8129 VHIT SMISS+9 (C8242 vs 8233 BIG)
c01r P2000S38E00 RAW8198 -> RAW8198 a255b597 ID1 VHIT SHIT (==COMPRAW9 c01)
c02r P2000S41E00 RAW8198 -> RAW8198 ef5df7c7 ID1 VHIT SHIT (==c02, E00 no-match)
c03r P2000S38E09 RAW8198 -> RAW8198 a255b597 ID1 VHIT SHIT (==c01r bytes, ==c03)
c04r P2000S41E09 COMP8191 -> COMP8191 86f94667 t2ln11lit8158 VHIT SHIT (==c04, ==E05)

## Autopsy (prefix sea-coupled, ln deterministic)
Full C(P) seed400 TOTAL8192 (13pts): P0 8221 pre1ln6; P250 8222 pre1ln7; P500 8226 pre1ln11; P750 8228 pre3; P1000 8228 pre3; P1500 8229 pre4; P2000 8232 pre7; P2500 8232 pre7; P3000 8237 pre12; P4000 8237 pre12; P5000 8226 pre1; P6000 8234 pre9; P7000 8242 pre17. All others ln11. Span 21 (8221..8242).
Prefix seq 1,1,1,3,3,4,7,7,12,12,1,9,17. Mean 6.0. Wild 12->1->9->17 at high P. No P-only smooth form. Sea-context (0x41 counts, 8B windows) shows no simple correlate. Hash/lazy coupling pseudorandom in P. S-indep holds (all P 2/2 same C). Piecewise linear/sqrt/saturating all REJECT (monotonic or wrong slope; fall-then-spike unfittable).
ln solved: ln=lenbytes(v0)+lenbytes(v1)+lenbytes(v2). v0=(P-1)+prefix (absent P0), v1=S-prefix (<255 here =>1), v2=TOTAL-P-S (>=255 here =>5). So ln=7 if v0<255 else 11 (P>0). P250 v0 250<255 =>ln7. P500+ v0>=255 =>ln11. P0 no v0 =>ln6. Threshold P+prefix>=256. Deterministic, not fitted.
P7000 pre17 max ever (prev 12). P5000 pre1 dip (==P0). Both S-indep, det-stable, framing-clean. Not noise. Sea/hash state, not measurement error.
Level: E09==E05 bytes-exact (c04r sha 86f94667 ==COMPRAW9 c04; c03r==c01r a255b597). E00 no-match (c02r RAW vs E05 COMP8191). S5.7 literals-only confirmed. Gate TOTAL+1 holds all levels (E05/E09; E00 always RAW here).

## Verdict: C(P)-FORMULA + LEVEL rule + port-harness rule
C(P)-FORMULA (TOTAL8192 seed400, S<255, v2>=255): C=8214+prefix(P)+ln(P). ln=6 P0; 7 if P+prefix<256; else 11. So C=8220+prefix P0; 8221+prefix small-P; 8225+prefix main. Prefix(P) empirical table above, range 1..17, no closed P-only form (sea/hash-coupled). Slope -1 S-indep universal. Do NOT extrapolate piecewise.
LEVEL rule: E09 SAME as E05 (same C(P), same gate T2<=8193, same bytes). E00 SEPARATE (no LZ matches, literals-only, always RAW for this corpus S<=80; attempt>thresh). Level changes parse effort only, not grammar (S5.7).
Port-harness rule (compact, MUST): per-block attempt COMP, keep COMP iff comp_block_len <= decoded_size (allow equal; single-block equiv T2<=TOTAL+1), else RAW. Whole-stream fallback per S5.3 step4 if sum>input. MUST NOT hardcode C(P) or 8232-S or prefix table (shifts ±16, near-edge flips: P7000 S47 RAW vs S80 COMP, P5000 dip). MUST encode actual + compare. MAY use TOTAL+1 as correctness heuristic, never byte-identity.
Domain: TOTAL8192, P 0..7000, S 38..80 (plus COMPRAW9 S10..200), E05/E09. E00 outside. Seed400 only (seed-generality OPEN).

## Artifacts
PREDICTED.md/csv (19:07:30/35), compraw10_enc.c/enc (19:08:09), run10.py, RUN10.log/stdout (19:08:13), MEASURED.csv, COMPRAW10.md, work/ (16 .bin +16 .lz +4 det).

## Unresolved
1. Prefix(P;sea) mechanism 1..17 pseudorandom high-P; need hash model or dense P-map step50 4000..8000 + seed401/402 to separate P vs sea.
2. P+prefix<256 ln7 regime edge exact (P 250..260 transition? test P255/256 S47).
3. E00 COMP threshold (S200/1000 E00? Huffman-only gain vs table cost).
4. TOTAL-general beyond 16K (64K multi-block? C breaks).
5. P7000 pre17 max: does prefix grow further 7500..8100? (v2 shrinks <255 => ln drops to 7? test).
6. Whole-stream fallback exact compare (sum blocks vs TOTAL? vs TOTAL+5? need multi-block probe).
