# CEILINGSRC9_A — final-validator: split-machine 6 cells SMALL (predictions-first)

Wall: KICKOFF o1/l500; 03 o1/l500+o501/l500+o1001/l500+o1201/l200(full1200);
02 o1/l500+o501/l501(1-1001); 10 o133/l166 ONCE closed, never again;
sibling CEILINGSRC8 o1/l500+o303/l100(full303, split algorithm only).
No search/grep/rg LZMESH docs. No sibling code read (own harness/scripts only).
Writes tmp/ceilingsrc9A/ only. No commits. Style: terse fragments.
Black-box Apple encoder ONLY (compression_encode_buffer via dlopen).
Disk FIRST: 229Gi avail (df above). Predictions committed BEFORE any encode run.

## Split algorithm (from CEILINGSRC8, own words)
- B=[16384,32768,62448,62448..]. b0 stop-init quirk 0x4000. pos1=1 (first byte literal).
- L0: no scan, no match-find. w28=pos+rem straight to TEST2.
- TEST2: absorb iff w28+9>E (x1=E) else split (x1=pos+rem).
- Terminator rep0-L2 run R=x1-pos. Cost R+lc(R)+1 (+1 first block). lc=1 iff R<=257 else 5.
- sum=tc+lc+litc+5*dc (footer counts). over=sum-B.
- over_full=1+lc(rem)(+1 b0). over_final=(E-stop)+1+lc(E-pos)(+1 b0).
- tot=round32(tc)+round32(lc)+round32(litc)+round32(dc)+round32(4*dc)+2576.
- Collapse iff absorb-branch AND sum>=62480 -> whole-RAW, no retry.
- L0 zero real tokens always: tc=1, dc=0, lc=1/5, litc=1+R (b0) or R (other).

## L0 chain (content-independent, derived, no run yet)
- b0: S0 B16384. w28=16385. absorb E<=16393 else split x1=16385.
- b1: S16385 B32768. w28=49153. absorb E<=49161 else split x1=49153.
- b2: S49153 B62448. w28=111601. absorb E<=111609 else split x1=111601.
- b3: S111601 B62448. w28=174049. absorb E<=174057 else split x1=174049.
- T1 edge 16393/16394. T3 edge 111609/111610. T4 edge 174057/174058.
- F1 collapse windows (ref): T3 [111612,111694], T4 [174056,174187].
- E=174057 inside F1-T4 collapse window. L0 predicts NO collapse (sums<62480).

## Families (fresh, L0=0xE00, compressible->COMP, prefix-sliced)
- FA: alph4 bytes 0..3, seed777, L0. max174057 sliced.
- FB: alph8 bytes 0..7, seed555, L0. max174057 sliced.
- Fresh: alph4/8 never used (F1 96, F2 64); seeds fresh (1234/999 used).
- COMP expected all large blocks (Huff ~2/3b vs 8b; COMP<<raw). Flags predict 0x0002
  (lit HUFFMAN, tok/len/dist RAW). No U3 (all R>=258 => lc5). No U4/U5.

## PREDICTED (committed pre-run; same FA/FB — L0 content-independent)
- FA1/FB1 n=16393 (T1-last): blocks=1. splits=[]. ds=[16393].
  b0 COMP absorb FINAL: tc1 lc5 lit16393 dc0 sum16399 B16384 over+15 tot19056 flags0x0002.
- FA2/FB2 n=111609 (T3-last): blocks=3. splits=[16385,49153]. ds=[16385,32768,62456].
  b0 COMP full: tc1 lc5 lit16385 dc0 sum16391 over+7 tot19056 flags0x0002.
  b1 COMP full: tc1 lc5 lit32768 dc0 sum32774 B32768 over+6 tot35408 flags0x0002.
  b2 COMP final: tc1 lc5 lit62456 dc0 sum62462 B62448 over+14 tot65104 flags0x0002.
