# GHIDRAVERIFY.md — LZMESH decomp re-verified with real Ghidra headless output

- status: LIVE (not blocked). Owner acceptance confirmed: all analyzeHeadless calls ran clean, no hang/prompt.
- verdict: **GHIDRA-DIFF NONE-CONFIRMED** — zero Ghidra-only code finds; 4-way exact agreement.

## 1. Liveness (step 1)
- analyzeHeadless: /opt/homebrew/Cellar/ghidra/12.0.4/libexec/support/analyzeHeadless
- no-args probe: RC=1 usage printed, no license prompt, no hang (log: 00-gate-liveness.md)
- trivial: import+analyze /usr/bin/true RC=0 ("Analysis succeeded", "Import succeeded")
- note: project_location dir must pre-exist; macOS lacks timeout(1) → python3 subprocess timeouts used
- java openjdk 25.0.2 Temurin; python3 3.14.6; ipsw 3.1.666; r2 6.2.2; Ghidra 12.0.4

## 2. Targets + re-derived bounds (step 2; trusted nothing)
- 27.0 primary: iOS 27.0 sim cryptex dyld_sim_shared_cache_arm64 (dyld_v1 arm64 iOsSimulator, 1826 imgs)
  - no standalone dylib in 27.0 RuntimeRoot (/usr/lib has 46 entries, libcompression absent) → extracted via
    `ipsw dyld macho <DSC> /usr/lib/libcompression.dylib --extract --output out --force`
  - out/libcompression.dylib 6377472 B, sha256 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3
  - arm64 non-PAC; nm 654 (450 t/113 s/54 T); posctl _compression_decode_buffer = 1
  - __text 396484 __const 486961 __cstring 311; PAC insns 0
- 26.5 predecessor: standalone arm64, 961088 B, sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e
  - nm 621 (431 t/101 s/54 T); posctl 1; Msh 0; __text 371132 __const 485569 __cstring 311; PAC 0
- nm bounds 27.0 (next-symbol distance, contiguous span _zcfree → _HuffmanBufferEncodeIO):
  - _msh_decode_scratch_size 0x25d29ffa4 +8
  - _msh_decode_buffer 0x25d29ffac +3612
  - _MshDecoderFetchStream 0x25d2a0dc8 +224
  - _msh_encode_scratch_size 0x25d2a0ea8 +52
  - _msh_encode_buffer 0x25d2a0edc +7908
  - _MshEncoderFlush 0x25d2a2dc0 +2344
  - _MshEncoderAppendStream 0x25d2a36e8 +184
  - TOTAL 7 funcs 14332 B — parent baseline CONFIRMED by independent derivation (log: 01-nm-bounds-27.txt)
- nm bounds 26.5 Pal: 8/3584/224/56/7900/2184/184 = 14140 B; delta 27.0−26.5 = +192 (log: 01-nm-bounds-265.txt)

## 3. Ghidra vs baselines (step 3)
- import+analyze RC=0 "Analysis succeeded" (log: 10-ghidra-import-analyze.log)
- Ghidra Msh (postScript MshDump2.java, -noanalysis; log: 13-ghidra-mshdump2.txt, listing: 14-ghidra-msh-listing.txt):
  - 7/7 funcs, body bytes 8/3612/224/52/7908/2344/184 = 14332 — EXACT vs nm
  - insns 2/903/56/13/1977/586/46 = 3583; density 4.000 B/insn; span 25d29ffa4..25d2a379f; no gaps
  - EXTRA-COUNT 0 → no Ghidra-only functions, no splits, no thunks in span
  - MSH-SYM: 7 IMPORTED funcs + 4 IMPORTED table labels (rep_distance 25d30033c, rep_distance4 25d30034c,
    rep_distance8 25d30035c, maxDistance 25d3003a4) + 11 DEFAULT string labels (LINKEDIT 0x26b...)
  - quirk (non-code): 3× 1-byte 0-insn ANALYSIS functions named MshCopyFirst16 at 25d30033c/34c/35c
    (data labels misfired as functions; excluded from span/totals)
