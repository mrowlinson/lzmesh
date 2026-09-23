# GATE2 ADDENDUM — POST-HOC location (OUR b0+b1=31520 from A09), FRESH edge tests.
NOT counted in x/53. scored separately as mechanism re-test. committed BEFORE G2 runs.
OUR T2: pos=31520 cut=31519 (predicted; L-cells verify). tail=len-31520.
mid-foot baseline (D cells): B1(tok5501 len1 lit218 dist5410) spend32770 F1=5faebaf73fa4ba95.
B0 baseline: spend16390 F0=29732b85db0d2edc.

## G2 sweep S20..S35: len 31520..31535 unmutated.
S20 31520 t0 -> nb2. B1==mid (F1 exact). WEAK-subcase (empty tail).
S21..S27 31521..31527 t1..t7 -> nb2. B0==F0. lit=218+t.
S28 31528 t8 -> nb2. B1 last-foot: lit=226 MEDIUM; tok in {5501,5502}; len in {1,2}; spend in (0x8000,0x8000+32].
S29 31529 t9 -> nb3. B1==mid F1 exact; B2 raw9 tag00.
S30..S35 31530..31535 t10..t15 -> nb3. B1==mid F1; B2 raw, raw_size=t.
ALL S: dec==len && MOK. B0==F0 all 16.

## G2 tail-mut M1..M4 (rotate in-alphabet).
M1 31528 mut@31521 -> nb2. M2 31528 mut@31527(last) -> nb2.
M3 31529 mut@31521 -> nb3 B2raw9. M4 31529 mut@31528(last) -> nb3 B2raw9.
ALL M: MOK. B0/B1 FNV unchanged vs S28/S29 (tail bytes do not move cut).

## G2 len-flip P1..P3.
P1 (31527,31528) -> noflip nb2/nb2. P2 (31528,31529) -> FLIP nb2->nb3 (OUR one-byte x3 flip).
P3 (31529,31530) -> noflip nb3/nb3. +determinism: enc bytes == S-run bytes.

## G2 early-mut E1..E4.
E1 31528 mut@0 -> nb2. E2 31528 mut@15000 -> nb2. E3 31529 mut@0 -> nb3. E4 31529 mut@15000 -> nb3.
MEDIUM (spend-neutral rationale). ALL MOK.

## G2 lldb L1'..L4' (OUR lens; site addrs from live TEXT find).
L1' 31528 loop-back: falls include (31520,31519); hit counts RECORD (not predicted).
L2' 31529 loop-back: falls (31520,31519) then B2-end (pos,cut) RECORD.
L3' 31528 shared: 2 hits N (B0 mid) then T (B1 final absorb).
L4' 31529 shared: 3 hits N,N,T (B0 mid, B1 mid, B2 final).
PRIMARY: taken patterns + T2 (31520,31519) values. hit counts secondary (record).

G2 count: 16+4+3+4 = 27 black-box + 4 lldb.
