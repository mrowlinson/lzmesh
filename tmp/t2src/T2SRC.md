# T2SRC — T2 B1-budget + 9-rule SOURCE sites. evidence + verdict.
wall: clean-room. read: KICKOFF, 03-full, 10/133-298(one window), T2TRIG.md. no search on LZMESH docs. no commits.
tools: nm, otool -l, llvm-objdump(TEXT), r2+pdg(decompile), lldb(own harness). Apple TEXT only; no __const dumps.
targets: (1) 26.5 sim libcompression-ios265-sim.dylib arm64 621syms sha5b66dd28 (OWN copy in this dir; vmaddr=fileoff, TEXTbase 0). (2) host 27.0 dyld-cache libcompression arm64e (lldb-live; slide 0x4BB6000; file=loaded-0x4BB6000; __text live [0x1963037C0,0x196368B8C) size 414668).
own harness: t2src_probe.c (xorshift64* seed0x12345 alph8; dlopen host; header walk per KICKOFF). linked twin t2src_probe_lldb (-lcompression) for lldb. pos controls every cell: ds=65536 es=1388428.
own adjacent pair (maps T2TRIG 31497/31498; BASE bytes unreadable w/o forbidden t2probe.c): 31560->nb2 (b1 last-foot tok5511 len1 lit237) / 31561->nb3 (b1 mid-foot tok5510 len0 lit229, b2 raw9). b0+b1=31552, +9=31561. B1 spend 32769 (+1 over 0x8000). B0 spend 16386 (+2 over 0x4000).

## verdict (terse)
- T2 trigger = L5 parser loop-exit when pos>=cut ([0xd4]=consumed+remaining-1, remaining=[0xcc] spent to budget) WITH tail>=9 -> shared-exit b.hi NOT taken -> mid-Flush emits B1, B2 starts. tail<=8 -> b.hi TAKEN -> final-Flush absorbs. one-byte len flip (x3 31560 vs 31561) flips b.hi. confirmed live both sites both cells.
- B1 budget 0x8000 has NO immediate anywhere (whole-TEXT 0x8000 census: 32 hits, 0 in Pal/Msh). computed: [0xc8] init 0x4000 -> lsl#1 per emit -> clamp 0xF3F0. chain B0 0x4000 -> B1 0x8000 -> B2+ 0xF3F0. confirmed live (br6/br7: 0x8000->0x8000, 0x10000->0xF3F0, 0x1E7E0->0xF3F0).
- accumulator = struct+0xcc (remaining), decremented per token (len -1, long-len extra -4, tok -1, lit -1/B); cut branch = L5 loop-back b.ls (+9/ccmp/cut triple) + shared-exit b.hi.
- 27.0 vs 26.5: same idioms/ids, blocks reordered (Flush budget-update at end; L5 loop first). register alloc differs (struct x21 vs x19; clamp Rd w8 vs w9). all offsets identical.

