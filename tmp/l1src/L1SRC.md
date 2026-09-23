# L1SRC — WHY is L1 blind below L7? (source-finder probe, host Msh + Pal xref)
Style: terse fragments. Depth max. No commits. All paths under tmp/l1src/.

## PROVENANCE (inputs consulted, exhaustive)
- READ LZMESH docs (windows only, no search): KICKOFF-CLEANROOM.md (off1 lim500);
  docs/03-clean-room-re.md full (off1 lim500 + off501 lim800); docs/02-format-spec.md
  lines 1-1001 ONLY (off1 lim500 + off501 lim501); docs/10-provenance-and-licensing.md
  ONE WINDOW off133 lim166 (single read, never again); sibling OURS
  LZMESH-cleanroom/tmp/l1fastB/L1FAST_B.md (off1 lim500, cells only).
- Apple binaries (wall-allowed): host 27.0 libcompression via lldb on OWN harness;
  iOS 26.5 sim libcompression (Pal, symbolized) via nm/otool/llvm-objdump/r2/xxd.
- No other LZMESH/LZMESH-cleanroom files. No decompiler output kept (hand pseudo-C
  below transcribed from disasm readings, tmp-only per 03 R3.45).

## TARGETS
- T-HOST: /usr/lib/libcompression.dylib in host DSC (macOS 27, arm64e, ASLR-off
  under lldb). Slide 0x4BB6000 (loaded 0x19630EB40 = file 0x191752B40).
  msh_encode_buffer file VMA 0x191752B40 (__text+45952). ES-L1=1372044,
  ES-L5=1388428, DS=65536 (own harness, matches L1FAST_B + 03-appx).
- T-PAL: iOS 26.5 sim libcompression.dylib, 961088 B,
  sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e,
  621 syms, control _compression_decode_buffer=1, arm64, __text 371132.
  pal_encode_buffer VMA 0x1BB68. VMA=fileoff for __text/__const here.
- ipsw host-cache extraction MALFORMED (0 syms, size fails) — discarded, lldb used.

## VERDICT (one paragraph)
L1 blindness below L7 is NOT a min-length const — no cmp #7 exists on the L1 path.
L1 = single 6-byte hash (u64 load, mul C=0x5D97CB4C1DB10000 ctz16, bucket =
prod>>(64-hashbits)), 6-byte verify (tst 0xFFFFFFFFFFFF), extend-from-6,
backward-extend <=7, immediate take, no lazy, no filter, no chains. L6-miss at
even P = skip-ahead parity: literal step 1+(pos-anchor)>>8 (anchor init 1) walks
ODD positions only from 257 (step 2), so pos 500 never visited; neighbors'
6B windows straddle test/tail (guard-forced 6th-byte mismatch) or random bytes.
L7-hit = visit 501 verifies V[1..6] vs source, backward-extends V[0], takes
len7 d28 at 500. PROOF of no-minlen: L6 at odd P=501 TAKES (len6 d28).
Sibling "L1 takes iff L>=7" REFUTED as length rule; true rule = 6B-window fit
at a VISITED position (+ backext). x6 (L8 P1000 miss) = step-4 gap (999,1003:
no fitting window visited). L5 contrast: triple hash 7B/5B/3B + 3 rep slots +
maxDistance filter on 3B path + lazy chooser; takes short via 3B hash.

## DECISIVE EXPERIMENTS (own harness l1probe.c, L1=0xE01, d28, occ2, guards ok)
- E1 L6 P500 n1506 (miss shape; L1 enc538 be74b1ecc2a8c0db): visits
  495,497,499,501,503,505,507 (odd only). 499: bucket 0x6e27 cand 0 (empty),
  x10=eor 0xf4b367944cb8f7a1 -> skip. 501: bucket 0x7bf4 cand 0, x10
  0xf42ad08c29f355ff -> skip. Zero verify-pass (+6968), zero takes at test.
  Only take: (507,999,rep0) tail. Logs: lldb-vis6.log, lldb-dec6.log.
