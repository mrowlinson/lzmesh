# Q1FINDER4 — static-closer (Q1FINDER3 UNPROVABLE + CHAOS)

Style: terse fragments. Numbers first. Every claim addr+bytes+transcript+cells.
Scope: Apple codec only. Own harness qh4.c + builders q4lib.py (reimpl, no copy).
Targets: 26.5 sim Pal (fileaddrs, xxd) + host 27.0 Msh (runtime addrs, lldb; slide 0x4EBC000 this boot; file=runtime-0x4EBC000).
Artifacts: tmp/q1finder4/ (qh4.c, q4lib.py, inputs/, out/, logs/).

## Provenance

- Harness qh4.c (dlopen /usr/lib/libcompression.dylib, dlsym, no Apple headers). Built xcrun clang -O2.
- Smoke byte-exact: empty->ff; A->00 01 00 00 00 41 ff; AB->00 02 00 00 00 41 42 ff. det=1 all.
- dec_scratch(E05)=65536, enc_scratch(E05)=1388428. Host base 0x196303000 (this boot).
- Sim26.5: 621 syms (431t 101s 54T), __text371132 __const485569 __cstring311, sha5b66dd28...f7d54e. Pal Msh-shape.
- Host27.0 lldb resolves 7 Msh funcs (msh_encode_buffer __text+45952 etc). No data syms via lookup; dis annotates maxDistance.
- Cells: own builders (xorshift64 filler, island+guards+helpers). Analogous to Q1FINDER3 (exact q3lib bytes forbidden). ~40 cells. All ACCEPT, match=1, det=1.
- Solver q4lib.py (S2 walk + S3.9/3.10/3.11/3.12 + S4.1 + S4.4.b clamp eff0 + brute tot<=12). RAW/REPEAT only. HUFFMAN->mark.

## Static core (both builds, identical logic)

- Hash triple (L5/L9): C1=0x995d97cb4c1db100, C2=0x97cb4c1db1000000, C3=0x3779b100 (u32).
  Pal file 0x1bd44 (36B): 07 20 96 d2 a7 83 a9 f2 67 f9 d2 f2 a7 2b f3 f2 1e 20 b6 d2 be 83 c9 f2 7e f9 f2 f2 18 20 96 52 38 ef a6 72.
  Host rt 0x19630ed2c (48B): 07 20 96 d2 a7 83 a9 f2 67 f9 d2 f2 a7 2b f3 f2 1e 20 b6 d2 be 83 c9 f2 7e f9 f2 f2 2f b6 a3 d2 8f 69 d9 f2 ef b2 eb f2 01 20 96 52 21 ef a6 72.
  (x7/x30 same; short w1 host vs w24 Pal, same const; x15 L1 const 0x5d97cb4c1db10000 host.)
- Hash muls (L5 site1): h1=(u64*C1)>>(64-hb), h2=(u64*C2)>>(64-hb), h3=(u32*C3)>>20.
  Pal 0x1c434 (28B): 88 6a 69 f8 0a 7d 07 9b 4d 25 d9 9a 0a 7d 1e 9b 4e 25 d9 9a 0a 7d 18 1b 4f 7d 14 53.
  Host 0x19630ef70 (24B): 0a 7d 07 9b 4d 25 d9 9a 0a 7d 1e 9b 4e 25 d9 9a 0a 7d 01 1b 4f 7d 14 53.
- hash_bits=min(cap, floor(log2(N+1))+5), cap 18 (L<9) / 21 (L9). Pal 0x1bc64-98 (mov21/18, cmp9, csel, add1, clz, sub36-, cmp, csel).
  Table main 2^hb u32 (bzero 4<<hb), short 4096 u32 (bzero 0x4000). Shift w25=64-hb.
- Single-head (no chain): 3 ldr (2 long [x4/x5] + 1 short [x2/x4]), no next-ptr walk. Bound=1.
  Host +1096-1104: ldr w12,[x4,x13,lsl2]; ldr w11,[x4,x14,lsl2]; ldr w10,[x2,w15,uxtw2].
- Prefix checks: 7B (tst 0xffffffffffffff) -> +1868; 5B (0xffffffffff) -> +1940; 3B (0xffffff) -> extend else no-match +2500.
  Host +1208/1220/1232. Pal 0x1c4c8/0x1c4d4/0x1c4e0 same masks.
