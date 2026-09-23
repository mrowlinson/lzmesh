# SYMWIDTH — max-d syms + nonzero suffix + Huffman widths (20 cells)

Style: terse fragments. Host arm64 macOS 27.0. Selector E05. Dylib system.
Harness: sw_enc.c → sw_enc (u1/file, dlopen, malloc-checked, free-prompt). Parser: sw_parse.py (walk/footer/byteregion/lane-suffix + full Huffman S3.3-3.8). Drivers: sw_run.py (U1), sw_run_c.py + sw_gen_c.py (Huffman multi-match).
U1: P(L 0xA0+i)+CC(0xCC)*(d-L)+P+DD(0xDD)*200. Fresh new-dist expected. C-cells: 50×(Pi+E0..+CC*(di-8)+Pi)+DD200, Pi distinct E0E1E2E3-lo-hi-E6E7, di pool 1K..512K + target.
All cells: nblk1, RT OK (Apple dec==in), se1388428 sd65536. No commits.

## A — max-d ladder L8 d 2^26..2^30 (5 cells). sb24..27 EXIST. No top-out to 30.

All: tc3 lc7 litc10 dc1 flags0200 ml0 mt0 mlen0 md1 REPEAT. toks c7/26/4f t1-0x26 m8 new. low7 suf0. Formula-exact 5/5.

| d | in | enc | dsym | sb | lane0 | region | ib |
|---|---:|---:|---|---|---|---|---|
| 67108864 2^26 | 67109072 | 48 | 0xbf | 23 | 3 | 7 | 2 |
| 134217728 2^27 | 134217936 | 48 | 0xc7 | 24 | 3 | 7 | 2 |
| 268435456 2^28 | 268435664 | 49 | 0xcf | 25 | 4 | 8 | 3 |
| 536870912 2^29 | 536871120 | 49 | 0xd7 | 26 | 4 | 8 | 3 |
| 1073741824 2^30 | 1073742032 | 49 | 0xdf | 27 | 4 | 8 | 3 |

Lane step 3|4 between sb24|sb25 (d27|d28). Enc step 48|49 same edge. Sym storage 8b REPEAT all. sb = floor(log2(d+7))-3 holds.
Verdict: sb24,25,26,27 exist. No bound to 2^30. sb28 needs d≈2^31 (2G input, HOST-LIMIT untested). sb29..31 impossible under MAX_SIZE (need d≥2^32-7 >2G).

## B — nonzero suffix sb {9,13,17,20,24} × sval {1,max} low3=0 (10 cells). ACCEPT 10/10 EXACT 10/10.

All L8 U1 MATCH t1-0x26 m8. dsym low0 (0x48/68/88/a0/c0). RT OK. Formula-exact (dist==d).

| sb | sval | d | in | enc | dsym | suf | lane0 | region | ib |
|---|---|---|---|---|---|---|---|---|---|
| 9 | 1 | 4097 | 4305 | 47 | 0x48 | 1 | 2 | 6 | 2 |
| 9 | 511 max | 8177 | 8385 | 47 | 0x48 | 511 | 2 | 6 | 2 |
| 13 | 1 | 65537 | 65745 | 47 | 0x68 | 1 | 2 | 6 | 2 |
| 13 | 8191 max | 131057 | 131265 | 47 | 0x68 | 8191 | 2 | 6 | 2 |
| 17 | 1 | 1048577 | 1048785 | 48 | 0x88 | 1 | 3 | 7 | 2 |
| 17 | 131071 max | 2097137 | 2097345 | 48 | 0x88 | 131071 | 3 | 7 | 2 |
| 20 | 1 | 8388609 | 8388817 | 48 | 0xa0 | 1 | 3 | 7 | 2 |
| 20 | 1048575 max | 16777201 | 16777409 | 48 | 0xa0 | 1048575 | 3 | 7 | 2 |
| 24 | 1 | 134217729 | 134217937 | 48 | 0xc0 | 1 | 3 | 7 | 2 |
| 24 | 16777215 max | 268435441 | 268435649 | 48 | 0xc0 | 16777215 | 3 | 7 | 2 |

Suffix-bit read path verified nonzero values 1 + max across widths 9..24. Low3=0 coverage new (prior ladder low3 6/7 only). Lane bytes 2 for sb9/13 (9/13b→2B), 3 for sb17/20/24 (17/20/24b→3B). No width step at filter bounds (consistent 4A).

## C — Huffman distance syms d {4096,65536,1048576,2^26} (4 cells). SAME 4/4.

All: N50 multi-match, nblk1, flags0490 ml0 RAW mt2 mlen2 md2 HUFFMAN. tc243 lc472 litc59 dc52. RT OK. Target idx0 (first distance).
Huffman decode full (meta/group/round-robin/suffix-pass). Dists resolve exact incl pool 1K..512K + filler d8 + term d1.

| target d | in | enc | HUFF dsym | sb | suf | RAW exp | verdict | lanes | ib | region |
|---|---|---|---|---|---|---|---|---|---|---|
| 4096 | 4607696 | 505 | 0x4f | 9 | 0 | 0x4f sb9 | SAME | [75,49,50,49,47,47,48,54] | 7 | 426 |
| 65536 | 4669136 | 507 | 0x6f | 13 | 0 | 0x6f sb13 | SAME | [76,50,50,48,47,48,48,54] | 7 | 428 |
| 1048576 | 5652176 | 512 | 0x8f | 17 | 0 | 0x8f sb17 | SAME | [77,50,50,49,48,48,48,56] | 7 | 433 |
| 67108864 | 71712464 | 510 | 0xbf | 23 | 0 | 0xbf sb23 | SAME | [77,50,50,49,47,48,48,55] | 7 | 431 |