## evidence S1: budget init/double/clamp + accumulator (static)
26.5 pal_encode_buffer init (struct x19=sp+0x38):
- 0x1bc5c 0F022400 movi.2s v0,#0x40,lsl#8 (lanes 0x4000); 0x1bce4 FD0083E0 str d0,[sp,#0x100] -> [0xc8]=[0xcc]=0x4000; 0x1bcd0 B9010FEC str w12,[sp,#0x10c] -> [0xd4]=0x4000; 0x1bbbc str xzr,[sp,#0x110] -> [0xd8]=0.
26.5 PalEncoderFlush double/clamp (post-emit):
- 0x1dc48 B940CA68 ldr w8,[x19,#0xc8]; 0x1dc4c 531F7908 lsl w8,w8,#1; 0x1dc50 529E7E09 mov w9,#0xf3f0; 0x1dc54 6B09011F cmp w8,w9; 0x1dc58 1A893108 csel w8,w8,w9,lo; 0x1dc6c stp w8,w8,[x19,#0xc8] (budget+remaining); 0x1dc70-78 [0xd0]=[0xd8]=pos,[0xd4]=budget+pos.
host msh_encode_buffer init (struct x21): +300 0x191758C6C 52880009 mov w9,#0x4000; +304 0x191758C70 B9010FE9 str [0xd4]; +308 0x191758C74 0F022400 movi; +312 0x191758C78 FD0083E0 str d0 (loaded +0x4BB6000).
host MshEncoderFlush double/clamp: +2284 0x19175B388 529E7E08 mov w8,#0xf3f0; +2288 0x19175B38C B940CA69 ldr w9,[x19,#0xc8]; +2292 0x19175B390 531F7929 lsl; +2296 0x19175B394 6B08013F cmp w9,w8; +2300 0x19175B398 1A883128 csel w8,w9,w8,lo; +2320 stp [0xc8]; +2324-2332 [0xd0]/[0xd4]/[0xd8].
L5 accumulator decrements (struct+0xcc=[sp,#0x104]):
- host: +1716 0x1917591F4 5100054A sub#1 (len); +1724 0x1917591FC 7103FD3F cmp#0xff; +1728 b.lo (long-len skip); +1760 0x191759220 5100114A sub#4 (long-len ext); +1820 0x19175925C 51000529 sub#1 (tok); +1840 0x191759270 7140115F cmp max,#0x4000 (tok-cap); +1844 1A9F312A csel; +1848 0B08014A add; +1852/+1856 str [0xcc]/[0xd4].
- 26.5 mirror: 0x1c6d8 5100114A sub#4; 0x1c710 51000529 sub#1; 0x1c724 7140115F cmp#0x4000; 0x1c728 1A9F312A; 0x1c72c 0B08014A; 0x1c730/0x1c734 str. (len -1/-4 pair above 0x1c6cc not isolated; host fully mapped.)
cut-pos write (Flush, shared): 26.5 0x1db20 7140117F cmp w11,#0x4000; 0x1db24 csel; 0x1db28 add; 0x1db2c str [0xd4]. host +232 0x19175AB84 7140117F (same 4-insn shape).
emit gate (Flush): 26.5 0x1db58 713D011F cmp w8,#0xf40 (spend>>4<=3904 else -1). host +288 0x19175ABBC 713D011F.

## evidence S2: cut branch + 9-rule (static census, L5 path; w28=pos w10=cut w9=pos+9 w3=len)
26.5 (PalEncoder range 0x1bb68-0x1e384):
- L5 loop-back: 0x1c9cc 11002789 add w9,w28,#9; 0x1c9d0 6B0A039F cmp w28,w10; 0x1c9d4 7A433122 ccmp w9,w3,#2,lo; 0x1c9dc 54FFC609 b.ls->0x1c29c; fall 0x1c9e0 b->0x1cccc.
- shared exit: 0x1d900 6B03013F cmp w9,w3; 0x1d904 540002E8 b.hi->0x1d960(final Flush); fall mid-Flush 0x1d940; cap gate 0x1d91c 71009D5F cmp#0x27 / 0x1d920 5288000B mov#0x4000 / 0x1d924 7A4BC122 ccmp.
- outer gate: 0x1bd80 add / 0x1bd84 cmp / 0x1bd88 b.hi->0x1d960.
- sibs: L1 loop-back 0x1c26c-0x1c278 (->0x1be94); L0 add-only 0x1c28c (->shared); L9 loop-back 0x1d8f0-0x1d8fc (->0x1d020). L1/L9 verified via decompile dispatch (EncBuf.pdg:5->0x1c29c, 9->0x1d020, 1->0x1be94, 0->shared).
host file addrs (msh_encode_buffer file 0x191752B40; MshEncoderFlush file 0x191754A9C):
- L5 loop-back: +2520 0x191759518 11002789 add; +2524 0x19175951C 6B0A039F cmp; +2528 0x191759520 7A433122 ccmp; +2532 0x191759524 54FFC569 b.ls->+656(0x191758A50); fall +2536 0x191759528 140003D5 b->+6460->shared.
- shared exit: +7676 0x19175A93C 6B03013F cmp; +7680 0x19175A940 540003A8 b.hi->+7796(final-Flush prologue; mid-Flush call +7740 file 0x19175A97C, final-Flush call +7804 file 0x19175A9BC); cap gate +7700 0x19175A958 71009D5F / +7708 0x19175A95C 5288000B / +7712 0x19175A960 7A4BC122.
- outer gate +568/+572/+576 (b.hi->+7796); L0 add-only +644 (->shared +7676).
- sibs: L1 loop +6652 back +7672 (add +7660); L9 loop +4136 back +6456 (add +6444). dispatch: w5==1->+6652, ==5->+652, ==9->+4136, ==0->+632(L0). (initial positional map swapped L5/L9; corrected via dispatch decode + L9-back-edge 0-hit negative control expC.)
distinguished NON-9-sites: cmp w5,#9 level/hash-sel (26.5 0x1bc6c/0x1bdb0; host +324/+616); cmp#8 pack-loop skip (Flush 26.5 0x1dda4); tok-cap cmps#0x4000 x3 (26.5 0x1c24c/0x1c724/0x1d4a4; host +1840/+5316/+7636) — S5.4.c, never fires (max tok 10476 <16384); Flush output-space add#9 (26.5 0x1db68; host Flush+304).

## evidence D1: doubling live (expA br6/br7; MshEncoderFlush+2296/+2320)
- B0 emit (both runs): x9=0x8000(0x4000<<1) x8=0xF3F0 -> new x8=0x8000. B1 budget confirmed, no imm.
- B1 emit (both): x9=0x10000(0x8000<<1) -> new 0xF3F0 (clamp path).
- B2 emit (run B): x9=0x1E7E0(0xF3F0<<1) -> new 0xF3F0 (clamp).
- emit-gate br9 x8: B0 0x400 (16386>>4), B1 0x800 (32769>>4), B2 0x0. cap-cmp br8 x11: B1 0x1587=5511, B2 2 (both <<0x4000; absent on mid-Flushes = append skipped, w1<=[0xd8]).

## evidence D2: cut + 9-rule live (expA br3/br4/br5; shared +7676/+7680; expD br2/br3/br4; L5 +2532)
run 31560 (nb2): loop-back 129 hits pos31001->31552 (128 taken, cpsr 0x80001000 N.Cclr); fall#1 pos31552 cut31551 (pos>cut CUT; cpsr 0x20000000 Cset). shared: x9=9429/31560/pos9420 -> NOT-taken(mid,B0); x9=31561/31560/pos31552 -> TAKEN(final,B1 absorbs tail8).
run 31561 (nb3): loop-back 130 hits, 129 taken, falls: (31552,cut31551 CUT,identical) -> shared 31561<=31561 NOT-taken -> mid-Flush B1 emits 22132, B2 starts (cut 93999=31552+62448-1); (31557,cut93999 TAIL pos+9=31566>31561) -> shared TAKEN -> final-Flush B2 raw9.
prefix-identity: first3 loop-back hits bit-identical exc x3 (31001/31756/31010...). L9 back-edge 0 hits (expC) while L5 hot. entry x5=5 x3=len both runs.

## decompile (1:1, this dir only, uncommitted)
Flush.pdg (419 lines, PalEncoderFlush): append paths, [0xd4]=[0xd8]+(rem-1 or 0 on cap), emit gate spend>>4<0xF41, raw([0x30]<0x100)/compressed select, 4x AppendStream, footer 5xu16 (modes,tok[0x60],len[0x50],lit[0x40],dist[0x70]), budget double/clamp lines 393-406.
EncBuf.pdg (1609 lines, pal_encode_buffer): prologue/init, level dispatch (0/1/5/9), L1/L5/L9 loops, loop-back bounds (lines 163,375-390,782,792-793,1251,1331-1332,1473-1474,1597), Flush calls, raw-fallback + 0xFF terminator.
host: full lldb disasm host_enc.log (msh_encode_buffer/MshEncoderFlush/MshEncoderAppendStream) + site map above. r2 pdg on host impossible (no standalone file; cache extract malformed).

## port-harness MUSTs
- budgets: [0xc8] init 0x4000; per emit: min(b<<1, 0xF3F0). NO 0x8000 constant exists; ports must compute. B1=0x8000 exact.
- cut: parse while pos<[0xd4] AND pos+9<=len (unsigned, BOTH conds, loop-back AND shared-exit recheck). [0xd4]=consumed+remaining-1 ([0xcc]-1), or consumed+0 if tok>=0x4000 or len>=0x4000.
- 9-rule: trailing<=8 absorbed (final-Flush path), >=9 splits (mid-Flush path). applies at T2 AND T3 AND B2-end (loop-back tail exit at 31557).
- Flush call arg w1: mid = [0xcc]+[0xd8] gated ([0xcc]>0x27 AND maxcounts<=0x3FFF else +0); final w1=len. append skipped if w1<=[0xd8].
- emit gate: (len+lit+tok+5*dist)>>4 <= 3904 else Flush returns -1 (refuse). raw select [0x30]<0x100.
- footer order u16: modes, tok, len, lit, dist. modes = orr(AppendStream rets <<0/3/6/9).
- level dispatch on 6th arg (0/1/5/9 select loops; else return 0). L0: pos=[0xcc]+[0xd8] direct to shared exit.
- per-token [0xcc] weights EXACT values unresolved (see U1) — ports must derive from spend identity, not from these notes.

## unresolved
- U1 per-token decrement weights (dist path cost not isolated; totals consistent w/ spend=len+lit+tok+5*dist but path-level proof needs token trace).
- U2 26.5 L5 len-store -1/-4 pair exact addrs (host +1716/+1760 firm; 26.5 mirror above 0x1c6cc unisolated).
- U3 T1 (b0->b1) cut regs (only B1-cut traced; same branch, different budget — trivially extendable, not run).
- U4 T3 cut (same branch, budget 0xF3F0; not traced live).
- U5 cap branches (tok/len 0x4000) never-taken confirmation beyond corpus (max tok 10476; adversarial untested — matches T2TRIG U1).
- U6 L0/L1/L9 loop-back live confirmation (L1/L9 addrs firm statically; only L5 traced + L9 0-hit control).
- U7 emit-gate refusal (-1) path live trigger (spend>62479 unreached; all emits pass).

## files (this dir ONLY)
T2SRC.md(this); CHECKPOINT1/2.md; t2src_probe.c, t2src_probe, t2src_probe_lldb; cells_own.log scan1.log; nm265.txt text265.txt pal_encode_buffer.txt PalEncoderFlush.txt PalEncoderAppendStream.txt Flush.pdg EncBuf.pdg (+errs); host_enc.log lldb_dispatch(_full).log lldb_bytes.log; exp{1,2,A,B,C,D}.lldb smoke{,_lldb,2}.lldb exp{A,B,C,D}.log smoke_lldb.log smoke2_lldb.log; libcompression-ios265-sim.dylib (OWN Apple copy, sha5b66dd28) host-out/(malformed extract, nm-dead, kept as failure evidence).