- otool oracle (bounded by nm addrs; 17-otool-oracle.txt): 2/903/56/13/1977/586/46 = 3583 EXACT
- r2 6.2.2 oracle (aaa; 18-r2-afl.log, 18-r2-pdf.log): sizes 8/3612/224/52/7908/2344/184 EXACT;
  nbbs 1/121/11/1/429/57/12; in-span non-msh 0; unique in-span addrs 3583 EXACT
- program totals: Ghidra 537 funcs vs nm-code-syms 504 vs r2 526 (all deltas outside Msh span)
- r2 dispatcher XREFs (bonus corroboration): _msh_decode_scratch_size ← sym._compression_decode_scratch_buffer_size @ 0x25d2e8a08;
  _msh_decode_buffer ← sym._compression_decode_buffer @ 0x25d2e9230;
  _msh_encode_scratch_size ← sym._compression_encode_scratch_buffer_size @ 0x25d2e8b98;
  _msh_encode_buffer ← sym._compression_encode_buffer @ 0x25d2e8e88
- NEW-FINDINGS list: NONE. Every r2+rz-ghidra baseline value (7 funcs / 14332 B) reproduced to the byte.

## 4. SIMD/accel census via Ghidra listing (step 4; operand-verified, case handled: Ghidra renders .2D/.4S uppercase)
- vector-ALU 29 total (log: 16-simd-census.txt; full lines with addr+bytes in §VEC LINES there):
  - decode 2: movi v0.2D,#0 @ 25d29ffe8, 25d2a018c (bytes 00e4006f)
  - encode 2: movi v0.2D,#0 @ 25d2a0f20; movi v0.2S,#0x40,LSL#8 @ 25d2a100c (0024020f)
  - flush 25 @ 25d2a2f10–25d2a3440: movi 2, dup 5, mul 1 (25d2a3044 219ca24e), shl 2, st1 4, add 3, ld1 6, sub 1, addv 1 (25d2a3440 00b8b14e)
- vector-reg data movement 69: q-reg 16B str/stur/stp/ldp (decode 25, encode 27, flush 17); scalar FP-reg moves 7
  (str d0/s3/s4, ldp s1/s2, fmov w8,s0 @ 25d2a3444 0800261e)
- FP arithmetic 0; crypto (aes/sha) 0; crc32 0; tbl/tbx/pmull 0
- scalar bit idioms (NOT accel): rbit ×22 (x-reg, e.g. 25d2a125c 2901c0da), bic/bfxil/clz all w/x-reg
- net: integer NEON only, flush-concentrated (25/29); decode+encode use NEON solely for zero/const + 16B moves

## 5. Verdict (step 5)
- GHIDRA-DIFF: NONE-CONFIRMED. Ghidra adds no functions, no bytes, no instructions beyond r2+rz-ghidra baseline
  and nm/otool oracles. Only delta is 3 bogus 1-byte functions on __const labels (analysis noise, not findings).

## 6. Transcripts (all under tmp/ghidraverify/)
- 00-gate-liveness.md, 01-nm-bounds-27.txt, 01-nm-bounds-265.txt, 02-targets.md, 03-results.md
- 10-ghidra-import-analyze.log, 11-ghidra-mshdump.txt, 12-ghidra-postscript*.log, 13-ghidra-mshdump2.txt,
  14-ghidra-msh-listing.txt (3590 lines: 7 FUNC + 3583 I), 15-ghidra-postscript3.log
- 16-simd-census.txt, 17-otool-oracle.txt, 17-otool-full.txt, 18-r2-afl.log, 18-r2-pdf.log
- scripts/: MshDump.py (failed: PyGhidra unavailable headless), MshDump.java, MshDump2.java; bounds.py, simdcensus.py
- out/libcompression.dylib (extraction; no decompiler output anywhere — listing only, per wall rules)

## 7. Unresolved / notes
- Jython .py postScripts fail headless on this install ("Ghidra was not started with PyGhidra"); Java scripts used.
- 27.0 extraction carries 5.4 MB __LINKEDIT + dyld_info SG_READ_ONLY artifact (ipsw rebuild; code/const/symbols clean).
- __AUTH_CONST absent on both sim targets (expected: non-PAC arm64; F2 dispatch-table concern is arm64e-only).
- Program-level func delta Ghidra 537 vs r2 526 vs nm 504 unexplored (outside Msh span, out of scope).
