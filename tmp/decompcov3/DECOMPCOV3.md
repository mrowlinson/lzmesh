# DECOMPCOV3 — decomp-coverage re-verify (clean-room)

Prior verdict: decomp 100% + HW-accel absent. Re-proven below with 7 tools.
Style: terse fragments. Every claim carries tool+version+addr+transcript.

## Targets (Apple binaries, analyzed in place / cache-extract to tmp)

- T27 PRIMARY: iOS 27.0 sim (24A434) libcompression from dyld_sim_shared_cache_arm64,
  ipsw-extracted. arm64, no PAC. file 6377472 B.
  sha256 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3.
  nm 654. __text 396484 @0x25d29f640. __const 486961. PAC insns 0.
  Transcript: targets.log.
- T26 SECONDARY: iOS 26.5 sim (23F77) standalone libcompression.dylib. arm64.
  sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e.
  nm 621. __text 371132 @0x640. Transcript: targets.log.
- Note: 27.0 sim ships cache-only, no standalone dylib. Cache:
  dyld_sim_shared_cache_arm64 (2043297792 B) + .01 (1786019840 B),
  dyld_v1 arm64 iOsSimulator OS 27, 1826 images.
  libcompression __TEXT 0x25D29F000->0x25D377ED8 per .map. Transcript: targets.log.
- LZMESH TEXT (T27) = 7 named local t funcs, contiguous 0x25d29ffa4..0x25d2a37a0,
  14332 B total (next-symbol bounds, nm27.txt). Transcript: msh27-bounds.txt.
- Callees (depth1): _HuffmanBufferEncodeIO 872 B @0x25d2a37a0,
  _HuffmanBufferDecodeIO 516 B @0x25d2a4d74; libc stubs (stack_chk_fail, bzero,
  memcpy, memmove, memset). Sweep MSH+HUFF = 15720 B / 3930 insns.
  Transcript: bl27.txt, huff27-bounds.txt.

## (a) Tool inventory (this machine, macOS 27.0 26A428, Xcode 27.0 27A266a)

| # | Tool | Version | Status |
|---|---|---|---|
| T1 | radare2 r2/rabin2/rasm2/r2pm | 6.2.2 abi142 (2026-09-06) | ok |
| T1d | r2ghidra core_ghidra.dylib + sleigh 6.1.4 | paired r2 6.2.2, AARCH64:LE:64:AppleSilicon avail, pdg ok | ok |
| T2 | Ghidra + analyzeHeadless (Temurin JDK 25.0.2) | 12.0.4 build 20260304 | ok |
| T3 | otool (cctools) | Apple Inc. cctools-1040 | ok |
| T4 | llvm-objdump / llvm-nm (xcrun, no bare PATH bin) | Apple LLVM 21.0.0 | ok |
| T5 | ipsw | 3.1.666 fc3a83c6 | ok |
| T6 | capstone python module / pip meta / engine | 5.0.7 / 5.0.9 / (5,0,1280) — meta/module mismatch noted | ok |
| T7 | unicorn (emu assist) | 2.1.4, arm64 ok | avail, unused (no emu needed) |
| — | lldb | 2103.0.34.103 | avail, unused |
| — | rizin / rz-asm / rz-bin / rz-ghidra | ABSENT (task said r2+rz-ghidra; box has r2+r2ghidra) | n/a |
| — | IDA / ida-free | ABSENT (PATH, /Applications x184, ~/Applications, /usr/local/bin, /opt) | n/a |
| — | Hopper / demo | ABSENT (same sweep) | n/a |
| — | Binary Ninja / demo | ABSENT (same sweep) | n/a |
| — | cutter, jtool, dyld-shared-cache-extractor, llvm-mc | ABSENT | n/a |

Transcript: tool-inventory.log.

## (b) Per-tool LZMESH TEXT coverage (T27, denom 7 funcs / 14332 B)

Per-func sizes (all tools agree): scratch_dec 8 @ffa4, decode_buffer 3612 @ffac,
fetch 224 @0dc8, scratch_enc 52 @0ea8, encode_buffer 7908 @0edc, flush 2344 @2dc0,
append 184 @36e8 (addrs 0x25d29ffa4 etc). Insns: 2/903/56/13/1977/586/46 = 3583.

