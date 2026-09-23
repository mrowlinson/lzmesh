# LENGTHS — multi-corpus scratch lengths-array isolation

Role: cleanroom-re. Tags: MEASURED/SYMBOL/INFERRED+chain/APPLE-DOC.
Wall: reads per brief only (KICKOFF-CLEANROOM; 03 full; 02 lines 1-1004; 10 lines 133-298;
VERDICT3.md method ref). No forbidden material contacted. Same boot as sibling
(msh_decode runtime 0x19630DBE0 identical, re-observed).
Artifacts (this dir): len_probe.c + len_probe, s_<corpus>.lldb, run_<corpus>.log,
pre/post_<corpus>.bin, lenscan.py, scan_<corpus>.log, gapgroups.py, gen_lldb.sh.

## Method (own probe + lldb pre/post, re-derived from 03 S7.3/S7.6)

- Probe: 65536B input/corpus, LCG(0x12345678) own PRNG; alpha2 {41,42}, alpha4 {41..44},
  alpha16 {40..4F}, text = periodic English paragraph. Encode via 0xE05 NULL scratch;
  decode with explicit 64KiB scratch poisoned 0xA5. [MEASURED]
- lldb per corpus: break compression_decode_buffer; save x4->$sc; dump 65536B pre;
  write-watch 8B @x0(dst); continue to first-output stop; dump 65536B post via $sc.
  x4==&g_scratch observed all runs (control). [MEASURED]
- Scan: step-1 sliding 256-windows over full 64KB; gate all values<=15; Kraft-exact
  integer test (sum 2^(M-L)==2^M), Fraction confirm; 248-scan secondary; <=15-window
  census; ramps (+1 runs>=8) + perms (03 S6.4 find_permutations) near candidate. [MEASURED]

## Baseline (own probe) [MEASURED]

| corpus | distinct | enc | dec | match | dec_scratch | enc_scratch |
|---|---|---|---|---|---|---|
| alpha2 | 2 | 11384 | 65536 | 1 | 65536 | 1388428 |
| alpha4 | 4 | 19853 | 65536 | 1 | 65536 | 1388428 |
| alpha16 | 16 | 37906 | 65536 | 1 | 65536 | 1388428 |
| text | 39 | 343 | 65536 | 1 | 65536 | 1388428 |

Own alpha4 enc=19853 vs VERDICT3 sibling 19909: different bytes, independent corpus. [MEASURED]

## Capture (lldb) [MEASURED+SYMBOL]

- Pre md5 all 4: ee85d8ca0adf99e8be5ce2ce681908de (=64K x 0xA5).
- Post md5: alpha2 674a7556332f2bdd711b38f7468c0bd9; alpha4 0eacd828b36d8aa892f09e635122e5b6;
  alpha16 f3f62897c06a195166a1f939fdae7f72; text 29e8e416a7c7eb3169d39b91dcaff625.
- First-output stop all 4: msh_decode_buffer+2448 via compression_decode_buffer+524;
  x5=0xe05; first bytes 42/42/41/54 (=each corpus byte 0: B/B/A/T). [SYMBOL stop PC]

## Per-corpus isolation [MEASURED]

### alpha2 — off=18540, nonzero=56, maxlen=8, Kraft=1 (Fraction True)

- hist {0:200,5:20,6:19,7:3,8:14}; nchanged=17396 extent=[28..19051] runs=23.
- Uniqueness: exactly 1 Kraft-exact 256-window in 64KB; 248-scan 1 (@18540);
  <=15-window census 1 (=this window).
- Span [0..55], 7 groups [0..6], each 8/8 full, 0 interior zeros. arr[192..255] all 0.
- Gap before: 1552B poison (last changed @16987). Tail: perm @18795 len33
  [0,16..23? no: 0,16,17,18,19,24..39,8..15,20..23]; ramps @18800 24..39,
  @18816 8..15, @18844 48..255 len208 ending exactly @19051=extent end.

### alpha4 — off=18572, nonzero=86, maxlen=9, Kraft=1 (Fraction True)

- hist {0:170,5:4,6:41,7:22,8:13,9:6}; nchanged=17914 extent=[28..19083] runs=15.
- Uniqueness: exactly 1 Kraft-exact 256-window; 248-scan 1 (@18572); <=15 census 1.
- Span [0..87], 11 groups [0..10]; group0 6/8 (zeros @1,2), rest 8/8.
  arr[192..255] all 0. Nonzero=86 + maxlen=9 identical to VERDICT3 sibling values
  (their hist {0:170,5:6,6:37,7:21,8:14,9:8}); offset differs (18572 vs 18492).
- Gap before: 1040B (last changed @17531). Tail: perms @18873 len17, @18895 len12
  [8..16,19,20,22], @18908 len8 [0,3,4,5,6,7,1,2]; ramps @18855 65..81,
  @18876 23..31, @18895 8..16, @18916 88..255 len168 ending exactly @19083.

