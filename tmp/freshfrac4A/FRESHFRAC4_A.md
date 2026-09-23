# FRESHFRAC4-A — dist-sym width ladder (12 cells)

Style: terse fragments. Host arm64 macOS 27.0. Selector E05. Target system libcompression (dlopen-capable harness, dylib=system).
Harness: ff4a_enc.c → ff4a_enc (enc/dec/verify, optional dylib arg). Parser: ff4a_parse.py (walk/footer/RAW-REPEAT/lane-suffix, S2/S3 window). Driver: ff4a_run.py. Dumper: ff4a_dump.py.
Layout (U1 bound-cell): P(L=8, 0xA0..A7) + CC*(d-8) + P + DD*200. Fresh L8, new-dist expected all d.
All cells: nblk=1, ntok=3, toks=[0xc7,0x26,0x4f], t1=new m8 d=target. byte_ok 12/12 (replay==input). No Huffman.
Modes all cells: flags 0x0200, ml=0 RAW, mt=0 RAW, mlen=0 RAW, md=1 REPEAT (dc=1, single-value). tc=3 lc=7 litc=10 dc=1. bref 21/21.
Scratch all: enc 1388428 dec 65536. match=1 all.

## Ladder (measured, formula-exact 12/12)

| d | in | enc | dsym | sb | low3 | suf | sufbits | lane0B | region | ib | tok1 |
|---|---:|---:|---|---|---|---|---|---|---|---|---|
| 2048 | 2256 | 46 | 0x47 | 8 | 7 | 0 | 8 | 1 | 5 | 1 | 0x26 m8 |
| 4095 | 4303 | 47 | 0x4e | 9 | 6 | 0 | 9 | 2 | 6 | 2 | 0x26 m8 |
| 4096 | 4304 | 47 | 0x4f | 9 | 7 | 0 | 9 | 2 | 6 | 2 | 0x26 m8 |
| 8192 | 8400 | 47 | 0x57 | 10 | 7 | 0 | 10 | 2 | 6 | 2 | 0x26 m8 |
| 32768 | 32976 | 47 | 0x67 | 12 | 7 | 0 | 12 | 2 | 6 | 2 | 0x26 m8 |
| 65535 | 65743 | 47 | 0x6e | 13 | 6 | 0 | 13 | 2 | 6 | 2 | 0x26 m8 |
| 65536 | 65744 | 47 | 0x6f | 13 | 7 | 0 | 13 | 2 | 6 | 2 | 0x26 m8 |
| 131072 | 131280 | 47 | 0x77 | 14 | 7 | 0 | 14 | 2 | 6 | 2 | 0x26 m8 |
| 524288 | 524496 | 47 | 0x87 | 16 | 7 | 0 | 16 | 2 | 6 | 2 | 0x26 m8 |
| 1048575 | 1048783 | 48 | 0x8e | 17 | 6 | 0 | 17 | 3 | 7 | 2 | 0x26 m8 |
| 1048576 | 1048784 | 48 | 0x8f | 17 | 7 | 0 | 17 | 3 | 7 | 2 | 0x26 m8 |
| 2097152 | 2097360 | 48 | 0x97 | 18 | 7 | 0 | 18 | 3 | 7 | 2 | 0x26 m8 |

Lanes all: [lane0,0,0,0,0,0,0,0]. dists re-resolve exact via (8<<sb)+low3+8*suf-7.
Suffix values all 0 (chosen d give v>>3 = power-of-two; low sb bits zero). Suffix BITS = sb column.

## Bound-pair verdicts

- 4095|4096: sb 9|9 SAME. dsym 0x4e|0x4f (low3 6|7 only). lane0 2|2. region 6|6. NO step.
- 65535|65536: sb 13|13 SAME. dsym 0x6e|0x6f (low3 only). lane0 2|2. region 6|6. NO step.
- 1048575|1048576: sb 17|17 SAME. dsym 0x8e|0x8f (low3 only). lane0 3|3. region 7|7. NO step.
- Sym storage: 8b RAW/REPEAT all 12. NO step anywhere.
- Huffman widths: N/A (zero Huffman substreams in 12/12).
- Lane-byte steps observed: 1|2 between sb8|sb9 (d2048|d4095), 2|3 between sb16|sb17 (d524288|d1048575). NOT at filter bounds.

## Verdict

NO. Filter bounds 4095/4096, 65535/65536, 1048575/1048576 are NOT dist-sym width boundaries.
sb steps at v=2^n i.e. d=2^n-7 (4089, 65529, 1048569), 6-7 below each filter bound. Filter layer separate from distance coding.
dist formula S3.11 holds exact 12/12 across sb 8..18.

## Evidence lines

- d2048 b0t1 0x26 m8 dsym0x47 sb8 low3-7 suf0 lane[1,0..] ib1 in2256 enc46
- d4095 b0t1 0x26 m8 dsym0x4e sb9 low3-6 suf0 lane[2,0..] ib2 in4303 enc47
- d4096 b0t1 0x26 m8 dsym0x4f sb9 low3-7 suf0 lane[2,0..] ib2 in4304 enc47
- d8192 b0t1 0x26 m8 dsym0x57 sb10 low3-7 suf0 lane[2,0..] ib2 in8400 enc47
- d32768 b0t1 0x26 m8 dsym0x67 sb12 low3-7 suf0 lane[2,0..] ib2 in32976 enc47
- d65535 b0t1 0x26 m8 dsym0x6e sb13 low3-6 suf0 lane[2,0..] ib2 in65743 enc47
- d65536 b0t1 0x26 m8 dsym0x6f sb13 low3-7 suf0 lane[2,0..] ib2 in65744 enc47
- d131072 b0t1 0x26 m8 dsym0x77 sb14 low3-7 suf0 lane[2,0..] ib2 in131280 enc47
- d524288 b0t1 0x26 m8 dsym0x87 sb16 low3-7 suf0 lane[2,0..] ib2 in524496 enc47
- d1048575 b0t1 0x26 m8 dsym0x8e sb17 low3-6 suf0 lane[3,0..] ib2 in1048783 enc48
- d1048576 b0t1 0x26 m8 dsym0x8f sb17 low3-7 suf0 lane[3,0..] ib2 in1048784 enc48
- d2097152 b0t1 0x26 m8 dsym0x97 sb18 low3-7 suf0 lane[3,0..] ib2 in2097360 enc48

## Unresolved

- sb-step edges (4088|4089, 65528|65529, 1048568|1048569) not probed; inferred from formula + ladder, not directly measured.
- Nonzero suffix values not sampled (all suf0 by d choice); suffix-bit read path verified only at value 0 (lengths vary 8..18, lane bytes 1..3).
- Huffman sym widths untested (zero Huffman cells by design; counts ≤10 force RAW/REPEAT).
- Single-build (host system only). R3.41 open.
- E00/E01/E09 ladders out of scope (E05 only).

## Files

ff4a_enc.c/ff4a_enc, ff4a_parse.py, ff4a_run.py, ff4a_dump.py, ff4a_raw.log, CHECKPOINT.md, in_d*.bin, enc_d*.bin.