Verdict: YES. Huffman-coded dsyms identical values to RAW ladder/formula. Widths (sb) same. Entropy coding changes storage (Huffman code lengths) not symbol values.

## D — L6/d=2^30 bound spot (1 cell). MATCH.

L6 U1 d1073741824 in1073742030 enc47 t1-0x24 m6 dsym0xdf sb27 low7 suf0 lane[4,0..] ib3 region8. tc3 lc? litc8? dc1 flags0200. RT OK.
Verdict: MATCH. L6+ unbounded to 2^30. Consistent FRSF4 + task A (no encoder bound L6+).

## Evidence lines (all values)

- a-2p26 L8 d67108864 in67109072 enc48 b0t1-0x26-m8 dsym0xbf-sb23-low7-suf0 lane[3,0..]-ib2-region7 MATCH
- a-2p27 L8 d134217728 in134217936 enc48 dsym0xc7-sb24-suf0 lane[3,0..]-ib2 MATCH
- a-2p28 L8 d268435456 in268435664 enc49 dsym0xcf-sb25-suf0 lane[4,0..]-ib3-region8 MATCH
- a-2p29 L8 d536870912 in536871120 enc49 dsym0xd7-sb26-suf0 lane[4,0..]-ib3 MATCH
- a-2p30 L8 d1073741824 in1073742032 enc49 dsym0xdf-sb27-suf0 lane[4,0..]-ib3 MATCH
- b-sb9-s1 d4097 in4305 enc47 dsym0x48-sb9-low0-suf1 lane[2,0..]-ib2 ACCEPT-EXACT-MATCH
- b-sb9-smax d8177 in8385 enc47 dsym0x48-sb9-suf511 ACCEPT-EXACT-MATCH
- b-sb13-s1 d65537 in65745 enc47 dsym0x68-sb13-suf1 ACCEPT-EXACT-MATCH
- b-sb13-smax d131057 in131265 enc47 dsym0x68-sb13-suf8191 ACCEPT-EXACT-MATCH
- b-sb17-s1 d1048577 in1048785 enc48 dsym0x88-sb17-suf1 lane[3,0..]-ib2 ACCEPT-EXACT-MATCH
- b-sb17-smax d2097137 in2097345 enc48 dsym0x88-sb17-suf131071 ACCEPT-EXACT-MATCH
- b-sb20-s1 d8388609 in8388817 enc48 dsym0xa0-sb20-suf1 ACCEPT-EXACT-MATCH
- b-sb20-smax d16777201 in16777409 enc48 dsym0xa0-sb20-suf1048575 ACCEPT-EXACT-MATCH
- b-sb24-s1 d134217729 in134217937 enc48 dsym0xc0-sb24-suf1 ACCEPT-EXACT-MATCH
- b-sb24-smax d268435441 in268435649 enc48 dsym0xc0-sb24-suf16777215 ACCEPT-EXACT-MATCH
- c-d4096 in4607696 enc505 HUFF-md2-tc243-dc52 idx0-dsym0x4f-sb9-suf0-exp0x4f SAME lanes[75,49,50,49,47,47,48,54]-ib7-region426
- c-d65536 in4669136 enc507 idx0-dsym0x6f-sb13-suf0-exp0x6f SAME
- c-d1048576 in5652176 enc512 idx0-dsym0x8f-sb17-suf0-exp0x8f SAME
- c-d2p26 in71712464 enc510 idx0-dsym0xbf-sb23-suf0-exp0xbf SAME
- d-L6-2p30 L6 d1073741824 in1073742030 enc47 t1-0x24-m6-dsym0xdf-sb27-suf0 MATCH

## Unresolved

- sb28 (d≈2^31-7, 2G input) untested HOST-LIMIT. Malloc 2G+2G peak unsafe. No evidence for/against.
- sb29..31 unrepresentable under MAX_SIZE (need d≥4G). No encoder test possible. Decoder craft would violate C13 (dist>written) or C3 (ds>MAX). Untestable.
- Huffman code lengths (bit widths) per dsym not tabulated (values SAME recorded, lengths in bitstream but not extracted to table). Parser has tables; dump possible if needed.
- Nonzero suffix with low3≠0 at sb24? Covered low3=0 only for B (low3=7 covered A power-of-two suf0). Mixed low3+sval combos (e.g. low3=7 sval=1) not sampled. Formula predicts independent; no contrary evidence.
- Single-build (host system only). R3.41 open. No arm64e/sim cross-check.
- E00/E01/E09 ladders out of scope (E05 only).
- OVER clamp not hit (all exact-fill). MshFilterMatch maxDistance scalar not measured.

## Files

sw_enc.c/sw_enc, sw_parse.py, sw_run.py, sw_gen_c.py, sw_run_c.py, enc_*.bin (20), log_*.txt (20), in_c_*.bin (4+1 trial, to 71M), SYMWIDTH.md (this).
Mem-safe: malloc-checked (10=HOST-LIMIT, none hit), one cell at a time, free-prompt. Peak 2×1G (a_2p30/d_L6) OK.
No commits. No LZMESH-doc contact beyond ALLOW windows. No sibling code read (md only).
