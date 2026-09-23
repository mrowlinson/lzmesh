# HUFFMIN — huffman min-length + degenerate single-symbol tables
Style: terse fragments. Depth max. Wall: clean-room. Black-box Apple decoder only.
Scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmin/ only. No commits.
Reads: KICKOFF full; 03 full; 02 L1-1001; 10 L133-298; CONSISTENCY*.md 20-line heads only.
No search LZMESH docs. No port source. No disasm. Mechanics local only.

## Harness
- huffmin_probe.c: linked -lcompression, dlopen TARGET_DYLIB if env set. Reports ret, walkclean, fnv1a64, prefix_hex, src_hex.
- huffmin_encode.c: Apple encoder helper for baselines only.
- build_block.py: hand crafter. Canonical S3.7.b, Kraft 1024, meta auto-craft (split-min, most-freq shortest), lanes i%8, header lane0 only, index S3.3/S5.6.
- Baseline: t_run 100xA Apple enc 23B walk [C ds100 bo12 fo12 blen22] END ret100. Sanity hand-HUFFMAN k2 [1,1] ret100 MATCH.
- dec_scratch 65536. Build macOS 27.0 26A428 arm64. Dylib: system libcompression (linked).
- Walk-clean: all 36 mut streams wc=1. Walk bytes per case in logs/*.log (walk= + src_hex=).

## Replay frame (all literals-HUFFMAN unless noted)
- D=100. LIT=20 (or noted). Tok 0xC7 (lit esc + len esc). Lens [16,71]: lit_run 19 extra16, match80 code78 extra71.
- L10: lens [6,81]. L5: [1,86]. L1: tok 0x07 lens [90]. L22: [18,69].
- Expected out: lit + last*(D-len(lit)). Verified MATCH every ACCEPT via full_hex.
- Flags 0x000A (LIT HUFF, TOK REPEAT, LEN/DIST RAW). Tokens-HUFFMAN cases flags 0x0010.

## (a) k small x min — Kraft decides, min alone never
| case | k | lens | kraft | ret | out |
|---|---|---|---|---|---|
| a_k1_min1 | 1 | [1] | 512 | 0 | REJECT |
| a_k1_min2 | 1 | [2] | 256 | 0 | REJECT |
| a_k1_min3 | 1 | [3] | 128 | 0 | REJECT |
| a_k2_min1_valid | 2 | [1,1] | 1024 | 100 | ACCEPT MATCH fnv b91bc940dbd4aed9 |
| a_k2_min1_invalid | 2 | [1,2] | 768 | 0 | REJECT (min1 yet incomplete) |
| a_k2_min2 | 2 | [2,2] | 512 | 0 | REJECT |
| a_k2_min3 | 2 | [3,3] | 256 | 0 | REJECT |
| a_k3_min1_valid | 3 | [1,2,2] | 1024 | 100 | ACCEPT MATCH |
| a_k3_min1_invalid | 3 | [1,3,3] | 768 | 0 | REJECT |
| a_k3_min2 | 3 | [2,2,2] | 768 | 0 | REJECT |
| a_k3_min3 | 3 | [3,3,3] | 384 | 0 | REJECT |
Walk: fo33 blen43 END43 (min3 len3-bit meta fo37 blen47 END47). All wc1.

## (b) min sweep k fixed
| case | k | lens | kraft | ret | out |
|---|---|---|---|---|---|
| b_k4_min1 | 4 | [1,2,3,3] | 1024 | 100 | ACCEPT MATCH |
| b_k4_min2 | 4 | [2,2,2,2] | 1024 | 100 | ACCEPT MATCH (min2 ok) fnv 6da8f793e7fa8cbd |
| b_k4_min3_invalid | 4 | [3,3,3,3] | 512 | 0 | REJECT |
| b_k8_min3 | 8 | [3x8] | 1024 | 100 | ACCEPT MATCH (min3 ok) fnv 655960341d8b9fd1 |
| b_k8_min1 | 8 | [1,3x7] | 1408 OVER | 0 | REJECT over-subscribed |
| b_k8_min2_valid | 8 | [2,2,3,3,4,4,4,4] | 1024 | 100 | ACCEPT MATCH |
| e_over_k3 | 3 | [1,1,1] | 1536 OVER | 0 | REJECT over small-k |
Verdict: min1/2/3 each ACCEPT iff Kraft==1024. Min never sufficient, never blocking.

## (c) degenerate k=1
| case | table | payload | kraft | ret | out |
|---|---|---|---|---|---|
| a_k1_min1 | k1 [1] | 41x20 | 512 | 0 | REJECT |
| c_k1_payload10 | k1 [1] | 41x10 | 512 | 0 | REJECT (count10 irrelevant, Kraft) |
| c_count1_k1 | k1 [1] | 41x1 | 512 | 0 | REJECT |
| c_k1_dummy2 | k2 [1,1] 41+40 | 41x20 | 1024 | 100 | ACCEPT MATCH fnv 919261d38b7de779 (single-symbol payload ok iff table completed) |
| c_k1_dummy4 | k4 [2x4] | 41x20 | 1024 | 100 | ACCEPT MATCH |
| c_count5_valid | k2 [1,1] | ABABA | 1024 | 100 | ACCEPT MATCH (HUFFMAN count5<=10 allowed; encoder RAW rule not enforced) |
| c_count1_valid | k2 [1,1] | 41x1 | 1024 | 100 | ACCEPT MATCH (HUFFMAN count1 allowed) |
| c_repeat_baseline | REPEAT | 41x20 | — | 100 | ACCEPT bo13 fo13 empty bitstream |
| e_tok_valid | tokHUFF k2 C7+00 | tok [C7] | 1024 | 100 | ACCEPT MATCH (tokens same rule) |
| e_tok_k1 | tokHUFF k1 [1] | tok [C7] | 512 | 0 | REJECT (degenerate rejects in tokens too) |
Verdict: k=1 table (single non-zero length) unrepresentable Kraft-complete, always REJECT. k=1 payload ACCEPTS iff table padded with dummy (never-emitted symbol) to Kraft 1024.

## (d) empty-range guard
| case | gbits | kraft | ret |
|---|---|---|---|
| d_allzero_g1 | auto 0 (no groups) | 0 | 0 REJECT |
| d_allzero_bitmap1 | forced 1 (group0 zeros) | 0 | 0 REJECT |
| d_bitmap0_nonzero | forced 0 (lens k2 hidden) | decoder sees 0 | 0 REJECT (bitmap0 always, nothing transmitted) |
| d_meta_allzero | meta 11x0 | meta Kraft 0 | 0 REJECT |
| d_extra_empty_group | 0x101 (valid k2 + zero group0) | 1024 | 100 ACCEPT MATCH (extra zero group harmless) |
| d_len0_payload | k2 [1,1], payload has 43 len0 | 1024 | 100 ACCEPT all-41 (dummy 0-bit decoded as 41; no payload-vs-table validation) |
Verdict: all-zero REJECT (code 0). Zero groups tolerated iff Kraft holds. Decoder never validates payload symbols against table (impossible — bits always decode to some table entry).

## Extra edges
- e_max10 k11 [1..10,10] kraft1024 ret100 MATCH fnv 812772ce97da6373. Max10 ACCEPTS (spec limit holds). Lanes [11,4,4,3,3,4,3,3] ib4.
- e_max9 k10 max9 ret100 MATCH (control).
- e_sparse 0x00/0xFF groups0+31 gbits 0x80000001 used16 ret100 MATCH. Sparse bitmap fine.
- Meta degenerate: b_k8_min3 used 8x3 single-distinct -> meta [1,1] degenerate per S3.8.d ACCEPTS. e_max10 11-distinct meta max4 ACCEPTS. 44/331 degenerate rate (LANES head) consistent.

## Cross-validate (CONSISTENCY heads only, 20-line cap)
- LANES: headers 331/331 Kraft==1, table Kraft 331/331, table_max 1-9 never 10, meta_max 1-5, degenerate 44/331, HUFFMAN min counts L17/T19/N23/D116, HUFFMAN->non-empty 115/115.
- AGREE: Kraft enforced exact (ours 14/14 ACCEPT iff 1024, 22/22 REJECT iff !=1024, incl over 1408/1536). Degenerate meta ACCEPTS. HUFFMAN->non-empty (our c_repeat empty bitstream REPEAT-only; every HUFFMAN non-empty).
- EXTEND: table_max 10 never observed in Apple output yet decoder ACCEPTS (e_max10). Encoder floor counts (>10) not decoder-enforced (count5/count1 ACCEPT).
- REPLAY head: HUFFMAN+empty reject, mode3 reject — consistent (untested here, out of scope).
- No conflict. Port-observed behavior: spec S3.7.c Kraft exact holds; min-length no independent gate.

## Evidence lines (all values; logs/ has full walk + src_hex + fnv)
- 36/36 walkclean=1. ACCEPT 14/36 ret=100 (or 100 each), REJECT 22/36 ret=0. No other codes (decoder signals 0 only).
- ACCEPT fnv: a_k2 b91bc940dbd4aed9; b_k4_min2 6da8f793e7fa8cbd; b_k8_min3 655960341d8b9fd1; c_dummy2 919261d38b7de779; e_max10 812772ce97da6373; rest in logs.
- Walk bytes ex: a_k2 [C ds100 bo12 fo33 blen43] END43 src 01640000000c002100...ff; b_k8_min3 fo37 blen47 END47; e_max10 fo52 blen62 END62; e_tok_valid bo31 fo52 blen62 END62; c_repeat bo13 fo13 blen23 END23.
- Output: every ACCEPT full_hex MATCHES lit+last*(D-len). d_len0 substitution all-41 recorded.

## Unresolved
- U1 lengths/distances HUFFMAN degenerate: tested literals + tokens count1 only. Same header machinery (S3.8) predicts same Kraft gate; lengths/distances multi-symbol HUFFMAN not directly measured.
- U2 meta_max 6-7: 3-bit field allows 7, Apple emits 1-5 (LANES). Forced unbalanced meta (max6) not probed (metaedge scope).
- U3 max_len 10 ceiling vs 11: 11 untransmittable (meta alphabet 0-10). Over-long via corrupt meta values impossible (3-bit cap 7 for meta, 4-bit? main values cap 10). Boundary closed by construction.
- U4 error codes beyond 0: decoder returns 0 only; no distinct codes for Kraft vs bitmap vs meta. Recorded 0 throughout.
- U5 encoder mode floors (count<=10 RAW, single-value REPEAT): decoder ignores (proven). Byte-identity encoders must still follow S5.5.

## Files
- huffmin_probe.c/.dSYM/huffmin_probe, huffmin_encode.c, build_block.py, run_mutations.py, run_round2.py, run_round3.py, sanity.py, verify_round1.py
- mut/*.lz (36), logs/*.log (36) + run1_console.txt + run2_console.txt + run3_console.txt + verify1.txt
- t_run.txt/t_run.lz (Apple baseline), sanity.lz
