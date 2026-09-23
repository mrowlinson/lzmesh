# GAPH34 PREDICTIONS — commit BEFORE probes run

Role: gaph34 (P2 GAP-04 H3/H4). Terse fragments. Depth max.
Wall: clean-room. Apple decode via dlopen. lldb Apple TEXT ONLY. No commits.
Date: 2026-09-17. Status: PRED (no probe run yet).

## Carriers

- CARRIER-A: S3.13 worked 27B (`01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff`). ds=16777216. dc0+rep0+escape. Real Apple bytes.
- T(tc): template. tag 01, ds=1+2*tc LE32, bo=11, fo=11, payload `41 00`, empty bitstream, flags 0x0009, tc, lenc=0, litc=1, dc=0, END ff. Stream 22B. Replay: 'A' + tc×(len2,dist1). Valid iff C17 holds (ds exact) + scratch ceiling (S4.2.e).
- U-lit(tc): tok 0x40 (lit_run1,rep0,len0). litc=1+tc, ds=1+3*tc, lenc=0, dc=0. flags 0x0009. payload `41 40`.
- L-esc(tc): tok 0xC0 (lit_esc,rep0,len0). len REPEAT 1B `00`. lenc=tc, litc=1+3*tc, ds=1+5*tc. flags 0x0049. payload `41 C0 00`. bo=12 fo=12.
- D-new(tc): tok 0x20 (new_dist,len0). dist REPEAT 1B (d1=`00`). dc=tc, litc=1, lenc=0, ds=1+2*tc. flags 0x0209. payload `41 20 <dsym>`. bo=12 fo=12. sb must be 0 (empty bitstream → no suffix bits readable).
- HUFF-C: Apple-encoded text at E05/E00/E01/E09 (real HUFFMAN lanes). Bytes captured at probe time, logged.

## Scratch-ceiling model (S4.2.e, predicts CEILS boundary)

Order: dist(4×dc), dist_sym(dc), len(lenc), lit(litc), tok(tc). Each round32 (0→32 assumed; 62816-shape evidence). +2576 ≤ 65536.
T(tc): total = 96+32+round32(tc). Ceil: round32(tc) ≤ 62832 → tc ≤ 62816 ACCEPT, tc ≥ 62817 REJECT.
Boundary pair: 62816/62817. 65407 (0xFF7F): round=65408 → REJECT both legs (pred).

## H3-CMP: 0xb7/0x11 compare sites (16 cells)

| ID | Probe | Pred |
|---|---|---|
| H3-CMP-01 | lldb break compression_decode_buffer, x5 on E05 decode | x5=0xe05 |
| H3-CMP-02 | step dispatcher → impl addr inside libcompression TEXT | yes, 1 hop |
| H3-CMP-03 | disasm impl: cmp #0xb7 exists | ≥1 site |
| H3-CMP-04 | disasm impl: cmp #0x11 exists | ≥1 site |
| H3-CMP-05 | break 0xb7 site, decode CARRIER-A | hits ≥1 |
| H3-CMP-06 | break 0x11 site, decode CARRIER-A | hits ≥1 |
| H3-CMP-07 | 0xb7 hit count T(10) vs T(1000) | fixed (per-block, not per-token) |
| H3-CMP-08 | 0x11 hit count T(10) vs T(1000) | fixed (per-block) |
| H3-CMP-09 | T(17) vs T(18) | both ACCEPT (0x11 not tc-ceil) |
| H3-CMP-10 | T(183) vs T(184) | both ACCEPT (0xb7 not tc-ceil) |
| H3-CMP-11 | U-lit litc 17 (tc16) vs 18 (tc17) | both ACCEPT |
| H3-CMP-12 | L-esc lenc 17 vs 18 | both ACCEPT |
| H3-CMP-13 | D-new dc 17 vs 18 (dsym 00) | both ACCEPT |
| H3-CMP-14 | T(91) ds=183 valid vs U-lit(61) ds=184 valid | both ACCEPT |
| H3-CMP-15 | T(10) padded bo/fo 17 vs 18 (zero pad, cursor≤bo) | both ACCEPT |
| H3-CMP-16 | HUFF-C index_bits patched to 17 vs valid | valid ACCEPT, patched REJECT 0 |

## H3-PAL: 65407 boundary (8 cells)

| ID | Probe | Pred |
|---|---|---|
| H3-PAL-01 | T(65407) host | REJECT 0 (ceiling) |
| H3-PAL-02 | T(65406) host | REJECT 0 |
| H3-PAL-03 | T(62816) host | ACCEPT 125633B 'A' |
| H3-PAL-04 | T(62817) host | REJECT 0 |
| H3-PAL-05 | T(65407) Pal leg | REJECT 0 (holds-both) |
| H3-PAL-06 | T(62816) Pal leg | ACCEPT same bytes |
| H3-PAL-07 | U-lit(65406) litc=65407 host | REJECT 0 |
| H3-PAL-08 | Pal leg reachable (26.5 sim dylib on disk) | reachable |

If Pal unreachable: record, mark 05/06 UNRUN-PAL-MISSING (not fail).

## H3-SGH: signed-vs-hs (10 cells)