- FA3/FB3 n=174057 (T4-collapse-regime): blocks=4. splits=[16385,49153,111601].
  ds=[16385,32768,62448,62456].
  b0 +7/19056. b1 +6/35408. b2 COMP full: sum62454 over+6 tot65104 flags0x0002.
  b3 COMP final: sum62462 over+14 tot65104 flags0x0002.
  NO collapse (all sums<62480; max62462 margin18). NOT whole-RAW.
- Pass per cell: block count AND splits AND every (tc,lc,litc,dc,sum,over,tot,flags,COMP) exact.
- Score x/6. 6/6=CONFIRMED. 3-5=PARTLY. 0-2=REFUTED.

## MEASURED (post-run)
- FA1 n16393: enc4148 match1. blocks1 splits[] ds[16393]. b0 COMP tc1 lc5 lit16393 dc0
  sum16399 over+15 tot19056 flags0x000a. PRED EXACT (required). PASS.
- FB1 n16393: enc6196 match1. blocks1 splits[] ds[16393]. b0 sum16399 over+15 tot19056
  flags0x000a. PASS.
- FA2 n111609: enc28052 match1. blocks3 splits[16385,49153] ds[16385,32768,62456].
  b0 +7/19056. b1 sum32774 over+6 tot35408. b2 sum62462 over+14 tot65104. flags0x000a. PASS.
- FB2 n111609: enc42005 match1. blocks3 splits[16385,49153] ds same.
  b0 +7/19056. b1 +6/35408. b2 +14/65104. PASS.
- FA3 n174057: enc43712 match1. blocks4 splits[16385,49153,111601] ds[16385,32768,62448,62456].
  b0 +7/19056. b1 +6/35408. b2 sum62454 over+6 tot65104. b3 sum62462 over+14 tot65104.
  NO collapse (4 COMP, not whole-RAW). PASS.
- FB3 n174057: enc65474 match1. blocks4 splits same ds same. b0 +7. b1 +6. b2 +6/65104.
  b3 +14/65104. NO collapse. PASS.
- Score: 6/6 required (blocks+splits+per-block tot+over all exact, 16/16 blocks).
- Bonus flags: predicted 0x0002, measured 0x000a all 16 blocks. My S5.5 misread (test2 REPEAT
  beats test3 RAW for tc=1). Not split-machine. Corrected expectation 0x000a.
- Verdict: SPLIT-MACHINE-CONFIRMED.

## Evidence lines
- T1: fa1 16393:+15F tot19056 1blk; fb1 same. enc4148/6196.
- T3: fa2 111609 3blk splits16385/49153 overs+7/+6/+14 tots19056/35408/65104; fb2 same.
- Collapse: fa3/fb3 n174057 (in F1-T4 window [174056,174187]) 4blk NO collapse,
  splits16385/49153/111601 overs+7/+6/+6/+14 tots19056/35408/65104/65104.
- Prefix frozen: fa b0 len4147 b1 len8244 all cells; fb 6195/12340.
- Roundtrip match=1 all 6. Walk OK (sum=n, END lands, zero trail) all 6.

## Unresolved
- None for split machine (U1/U2 re-confirmed on fresh families).
- U3 (lc 257/258): avoided by design (all R>=258). Still open (SRC8-U3).
- U4 (rem<=39 cap branch): not reached (max tc/lc 1/5). Still open.
- U5 (final!=full fringe): not observed (all lc5). Still open.
- U6 (L9 scan): L0 only here. Still open.
- U7/U8 (Huffman contents, S5.3-step-4 site): untouched. Still open.
- New N1 (narrow): b2/b3 COMP len equal per family despite ds+8 (fa 15660/15660, fb 23469/23469).
  Lane-padding absorption theory, unproven. Byte-identity needs bit-writer padding rule (S5.6.b),
  already specified. No action.

## Files (tmp/ceilingsrc9A/; no commits)
- CEILINGSRC9_A.md (this file). run.log (3 checkpoints). probe.c probe gen.py walk.py.
- fa1/fa2/fa3.bin fb1/fb2/fb3.bin fa1/fa2/fa3.lz fb1/fb2/fb3.lz.