- Filter maxDistance[min(len,6)]: [0,0,0,4096,65536,1048576,0x80000000,0].
  Pal file 0x7b4c0 (32B): 00*12 00 10 00 00 00 00 01 00 00 00 10 00 00 00 00 80 00 00 00 00.
  Host rt 0x196368c24 (32B): same bytes (lldb31). Reject if dist>=max (b.hs no-match).
  Code Pal 0x1c7dc (20B): ea 02 00 f0 4a 01 13 91 49 59 69 b8 9b 03 0b 4b 7f 03 09 6b.
  Host 0x19630f320 (12B): ca 02 00 b0 4a 91 30 91 49 59 69 b8 (annotated MshFilterMatch.maxDistance).
- Rep tables (decode CopyFirst16): rep_distance 16B 00 11 12 12 14 14 12 15 18 12 14 16 18 1a 1c 1e (Pal 0x7b46c);
  rep4 00 05 06 06 08 05 06 07 08 09 0a 0b 0c 0d 0e 0f (0x7b47c); rep8 00 09 0a 09 0c 0a 0c 0e 10 09 0a 0b 0c 0d 0e 0f (0x7b48c).
  Host addrs via code refs (no data syms); bytes assumed same (Pal->Msh rename, filter identical; rep bytes not dumped on host - open).
