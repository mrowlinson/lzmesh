# COMPRAW2 — COMP/RAW threshold bisect + mechanism at 38B scale

Style: terse fragments. 557 encodes via compraw2_enc + 38 via hyst, 0 match fail, 0 walk fail, 0 encode-zero.
Harness: compraw2_enc.c (dlopen /usr/lib/libcompression.dylib + dlsym 4 fns, no link-time compression).
Hyst: hyst.c (N encodes one process, predecessor/order test).
Dylib: /usr/lib/libcompression.dylib via dyld cache. Scratch e05: dec 65536, enc 1388428 every cell.
Input: TOTAL 8192B. Sea rand seed 0xC0FFEE (Random.getrandbits/8, single Random instance).
Island: replace at pos P, total stays 8192. Level default e05.
Verdict: single-block tags R=RAW (enc always 8198=n+6), C=COMP. ALL 557 single-block. 339 C, 218 R.
Repro: A38 grid CCCC RRRR at 0/500/1000/1500/2000/3000/4000/6000. A39@2000 C 8193 fo8182 t2 l11 L8160.
A40@2000 C 8192 sha9c0d918e2b8c0442 (matches COMPRAW). Pure-rand R 8198.

## (a) size bisect P2000 e05 A-island — NON-MONOTONIC, 5 flips

Even 20..60 step2: R 20..38, C 40..60. Flip bracket 38|40.
Odd 21..59 step2: R 21..37, C39, R41, C43 C45, R47, C49 C51 C53(t3) C55 C57 C59(t3).
Full step1 20..60: R 20-38, C39, C40, R41, C42-46, R47, C48-60.
Exact flips e05 P2000: 38|39 R->C, 40|41 C->R, 41|42 R->C, 46|47 C->R, 47|48 R->C.
41 RAW 5/5 determinism sha50ea3bd9af820d0d. 47 RAW shaff263a6ec94ec8e6.
COMP bytes (enc/fo/L): 39:8193/8182/8160 sha104e8831f2ecf3f3; 40:8192/8181/8159; 42:8190/8179/8157;
43:8189/8178/8156; 44:8188/8177/8155; 45:8187/8176/8154; 46:8186/8175/8153; 48:8184/8173/8151;
49:8183/8172/8150; 50:8182/8171/8149; 51:8181/8170/8148; 52:8180/8169/8147;
53:8188/8177/8143 flags0x0200 t3 l16 d1 bo8172 fo8177 (5B bitstream, 2nd match);
54:8178/8167/8145; 55:8177/8166/8144; 56:8176/8165/8143; 57:8175/8164/8142;
58:8174/8163/8141; 59:8182/8171/8137 flags0x0200 t3 l16 d1; 60:8172/8161/8139.
All C footer 0x0000 t2 l11 d0 except 53/59 (0x0200 t3 l16 d1). All bo=fo (empty bitstream) except 53/59.
RAW bytes: enc 8198 tag00 ds8192 verbatim + END ff. Head `00 00 20 00 00 f5 95 9e 2c 04 1f a9 6d 30 4c c4`.
e01 38..50 step1 P2000 (contrast): 38 R, 39..50 ALL C monotonic. enc 8193..8182 -1/size.
lit 8160..8149 -1/size. No holes. Holes are L5/L9-lazy-specific.

## (b) pos bisect sz38 e05 — NO single boundary, salt-and-pepper singletons

