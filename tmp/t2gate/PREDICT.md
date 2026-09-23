# T2GATE PREDICTIONS DECK — committed BEFORE any probe runs. zero encoder executions so far.

wall: clean-room. inputs: KICKOFF, 03-full, 02/1-1001, 10/133-298(one window), T2SRC.md. no LZMESH-doc search.
claim under test (T2SRC.md): T2 = L5 loop-exit pos>=cut WITH tail>=9 -> mid-Flush (b.hi NOT taken);
tail<=8 -> final-Flush absorb (b.hi TAKEN). B1 budget 0x8000 = 0x4000<<1 (no imm), B2+ clamp 0xF3F0.
cut = consumed+remaining-1. spend = len+lit+tok+5*dist.

## generator G (own, from T2SRC.md stated params; choice fixed here)
xorshift64*: s=0x12345; per byte s^=s>>12; s^=s<<25; s^=s>>27; s*=0x2545F4914F6CDD1D; byte=(s&7)+'A'.
note: +'A' vs raw is symbol bijection -> match structure + spend + block cuts invariant. low-3-bit
reading of "alph8" is the falsifiable part: A09/A10 exact-repro decides it.
selector 0xE05 all cells. NULL scratch. enc buf len+4096, dec buf len.

## verdict rule (pre-committed)
score = strict pred=meas on PRIMARY fields over 53 cells + GLOBAL-GHOST.
T2SRC-CONFIRMED iff (i) A09+A10 exact AND (ii) >=45/53 pass AND (iii) L1-L4 counts+taken pass
AND (iv) GLOBAL-GHOST holds AND (v) every cell dec==len && memcmp==0.
NUMBERS vs MECHANISM split: A09/A10+L-regvalues = NUMBERS (generator-sensitive);
sweep shape + tail rule + clamp windows + taken patterns = MECHANISM (generator-robust).
post-hoc re-analysis (if numbers miss) allowed for AUTOPSY ONLY, labeled POST-HOC, never rescored.

## (a) loop-exit boundary sweep A01..A19: len 31552..31570 unmutated. PRIMARY: nb + B2.
PREDICT b0+b1(raw)=31552; T2 pos=31552 cut=31551 (L-cells); tail=len-31552.
A01 31552 t0  -> nb2. B1==mid-foot (tok5510 len0 lit229). WEAK-subcase: empty-tail path.
A02 31553 t1  -> nb2. B0-ident(all A). lit=230.
A03 31554 t2  -> nb2. lit=231.
A04 31555 t3  -> nb2. lit=232.
A05 31556 t4  -> nb2. lit=233.
A06 31557 t5  -> nb2. lit=234.
A07 31558 t6  -> nb2. lit=235.
A08 31559 t7  -> nb2. lit=236.
A09 31560 t8  -> nb2. STRONG: B1(tok5511 len1 lit237 dist5404) spend32769=0x8000+1; B0spend16386=0x4000+2.
A10 31561 t9  -> nb3. STRONG: B1(tok5510 len0 lit229) spend in (0x8000,0x8000+16]; B2 raw9 (tag00 raw9).
A11 31562 t10 -> nb3. B2 raw10. B1 bytes == A10.B1.
A12 31563 t11 -> nb3. B2 raw11. B1 == A10.B1.
A13 31564 t12 -> nb3. B2 raw12. B1 == A10.B1.
A14 31565 t13 -> nb3. B2 raw13. B1 == A10.B1.
A15 31566 t14 -> nb3. B2 raw14. B1 == A10.B1.
A16 31567 t15 -> nb3. B2 raw15. B1 == A10.B1.
A17 31568 t16 -> nb3. B2 raw16. B1 == A10.B1.
A18 31569 t17 -> nb3. B2 raw17. B1 == A10.B1.
A19 31570 t18 -> nb3. B2 raw18. B1 == A10.B1. (raw: compr min 23 > raw 5+18=23? need strictly-smaller -> raw.)
ALL A: B0 bytes identical across A01..A19 (prefix causality S2.9.b). dec==len && MOK.
A01..A08 lit=229+t MEDIUM; tok in {5510,5511} len in {0,1} LOOSE (record exact).

