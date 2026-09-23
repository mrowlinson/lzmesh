# FRESHFRAC4-B — policy-tester (short-match bounds ENCODER-ONLY? + L-coupling)

Style: terse fragments. Host Darwin 27.0.0 arm64 macOS 27.0 26A428. Selector E05. Dylib system.
Harness: ff4b_enc.c → ff4b_enc (enc/dec/scratch/walk + dlopen dylib arg). Scratch E05 enc1388428 dec65536.
Parser: ff4b_parse.py (walk/footer/byteregion/tokens/dist-sym/lane-suffix, S2/S3 window; RAW/REPEAT only, aborts Huffman).
Craft: ff4b_craft.py (raw(d)+comp(L/d+trail50)+FF, 2-token C6-safe).
Drivers: ff4b_run_a/b/c.py. Logs: a/b/c_raw.log. All cells byte-verified (replay==input, Apple round-trip exact).
Total 19 cells: a3 + c3+2controls + b9+2. Checkpoint every 2 (CHECKPOINT1-4.md).

## A — decoder policy: hand-crafted beyond-bound (3 cells). ENCODER-ONLY.

Layout: raw blk0 P(L 0xA0+i)+CC*(d-L) (ds=d) + comp blk1 2tok (t0 lit0/new mL d, t1 rep1/lit0/esc trail50) + FF.
C6-safe: ds=L+50 (53/54/55) > fo 19/19/20. Grammar valid per sym ladder (dsym/sb match 4A).
- L3/d4096 (bound 4095, +1 beyond): stream4131 exp4149 t0-0x21 dsym0x4f sb9 suf0 bytereg-210f294f region-000002000010 bo13 fo19 ds53. Replay exact. Apple dec 4149 exact. Verdict ACCEPT-EXACT.
- L4/d65536 (bound 65535, +1): stream65571 exp65590 t0-0x22 dsym0x6f sb13 suf0 bytereg-220f296f region-000002000010 bo13 fo19 ds54. Replay exact. Apple 65590 exact. ACCEPT-EXACT.
- L5/d1048576 (bound 1048575, +1): stream1048612 exp1048631 t0-0x23 dsym0x8f sb17 suf0 bytereg-230f298f region-00000003000010 bo13 fo20 ds55. Replay exact. Apple 1048631 exact. ACCEPT-EXACT.
Verdict: 3/3 ACCEPT-EXACT. Bounds NOT decoder-enforced. ENCODER-ONLY policy. Filter layer separate from grammar (S3.11 formula accepts all d).

## B — L-coupling: L6/8/16 × 2M/8M/16M (9 cells) + >2^24 (2 cells). NO coupling, unbounded to 2^26.