Coarse 1500..2500 step100: C C C R C R R R R R R (1500C 1600C 1700C 1800R 1900C 2000R 2100R 2200R 2300R 2400R 2500R).
Mid 1500..2100 step25 (25 cells): 1500C 1525C 1550R 1575R 1600C 1625C 1650C 1675C 1700C 1725C 1750R 1775C
1800R 1825C 1850C 1875C 1900C 1925R 1950C 1975R 2000R 2025C 2050C 2075R 2100R.
Fine step1 7 windows, 309 cells. Exact R positions (C = all others in window):
1525..1555 R: 1540 1547 1550 1554.
1570..1605 R: 1575 1582 1589 1590 1596 1603.
1720..1780 R: 1722 1729 1732 1736 1743 1750 1757 1760 1764 1771 1778.
1795..1830 R: 1799 1800 1807 1808 1815 1816 1823 1824.
1920..1960 R: 1920 1925 1927 1928 1931 1935 1936 1937 1943 1944 1949 1951 1952 1955 1959 1960.
1970..2030 R: 1973 1975 1976 1979 1983 1984 1985 1991 1992 1997 1999 2000 2003 2007 2008 2009 2015 2016 2021 2023 2024 2027.
2045..2080 R: 2045 2047 2048 2051 2055 2056 2057 2063 2064 2065 2066 2069 2073 2074 2075.
82 R of 309. Isolated singletons/pairs/triples, period ~6-8. Bisection ill-posed.
COMP neighbors: enc 8188..8193, footer 0x0000 t2 l11 L8155..8160 d0, bo=fo, toks always `c7 c0`.
Sawtooth: L cycles 8160 8159 8158 8157 8156 8155 then R (e.g. 1541..1546 C then 1547 R; 1528..1533 C then 1534 restart).
Hysteresis: NONE. H1 P1540 alone/after-C/after-R all 8198 tag00 h8 3eefcc90. H2 P1539 alone/after-R/after-C
all 8188 tag01 h8 1cb3125b. H3 asc vs desc 1539..1546 identical per-cell. H4 x3 repeats identical.
H5 sz40(C)/sz41(R) predecessor swap identical. Encoder stateless (NULL scratch fresh each call).

## (c) content sweep at threshold — run vs non-run flips verdict

Cells: flipRAW P2000 S38 (A=R), flipCOMP P2001 S38 (A=C 8193 L8160), R1540 (A=R), C1539 (A=C 8188 L8155),
A41RAW P2000 S41 (A=R), A39COMP P2000 S39 (A=C 8193 L8160). Kinds: A ZERO FF AB ABC INCR RAND COPY.
flipRAW: A R, ZERO R, FF R, AB R, ABC R, INCR R, RAND R, COPY C (8193 flags0x0200 t2 l11 L8154 d1 bo8177 fo8182).
flipCOMP: A C 8193, ZERO C 8193, FF C 8193 (same footer, diff sha), AB R, ABC R, INCR R, RAND R,
COPY C (8193 0x0200 L8154 d1).
R1540: A/ZERO/FF/AB/ABC/INCR/RAND all R, COPY C (8193 0x0200 L8154 d1).
C1539: A C 8188, ZERO C 8188, FF C 8188, AB R, ABC R, INCR R, RAND R, COPY R (pos-dependent exception).
A41RAW: ALL 8 R including COPY (even distance match fails at 41-hole).
A39COMP: A/ZERO/FF C 8193, AB/ABC/INCR/RAND R, COPY C 8192 (0x0200 L8153 d1).
Rule: constant-run islands (any byte value) share verdict. Patterned/random 38B islands never compress.
COPY (sea-copy, new-distance match) usually compresses but pos-dependent (C at 2000/2001/1540, R at 1539/41-hole).

## (d) level sweep e00/e01/e05/e09 at flip cells — L1 splits at 41/47 holes

flipRAW P2000 S38: e00 R, e01 R, e05 R, e09 R (all sha11689d5630fcc4db).
flipCOMP P2001 S38: e00 R, e01 C 8193, e05 C 8193, e09 C 8193 (L1/L5/L9 byte-identical sha74095592e1c6866e).
R1540: e00 e01 e05 e09 all R (shab57fb784793e9bdd).
C1539: e00 R, e01/e05/e09 C 8188 identical sha6f0f0edb706bd711.
A41RAW: e00 R, e01 C 8191 L8158 sha10bad5d369117c48, e05 R, e09 R. SPLIT L1-C vs L5/L9-R.
A39COMP: e00 R, e01/e05/e09 C 8193 identical sha104e8831f2ecf3f3.
A47RAW: e00 R, e01 C 8185 L8152 sha285268b22f982182, e05 R, e09 R. SPLIT again.
A40COMP: e00 R, e01/e05/e09 C 8192 identical sha9c0d918e2b8c0442.
e09==e05 at all tested (39 40 41R 42 46 47R 48 identical shas). e00 always R at 38-47B (needs ~274B per COMPRAW).
e01 monotonic 38|39 single flip, no holes. L5/L9 lazy introduces 41/47 holes + pos salt-and-pepper.

## (e) mechanism — per-block cost gate, NOT block-split

