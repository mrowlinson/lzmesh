# GHIDRAENC.md — LZMESH encoder deep-dive, first Ghidra-proper pass

- status: LIVE. all analyzeHeadless calls RC=0, no hang, no license prompt (python-subprocess 300s caps; macOS lacks timeout(1)).
- verdict: **GHIDRA-DIFF NONE-CONFIRMED** (0 hard divergences Ghidra vs r2 vs otool, all 8 encoder funcs) + structural findings E1–E22 below (all new this pass).
- wall: reads = KICKOFF + 03-full + 02-lines-1..1001 + 10-one-window(133+166) + GHIDRAVERIFY.md + own files + Apple binaries. no other tmp/ dirs touched. TEST2/CUTHEAD/TIER labels from brief only; semantics unresolved (defs in forbidden material, not consulted).

## 1. Targets (own acquisition, own derivation)

- 27.0: ipsw-extracted from iOS 27.0 sim cryptex DSC → libcompression-270.dylib, 6377472 B, sha256 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3, arm64, nm 654 (450t/113s/54T), posctl 1, __text 396484 __const 486961, PAC 0.
- 26.5: standalone sim RuntimeRoot → libcompression-265.dylib, 961088 B, sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e, arm64, nm 621 (431t/101s/54T), posctl 1, Msh 0, __text 371132 __const 485569, PAC 0.
- nm bounds 27.0 Msh: 8/3612/224/52/7908/2344/184 = 14332 (7 funcs). encoder subset = 52+7908+2344+184 = 10388 B @0x25d2a0ea8/0x25d2a0edc/0x25d2a2dc0/0x25d2a36e8.
- nm bounds 26.5 Pal: 8/3584/224/56/7900/2184/184 = 14140. encoder = 56+7900+2184+184 = 10324 B @0x1bb30/0x1bb68/0x1da44/0x1e2cc.
- transcripts: 00-sha/file/nmcount-*, 01-needle/posctl/size/nmtypes/pac/bounds-*, 02-targets.md.

## 2. Ghidra import + inventory (task a)

- import+analyze RC=0 both (logs 10-ghidra-import27.log, 10-ghidra-import265.log; "Analysis succeeded" + "Post-analysis succeeded" both).
- program totals: 27.0 = 537 funcs (AARCH64:LE:64:AppleSilicon, imagebase 25d29f000); 26.5 = 510 funcs (imagebase 0).
- Msh/Pal body bytes EXACT vs nm all 14 funcs; insns 27.0 = 2/903/56/13/1977/586/46 = 3583; 26.5 = 2/896/56/14/1975/546/46 = 3535.
- in-span extras (true code span): 0 both. 3× bogus 1-byte ANALYSIS funcs on table labels both (MshCopyFirst16 @25d30033c/34c/35c; PalCopyFirst16 @7b46c/47c/48c) — analysis noise, excluded.
- labels: 4 IMPORTED tables + 11 DEFAULT LINKEDIT strings both (same shape).
- encoder call graph (both, identical shape): enc_buffer → {Flush, bzero, memcpy}; Flush → {Append, memmove, memcpy, stack_chk_fail}; Append → {HuffmanBufferEncodeIO, memcpy}; callers: scratch←compression_encode_scratch_buffer_size, buffer←compression_encode_buffer, Flush←buffer, Append←Flush.
- E1: NO separate finder/lazy/chooser callees exist. all match-find + lazy inline in enc_buffer (7908 B/1977 insns). enumeration from Ghidra function list + call graph + r2 xrefs, all agree.
- inventory transcripts: 11-inventory-270.txt, 11-inventory-265.txt.

## 3. 1:1 diff Ghidra vs r2 vs otool (task b)

- per-func counts (Ghidra/r2/otool addr sets): 27.0 = 13/1977/586/46 all three; 26.5 = 14/1975/546/46 all three. bytes per-addr exact. blocks Ghidra vs r2: 27.0 = 1/429/57/12 exact; 26.5 = 1/429/59/12 exact.
- bl census (19 sites 27.0): Flush 2, Append 4, HuffmanEncodeIO 1, stack_chk 1, bzero 2, memcpy 8, memmove 1 — r2 pdf targets identical (name-mapped).
- r2 xrefs: buffer→Flush @25d2a2cbc + @25d2a2ce4; Flush→Append @25d2a30e8/3100/311c/3134 (26.5: @1d940/1d968; @1dd4c/1dd64/1dd80/1dd98). agree with Ghidra callees.
- TOTAL_HARD_DIVERGENCES = 0 (transcript 19-diff11.txt; mnemonic text compared formatter-level only: b.cs/b.hs, lo/cc aliases, bl-sym vs bl-addr — no semantic delta).
- decompiles: 8/8 succeed, no FAILED (14-encdecomp-270.txt 2331 lines; 14-encdecomp-265.txt 2297 lines). listings+blocks: 13-enclist-*.txt.