| Tool | Funcs | Bytes attr/unattr | Notes |
|---|---|---|---|
| otool cctools-1040 full __text (99618 ln, 486 labels) | 7/7 | 14332/0 | first/last addr exact per func. cov-otool27.txt |
| llvm-objdump 21.0.0 --disassemble --syms (100831 ln) | 7/7 | 14332/0 | insn counts identical to otool. cov-llvm27.txt |
| r2 6.2.2 aaa+pdf (afl 526) | 7/7 | 14332/0 | bbs 1/121/11/1/429/57/12. r2-afl.txt, r2-pdf-msh.txt, cov-r2.txt |
| r2ghidra pdg (sleigh 6.1.4) | 7/7 decompiled | n/a (2945 ln pseudo-C) | 4 benign WARNINGs only. r2-pdg-msh.txt |
| capstone 5.0.7/1280 linear sweep | 7/7 | 14332/0, 0 invalid | capstone27-msh.txt |
| ipsw 3.1.666 macho disass --symbol --count | 7/7 | 14332/0, 0 errors | ipsw27-msh.txt |
| ghidra 12.0.4 headless auto-analyzed (537 funcs) | 7/7 sizes exact | 14332/0 code | +3 bogus 1-B funcs on data tables (see c). ghidra-msh.txt |

T26 cross-check: capstone 7/7 3535 insns 0 invalid 14140/14140; llvm 7/7
14140/0; r2 afl 508 with 7/7 Pal exact sizes. Transcripts: capstone26-pal.txt,
llvm26-text.txt, r2-afl26.txt, coverage.log.

## (c) Differential vs r2+rz-ghidra baseline

- r2 in-range funcs [0x25d29ffa4,0x25d2a37a0): exactly 7, sizes exact. No unnamed
  func inside range. Transcript: coverage.log CHECKPOINT53.
- llvm F syms in range: exactly 7. Same addrs. Transcript: coverage.log.
- ghidra: 7 code funcs sizes exact; extra 3 hits = 1-byte bogus functions at
  0x25d30033c/34c/35c (MshCopyFirst16 .rep_distance tables, __const DATA, not
  TEXT). False positives, not missed code. MSH_BYTES=14335=14332+3.
  Transcript: ghidra-msh.txt.
- Whole-binary counts differ outside scope: r2 526 vs ghidra 537 (T27); none of
  the delta falls in LZMESH TEXT (per-func sizes exact both tools).
- Byte-level: otool/llvm/r2/capstone/ipsw insn counts per func identical
  (2/903/56/13/1977/586/46). Zero bytes any tool attributes that r2 does not.
- NEW-FINDINGS vs r2: NONE. List empty.

## (d) SIMD/accel re-sweep (MSH+HUFF, 3930 insns, 5 tools same classifier)

| Tool | NEON | SVE | SME | CRYPTO | FPscalar |
|---|---|---|---|---|---|
| capstone 5.0.7 | 157 | 0 | 0 | 0 | 4 |
| llvm-objdump 21.0.0 | 157 | 0 | 0 | 0 | 4 |
| otool cctools-1040 | 157 | 0 | 0 | 0 | 4 |
| r2 6.2.2 pdf | 157 | 0 | 0 | 0 | 4 |
| ipsw 3.1.666 | 157 | 0 | 0 | 0 | 4 |

AMX: N/A arm64 (x86-only). Ghidra: func-level only, no insn export (same
decompiler engine as r2ghidra; not double-counted).
Transcript: simd27.txt. MSH-only: n=3583 NEON=98 FP=1. T26 Pal-only (cap+llvm
agree): n=3535 NEON=73 FP=0, zeros elsewhere. Transcript: coverage.log.

NEON histogram (capstone, MSH+HUFF, total 157): stp 35, stur 22, ld1 18,
ldr 17, ldp 15, str 12, movi 9, add 5, shl 4, st1 4, sub 4, dup 3, addv 3,
ldur 2, mov 2, mul 1, cnt 1. Transcript: coverage.log CHECKPOINT61.
Per-func NEON (MSH): decode_buffer 27 @ffac, encode_buffer 29 @0edc,
flush 42 @2dc0, rest 0. Helpers hold 59. Transcript: coverage.log.