Block audit: 557/557 single-block (339 COMP+END, 218 RAW+END), 0 multi, walk exact 557/557.
COMP-side neighbor vs RAW-side neighbor share same block count (1). No split anywhere. S1 ~8190 < B0 16384.
COMP block bytes: `01 00 20 00 00 <bo16> <fo16>` + byte-region (L+13B: L lits + 2 toks + 11 lens) + empty bitstream
(bo==fo) + footer 10B + END ff. Footer 0x0000 t2 l11 L8155..8160 d0. Toks `c7 c0` always.
Lens 11B pattern `ff <u32le first-lit> <match-extra> ff <u32le second-lit>` e.g. P1539 `ff 00 06 00 00 1c ff d4 19 00 00`
(first lit 1539=pos, match 37, second lit 6615) vs P1541 `ff 07 06 00 00 17 ff d2 19 00 00`
(first lit 1546=pos+5, match 32, second lit 6613). Lit delta +5 = match shortening 5.
RAW block bytes: `00 00 20 00 00` + verbatim 8192B + ff. enc 8198.
Gate: enc=lit+33, fo=lit+22 (t2l11). Kept COMP iff lit<=8165 (enc<=8198) + fo<ds. Observed COMP lit 8155..8160
(margin 5..10B). RAW COMP-attempt lit>=8166 inferred (unobservable, encoder discards). Jitter ~6B straddles gate.
Sea context: no 0x41 in 1520..1560 or 1995..2010. Dist1 runs 0..2600: 10, all len2
(at 264 499 599 793 894 1577 1877 2126 2133 2313). Backward extension (needs sea 0x41) never fires at flips.
So lit jitter NOT backward extension. Sawtooth match 32..37, cause = L5 lazy picks shorter run match at some pos
(hash-state or p+1/p+2 comparison on run tail — exact trigger unresolved, needs token trace).
Rule: budget NO (no split). Cost model YES (per-block COMP-vs-RAW size gate + second-level total<=n+6).
Alignment NO (R at all pos mod 4/8/16, no alignment). Parse-local YES (lazy decision varies ±5B with pos).

## Block-type specimens (head16 hex)

RAW (any R): `00 00 20 00 00 f5 95 9e 2c 04 1f a9 6d 30 4c c4` tag00 ds8192 + verbatim.
COMP e05 (P1539 C): `01 00 20 00 00 f1 1f f1 1f f5 95 9e 2c 04 1f a9` bo=fo=0x1ff1 empty bitstream.
COMP e05 (P2001 C): `01 00 20 00 00 f6 1f f6 1f f5 95 9e 2c 04 1f a9` bo=fo=8182.
COMP e05 t3 (sz53): `01 00 20 00 00 ec 1f f1 1f f5 95 9e 2c 04 1f a9` bo8172 fo8177 5B bitstream.

## Artifacts

compraw2_enc.c, compraw2_enc, hyst.c, hyst, c2lib.py, run_repro.py, run_a_size.py, run_a2_odd.py,
run_a3_full.py, run_b_pos.py, run_b_fine.py, run_b_tail.py, run_c_content.py, run_e_mech.py,
run_hyst.py, run_e01_audit.py, build_matrix.py, MATRIX.tsv (557 rows), COMPRAW2.md (this file),
logs/ (per-cell .bin/.lz/.log + b_fine.log cd.log hyst.log e01_audit.log matrix_stat.log).
Counts: repro 12, a_size 34, a2_odd 32, a3_full 41, b_pos 36, b_fine+tail 302, c/d 80, e01_audit 20 = 557
unique cells in MATRIX (2073 overwritten once by tail rerun, counted once). Hyst 38 encodes separate (no .lz, stdout in hyst.log).

## Unresolved

1. RAW-cell COMP-attempt size unobservable (encoder discards). RAW-side distance-to-gate inferred (>=8166 lit), not measured.
2. Exact lazy trigger for match shortening 37->32 (which p+1/p+2 comparison fires, which hash state bit). Needs token-level
   trace or hash-table dump; identifiers inferred from lens bytes only.
3. COPY-island verdict pos-dependence (C at 2000/2001/1540, R at 1539/41-hole). Which copy-match cost flips it.
4. Second-level gate exact form (total<=n+6?). Only 8193-kept point + 8198-RAW points; no 8194..8197 COMP-kept case seen.
5. 53/59 t3-mode trigger (2nd distance match appears at sz53/59 but not 52/54/58/60). Which sea 8-mer collides.
6. e00 threshold pos-flicker at exact 274 (COMPRAW open item, not re-probed here).