Layout (U1/4A): P(L)+CC*(d-L)+P+DD*200. Fresh new-dist expected. All nblk1 tc3 lc7 dc1 flags0200 (ml/mt/mlen RAW, md REPEAT) toks-c7/t1/4f. Lanes [3,0..] ib2 all 11. Replay 11/11. RT 11/11.
- L6/d2M (2097152): in2097358 enc46 t1-0x24 m6 dsym0x97 sb18 suf0 dist2097152. MATCH.
- L6/d8M (8388608): in8388814 enc46 t1-0x24 m6 dsym0xa7 sb20 suf0 dist8388608. MATCH.
- L6/d16M (16777216): in16777422 enc46 t1-0x24 m6 dsym0xaf sb21 suf0 dist16777216. MATCH.
- L8/d2M: in2097360 enc48 t1-0x26 m8 dsym0x97 sb18 suf0. MATCH.
- L8/d8M: in8388816 enc48 t1-0x26 m8 dsym0xa7 sb20 suf0. MATCH.
- L8/d16M: in16777424 enc48 t1-0x26 m8 dsym0xaf sb21 suf0. MATCH.
- L16/d2M: in2097368 enc56 t1-0x2e m16 dsym0x97 sb18 suf0 litc18. MATCH.
- L16/d8M: in8388824 enc56 t1-0x2e m16 dsym0xa7 sb20 suf0 litc18. MATCH.
- L16/d16M: in16777432 enc56 t1-0x2e m16 dsym0xaf sb21 suf0 litc18. MATCH.
- L8/d32M (33554432=2^25): in33554640 enc48 t1-0x26 dsym0xb7 sb22 suf0. MATCH. >2^24 confirm 1/2.
- L8/d64M (67108864=2^26): in67109072 enc48 t1-0x26 dsym0xbf sb23 suf0. MATCH. >2^24 confirm 2/2.
Syms by d only, NOT L: 2M 0x97/sb18 all L; 8M 0xa7/sb20 all L; 16M 0xaf/sb21 all L. NO L-coupling (no wider syms for larger L at same d).
Larger-d syms YES beyond 0x97/sb18: 0xa7/sb20 @8M, 0xaf/sb21 @16M, 0xb7/sb22 @32M, 0xbf/sb23 @64M. Max-d sym this probe: 0xbf/sb23 @64M. Formula-exact 11/11.
L6+ bound: 11/11 MATCH to 64M. No bound to 2^26. Consistent freshfrac3-A to 2^30 (not retested to 30 here).
Litc: L6-8, L8-10, L16-18 (counts ≤18, RAW; no Huffman 11/11 despite litc18 — test4 Huffman-doesn't-pay).

## C — const-hunt: L5 bound exact? + L4 far (3 cells + 2 controls). EXACT 2^20-1.

Same U1 layout. LITERAL shape: toks c7/c7 dc0 flags0008 tc2 lc8 (tail-as-lits). MATCH shape: toks c7/23/4f dc1 flags0200 tc3 lc7.
- L5/d1048576 (2^20, +0 beyond): in1048781 enc41 toks-c7/c7 dc0 litc12. Replay exact. RT exact. LITERAL.
- L5/d2097152 (2^21, far beyond): in2097357 enc41 toks-c7/c7 dc0 litc12. Replay exact. RT exact. LITERAL. No rebound.
- L4/d1048575 (≈2^20-1, far beyond L4 bound 65535): in1048779 enc39 toks-c7/c7 dc0 litc10. Replay exact. RT exact. LITERAL. L4 never takes 1M.
Controls:
- L5/d1048575 (2^20-1, edge): in1048780 enc45 t1-0x23 m5 dsym0x8e sb17 suf0 dist1048575. MATCH.
- L5/d1048574 (edge-1): in1048779 enc45 t1-0x23 dsym0x8d sb17 dist1048574. MATCH.
Edge exact 1048575|1048576 MATCH|LITERAL (±0, 1B step). Bound EXACTLY 2^20-1. Bounds 4095/65535/1048575 = 2^12-1/2^16-1/2^20-1 hold (L3/4 from freshfrac2 + L5 here). Encoder filter consts, not grammar (task A accepts beyond).

## Evidence lines (all values)

- A-L3/d4096 stream4131 exp4149 blk1-COMP-ds53-bo13-fo19-tot29 flags0000-tc2-lc1-litc0-dc1 t0-0x21-m3-new dsym0x4f-sb9-low7-suf0 lane[2,0..]-ib2 region-000002000010 bytereg-210f294f ACCEPT-EXACT
- A-L4/d65536 stream65571 exp65590 ds54-bo13-fo19 flags0000-tc2-lc1-litc0-dc1 t0-0x22-m4 dsym0x6f-sb13 suf0 region-000002000010 bytereg-220f296f ACCEPT-EXACT
- A-L5/d1048576 stream1048612 exp1048631 ds55-bo13-fo20 flags0000-tc2-lc1-litc0-dc1 t0-0x23-m5 dsym0x8f-sb17 suf0 region-00000003000010 bytereg-230f298f ACCEPT-EXACT
- B-L6/d2M in2097358 enc46 b0t1-0x24-m6 dsym0x97-sb18-low7-suf0 lane[3,0..]-ib2 litc8 MATCH
- B-L6/d8M in8388814 enc46 b0t1-0x24-m6 dsym0xa7-sb20-suf0 lane[3,0..]-ib2 MATCH
- B-L6/d16M in16777422 enc46 b0t1-0x24-m6 dsym0xaf-sb21-suf0 MATCH
- B-L8/d2M in2097360 enc48 b0t1-0x26-m8 dsym0x97-sb18-suf0 litc10 MATCH
- B-L8/d8M in8388816 enc48 b0t1-0x26-m8 dsym0xa7-sb20-suf0 MATCH
- B-L8/d16M in16777424 enc48 b0t1-0x26-m8 dsym0xaf-sb21-suf0 MATCH
- B-L16/d2M in2097368 enc56 b0t1-0x2e-m16 dsym0x97-sb18-suf0 litc18 MATCH
- B-L16/d8M in8388824 enc56 b0t1-0x2e-m16 dsym0xa7-sb20-suf0 litc18 MATCH
- B-L16/d16M in16777432 enc56 b0t1-0x2e-m16 dsym0xaf-sb21-suf0 litc18 MATCH
- B-L8/d32M in33554640 enc48 b0t1-0x26-m8 dsym0xb7-sb22-suf0 MATCH
- B-L8/d64M in67109072 enc48 b0t1-0x26-m8 dsym0xbf-sb23-suf0 MATCH
- C-L5/d1048576 in1048781 enc41 nblk1-tc2-lc8-litc12-dc0-flags0008-toks-c7/c7 LITERAL
- C-L5/d2097152 in2097357 enc41 nblk1-tc2-lc8-litc12-dc0-flags0008 LITERAL
- C-L4/d1048575 in1048779 enc39 nblk1-tc2-lc8-litc10-dc0-flags0008 LITERAL
- C-L5/d1048575 in1048780 enc45 nblk1-tc3-lc7-litc7-dc1-flags0200-t1-0x23-dsym0x8e-sb17 MATCH
- C-L5/d1048574 in1048779 enc45 t1-0x23-dsym0x8d-sb17 MATCH

## Unresolved

- Max-d sym beyond 64M/sb23 (to 2^30 per freshfrac3-A unconfirmed here; sb up to 31 possible, untested 24..31).
- Nonzero suffix values unsampled (all suf0 by power-of-two d choice; lengths 9..23 covered, values 0 only).
- Huffman sym widths untested (0 Huffman cells by design; litc18 still RAW; need counts>10 multi-value to force Huffman).
- L3/d4095 edge control not rerun here (relies freshfrac2 4095 MATCH; task A proves decoder accepts 4096, encoder side from sibling).
- L4/d65535|65536 edge not rerun (relies freshfrac2; task A proves decoder accepts 65536).
- Single-build (host system only). R3.41 open. E00/01/09 ladders out of scope (E05 only).
- OVER clamp not hit (all blocks exact-fill, no clamp; parser implements clamp but unexercised).
- Decoder maxDistance scalar (MshFilterMatch) not measured; filter consts [12,16,20] inferred from bounds, not read from binary.

## Files

ff4b_enc.c/ff4b_enc, ff4b_parse.py, ff4b_craft.py, ff4b_run_a/b/c.py, a/b/c_raw.log, a_*.bin/exp/dec, b_*.bin/enc/dec, c_*.bin/enc/dec, CHECKPOINT1-4.md, FRESHFRAC4_B.md (this).
Caveats: b_*.bin large (to 67M); c_*.bin to 2M. No commits. No Huffman parser (abort on mode2).