| ID | Probe | Pred |
|---|---|---|
| H3-SGH-01 | T(32768) host | ACCEPT 65537B (control) |
| H3-SGH-02 | T(40000) host | ACCEPT 80001B (unsigned; s16 would reject) |
| H3-SGH-03 | T(50000) host | ACCEPT 100001B |
| H3-SGH-04 | T(60000) host | ACCEPT 120001B |
| H3-SGH-05 | T(65535) host | REJECT 0 (unsigned ceil; s16 would accept/crash) |
| H3-SGH-06 | lldb: 0xb7 site branch kind | HS/LO family (unsigned) |
| H3-SGH-07 | lldb: 0x11 site branch kind | HS/LO family |
| H3-SGH-08 | lldb: scratch-ceil branch kind | HS/LO family |
| H3-SGH-09 | lldb: C3 MAX_SIZE branch kind | HS/LO family |
| H3-SGH-10 | ds=0x80000001 small body (T(10)+patched ds) | REJECT 0 (C3 or C17) |

## H3-MIS: misaligned scratch/dst/src (8 cells)

Carrier: T(100) (201B out). Scratch size 65536 unless noted.

| ID | Probe | Pred |
|---|---|---|
| H3-MIS-01 | scratch=NULL | ACCEPT, bytes == explicit |
| H3-MIS-02 | scratch aligned malloc | ACCEPT (control) |
| H3-MIS-03 | scratch+1 | ACCEPT same bytes |
| H3-MIS-04 | scratch+2 | ACCEPT same bytes |
| H3-MIS-05 | scratch+8 | ACCEPT same bytes |
| H3-MIS-06 | dst+1 (cap-1, same block) | ACCEPT prefix at dst+1 |
| H3-MIS-07 | src+1 (copy stream to srcbuf+1) | ACCEPT same bytes |
| H3-MIS-08 | scratch+3 | ACCEPT same bytes |

## H3-DR0: dc0-rep0 (8 cells)

| ID | Probe | Pred |
|---|---|---|
| H3-DR0-01 | CARRIER-A | ACCEPT 16777216×'A' |
| H3-DR0-02 | T(10) | ACCEPT 21×'A' |
| H3-DR0-03 | T(10) tok 0x00→0x20 (new_dist, dc0) | REJECT 0 (C14) |
| H3-DR0-04 | T(10) tok 0x00→0x08 (rep1) | ACCEPT 21×'A' |
| H3-DR0-05 | T(10) tok→0x10 (rep2) | ACCEPT |
| H3-DR0-06 | T(10) tok→0x18 (rep3) | ACCEPT |
| H3-DR0-07 | 1-tok escape: tok 07, len RAW `00`, lenc=1, ds=10 | ACCEPT 10×'A' |
| H3-DR0-08 | same + FF-redundant len (`ff 00 00 00 00`, lenc=5, ds=10) | ACCEPT 10×'A' |

## H4-SEL: selector sweep (12 cells)

H1/H2 replication note: P1 H1/H2 forges parallel-unavailable; use shape-equivalents: real HUFFMAN blocks (H1-shape) + C14/order forges (H2-shape). True cell-for-cell H1/H2×selector rerun awaits P1 artifacts (recorded OPEN).

| ID | Probe | Pred |
|---|---|---|
| H4-SEL-01 | CARRIER-A decode alg E00 | ACCEPT same bytes as E05 |
| H4-SEL-02 | CARRIER-A decode alg E01 | ACCEPT same |
| H4-SEL-03 | CARRIER-A decode alg E09 | ACCEPT same |
| H4-SEL-04 | CARRIER-A decode alg E05 | ACCEPT (control) |
| H4-SEL-05 | T(10) decode E00 | ACCEPT 21×'A' |
| H4-SEL-06 | T(10) decode E01 | ACCEPT |
| H4-SEL-07 | T(10) decode E09 | ACCEPT |
| H4-SEL-08 | C14-forge (DR0-03) decode E00 | REJECT 0 |
| H4-SEL-09 | C14-forge decode E01 | REJECT 0 |
| H4-SEL-10 | C14-forge decode E09 | REJECT 0 |
| H4-SEL-11 | Apple-encode text E00 → decode E05 | ACCEPT round-trip |
| H4-SEL-12 | Apple-encode text E01,E09 → decode E05 | both ACCEPT round-trip |

Decode-ignores-selector per S5.7.b (no level field, one decoder).

## H4-RC: return-code census (8 cells)

| ID | Probe | Pred |
|---|---|---|
| H4-RC-01 | CARRIER-A trunc 20B | 0 |
| H4-RC-02 | bad tag 0x02 at pos0 | 0 |
| H4-RC-03 | C13: D-new(1) dsym 0x07 (d8>written1) | 0 |
| H4-RC-04 | C15: tok 0x40, litc=1 (want 2nd lit) | 0 |
| H4-RC-05 | C16: tok 0x07 escape, lenc=0 | 0 |
| H4-RC-06 | C18: T(10) litc=2 (1 leftover) | 0 |
| H4-RC-07 | C19: T(10)+dc=1 REPEAT (no new_dist) | 0 |
| H4-RC-08 | HUFF-C bitstream last byte flip (index) | 0 |

Census verdict pred: 0-only on all error paths (no -1, no partial, no errno-signal). Undersize-dst excluded (returns capacity by design, not error).

## Totals

70 cells: CMP16 + PAL8 + SGH10 + MIS8 + DR0_8 + SEL12 + RC8. Pass bar: every cell pred=meas + bytes + transcript, or documented OPEN with reason.