- E2 L7 P500 n1507 (hit shape; L1 enc540 5cbd09c952d4388f): 499 skip (bucket
  0x3119 empty). 501: bucket 0x632e cand 473 (0x1d9), x10 0x5c11000000000000
  (low 6B zero; bytes 6-7 0x11/0x5c ignored by mask) -> b.eq TAKEN -> take
  (500,7,28): visit 501 minus backext 1. Then (508,999,d1). Logs: vis7, dec7.
- E3 L6 P501 n1507 (PREDICTED hit; L1 enc541 4f9d2d1d32dfc902): verify-pass
  (501, cand 473) -> take (501,6,28) direct. NO minlen gate. Log: lldb-odd.log.
- E4 L8 P1000 n2008 (x6 repro; L1 enc1042, L5 1039 — both match sibling x6
  exactly): visits 991,995,999,1003,1007 (step 4); fitting windows
  1000,1001,1002 unvisited; 999/1003/1007 hash-miss; take (1011,997,rep0).
  Log: lldb-x6.log.
- Regs at first L1 hash (+6864, pos1): x25=49 (hashbits 15, n1507:
  min(18,36-clz(1508))=15, table 32768 u32), x15=C, x14=x23=tablebase
  (single table). Log: lldb-regs.log.

## SITES (a) — host file VMA = 0x191752B40+off; loaded = +0x19630EB40
L1 dispatch (msh_encode_buffer):
- +564 w28=1; +568 add w8,w28,#9; +572 cmp w8,w3; +576 b.hi +7796 (9B guard).
- +580 cmp w5,#4; +584 b.gt +608; +588 cbz w5,+632 (L0); +592 cmp w5,#1;
  +600 b.ne +7972 (reject 2,3,4); +604 b +6652 (L1); +608 cmp w5,#5;
  +612 b.eq +652 (L5); +616 cmp w5,#9; +624 b.ne +7972; +628 b +4136 (L9).
L1 hash const (file 0x1917544D8, bytes d2a3b62f f2d9698f f2ebb2ef):
- +6596 mov x15,#0x1db10000; +6600 movk x15,#0xcb4c,lsl#32;
  +6604 movk x15,#0x5d97,lsl#48. C=0x5D97CB4C1DB10000, ctz=16 -> low 6B only.
L1 loop+rep (file 0x19175453C; bytes @+6664: 787c4a8a 78694a8b):
- +6652 loop head; +6664 ldrh w10,[x20,w28]; +6668 ldrh w11,[x20,w9];
  +6672 cmp; +6676 b.ne +6864 (hash). Rep0-2B. Extend-from-2 +6680..+6744
  (cbz w21 -> hash; else take w26=0).
