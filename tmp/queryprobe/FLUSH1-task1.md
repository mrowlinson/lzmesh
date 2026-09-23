# FLUSH1 — Task1 reads + base reconstruction (oracle-only)

Docket: SQ-u6t-1 (e00 REV-8 4th gate) + SQ-u6t-2 (ZA-415 bulk leniency).
Exclusion chain (carried): cap + wrap-lit/decode_len + wrap-match + overlong-5B + C21 — all silent.

## Reads done
- GAPLOG-u6t.md (queries + exclusion chain), FUZZDEC-R8.md (verdict/delta/triage/repros),
  SPECFINAL-v2.md S1-S7 + App A-D (accept/reject map; gap area S3.3.d / S3.10 / S4.3-S4.4),
  decfuzz_r8.py (op semantics + seeding), repro metas, oracle_probe.py + oracle_harness.py
  (dlopen pattern; harness `got==out_size` check NOT reused — raw ret needed).
- Wall kept: no portrepo/impldec/implenc reads; no port binary runs.

## Oracle bench (tmp/queryprobe/oq.py)
- Own ctypes dlopen of /usr/lib/libcompression.dylib; decode() returns raw (ret, bytes);
  verdict() uses cap=raw+1024 (fuzzdec DECODE_SIZE mirror). Smoke: 4-level roundtrip OK.

## Base reconstruction (both repros cracked)
- R8R1 (REV, e00, swap2 m13, raw100 len51): seed RNG -> swap pos 28,29. Unswapped base:
  oracle OK 100B (sha bffa7eb6c3c0f07d). Pair: base ok / mutant refused, 2-byte adjacent swap.
  Parse mutant: COMP ds100 bo11 fo40 modes 0x4a [m1=2 HUFF lit! m2=1 m3=1 m4=0] tc1 lc1 litc100 dc0,
  ib4 idx5. Lane layout: payload [11,35) 24B; L0=10 [11,21), L1..L6=2B each, L7=2B [33,35).
  Swap @28,29 straddles L4/L5 boundary (L4=[27,29) L5=[29,31)); base 00 02 -> mutant 02 00.
- R8R2 (ZA, e00, byte1 m39, raw33 len23): seed RNG -> pos 11, newval 0x1e. Base hunt:
  apple_encode(single-byte-run x33, e00) over all 256 run bytes -> UNIQUE hit run 0x41 ('A'):
  output len 23, differs from mutant ONLY at byte 11 (base 0x1d=29). Base = valid Apple L0.
  Parse: COMP ds33 bo12 fo12 (EMPTY region, bo==fo, no lane index) modes 0x49 [1,1,1,0]
  tc1 lc1 litc33 dc0. Repeat-value bytes @9,10,11 = 41 c0 {1d->1e}.
  So: single-increment 29->30 of third repeat byte flips PORT ok->refused, oracle stays ok-33B.
  NOTE: bo==fo here -> R8R2 mechanism is NOT S3.3.d-index (no index exists); S3.3.d-skip
  hypothesis needs fo>bo rows — ZA survey must split bo==fo vs fo>bo.

## Next (task2): probe matrices
- Q1: full 50-swap map on R8R1-base + bytes 28,29 x256 sweeps (value sensitivity) + lane-boundary test.
- Q2: bytes 9,10,11 x256 sweeps on R8R2-base (field roles + oracle accept sets) + ZA e00 survey
  (mutation-site field census over len-preserving-op rows) + S3.3.d-skip forges (fo>bo, dist0,
  no-Huffman, invalid index) on self-encoded bases.
