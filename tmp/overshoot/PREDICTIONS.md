# OVERSHOOT PREDICTIONS — committed pre-run

Wall: KICKOFF o1/l500; 03 o1/l1000+o1001/l1000(full1200); 02 o1/l500+o501/l501(1-1001); 10 o133/l166 ONCE closed; sibling 9A o1/l1000(full93, formulas only). No search LZMESH docs. Own harness/parser only. Writes tmp/overshoot/ only. No commits.
Disk: 211Gi avail (df pre-run). Terse fragments.
Formulas (from 9A, own words): B=[16384,32768,62448..]. pos1=1. w28=pos+rem. TEST2 absorb iff w28+9>E else split x1=pos+rem. R=x1-pos. lc=1 iff R<=257 else 5. sum=tc+lc+litc+5*dc. over=sum-B. tot=r32(tc)+r32(lc)+r32(litc)+r32(dc)+r32(4*dc)+2576. r32(0)=0 else ceil32. Collapse iff absorb AND sum>=62480. L0: tc1 dc0 lc1/5 litc1+R(b0)/R.
Chain L0: S0=0 w2816385 T1last16393 x16385; S16385 w49153 T2last49161 x49153; S49153 w111601 T3last111609 x111601; S111601 w174049 T4last174057 x174049; S174049 w236497 T5last236505 x236497; S236497 w298945 T6last298953.
Full: b0 sum16391 over+7 tot19056; b1 sum32774 over+6 tot35408; b2+ sum62454 over+6 tot65104.
Tiny final R9: sum11 tot2672 over-32757(B32768)/-62437(B62448).
Flags BONUS (not overshoot): large litc alph256 predict 0x0008 (lit RAW) accept 0x000a; large alph2/4/16 predict 0x000a accept 0x0008; litc<=10 predict 0x0008. Over/tot unaffected.
Collapse: predict NO collapse all 60 (L0 sums<62480 max62462; L1/L5 incompressible same; compressible sums smaller).
Enc size: not predicted (entropy). Record only.
MOK: decode match=1 + walk sum=n END-zero-trail every cell.

## Group A — T1..T5 last/split, alph256 seed7777, L0/L1/L5 (30 cells, all predict L0 chain, incompressible no-match)
Gen: bytes 0..255 uniform rand seed7777, prefix-sliced to n. Lvl 0xE00/0xE01/0xE05.

A01 n16393 L0: 1blk ds[16393]. b0F sum16399 over+15 tot19056 flags0x0008/0x000a.
A02 n16393 L1: same as A01.
A03 n16393 L5: same as A01.
A04 n16394 L0: 2blk ds[16385,9]. b0 +7/19056. b1F sum11 over-32757 tot2672 flags0x0008.
A05 n16394 L1: same as A04.
A06 n16394 L5: same as A04.
A07 n49161 L0: 2blk ds[16385,32776]. b0 +7/19056. b1F sum32782 over+14 tot35440.
A08 n49161 L1: same as A07.
A09 n49161 L5: same as A07.
A10 n49162 L0: 3blk ds[16385,32768,9]. b0 +7 b1 +6/35408 b2F 11/-62437/2672.
A11 n49162 L1: same as A10.
A12 n49162 L5: same as A10.
A13 n111609 L0: 3blk ds[16385,32768,62456]. b0+7 b1+6 b2F sum62462 over+14 tot65104.
A14 n111609 L1: same as A13.
A15 n111609 L5: same as A13.
A16 n111610 L0: 4blk ds[16385,32768,62448,9]. b0+7 b1+6 b2+6/65104 b3F 11/-62437/2672.
A17 n111610 L1: same as A16.
A18 n111610 L5: same as A16.
A19 n174057 L0: 4blk ds[16385,32768,62448,62456]. b0+7 b1+6 b2+6 b3F+14/65104.
A20 n174057 L1: same as A19.
A21 n174057 L5: same as A19.
A22 n174058 L0: 5blk ds[16385,32768,62448,62448,9]. b0+7 b1+6 b2+6 b3+6 b4F-62437/2672.
A23 n174058 L1: same as A22.
A24 n174058 L5: same as A22.
A25 n236505 L0: 5blk ds[16385,32768,62448,62448,62456]. b0+7 b1+6 b2+6 b3+6 b4F+14/65104.
A26 n236505 L1: same as A25.
A27 n236505 L5: same as A25.
A28 n236506 L0: 6blk ds[16385,32768,62448,62448,62448,9]. b0+7 b1+6 b2+6 b3+6 b4+6 b5F-62437/2672.
A29 n236506 L1: same as A28.
A30 n236506 L5: same as A28.
PASS A: blocks+splits+every(sum,over,tot) exact. Flags bonus. NO collapse. MOK.