## 4. Per-function notes (27.0 addrs; 26.5 mirrors in §6)

### F1 _msh_encode_scratch_size @25d2a0ea8 +52, 13 insns, 1 block
- sig: int (uint level). pure deswitch, no calls, no stack frame.
- 0ea8 mov w8,#0x4000 (08008852); 0eac cmp w0,#1 (1f040071); 0eb0 csel hi (08819f1a) → +0x4000 iff level ≥ 2.
- 0eb4/0eb8 mov+movk → w9 = 0x4ef8c; 0ebc orr → w10 = 0x14ef8c; 0ec0 orr → w11 = 0x84ef8c.
- 0ec4 cmp w0,#9 (1f240071); 0ec8 csel cc → 0x14ef8c iff level < 9 else 0x84ef8c.
- 0ecc add; 0ed0 cmp w0,#0; 0ed4 csel eq → level 0 yields 0x4ef8c; 0ed8 ret.
- values: L0 = 0x4ef8c = 323468; L1 = 0x14ef8c = 1372044; L2–8 = 0x152f8c = 1388428; L9+ = 0x852f8c = 8728460. (two mental-math slips self-caught by probe: 323468 not 323724; 8728460 not 8674700.)
- dynamic CONFIRM (21-probe.txt, host macOS 27): 323468/1372044/0(E02)/1388428/8728460 + dec 65536 control. all exact.

