# REPSLOTS2_A — rep3-Dt + exact ties (probe log, incremental)
Status: RUNNING. Selector 0xE05. Black-box Apple codec only.
Target: /usr/lib/libcompression.dylib via dlopen.
Harness: repslots2a_probe.c (build below) + parse2a.py + gen2a.py
Checkpoint: every 4 cells.

## Build
- cc repslots2a_probe.c -> probe2a (dlopen, no link-time libcompression)

## Cells format
- [idx] name L tok kind D verdict raw_hex_tokens distances recent_before

## Checkpoints

## Checkpoint rep3 cells 4/21
- [0] R3_D8L2 P=137 in=155 enc=148 in=155 chk(a=True,cap=True,back=True) toks=[ea ea ea ea c0] dists=[8, 20, 24, 32] test=C0-term-lit LIT D=- verdict=NO-MATCH
- [1] R3_D8L3 P=137 in=156 enc=148 in=156 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 61 c0] dists=[8, 20, 24, 32, 8] test=61 NEW D=8 verdict=tok=61 NEW D=8 mlen=3 lit=1 slot(Dt)=3
- [2] R3_D8L4 P=137 in=157 enc=148 in=157 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 62 c0] dists=[8, 20, 24, 32, 8] test=62 NEW D=8 verdict=tok=62 NEW D=8 mlen=4 lit=1 slot(Dt)=3
- [3] R3_D8L5 P=137 in=158 enc=148 in=158 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 63 c0] dists=[8, 20, 24, 32, 8] test=63 NEW D=8 verdict=tok=63 NEW D=8 mlen=5 lit=1 slot(Dt)=3


## Checkpoint rep3 cells 8/21
- [4] R3_D8L6 P=137 in=159 enc=148 in=159 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 64 c0] dists=[8, 20, 24, 32, 8] test=64 NEW D=8 verdict=tok=64 NEW D=8 mlen=6 lit=1 slot(Dt)=3
- [5] R3_D8L7 P=137 in=160 enc=148 in=160 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 65 c0] dists=[8, 20, 24, 32, 8] test=65 NEW D=8 verdict=tok=65 NEW D=8 mlen=7 lit=1 slot(Dt)=3
- [6] R3_D8L8 P=137 in=161 enc=148 in=161 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 66 c0] dists=[8, 20, 24, 32, 8] test=66 NEW D=8 verdict=tok=66 NEW D=8 mlen=8 lit=1 slot(Dt)=3
- [7] R3_D12L2 P=137 in=155 enc=149 in=155 chk(a=True,cap=True,back=True) toks=[ea ea ea ea c0] dists=[12, 20, 24, 32] test=C0-term-lit LIT D=- verdict=NO-MATCH


## Checkpoint rep3 cells 12/21
- [8] R3_D12L3 P=137 in=156 enc=150 in=156 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 61 c0] dists=[12, 20, 24, 32, 12] test=61 NEW D=12 verdict=tok=61 NEW D=12 mlen=3 lit=1 slot(Dt)=3
- [9] R3_D12L4 P=137 in=157 enc=150 in=157 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 62 c0] dists=[12, 20, 24, 32, 12] test=62 NEW D=12 verdict=tok=62 NEW D=12 mlen=4 lit=1 slot(Dt)=3
- [10] R3_D12L5 P=137 in=158 enc=150 in=158 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 63 c0] dists=[12, 20, 24, 32, 12] test=63 NEW D=12 verdict=tok=63 NEW D=12 mlen=5 lit=1 slot(Dt)=3
- [11] R3_D12L6 P=137 in=159 enc=150 in=159 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 64 c0] dists=[12, 20, 24, 32, 12] test=64 NEW D=12 verdict=tok=64 NEW D=12 mlen=6 lit=1 slot(Dt)=3


## Checkpoint rep3 cells 16/21
- [12] R3_D12L7 P=137 in=160 enc=150 in=160 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 65 c0] dists=[12, 20, 24, 32, 12] test=65 NEW D=12 verdict=tok=65 NEW D=12 mlen=7 lit=1 slot(Dt)=3
- [13] R3_D12L8 P=137 in=161 enc=150 in=161 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 66 c0] dists=[12, 20, 24, 32, 12] test=66 NEW D=12 verdict=tok=66 NEW D=12 mlen=8 lit=1 slot(Dt)=3
- [14] R3_D28L2 P=137 in=155 enc=149 in=155 chk(a=True,cap=True,back=True) toks=[ea ea ea ea c0] dists=[28, 20, 24, 32] test=C0-term-lit LIT D=- verdict=NO-MATCH
- [15] R3_D28L3 P=137 in=156 enc=150 in=156 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 61 c0] dists=[28, 20, 24, 32, 28] test=61 NEW D=28 verdict=tok=61 NEW D=28 mlen=3 lit=1 slot(Dt)=3