- Lazy: backward-ext (byte-1 eq -> ext=(clz(XOR|1)/8) capped min(ext,avail), max7 via orr#1, take immediately);
  len>39 take; cost=36-clz(dist+7)=bitlen+4 (Pal 0x1c848, host 0x19630f390 24B: a9 1e 00 11 29 11 c0 5a 8a 04 80 52 49 01 09 4b bf 02 00 71 e9 03 89 1a);
  rep0@+1 (2B chk), hashed@+1, rep0@+2; 4x weighting (add w12,w13,w12,lsl2 host +2648) +4 penalty (add #4 +2652). +8 (for +2) not isolated (time).
  Len39 Pal 0x1c834 (12B): 1f 9d 00 71 8d 00 00 54 f5 03 1c aa. Host 0x19630f37c (20B): 1f 9d 00 71 8d 00 00 54 fa 03 1c aa fb 03 08 aa da fe ff 17.
  Ext-take host 0x19630f4e8 (28B): 5f 01 09 6b 49 31 89 1a 28 01 08 0b 9c 03 09 4b fa 03 1c aa fb 03 08 aa a8 cf ff 35.
- Skip predicate (no-match): pos += 1+(pending_lits>>8). Pal 0x1c9c0 (16B): 89 03 08 4b 93 23 49 0b 7c 06 00 11 89 27 00 11.
  Host 0x19630f504 (32B): e8 13 41 b9 ea 0f 41 b9 89 03 08 4b 93 23 49 0b 7c 06 00 11 89 27 00 11 9f 03 0a 6b 22 31 43 7a.
- Levels: L0 no-hash (x5=0 -> tables NULL, literals only); L1 single-hash x15 + no lazy; L5 triple+lazy; L9 triple+lazy+full@+1.
  Dispatch host 0x196354b18 (32B): 48 03 38 51 1f 25 00 71 29 00 80 52 28 21 c8 1a 69 44 80 52 08 01 09 0a 04 99 40 7a a1 06 00 54.
  Mask 0x223 (bits 0,1,5,9) -> selectors E00/E01/E05/E09. Level=x5&0xff to msh (lldb10 x5=5).
- Budget (Flush): start 0x4000, double, cap 0xf3f0; reject (tok+len+lit+5*dist)/16>0xf40; caps tok/len<0x4000 gate.
  Host 0xf40 0x196310ba0 (32B): 63 42 40 b9 29 01 03 0b 28 01 08 0b 69 72 40 b9 29 09 09 0b 08 01 09 0b 08 7d 04 53 1f 01 3d 71.
  Host cap 0x196311388 (20B): 08 7e 9e 52 69 ca 40 b9 29 79 1f 53 3f 01 08 6b 28 31 88 1a.
  4x MshEncoderAppendStream calls (Flush +852/876/900/924). Token spend formula (S5.4.b) site not isolated (open).
- AppendStream (per-substream, NOT hash): calls HuffmanBufferEncodeIO; returns 0 (RAW/memcpy), 1 (REPEAT/strb), 2 (HUFFMAN).
  Pal 0x1e2cc 184B (r2 clean log). Host MshEncoderAppendStream __text+56448 (not disassembled fully - same shape assumed).
- Fetch (decode, NOT bit-reader): 3 modes (0 memcpy RAW, 1 memset REPEAT, 2 HuffmanBufferDecodeIO HUFFMAN).
  Pal 0x1ba50 224B. Host 0x19630ea28 (lldb31 dis: cmp w4,2/1, cbnz; Fetch->HuffmanBufferDecodeIO +212).
- Scratch sizes: L0 0x4ef8c; L1 0x14ef8c; L5 0x152f8c=1388428; L9 0x800000+... (host dis lldb31 tail; Pal 0x1bb30 clean log).
- 9x u32 1 arrays (Pal 0x7b448 + 0x7b49c, no syms; ldp q loads at encode 0x1bc4c/decode 0x1aca8): purpose open (chain/init? - not recent[4]; 9 not 4).

## Verdicts per Q1FINDER3 UNPROVABLE

- U1-family CLOSED-STATIC. Hash exact (triple+single, consts above, shift 64-hb/20, tables 2^hb/4096, bound1, skip predicate).
  OVERTURN named site: hash in msh_encode_buffer (+1072 host / 0x1c434 Pal), NOT MshEncoderAppendStream (Append=substream coder).
  lldb: lldb10 (x8=0x244932249 word, x25=47, x7=C1, lr=C2, x1=C3 at pos1040); lldb11 (x13=120850=h1, x14=34378=h2 exact).
  Cells: U1a-K4 LIT vs K5 S (thresh K5 ours vs K6 Q1F; P-dependent: K3@P200, K5@P1000); occupancy lt8k 4522 (K4) vs 6064 (K5) (logs/q4-occupancy.log); buckets short@322976 main@339360 (N8000 hb17) with P=1040 at 3 offs (333100/476872/822760), idx math exact (logs/q4-bucket.log).
- U2-chain CLOSED-STATIC. No chain: 3 single-heads + 3 reps + filter/lazy/ext select. Slots=6, not 16. Winners all among heads/reps.
  far44 second-near: candidates 972/972/972 (all heads second-near Q, near 988 covered/never inserted) -> d28 new (lldb18).
  far40 near-rep: hash skipped (rep hit, lldb19 never hits hash at pos1000), recent [16,12,1,1], x21=-1 rep, sel1 d12 (lldb15/17).
  Far-steal (d500): not reproduced (ours FARSTEAL d12 near-wins, last-head-wins); Q1FINDER3 d500 implies near-covered (same mechanism as far44 972), exact cell open (filler-dependent).
  Cells: U2gap0-far40 S d12 rep tc10 / far44 S d28 new tc11; g1 d13, g2 d14, g4 d16, g8 d28 (matches Q1F pattern incl gap8 anomaly).
- U3 CLOSED-STATIC (mechanism; closed-form=encoder simulation, note). Bands via site1-miss + ext-reach + skip + recent.
  P1040 S: site1 miss at 1040 (long buckets 0, lldb11/12 -> +2500 no-match), backward-ext2 from 1042 (x9=2,x8=12,x28=1040, lldb13) -> d12 L12.
  P1039 LIT: no ext to 1039 (lldb14 never hits, next call), stays LIT. 1B edge=ext-reach (guard-gated).
  Cells: U3-P1039 LIT vs P1040 S (1B edge, ours flipped vs Q1F take/skip but sharp); occupancy 6102 vs 6088 (same, bucket-order not count).
- U5-absolute STILL-OPEN (budget closed, absolute separation blocked). Budget: double/cap/0xf40/0x4000 confirmed (addrs/bytes above; lldb21: x8=491<=3904 pass, dist=2; x9=0x8000 doubled from 0x4000, cap 0xf3f0).
  Blocks: (a) token-spend site (S5.4.b lit+len+1 +5new, stop lit_pos+budget) not isolated (time, 1-2h); (b) split-before-P needs prefix-len sweep (vary prefix 0..20K step500 x rand/zeros/period4 to land split at P-1000; ~120 cells + parser, time). Opposite (absolute-skip + block-off-take) not achieved (all bi0, like Q1F).
  Cells: single-block only (N8000 nb1). No multi-block prefix cells run (open).
- U6-short CLOSED-STATIC (skip-over, not filter/cost). K6 P2000: pos2000 never visited (lldb23 hash never hits; lldb22 filter never hits); skip 1998->2006 over P (x28=1998,x19=2005,lits1990>>8=7, lldb24). Pending lits from Q-divergence (K6 vs K12 at Q976).
  K12 S via ext2 (x28=2000,x9=2,x8=12, lldb26), not direct hash (7B path never hits at 2000, lldb25). Filter (len6->max2G) would pass but never reached.
  Cost +4 (not +5; S5.8.a discrepancy note) + 4x/+4 confirmed static; +8 + cost-path lldb open (our cells took ext/skip, not lazy-cost; need non-ext len<=39 cell, time).
  Cells: U6s-P2000-K6 LIT tc4 vs K12 S tc8; P3000/5000 K12 LIT (pos flips, like Q1F U6-pos).
- U8-lane STILL-OPEN (index/direction/tables/sites done; bit-impl + LUT-shape blocked by time).
  Closed: lane index S3.3 on HUFF1 (ib6, isz6, payload117, lanes[36,13,14,12,10,12,10]+10=117; logs/q4-lane.log);
  direction forward (lldb29: payload-start hit before end, via Fetch+216 -> HuffmanBufferDecodeIO+120; ANS ruled out);
  tables extent (dscr changed 8599B, 0-10607; buffers 8032 + HUFFMAN_SCRATCH 2576 =10608);
  Fetch 3 modes + Fetch->HuffmanBufferDecodeIO (lldb31); sites 4 distinct on first 8B (+2448/+2696/+2776/+2812, lldb30).
  Blocked: S3.4/3.5/3.8 bit-reader + header impl + byte-exact HUFFMAN verify (~200 lines + test, time); LUT internal shape (64 distinct u16 at 8032, no pow2 runs - layout differs from naive LUT; needs HuffmanBufferDecodeIO static, 1-2h); steady-state sites (re-arm at +4096/32768, open).
  Cells: HUFF1 (flags 0x490, modes [0,2,2,2], tc31 lc94 lic7722 dc27, bitlen123).
- U10-formula CLOSED-STATIC (=U3 mechanism + counts). Discovery-count corroborated (occupancy 4522 vs 6064; skip lits>>8 accelerates with misses).
  Cells: U3-P1039/1040 (same as U3).
- U11 STILL-OPEN (wall, not technical). Do NOT fetch second build in finder lane. Needs Target1 sim27 + Target2 ramdisk grid re-runs (G1a K6, G3a 1039/40, G2a gap0 far16, U4c1 max, U6long K10, U7rep) + table-inventory diff per R3.41/Stage5, other lane.
  Done here (no fetch): 27.0 Msh == 26.5 Pal for hash consts/muls/shift/filter table+code/budget/cap/fetch-modes/scratch (lldb vs sim disasm, bytes identical modulo regs). Rep bytes on host not dumped (open, needs code-ref walk). No 27.0-sim/ramdisk artifacts touched.

## CHAOS verdicts (lldb verify: state vs timing)

- U2-gap CHAOS-HOLDS-STATE (confirmed, explained; not timing). Far40 recent [16,12,1,1] -> rep1 d12 (hash skipped); far44 recent [16,1,1,1] -> new d28 (heads 972). 1 far-Q shift flips priors->recent->winner. Timing flat 25-27us (not timing-driven). Gap8 d28 same (state).
- U4-otherP STILL-OPEN (periodic-exact; blocked: periodic builder + time). Hypothesized same mechanisms (guards->ext-block per U3; prior->recent per U2; position->hash per U3/U6). No periodic lldb (no builder). Do not claim.
- U6-pos CLOSED-STATE (=U3/U6-short P-state). Same code paths (hash/ext/skip); pos flips via same mechanisms. Cells show flips (K12 d1024 S@P2000, LIT@P3000/5000). No separate lldb (covered by U3/U6-short transcripts).

## Token/catalog notes (ours)

- Take t1 lit0 0x2a / t0 lit-esc 0xea (prior found vs first; matches Q1F). Short 0xe1-0xe9. Term 0xc0 rep0 m2 eff0 (clamp). Rep tb0x0f sel1 (far40).
- Dist syms: sb via (b>>3); tot small (0-7 RAW cells). Modes solved all 0x0000 except HUFF1 0x490.
- Thresh ours: K5@P1000/d12 (Q1F K6), K3@P200/d8 (same), K8+ S@d1024/P2000 (Q1F K10; builder-dependent). Rule thresh=f(P,d,state) holds.

## Evidence lines (values)

- SCRATCH-SIZES: esz1388428 dsz65536 (qh4 all cells). Smoke ff / 00 01 00 00 00 41 ff / 00 02 00 00 00 41 42 ff.
- U1a-K4: enc7961 LIT(ti1) tc4 tot2 ns23000. U1a-K5: enc7897 S(d12,L5) tc7 tot1 ns26000. U1bP200-K2 LIT / K3 S(d8,L3).
- U1long-K8..K20 S(d1024) (ours, no thresh10; builder-dependent).
- U3-P1039: enc7887 LIT tc7. P1040: enc7884 S(d12,L12) tc8. 1B edge.
- U2gap0-far40: enc7861 S(d12,rep,sel1,L12) tc10 ns26000. far44: enc7863 S(d28,new,L12) tc11 ns27000. g1 d13, g2 d14, g4 d16, g8 d28.
- U6s-P2000-K6: LIT tc4. K12: S(d1024,L12) tc8 tot7. P3000-K12 LIT. P5000-K12 LIT.
- FARSTEAL: enc7885 S(d12) (near-wins, not reproduced d500).
- HUFF1: enc7865 flags0x490 modes[0,2,2,2] tc31 lc94 lic7722 dc27 bitlen123 ib6 lanes[36,13,14,12,10,12,10]+10.
- Occupancy lt8k: K4 4522 vs K5 6064; P1039 6102 vs P1040 6088; far40 6077 vs far44 6100.
- Buckets N8000 hb17: short@322976 main@339360; P1040 idx h1=120850 h2=34378 (lldb x13/x14 exact); offs 333100/476872/822760.
- lldb regs: msh entry x5=5 (level); hash x8=0x244932249 x25=47 x7=C1 lr=C2 x1=C3; ext x9=2 x8=12 x28=1040/2000; skip x28=1998 x19=2005; emit far40 x21=-1 recent[16,12,1,1] vs far44 x21=28 recent[16,1,1,1]; flush x8=491 x9=10, x9=0x8000 cap0xf3f0; decode Fetch+216 Huffman+120, sites +2448/2696/2776/2812.

## Files

- qh4.c, qh4, q4lib.py; inputs/*.bin (cells + SCR-* + HUFF1 + FARSTEAL); out/*.lz/*.dec; logs/ (grids q4-grid*.log, occupancy, bucket, lane, lut, farsteal, huff; sim 265-* disasm/inventory/hex; lldb*.cmd/*.log/*.dis (lldb1-31, incl 9-msh_encode, 20-flush, 31-bytes); scratch/*.escr/*.dscr).
- Sim tables: 265-rep_distance.hex etc; 265-table-inventory.txt; 265-pal_encode_scratch_size.clean; 265-PalEncoderAppendStream.clean; 265-full-text.dis (93270 lines); enc/flush slices.

## Unresolved (STILL-OPEN, exact blocks)

- U5-absolute: split-before-P sweep (prefix-len 0..20K step500 x3 kinds, ~120 cells + multi-block parser) + spend-site static (1-2h). Time.
- U8-lane: bit-reader/header impl (S3.4/3.5/3.8, ~200 lines) + byte-exact HUFFMAN verify + LUT-shape static (HuffmanBufferDecodeIO disasm, 1-2h) + steady-state sites. Time.
- U10-formula closed-form: =encoder simulation (no closed form; mechanism closed). Note, not block.
- U11: wall (other lane; Target1 sim27 + Target2 ramdisk re-runs + table diff). Do not fetch here.
- U4-otherP: periodic builder + lldb (time). Hypothesized same mechanisms, unproven.
- U6-short cost-path lldb (+8, cost regs on lazy-taken cell): needs non-ext len<=39 cell design (time). Static done (+4/4x; +8 open).
- Rep bytes on host 27.0 (code-ref walk + memory dump, 1h). Filter identical; rep assumed same (Pal->Msh rename).
- 9x u32 1 arrays purpose (0x7b448/0x7b49c): open (init? not recent).
- Far-steal exact Q1F cell (d500): filler-dependent, not reproduced (mechanism=coverage, same as far44).

## Checkpoint note

- Checkpointed per grid (logs/q4-*.log) + per lldb (lldb*.log) + disasm slices. 31 lldb sessions, all own harness, transcripts saved.
- No commits. No LZMESH-impl reads. No fetches (sim27/ramdisk untouched). Wall intact (allowed reads only + own files + Apple binary via tools).
- Depth max on hash/chain/filter/ext/skip/budget/direction; time-boxed on lane-impl/periodic/split-sweep (declared open, not silently skipped).