L1 hash (file 0x191754610; bytes f8686a8a 9b0f7d49 9ad9252b b86b79c9):
- +6864 ldr x10,[x20,x8] (u64); +6868 mul x9,x10,x15; +6872 lsr x11,x9,x25;
  +6876 ldr w9,[x14,x11,lsl#2] (single u32 cand, direct-mapped, zero-init).
- Fill +6880..+6920: for w19+1..w28: hash+store (skipped pos inserted).
Verify (file 0x191754658; bytes f240bd5f 540000e0):
- +6924 ldr x12,[x20,x9]; +6928 eor x10,x12,x10; +6932 str w28,[x14,x11,lsl#2];
  +6936 tst x10,#0xffffffffffff (6B); +6940 b.eq +6968 (extend).
- NO length compare anywhere +6940..take. cbz w21,+6948 only (nonzero).
Skip (+6944): w9=pos-anchor; w19=pos+(w9>>8); w28=w19+1. Anchor [sp,#0x110]
  init 1 (first byte literal); = match end after take.
Extend (+6968; mov w21,#6 bytes 528000d5 @+6976): sub w26,w28,w9 (dist);
  8B-compare loop +6980..+7032 (rbit/clz count); byte path +6520.
Backext (+7044..+7132; lsr#56 d378fd4b @+7096, cbnz b5fff52b @+7100):
  8B at pos-8 vs cand-8, top byte (pos-1 vs cand-1); differ -> take +6752;
  equal -> orr/clz extension <=7 capped by pos-anchor (w28-=ext, w21+=ext).
Take +6752 (shared rep/hash): recent[] MTF update, literal-run emit,
  distance symbol (new_dist: (8<<sb)+low3.., budget-5), len escapes,
  token byte (lit<<6|...), budget/caps (0x4000), w28+=w21.
Loopback +7660: w9=w28+9; cmp w28,w10(blockend); ccmp w9,w3; b.ls +6652.
Pal xref (VMA): dispatch 0x1BD80/8C/94/98/A0/A4/A8/AC/B0/BC/C0; L1 0x1BE94;
  rep 0x1BEA0/4 (bytes 8a4a7c78...); C @0x1BF00 (30b6a3d2...); hash 0x1BEFC
  (8b6a68f8) mul 0x1BF0C lsr 0x1BF10; tst 0x1BF58 (7fbd40f2) b.eq 0x1BF5C;
  mov#6 0x1BF80 (d3008052); backext lsr 0x1BFF4 cbz 0x1BFF8; take 0x1C000;
  loopback 0x1C26C b.ls 0x1BE94. r2 agrees all (r2-xref.log).

## L5 CONTRAST (b) — same function, host offsets
- Head +652. Rep0 +668..+684: 4B loads, eor, tst #0xffff (2B), extend-from-2.
  Rep1 +696..+704: 4B cmp, extend-from-4. Rep2 +860..+868: 4B cmp, ext-from-4.
- Hashes +1068..+1180: ldr x8 (u64); mul x7 (C=0x995D97CB4C1DB100 ctz8 ->
  7B); mul x30 (C=0x97CB4C1DB1000000 ctz24 -> 5B); mul w24
  (C=0x3779B100 32b ctz8 -> 3B, lsr#20 -> 12b idx, 4K table). Single probes.
- Verify: +1208 tst x13,#0xffffffffffffff (bytes f240ddbf, 7B) b.eq +1868
  (extend-from-7, NO filter -> +2040); +1220 tst 5B (f2409d9f) b.eq +1940
  (extend-from-5, NO filter); +1232 tst 3B (f2405d1f) b.ne +2500 (drop).
- 3B-only filter +1304..+1332 (bytes 7100191f 528000c9 1a893109
  b00002cb...): idx=min(len,6); cap=maxDistance[idx] @file 0x1917ACC24
  (__const+148, name resolved by lldb); drop iff dist>=cap (+2032 cmp
  w21,w9; b.hs +2500). Values: [0,0,0,0x1000,0x10000,0x100000,0x80000000]
  (lldb-bytes.log). Pal @0x7B4C0 identical bytes (pal-tables.log).
- Lazy chooser +2040.. (out of scope): backext check (same shape), +2108
  cmp w8,#0x27 (39 -> take long), cost/+1/+2 probes follow.
- Pal xref: L5 0x1C294; rep 0x1C2A8/BC/C0; hashes 0x1C434..; tsts 0x1C4C8
  (bfdd40f2, 7B) 0x1C4D4 (9f9d40f2, 5B) 0x1C4E0 (1f5d40f2, 3B); filter
  cmp 0x1C528 (1f190071) adrp 0x1C534 -> 0x7B4C0.
- Chain? NONE either path: one u32/bucket, single probe+store, zero-init
  bzero (main 4<<hashbits @x23; small 0x4000 @[sp,#0x10]). Fill loops only
  cover skip-ahead gaps. L1/L5 differ in hash WIDTH/COUNT + filter + lazy,
  not chaining.

## PSEUDO-C (hand-transcribed from disasm above; tmp-only)
L1 per pos (w28), anchor A=[0x110] init 1, table T u32[1<<hb] zero:
  if pos+9 > size: endblock.
  rep0: if u16(pos)==u16(pos-rep0): len=ext2(pos,cand); if len: take(pos,len,rep0).
  h=(u64(pos)*0x5D97CB4C1DB10000)>>(64-hb)   # low 6B effective
  for q in inserted+1..pos-1: T[hash6(q)]=q  # fill gaps
  cand=T[h]; T[h]=pos
  if u48(pos)!=u48(cand): pos+=1+((pos-A)>>8); continue   # 6B verify
  len=ext6(pos,cand); dist=pos-cand
  if pos>=dist+8 and pos-A>=1 and u8(pos-1)==u8(cand-1):
      k=min(matchback(pos-1,cand-1),7,pos-A); pos-=k; len+=k
  take(pos,len,dist); A=pos+len; pos+=len
  # NO len gate: hash path len>=6 emergent (6 verified), rep len>=2 emergent.
L5 per pos: rep0(2B)/rep1(4B)/rep2(4B) -> lazy-take; else h7/h5/h3 probes;
  7B/5B verify -> len -> chooser; 3B verify -> len=ext3 -> require
  dist<maxD[min(len,6)] -> chooser (39-take/cost/+1/+2). No L1 reuse.

## PORT-HARNESS MUSTs (byte-identity)
1. L1 hash EXACT: u64le * 0x5D97CB4C1DB10000 >> (64-hb); hb=min(18,
   36-clz(size+1)) (L1/L5), 21 L9. u32 direct-mapped zero table. 6B verify
   (mask 0xFFFFFFFFFFFF), NOT 8B memcmp. Top 2 load bytes ignored by BOTH.
2. NO L1 minlen const. Takes: rep len>=2, hash len>=6 (emergent). Harness
   MUST reproduce VISITS: step 1+(pos-anchor)>>8, anchor init 1, anchor=
   matchend. Parity decides L6 (even-P miss / odd-P hit) — assert takes,
   never a length rule.
3. Fill loop: insert EVERY skipped pos (table complete despite skips).
4. Backext <=7 capped by pos-anchor; pos/len adjust before token.
5. Rep0 2B + immediate take (no lazy/cost/filter). L1 emits m2 (cbz-only).
6. Guard pos+9<=size; entry pos1 + first byte literal.
7. L5 separate: 7B/5B/3B hashes (C above), rep 2B/4B/4B, 3B-only filter
   [0,0,0,4K,64K,1M,inf] with STRICT dist<cap, lazy chooser (39-take etc).
8. Oracle style: per-cell Apple-bytes compare (sibling MUST 5 stands); add
   odd-P L6-HIT cell (501,6,28) + P1000 step-4 L8-miss cell as parity proofs.

## UNRESOLVED
- U1 L5 lazy constants (cost formula, +1/+2 penalties, tie-breaks): untouched
  (L1 probe scope). Needed for L5 byte-identity, not L1 blindness.
- U2 L4-d1024 skip (sibling U6) vs maxD[4]=64K: passes filter -> dropped by
  lazy cost. Needs U1. Filter necessary, not sufficient.
- U3 L9 +1 full-search shape (+4136): noted, not analyzed.
- U4 L1 backext cap proof: min(.,7) from orr#1/clz>>3 read statically; E2
  exercised k=1 only. Multi-byte backext cell (e.g. len9 with Q=P+2) unrun.
- U5 crowding/rep-preference (sibling U1/U4/U5/U7): L1-side explained (6B +
  parity); L5-side open.
- U6 26.5-vs-27.0: L1/L5 finder + maxD + rep_distance byte-identical shape
  (reg-alloc only); no Pal/Msh behavioral delta found on these paths.

## FILES (all under tmp/l1src/)
l1probe.c, l1probe, run6/7.log, lldb-dispatch/syms/dis/vis6/vis7/dec6/dec7/
odd/x6/bytes/regs/t1/t2/t3/slide.log + .txt scripts, nm-pal-full.txt,
data-syms.txt, pal-enc-disasm.txt, pal-full-disasm.txt (93k lines),
encbuf-full.txt, host-extract/ (MALFORMED ipsw output, unused), cctmp/,
L1SRC.md (this).