## Checkpoint rep3 cells 20/21
- [16] R3_D28L4 P=137 in=157 enc=150 in=157 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 62 c0] dists=[28, 20, 24, 32, 28] test=62 NEW D=28 verdict=tok=62 NEW D=28 mlen=4 lit=1 slot(Dt)=3
- [17] R3_D28L5 P=137 in=158 enc=150 in=158 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 63 c0] dists=[28, 20, 24, 32, 28] test=63 NEW D=28 verdict=tok=63 NEW D=28 mlen=5 lit=1 slot(Dt)=3
- [18] R3_D28L6 P=137 in=159 enc=150 in=159 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 64 c0] dists=[28, 20, 24, 32, 28] test=64 NEW D=28 verdict=tok=64 NEW D=28 mlen=6 lit=1 slot(Dt)=3
- [19] R3_D28L7 P=137 in=160 enc=150 in=160 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 65 c0] dists=[28, 20, 24, 32, 28] test=65 NEW D=28 verdict=tok=65 NEW D=28 mlen=7 lit=1 slot(Dt)=3


## Checkpoint rep3 cells 21/21
- [17] R3_D28L5 P=137 in=158 enc=150 in=158 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 63 c0] dists=[28, 20, 24, 32, 28] test=63 NEW D=28 verdict=tok=63 NEW D=28 mlen=5 lit=1 slot(Dt)=3
- [18] R3_D28L6 P=137 in=159 enc=150 in=159 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 64 c0] dists=[28, 20, 24, 32, 28] test=64 NEW D=28 verdict=tok=64 NEW D=28 mlen=6 lit=1 slot(Dt)=3
- [19] R3_D28L7 P=137 in=160 enc=150 in=160 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 65 c0] dists=[28, 20, 24, 32, 28] test=65 NEW D=28 verdict=tok=65 NEW D=28 mlen=7 lit=1 slot(Dt)=3
- [20] R3_D28L8 P=137 in=161 enc=150 in=161 chk(a=True,cap=True,back=True) toks=[ea ea ea ea 66 c0] dists=[28, 20, 24, 32, 28] test=66 NEW D=28 verdict=tok=66 NEW D=28 mlen=8 lit=1 slot(Dt)=3


## Checkpoint ties 4/8
- [T0] T0v1_32_28 P=127 in=147 enc=121 in=147 S0=95 S1=99 Ls=27 tie=(True,True,True,True,True,True) toks=[f9 c2 39 42 c0] dists=[28, 32] want slots 0v1 D32vD28 verdict=tok=42 REP0 D=32 mlen=4 rb=[32, 28, 1, 1] slots=(0,1)
- [T1] T0v1_28_24 P=119 in=139 enc=121 in=139 S0=91 S1=95 Ls=23 tie=(True,True,True,True,True,True) toks=[f5 c2 35 42 c0] dists=[24, 28] want slots 0v1 D28vD24 verdict=tok=42 REP0 D=28 mlen=4 rb=[28, 24, 1, 1] slots=(0,1)
- [T2] T0v1_24_20 P=111 in=131 enc=121 in=131 S0=87 S1=91 Ls=19 tie=(True,True,True,True,True,True) toks=[f1 c2 31 42 c0] dists=[20, 24] want slots 0v1 D24vD20 verdict=tok=42 REP0 D=24 mlen=4 rb=[24, 20, 1, 1] slots=(0,1)
- [T3] T0v1_32_24 P=119 in=139 enc=120 in=139 S0=87 S1=95 Ls=23 tie=(True,True,True,True,True,True) toks=[f9 f5 42 c0] dists=[24, 32] want slots 0v1 D32vD24 verdict=tok=42 REP0 D=32 mlen=4 rb=[32, 24, 1, 1] slots=(0,1)


## Checkpoint ties 8/8
- [T4] T1v2_28_20 P=162 in=182 enc=136 in=182 S1=134 S2=142 Ls=27 pairs=[(54, 62), (55, 63), (56, 44), (57, 45)] tie=(True,True,True,True,True,True) Dx32match=False toks=[e2 37 f9 f9 4a c0] dists=[8, 20, 28, 32] want slots 1v2 D28vD20 Dx32nomatch verdict=tok=4a REP1 D=28 mlen=4 rb=[32, 28, 20, 8] slots=(1,2)
- [T5] T1v2_24_16 P=150 in=170 enc=137 in=170 S1=126 S2=134 Ls=23 pairs=[(94, 62), (55, 63), (56, 48), (57, 49)] tie=(True,True,True,True,True,True) Dx32match=False toks=[f5 c2 32 c2 31 4a c0] dists=[16, 24, 32] want slots 1v2 D24vD16 Dx32nomatch verdict=tok=4a REP1 D=24 mlen=4 rb=[32, 24, 16, 1] slots=(1,2)
- [T6] T1v2_20_12 P=138 in=158 enc=134 in=158 S1=118 S2=126 Ls=19 pairs=[(86, 62), (87, 63), (88, 52), (89, 53)] tie=(True,True,True,True,True,True) Dx32match=True toks=[f1 c2 71 ca 2d 42 c0] dists=[12, 20, 32] want slots 1v2 D20vD12 Dx32nomatch verdict=tok=42 REP0 D=32 mlen=4 rb=[32, 12, 20, 1] slots=(2,1)
- [T7] T1v2_28_16 P=162 in=182 enc=134 in=182 S1=134 S2=146 Ls=27 pairs=[(58, 54), (59, 55), (60, 56), (61, 57)] tie=(True,True,True,True,True,True) Dx32match=False toks=[e2 b9 f9 f9 4a c0] dists=[4, 16, 28, 32] want slots 1v2 D28vD16 Dx32nomatch verdict=tok=4a REP1 D=28 mlen=4 rb=[32, 28, 16, 4] slots=(1,2)