NEON compute clusters (all compiler-vectorized u32/popcount reductions, no
accel offload): 0x25d2a3034-0x25d2a30c4 Flush dup/mul/shl/add/st1;
0x25d2a3404-0x25d2a3440 Flush ld1/add/shl/sub/addv s0 + fmov w8,s0 @0x25d2a3444;
0x25d2a3888-0x25d2a3a80 EncodeIO same idiom + addv + fmov @0x25d2a3a84;
0x25d2a4e4c cnt.8b + 0x25d2a4e50 addv b0 DecodeIO + fmov pair @0x25d2a4e48/4e54.
Transcript: capstone27-all.txt, coverage.log CHECKPOINT74.

Jump tables: NONE. br x = 0, blr x = 0, lsl#3 = 0, sxtw = 0, adr = 0;
10 tbz/tbnz direct only; 27 shifted loads all lsl#2 u32 array indexing.
Transcript: coverage.log CHECKPOINT62-63.
Outlined helpers: NONE anonymous. All bl resolved: Msh-internal (fetch x4,
flush x2, append x4), _HuffmanBufferDecodeIO @0x25d2a4d74,
_HuffmanBufferEncodeIO @0x25d2a37a0, stubs __stack_chk_fail/bzero/memcpy/
memmove/memset. MshCopyFirst16/MshFilterMatch have no code syms; their 4 tables
referenced inline via adrp+add from 15 sites (rep_distance @0x25d30033c from
0x25d2a0a18/0b84; rep_distance4 @0x25d30034c from 0x25d2a0a38/0ba4;
rep_distance8 @0x25d30035c from 0x25d2a0a0c/0b78; maxDistance @0x25d3003a4 from
6 encode_buffer sites 0x25d2a18b0/1b50/2630/28d0/2af4/2bd4). Inlined, none
missed. Transcript: bl27.txt, coverage.log CHECKPOINT54/64/66.

## (e) Verdict

DECOMP-COMPLETE RE-CONFIRMED. HW-ACCEL ABSENT RE-CONFIRMED.
7/7 funcs, 14332/14332 B, 0 invalid, 7/7 decompiled, by 7 tools incl.
independent Ghidra 12.0.4 headless auto-analysis. No function/bytes any tool
found that r2+rz-ghidra missed. NEON present = bulk moves + small vectorized
reductions only; SVE/SME/CRYPTO zero across 5/5 insn tools on 3930 insns;
AMX N/A. No jump tables, no anonymous outlined helpers.

## Unresolved / limits

- IDA-free, Hopper-demo, Binja-demo, rizin: absent on box, could not verify
  with. No download attempted (quota/cost).
- Ghidra whole-binary delta (537 vs r2 526): 8 non-Msh extras unexplored,
  out of LZMESH TEXT scope.
- Depth2+ callee sweep (Huffman helpers' own callees): not run; depth1 covers
  task text (TEXT + callees).
- r2 WARN relocs-not-applied (ipsw-extracted image): addrs are cache slid;
  relative bounds/counts unaffected.
- capstone pip meta 5.0.9 vs module 5.0.7: two-installs or stale meta;
  engine (5,0,1280) recorded, behavior verified by 5-tool agreement.

## File manifest (all under tmp/decompcov3/)

tool-inventory.log, targets.log, coverage.log, simd27.txt, bl27.txt,
nm27.txt, nm26.txt, msh27-bounds.txt, pal26-bounds.txt, huff27-bounds.txt,
otool27-text.txt, llvm27-text.txt, llvm26-text.txt, r2-afl.txt, r2-afl26.txt,
r2-pdf-msh.txt, r2-pdf-huff.txt, r2-pdf-all.txt, r2-pdg-msh.txt,
capstone27-msh.txt, capstone27-huff.txt, capstone27-all.txt,
capstone26-pal.txt, ipsw27-msh.txt, ipsw27-huff.txt, ipsw27-all.txt,
ghidra-msh.txt, ghidra-run.log, ghidra-run2.log, cov-otool27.txt,
cov-llvm27.txt, cov-r2.txt, func-bounds.py, cov-parse.py, cap-sweep.py,
bl-census.py, simd-census.py, DumpMsh.py, DumpMsh.java, extract27/,
ghidra-proj/, DECOMPCOV3.md (this file).