## Group B — fixed n100000 alph sweep seed4242 L0/L1/L5 (15 cells)
L0 chain n100000: 3blk ds[16385,32768,50847]. b0+7/19056 b1+6/35408 b2F sum50853 over-11595 tot53488 (r32 litc50848). NO collapse.
Gen: alphA bytes 0..A-1 uniform rand seed4242. A=2,4,16,64,256.

B01 n100k a2 L0: predict L0 chain exact (+7/+6/-11595 tots19056/35408/53488).
B02 n100k a2 L1: PREDICT DEVIATION (matches, compressible). Splits!=[16385,49153]. tc>1 dc>0. sum/over/tot differ. over=sum-B by def holds, value unpredicted. PASS if deviation + root-caused term + MOK.
B03 n100k a2 L5: same DEVIATION as B02.
B04 n100k a4 L0: L0 chain exact.
B05 n100k a4 L1: DEVIATION (same shape as B02).
B06 n100k a4 L5: DEVIATION.
B07 n100k a16 L0: L0 chain exact.
B08 n100k a16 L1: DEVIATION (fewer/weaker matches than a2 but still deviation likely; if no deviation then L0 chain exact also PASS + note).
B09 n100k a16 L5: same as B08.
B10 n100k a64 L0: L0 chain exact.
B11 n100k a64 L1: predict L0 chain exact (incompressible, no 9B matches likely; if deviation then root-cause, still MOK).
B12 n100k a64 L5: same as B11.
B13 n100k a256 L0: L0 chain exact.
B14 n100k a256 L1: L0 chain exact.
B15 n100k a256 L5: L0 chain exact.
Flags: L0 a2/4/16 large predict 0x000a; a64/256 large predict 0x0008 (accept either). Deviation cells flags unpredicted.

## Group C — fixed n174057 seed sweep alph256 L0/L1/L5 (9 cells, all predict T4-last chain)
L0 chain n174057: 4blk ds[16385,32768,62448,62456] overs+7/+6/+6/+14 tots19056/35408/65104/65104.
Gen: alph256 uniform rand seeds 111/222/333.

C01 s111 L0: T4-last exact.
C02 s111 L1: same.
C03 s111 L5: same.
C04 s222 L0: same.
C05 s222 L1: same.
C06 s222 L5: same.
C07 s333 L0: same.
C08 s333 L1: same.
C09 s333 L5: same.
PASS C: seed-independence (same splits/sums/overs/tots across seeds) + MOK. Flags 0x0008 (accept 0x000a).

## Group D — fixed n20000 alph2/256 seed8888 L0/L1/L5 (6 cells)
L0 chain n20000: 2blk ds[16385,3615]. b0+7/19056 b1F sum3621 over-29147 tot6256 (r32 litc3616). NO collapse.
Gen: alphA uniform rand seed8888.

D01 a2 L0: L0 chain exact.
D02 a2 L1: DEVIATION (matches). Splits!=[16385] likely or same splits but tc>1/dc>0? Root-cause. MOK.
D03 a2 L5: DEVIATION same.
D04 a256 L0: L0 chain exact.
D05 a256 L1: L0 chain exact.
D06 a256 L5: L0 chain exact.

## Score
60 cells total. Exact-predict 52 (A30+B07+C09+D04? recount: A30 exact, B exact B01,B04,B07,B10,B11,B12,B13,B14,B15=9, C9 exact, D exact D01,D04,D05,D06=4; total exact=30+9+9+4=52). Deviation-predict 8 (B02,B03,B05,B06,B08,B09,D02,D03; B08/B09 soft).
Verdict: OVERSHOOT-EXACT x/52 on exact set + deviation catalog 8. Every claim pred=meas + enc/dec + transcript. Logs run.log.
Checkpoint: predictions file mtime precedes any .bin/.lz creation (ls -l proof in run.log).