## (b) tail rule under tail-region mutation B01..B08. mut=rotate byte +1 mod 8 in 'A'..'H'.
PREDICT nb preserved: tail bytes past lookahead do not move cut; count decided by tail>=9.
B01 31559 mut@31553 -> nb2. B02 31559 mut@31558(last) -> nb2.
B03 31560 mut@31553 -> nb2. B04 31560 mut@31559(last) -> nb2.
B05 31561 mut@31553 -> nb3 B2raw9. B06 31561 mut@31560(last) -> nb3 B2raw9.
B07 31562 mut@31553 -> nb3 B2raw10. B08 31562 mut@31561(last) -> nb3 B2raw10.
ALL B: dec==len && MOK. B2 tag00 raw_size=t regardless of content (compr 23+ > raw 5+t).

## (c) len-byte flip + early content mutation C01..C14.
C01 (31558,31559) -> noflip nb2/nb2. C02 (31559,31560) -> noflip nb2/nb2.
C03 (31560,31561) -> FLIP nb2->nb3. THE one-byte x3 flip of b.hi. +enc bytes == A09/A10 (determinism).
C04 (31561,31562) -> noflip nb3/nb3. C05 (31562,31563) -> noflip. C06 (31563,31564) -> noflip.
C07 31560 mut@0 -> nb2. C08 31560 mut@100 -> nb2. C09 31560 mut@15000 -> nb2. C10 31560 mut@20000 -> nb2.
C11 31561 mut@0 -> nb3. C12 31561 mut@100 -> nb3. C13 31561 mut@15000 -> nb3. C14 31561 mut@20000 -> nb3.
C07..C14 MEDIUM: rationale spend-neutral in random region (literal values only); miss => match-coverage finding.
ALL C: dec==len && MOK.

## (d) clamp D01..D07. lens 65536 100000 131072 200000 262144 524288 1048576.
EACH D: B0 bytes == A09.B0; B0spend 16386; B1 bytes == A10.B1; B1spend in (0x8000,0x8000+16];
every NON-FINAL compressed block k>=2: spend in (0xF3F0,0xF3F0+64] (clamp window, sticky);
B2spend < 0x10000 STRICT (unclamped-ghost killer: unclamped B2 budget would be 0x10000).
nb WEAK ranges: D01{2,3} D02{3,4} D03{3,4,5} D04{4,5,6} D05{5,6,7} D06{10..14} D07{20..28}.
ALL D: dec==len && MOK.
GLOBAL-GHOST (all black-box cells): zero non-final compressed blocks with spend in [0x10000,0x10000+64].

## (e) decode+MOK: embedded in every cell above (53/53) + S01 scratch control.
S01: ds(0xE05)=65536 es(0xE05)=1388428.

## (a-lldb) L1..L4 host 27.0. file base msh_encode_buffer 0x191752B40 (T2SRC).
loop-back b.ls file 0x191759528 (+2532); shared b.hi file 0x19175A940 (+7680).
regs assumed w28=pos w10=cut w9=pos+9 w3=len; taken from cpsr (b.ls: !C||Z; b.hi: C&&!Z).
site located live via TEXT pattern find (no slide assumption); count must be 1 each.
L1 31560 loop-back: hits=129 taken=128 (cpsr 0x80001000); falls=1: (w28=31552,w10=31551,cpsr 0x20000000).
L2 31561 loop-back: hits=130 taken=129; falls: (31552,31551) then (31557,93999).
L3 31560 shared: 2 hits: H1 NOT-taken (B0 mid), H2 TAKEN (B1 final absorb).
L4 31561 shared: 3 hits: N (B0 mid), N (B1 mid emit), T (B2 final raw9).
PRIMARY: hit counts + taken pattern. SECONDARY: reg values (generator+alloc sensitive).

cell count: A19+B8+C14+D7+S01+L4 = 53. plus GLOBAL-GHOST.