### F2 _msh_encode_buffer @25d2a0edc +7908, 1977 insns, 429 blocks
- sig: int (dst=x0, dstcap=x1, src=x2, srclen=x3, scratch=x4, level=w5). 6 params.
- entry guards: srclen>>31 ≠ 0 → ret 0 (MAX_SIZE+1); dstcap > 0x7ffffffe → clamp 0x7fffffff. empty src → skip to endgame (writes ff, returns 1).
- scratch layout (base=(scratch+0x1f)&~0x1f): literals +0x2200, tokens +0x11800, lengths +0x15800, distsym +0x19820, distval +0x1d820, lanes +0x2d820 (size 0x2156c → ends 0x4ed8c), table16k +0x4eda0 (level ≥ 2; bzero 0x4000 @1084), hashtable +(0x52da0 | 0x4ed8c if level < 2), size 4<<hashbits (bzero iff level ≠ 0).
- E2 hashbits: uVar15 = 18 (0x12), 21 (0x15) iff level > 8 (@101c cmp w5,#9 bf240071); then min(36 − clz(len+1)) → floor(log2(len+1))+5 clamp 18/21. matches S5.7.d structurally.
- E3 level dispatch: @1108 cmp w5,#4 → b.gt → L5/L9 region (@110c b.gt →1124); @1110 cbz w5 → L0 @15f4 (e81341b9 ldr budget; add pos; b →2c7c); @1114 cmp w5,#1 → b.ne → ret0 @2d8c (other levels reject); @1124 cmp w5,#5 → b.eq → L5 @1608; @112c cmp w5,#9 → fallthrough L9 @2394 else ret0. entries: L0=25d2a15f4, L1=25d2a1210, L5=25d2a1608, L9=25d2a2394.
- E4 hash consts (multipliers, all mov+movk materialized): M1 = 0x995D97CB4C1DB100 (@10c8–10d4: 072096d2/a783a9f2/67f9d2f2/a72bf3f2; +3 more sites 11f4/2018/2364); M2 = 0x97CB4C1DB1000000 (@10d8–10e0: 1e20b6d2/be83c9f2/7ef9f2f2; +2 sites); M3 = 0x3779B100 (w: mov 0xb100 + movk 0x3779<<16 @17c0/2540/2a00; >>0x14 → 12-bit index into 16 KB table). shifts: M1/M2 >> (64−hashbits). 21 const sites total.
- E5 L1 variant multiplier: 0x5D97CB4C1DB10000 = M1<<8 mod 2^64 (@127c–1284: 30b6a3d2/9069d9f2/f0b2ebf2). L1 single-hash probe only.
- E6 finder shape (L5/L9): 3 rep probes (slot0 2-byte head → tag 0; slot1 4-byte → −1; slot2 4-byte → −2), then 3-hash lookup (7-byte/5-byte/3-byte heads). 5-byte + 3-byte candidates pass maxDistance graduated filter (len capped 6; dist < table[len]).
- E7 maxDistance table @25d3003a4: u32 {0,0,0,0x1000,0x10000,0x100000,0x80000000,0}. 6 use sites (adrp 0x25d300000 + add #0x3a4 @18b4/1b54/2634/28d4/2af8/2bd8: 6b/4a/8c…910e91; indexed ldr w,UXTW#2). referenced BY NAME in decompile.
- E8 match-extend idiom: 8-byte compare loop + rbit + clz>>3 first-diff byte. rbit ×22 (e.g. 25d2a125c 2901c0da), clz ×43. Ghidra renders rbit as 5-stage mask swizzle.
- E9 lazy chooser consts: backward-extend ≤ 7 (clz(x|1)>>3, capped by litcount); long-match take ≥ 40 (L5: `0x27 < len` take; L9: `len < 0x28` else take — same boundary); cost = 0x24 − clz(dist+7); +1 rep0 compare (lenΔ×4+4); +1 hash compare incl. own cost (L5 single M1 probe; L9 FULL 3-hash search + table backfill — the L5/L9parse delta); +2 rep0 3-byte head compare (lenΔ×4+8).
- E10 skip-ahead: pos += 1 + (litrun>>8), shifted-reg add. L5 @1d38 9323490b; L1 @12e4 9a23490b; L9 @2c64 9a23490b. each sub (litrun) + add LSR#8 + add #1.
- E11 token emit: MTF-rotate recents; literal run (16B-copy fast path iff +0xf in range, else memcpy); new-dist symbol (low3 | suffixbits<<3, suffixbits = 0x1c − clz(d+7)) + suffix value incl. implicit 1; escapes (3 / 7|0x1f; ≥ 0xff → ff + u32); token byte lit<<6 | rep<<3 | len (rep 4 = new_dist bit); budget −= lit + lenbytes + 1 (+5 new dist); stop-pos = budget + litpos; hard caps tok/len < 0x4000 (else budget → 0).
- E12 block loop @2c7c: cmp; b.hi →2cdc final-flush if < 9 remain (@2c80 e8020054); else gate (budget ≥ 0x28 via cmp #0x27 @2c98 5f9d0071; maxcnt ≤ 0x3fff via ccmp vs 0x4000 @2c9c/2ca0) → Flush(end) @2cbc (41000094) loop while ≥ 0; final Flush @2ce4 (r2-confirmed).
- E13 endgame: dstcap < srclen+5 → ret 0; whole-input raw fallback (tag 0 + u32 + memcpy) iff fits + dst; ff marker; return outlen+1. 0xE02 → 0 observed live (consistent with internal level rejects + dispatcher).
- E14 tail artifact @2db0–2dbc: mov w8/w9,#0; tbz w9,#0 →2cf8 (never taken); b →2d00. compiler dead-test; Ghidra "unreachable block" warning benign. no hidden construct.

### F3 _MshEncoderFlush @25d2a2dc0 +2344, 586 insns, 57 blocks
- sig: w0 = (state=x0, endpos=w1). stack canary. returns 0 ok / −1 lane-fail (writes w0 before canary check).
- terminator token (len-2 @rep0): saves recents (q-reg) for raw-restore; emits leftover literals (0/1/N paths); token = lit_short<<6 (0x00/0x40/0x80/0xC0 for run 0/1/2/≥3).
- E15 precheck @2ed0–2ed8: lsr #4 (087d0453); cmp #0xf40 (1f013d71); b.hi →2f74 FAIL (e8040054). (len+lit+tok+5×dist)/16 > 0xf40 → return −1 (NOT raw; caller falls to whole-input raw).
- E16 compressed header: out += 9; tag 1; u32 = end − blockstart.
- E17 DEAD GATE @2f28–2f34: ldr w11,[x19,#0x30] (= lane-size field, constant 0x2156c — written once @encbuffer:201, never modified); cmp #0x100 (7f010471); b.cs →3020 else raw @2f38. statically false; real insns, defensive/legacy. NEW-FINDING (first report).
- lane init (vectorized): (0x2156c−0x20)>>3 = 0x42ac B/lane; dup/mul/shl NEON with {0,1,2,3}@25d300370 (ldr q2 @3040 62ddc03d).
- E18 AppendStream ×4 @30e8/3100/311c/3134 → modes; distance suffix writer (8-wide unrolled + tail; bitlen−1 widths; lane round-robin); bitstream_offset write; lane-byte reconciliation (all-zero → empty-bitstream path @3664).
- lane compact + index: bytes=(bits+7)>>8 with bounds check (fail →2f74 @3484 b.hi); memmove; index_bits = bitlen(maxbytes); 7 lengths + bits OR final byte; index_size = max(4,(7b+12)>>3) via `<5 → 4`.
- E19 footer + size gate @3664–368c: footer_offset write (sturh); capacity+null check (ccmp @367c; b.eq →raw @3680 c0c5ff54); rawsize vs complen (ldur/cmp UXTH; b.le →raw @368c 6dc5ff54) = strict-smaller rule; footer flags|tok|len|lit|dist strh ×5 (order tok,len,lit,dist ✓).
- E20 budget double @35b4–35c4: mov 0xf3f0 (087e9e52); ldr budget (69ca40b9); lsl #1 (29791f53); cmp; csel cc → min(budget<<1, 0xf3f0). counters reset; blockstart = end; stop = budget + end.
- raw path @2f38 (3 entries: fallthrough <0x100 gate; b @35a0 bitstream-capacity fail; b.eq/b.le @3680/368c): restores recents, tag 0 + memcpy, then budget-double shared tail @35b0.

### F4 _MshEncoderAppendStream @25d2a36e8 +184, 46 insns, 12 blocks
- sig: u8 mode (state, lanestate, ptr, count). count 0 → 0. else HuffmanBufferEncodeIO (bl @25d2a3718 22000094 → 25d2a37a0): <0 → RAW copy to byte region, return 0; 0 → HUFFMAN return 2; >0 → REPEAT 1 byte, return 1. (count≤10 + bit-size tests live inside HuffmanBufferEncodeIO, outside Msh span — boundary noted.)
- 2 rets (@3754 early-0, @379c common). capacity+null ccmp guards on both copy paths.

## 5. Missed constructs hunt (task c)

- E21: none missed. no `br xN` / `blr` anywhere in encoder funcs (0 indirect branches; all 19 calls direct `bl`); no jump tables (all 8 __const adrp refs resolve to data loads: maxDistance ×6, recent-init ×1, lane-const ×1); no switch dispatch (level deswitch is cmp/b.+cbz chains); no OUTLINED_FUNCTION refs; no thunks/splits in span (extras 0). r2 agrees on every call site + target. decompiler warnings: 1 benign unreachable-block (E14) + data-page pcode noise on table labels (25d30034c etc., outside code).
- encoder __const ref census (complete): 0x370 lane {0,1,2,3} (ldr q2 @3040); 0x380 recent {1}×8 (ldp q0,q1 @0fe8 400540ad); 0x3a4 maxDistance (6× indexed). rep_distance family (0x33c/0x34c/0x35c) NOT referenced by any encoder func — decoder-side (MshCopyFirst16) only.

## 6. 26.5 mirrors + deltas

- scratch @1bb30 +56, 14 insns: same values via orr-shape (mov 0x800000/0x100000; cmp #9 @1bb38; csel cc; mov 0x4000 @1bb40; cmp #1 @1bb44; csel hi; orr; add 0x4ef8c; cmp #0; csel eq). codegen-only delta (−4 B/−1 insn in 27.0).
- encbuffer @1bb68 +7900, 1975 insns, 429 blocks: same 7 dispatch cmps (same bytes: cmp w5,#9/#1/#0/#4/#1/#5/#9 @1bc6c/1bcb8/1bcd8/1bd8c/1bd98/1bda8/1bdb0); same hash consts (22 sites); same maxDistance use (adrp 0x7b000 + add #0x4c0 ×6 → 0x7b4c0); same rbit+clz total (65 = 27.0's 22+43); same budget/0x4000/0xf3f0/precheck/0x100 sites (@1dc4c lsl#1 / @1dc50 0xf3f0 / @1db58 cmp 0xf40 / @1dbf0 cmp 0x100). block multiset differs slightly (spill/codegen); +8 B/+2 insns = codegen churn, no algorithmic delta found.
- E22 Flush NEON delta: 26.5 Flush @1da44 +2184, 546 insns, 59 blocks, scalar lane-init (NO 0x7b000 adrp in Flush at all); 27.0 vectorized (dup/mul/shl + {0,1,2,3} const) = +160 B/+40 insns/−2 blocks. same semantics (lane base-offset fill), different codegen. root-caused via normalized-listing diff (bucket-1 cluster @270[152:195] vs 265[171:187]).
- Append: listing ratio 1.0 + block multiset equal → IDENTICAL across versions (modulo addrs).
- tables: maxDistance bytes IDENTICAL both (0,0,0,0x1000,0x10000,0x100000,0x80000000,0); recent-init content identical ({1}s; 32 B @27.0:0x380, 36 B @26.5:0x7b49c); byte-run {00 11..}{00 05..}{00 09..} IDENTICAL, but symbol partition shifted (27.0 names start one 16 B window earlier: rep_distance={1,1,1,1}@0x33c vs 26.5 rep_distance={00 11..}@0x7b46c — compiler static layout churn; each version self-consistent; encoder uses none of the three).
- decomp normalized diff: 20-decomp-diff.txt (3271 lines, mostly varname noise — see §4/§6 prose for semantic deltas).

## 7. Brief-label mapping (task d)

- 0x4000<<1 budget: CONFIRMED E20 + inits (F1 @0ea8; F2 @1004 w9 09008852; bzero size @1084 01008852; cap-compare @2c9c 0b008852; budget local = 0x4000 ×2 slots).
- skip-ahead step: CONFIRMED E10 (3 sites, all levels with finders).
- hash consts: CONFIRMED E4/E5 (M1/M2/M3 + L1 variant, 21–22 sites).
- TIER-1/TIER-2 gates: CANDIDATE mapping (brief semantics unknown): scratch tiers cmp w0,#1 @0eac + cmp w0,#9 @0ec4; encbuffer hashbits cmp w5,#9 @101c + table-base cmp w5,#1 @1048 + null-table cmp w5,#0 @1060. recorded neutrally; semantic mapping UNRESOLVED.
- CUTHEAD b.hi: UNRESOLVED as label. all Flush b.hi recorded: @2ed8 precheck→fail, @2fd0 memcpy-loop guard →36d8, @3484 lane-bounds→fail. encbuffer: 29 b.hi (match-extend bound checks + @2c80 block-loop tail check). no single "head-cut" site identifiable from brief text alone.
- TEST2: UNRESOLVED as label. structural gate census (candidates): precheck @2ed0–2ed8 (fail −1); dead 0x100 gate @2f28–2f34 (→raw); capacity+null @3678–3680 (→raw); strict-smaller @3684–368c (→raw); bitstream-capacity →raw @35a0; lane-bounds @3484-region (→fail −1). mapping to TEST2 unknown.

## 8. Transcripts + unresolved

- inputs: 00-*, 01-*, 02-targets.md, bounds.py, run_timeout.py, scripts/EncInventory.java, scripts/EncList.java, scripts/EncDecomp.java, enc270.r2, enc265.r2, oracle_bound.py, diff11.py, enc_probe.c.
- Ghidra logs: 10-ghidra-liveness.log, 10-ghidra-trivial.log, 10-ghidra-import27.log, 10-ghidra-import265.log, 12-enclist/decomp*.log; outputs 11-inventory-*.txt, 13-enclist-*.txt, 14-encdecomp-*.txt; Ghidra projects projloc27/lzenc27 + projloc265/lzenc265 + trivial-projloc (kept).
- oracles: 17-otool-enc-*.txt (raw), 17-otool-oracle-*.txt (bounded), 18-r2-enc-*.log, 18-r2-pdf-* (8 funcs + .err), 19-diff11.txt (0 hard divergences).
- analysis: 20-decomp-diff.txt, 21-probe.txt + enc_probe binary (rebuilt from source in-repo).
- unresolved: (U1) TEST2 mapping; (U2) CUTHEAD mapping; (U3) TIER-1/TIER-2 semantic mapping (candidates recorded); (U4) HuffmanBufferEncodeIO internals (count≤10 + bit-size rollback tests live outside Msh span — next pass if needed); (U5) 0xE02 rejection point dispatcher-vs-internal (both return 0; not distinguished — needs host-cache lldb by address); (U6) program-level func delta 537 vs 510 unexplored (outside encoder span, out of scope).
- evidence rule honored: every claim above carries addr + bytes + transcript file.