## Replacement T6 (20vs12 x32 failed Dx-match, use 24vs12 x32)
- [T6R] T1v2_24_12 P=150 in=170 enc=136 in=170 S1=126 S2=138 Ls=23 pairs=[(94, 58), (59, 59), (60, 60), (61, 61)] tie=(True,True,True,True,True,True) Dx32match=False toks=[f5 c3 31 f5 4a c0] dists=[12, 24, 32] want slots 1v2 D24vD12 Dx32nomatch verdict=tok=4a REP1 D=24 mlen=4 rb=[32, 24, 12, 1] slots=(1,2)

# DONE. Selector 0xE05. All RAW, suffix decoded, lanes start 0.
Target: /usr/lib/libcompression.dylib enc=0x1963549d8 dec=0x1963095a4. scratch E05 1388428/65536. Same build as REPSLOTS.
Harness: repslots2a_probe.c + probe2a + parse2a.py + gen2a.py + tie0v1.py + tie1v2.py + run_rep3.py + run_ties.py + fix1v2.py. Raw: raw2a.log.

## Grid rep3 (Dt slot3, lit1 sep)
| Dt | L2 | L3 | L4 | L5 | L6 | L7 | L8 |
|---|---|---|---|---|---|---|---|
| 8 | LIT c0-term | 61 NEW | 62 NEW | 63 NEW | 64 NEW | 65 NEW | 66 NEW |
| 12 | LIT c0-term | 61 NEW | 62 NEW | 63 NEW | 64 NEW | 65 NEW | 66 NEW |
| 28 | LIT c0-term | 61 NEW | 62 NEW | 63 NEW | 64 NEW | 65 NEW | 66 NEW |
Toks: ea ea ea ea [61..66] c0. Dists [Dt,20,24,32,Dt]. rb [32,24,20,Dt] slot(Dt)=3. mlen=L lit=1.
Minima: rep3=INF all Dt (never L2..8). Fresh=3 (L2 lit, L3 new 0x61). Same as Dt20 (prior 0x21..0x26 lit0; ours 0x61..0x66 lit1, same kind).

## Grid ties exact (L4)
0v1 (want 0,1): 32vs28 42 REP0 D32 rb[32,28,1,1]; 28vs24 42 REP0 D28 rb[28,24,1,1]; 24vs20 42 REP0 D24 rb[24,20,1,1]; 32vs24 42 REP0 D32 rb[32,24,1,1]. Lower wins 4/4.
1v2 (want 1,2): 28vs20 4a REP1 D28 rb[32,28,20,8]; 24vs16 4a REP1 D24 rb[32,24,16,1]; 24vs12 4a REP1 D24 rb[32,24,12,1]; 28vs16 4a REP1 D28 rb[32,28,16,4]. Lower wins 4/4.
Method: 0v1 Ls=D1-1 S1@setup1start S0 gap (D-safe rep0); 1v2 Ls=D1-1 S1@laststart S2 inside, ult-equality (early D4/D8 pushed to slot3, harmless). No D4 late shift.

## Evidence lines
- info: probe2a info E00 323468/65536 E01 1372044/65536 E05 1388428/65536 E09 8728460/65536 E02/E0F 0/0.
- rep3: raw2a.log [0]..[20] all chk True cap True back True.
- 0v1: raw2a.log [T0]..[T3] slots (0,1) exact.
- 1v2: raw2a.log [T4],[T5],[T7] + [T6R] slots (1,2) exact; [T6] failed Dx-match (0v1v2, rep0 wins) superseded by T6R.
- round-trip: implicit via parse (C17-C20 hold, mlen=L, lit counts match tail16). No HUFFMAN (all modes 0).

## Unresolved
- rep3 L9+ at Dt8/12/28: only L2..8 probed (prior Dt20 to L32 never). INF inferred, not proven long.
- ties L5+: only L4 exact (0v1 diff4 max L4 full-gap; 1v2 diff8+ could do L5..7, not run).
- rep0 L2 isolated: still merged-backward-ext risk (prior known).
- HUFFMAN: all RAW (counts<=10). No lane-advanced suffix.
- levels: E05 only (prior E01 rep0-only, E09 same).