### alpha16 — off=18540, nonzero=73, maxlen=9, Kraft=1 (Fraction True)

- hist {0:183,5:23,6:9,7:7,8:10,9:24}; nchanged=17914 extent=[28..19051] runs=19.
- Uniqueness: exactly 1 Kraft-exact 256-window; 248-scan 3 (@18540,18541,18542:
  2 leading zeros -> zero-pad slides, all contained in 256-window: 18542+248=18790
  <=18796); <=15 census 73 = run [10613..10684] + @18540.
- Lookalike @10613 (327B all-<=15): Kraft=388707/8192 ~47.45 (73 ones), max 13,
  dense small values head..tail, no group structure -> EXCLUDED by Kraft-exact gate
  (decoded substream payload, small-valued symbols). Isolation stands.
- Span [2..87], 11 groups [0..10], ragged edges (4,7,8,8,8,8,8,8,8,5,1).
- Gap before: 1040B (last changed @17499). Tail: perm @18828 len35; ramps @18798
  51..71, @18819 40..47, @18854 17..24, @18884 88..255 len168 ending exactly @19051.

### text — off=2700, nonzero=30, maxlen=5, Kraft=1 (Fraction True)

- hist {0:226,4:2,5:28}; nchanged=1575 extent=[28..3211] runs=7.
- Uniqueness: exactly 1 Kraft-exact 256-window; 248-scan 6 (@2700..2705: 5 leading
  zeros -> slides, contained: 2705+248=2953 <=2956); <=15 census 1.
- Span [5..47], 6 groups [0..5], ragged (1,3,8,7,8,3).
- Gap before: 1552B (last changed @1147). Tail: perms @2955 len28, @2986 len13
  [0,1,2,3,4,6,7,8,9,10,12,15,26]; ramps @2973 30..39, @3004 48..255 len208
  ending exactly @3211.

## Differential verdict

1. Offset MOVES: 18540 / 18572 / 18540 / 2700. Rejects fixed-address table.
   Same-offset pair (alpha2,alpha16) carries different content -> placement reuses
   slot, values content-dependent. [MEASURED]
2. Nonzero 56/86/73/30 vs input distinct 2/4/16/39: varies (not fixed/joint-constant)
   but does NOT track input alphabet (16->73 < 4->86; 39->30 smallest). Rejects
   literals-table-mirrors-input. [MEASURED]
3. NOT literals: all spans <88 (low symbols) while alpha inputs live at 0x40+ and
   text at 0x20+; a literals table would peak at input byte values. [INFERRED,
   chain: span max 87/87/87/47 vs input floors 0x40/0x40/0x40/0x20 -> disjoint]
4. S3.8-like per-substream shape: groups of 8 contiguous from group 0 (7/11/11/6
   groups), zeros allowed inside transmitted groups (alpha2 0, alpha4 2, alpha16 15,
   text 18 interior zeros); maxlen 8/9/9/5 all <=10 (S3.7.a). [MEASURED + INFERRED,
   chain: 8-group contiguity + transmitted-but-zero symbols = S3.8 group_bitmap shape]
5. Surviving-table reading: exactly one lengths array per dump + single shared
   table-build area (S4.2.e HUFFMAN_SCRATCH) -> last-built HUFFMAN substream table
   survives; low-symbol span points at a derived substream (token/length/distance
   family), identity OPEN. [INFERRED, chain: uniqueness x4 + S4.2.e single region +
   span<88; strength moderate]
6. Tail grammar repeats x4: lengths(256) + small tables/perms + terminal ramp ending
   exactly at extent end (48..255 for alpha2/text, 88..255 for alpha4/alpha16);
   gap pair (alpha2,text)=1552B / (alpha4,alpha16)=1040B. Pattern MEASURED,
   mechanism OPEN.
7. Second-corpus confirmation of alpha4 isolation: own independent alpha4 (enc 19853)
   reproduces unique Kraft-exact 256-array, nonzero=86, maxlen=9 — same summary as
   VERDICT3, different offset/content. Phenomenon robust; values content-dependent.
   [MEASURED]

## Unresolved

1. Which substream owns the surviving table (tokens vs length_bytes vs distances).
   Needs decode-stage-qualified dumps (pre/post per substream) or encoder-side
   single-substream-HUFFMAN corpora.
2. Gap/terminal-ramp pairing mechanism ((alpha2,text) vs (alpha4,alpha16)).
3. Bytes [0..27] untouched all 4 (sibling: [0..11]) — scratch header layout unknown.
4. Gap-byte ambiguity (0xA5 written vs untouched) inherited from VERDICT3 OPEN-2.
5. Text maxlen 5 / 30-nonzero table: consistent with small-token-parse reading but
   no direct substream-count cross-check done (footer not dumped this task).
