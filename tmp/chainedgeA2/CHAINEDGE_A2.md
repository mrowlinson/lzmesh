# CHAINEDGE-A2 — far cross-block, ONE spanning match each

Slice: 5 cells only. Black-box Apple decoder only. No commits.

## Harness
- `harness.c` + `harness`: dlopen TARGET_DYLIB (default `libcompression.dylib`), dlsym `compression_decode_buffer`, alg `0xE05`, scratch NULL.
- usage: `harness <src.bin> <dst_cap> <dst.bin> [dylib]`; prints `RET SRC CAP DYLIB`.
- `gen_a2.py`: builds streams, expected outputs (byte-by-byte forward = naive memmove), runs harness, checkpoints `A2_raw.log` per cell.
- raw log: `A2_raw.log`.

## Controls (pass)
- ctrl1 raw `00 01 00 00 00 41 ff` cap1: RET 1, byte `41`. Harness + alg OK.
- ctrl_run S3.13 27B `'A'x16777216`: RET 16777216, all `0x41`. Compressed/REPEAT/rep0 path OK.
- (16MB `ctrl_run.out` deleted after verify; hashes logged.)

## Construction (all RAW, no Huffman)
- Block1: `D1=d+32`. lit `0..d-1`, tok `0xFE` (lit_esc,new=1,len30), lb1=esc(`d-1`,3), dist1=new `d` (sym+suffix in lanes), bs1=minimal lane0-suffix region. Sets `recent[0]=d`.
- Block2: `D2=d+18`. lit `f0 f1`, tok `0x87` (lit2,new0,rep0,len_esc), lb2=esc(`L2-2`,7), dist0, bs empty. ONE rep0 match, `L2=d+16`, dest `[D1+2,D1+2+L2)`, src `[34,34+L2)`, spans `D1=d+32` by 18B every cell. Overlaps dest for small d (forward copy).
- Stream: blk1+blk2+`ff`. C6/C7 checked in generator. Flags `0x0000` both.

## Distance codes (S3.11a)
- d16: v23 sym `0x0f` sbits1 sval0
- d64: v71 sym `0x1f` sbits3 sval0
- d256: v263 sym `0x2f` sbits5 sval0
- d1024: v1031 sym `0x3f` sbits7 sval0
- d4096: v4103 sym `0x4f` sbits9 sval0
- All sval0 (powers of two). bs1 payload all-zero. bs1 (`d<=1024`): `00000000000000007f000008` (payload8+idx4). d4096: `00000000000000000056150010` (payload9+idx4, lane0=2B).

## Evidence (RET/EXACT vs naive fwd-copy)
- CELL d=16 RET=82 EXPECT=82 ACCEPT=True EXACT=True mismatch=-1 got=82 stream=74 blk1=50 blk2=23 D1=48 D2=34 L2=32 lb1=`0c` lb2=`17` sha=`0a25ff615f23e26e`
- CELL d=64 RET=178 EXPECT=178 ACCEPT=True EXACT=True mismatch=-1 got=178 stream=122 blk1=98 blk2=23 D1=96 D2=82 L2=80 lb1=`3c` lb2=`47` sha=`25dafa77ad968bb3`
- CELL d=256 RET=562 EXPECT=562 ACCEPT=True EXACT=True mismatch=-1 got=562 stream=318 blk1=290 blk2=27 D1=288 D2=274 L2=272 lb1=`fc` lb2=`ff07010000` sha=`35edf054ea78a2cd`
- CELL d=1024 RET=2098 EXPECT=2098 ACCEPT=True EXACT=True mismatch=-1 got=2098 stream=1090 blk1=1062 blk2=27 D1=1056 D2=1042 L2=1040 lb1=`fffc030000` lb2=`ff07040000` sha=`3d952b72861d1cda`
- CELL d=4096 RET=8242 EXPECT=8242 ACCEPT=True EXACT=True mismatch=-1 got=8242 stream=4163 blk1=4135 blk2=27 D1=4128 D2=4114 L2=4112 lb1=`fffc0f0000` lb2=`ff07100000` sha=`18df00be332d9988`
- SUMMARY: 5/5 ACCEPT, 5/5 EXACT. Apple decoder follows naive forward memmove on spanning cross-block matches at all probed d.

## Span check
- src0=34 all cells. D1=d+32. src_end=50+d. Past boundary: 18B all cells. Dest start D1+2=d+34. d16 also overlaps dest (src_end66 > dest50); larger d: src_end just past D1, dest extends far beyond.

## Unresolved
- Non-zero suffix values unprobed (all sval0 here). Need odd d (e.g. 17,100,1000) to exercise suffix bits=nonzero.
- d>4096 unprobed (16M window claim untouched).
- Rep slots 1-3 cross-block unprobed (only rep0).
- HUFFMAN-coded distances + suffix interplay unprobed (only RAW symbols + lane suffixes).
- Raw-block recent-restore (S3.12c) unprobed.
- Reserved flag bits / strict-vs-lenient checks untouched.
- Single Apple build only (host `libcompression.dylib`); no second-build cross-check.
- `u32` index overread into footer for d4096 (load at payload+1) accepted; strict within-region reading untested.

## Files
- `harness.c`, `harness`, `gen_a2.py`, `A2_raw.log`, `CHAINEDGE_A2.md`, `cell_d*.bin/.expected/.out`, `ctrl1.*`, `ctrl0.*`.
