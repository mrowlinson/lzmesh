# DECOMPCOV.md — decompilation-coverage maximization pass (clean-room)

- Verdict first: coverage closed. 0% decompiled before → 100% codec decompiled after (7/7 funcs × 4 texts). ISA census redone word-level with 24 positive controls: ZERO accel ISA in codec on all builds. No hidden routines: call graphs identical shape on all 4 (4 decode / 7 encode). No version with extra accel paths.
- TARGET_DYLIB = tmp/hwaccel/libcomp-270-sim.dylib (arm64 Msh, gates pass). Siblings: 265-sim arm64 Pal, 2651-device arm64e Pal, host-text.bin (live 414668B dump, slide 0x4BBC000). 270-host.dylib FILE malformed (offsets past EOF) — replaced by host-text.bin + live lldb.
- Wall: read KICKOFF + 03(full) + 02(1-1001) + 10(133-298) via read_file windows only, zero grep on LZMESH docs. Sibling reads confined to tmp/hwaccel*/. Writes confined here. No commits. Decompiler output stays in logs/decomp/ (tmp-only, delete at track end per R3.45).

## 1. Targets (Phase 1a)

| tag | file | bytes | sha2568 | arch | __text B | syms (t/T/s) |
|---|---|---|---|---|---|---|
| 265sim | hwaccel/libcomp-265-sim.dylib | 961088 | 5b66dd28… | arm64 | 371132 | 621 (431/54/101) |
| 2651dev | hwaccel/libcomp-2651-device.dylib | 913408 | d87c77a0… | arm64e | 379696 | 693 (478/54/106) |
| 270sim | hwaccel/libcomp-270-sim.dylib | 6377472 | 010fdddf… | arm64 | 396484 | 654 (450/54/113) |
| host | hwaccel2/logs/host-text.bin | 414668 | n/a (live) | arm64e | 414668 | 552 starts (ipsw) |

- hwaccel2/libcomp-265-sim.dylib = dup of 265sim (same sha). hwaccel2/libcomp-270-host.dylib + out-host copy = same malformed file (sha 1eb30353…, size/nm fail). Evidence: logs/phase1a-targets.txt, phase1b-nm.txt.

## 2. Function census (Phase 1b)

- nm ranges tile 100.00% of __text on all 3 files, 0 gaps → ZERO stripped/unnamed functions. Totals: 265sim 485, 270sim 504, 2651dev 532, host 552 (function starts).
- Codec = 7 syms each, contiguous span, ~14KB (3.6-3.8% __text). No MshCopyFirst16/MshFilterMatch CODE syms (inlined; tables only). Evidence: logs/census-*.txt.
- capstone single-word decode: 238 fails on ALL 3 files + host, IDENTICAL value histogram → same 5 data-in-text tables, 0 in codec. Owners (270sim): _lz4_decode_asm 100 (0x01000100 idx), _lzvn_decode_buffer 68 (0xfdf0xxxx jumptab), _lzfse_decode_literals 62 (2^n-1 masks), vec_table 7 (shuffle), _lz4_encode_2gb 1 (0x9e3779b1 gold). Evidence: logs/failattr-270-sim.txt.
- Host codec (unslid, lldb): DBD8 scratch, DBE0 decode, 2A28 fetch, 2B0C encscratch, 2B40 encode, 4A9C flush, 5440 append, end 5500 (HuffEncIO). Span 15144B file-equiv 14632B slid. Evidence: logs/lldb-hostbounds.log.

## 3. Prior-coverage inventory (Phase 1c)

Previously disassembled (from HWACCEL.md + logs + lldb-*.txt, sibling-allowed reads):
- Full-text otool disasm ×3 (disasm-*.txt: 92783/99121/94924 insn lines) + regex ISA census (census-2b.py, 12 groups) + codec slices (7 ranges each, exact counts) + BL census (270 OK, 265/2651 broken stubs) + strings/cstring full + imports full.
- Host: word-level BL/ADRP scan (blscan.py, 552 starts, 49 ext targets) + stub-island dis (3 insns × 49) + dispatch trace (80 steps) + hot PCs (~10 sites × 8-14 insns: decode +2564/+2596/+868/+900/+932, fetch+216, HuffWL +524/+1064/+1892) + ioaudit + vmmap + sample.
- NEVER done before: any decompilation (0 lines), recursive CFG walk, MOPS/SVE2/SME-word-level check, BTI-as-bti, codec data-xref sweep (visible), host full disasm, 265/2651 stub resolution.

COVERAGE = analyzed-codec-bytes / total-codec-bytes:

| dylib | codec B | disasm before | decomp before→after | ISA-cert before→after | CFG before→after | data before→after |
|---|---|---|---|---|---|---|
| 265sim | 14140 | 100% | 0→100% (7/7) | regex-partial→100% word | 0→100% (4+7) | 0→100% (4 tabs) |
| 2651dev | 14088 | 100% | 0→100% (7/7) | regex-partial→100% word | 0→100% (4+7) | 0→100% (4 tabs) |
| 270sim | 14332 | 100% | 0→100% (7/7) | regex-partial→100% word | 0→100% (4+7) | 0→100% (4 tabs) |
| host | ~14632 | ~1% spots | 0→100% (7/7 raw) | BL-only→100% word | 0→100% (4+7) | 0→100% (3 pats+addrs) |

- UNANALYZED remainder before this pass (precise): all 3583+3535+3562+~3650 codec insns never decompiled; 0/11 reachable routines CFG-walked recursively; MOPS/SVE2/SME/AMX uncertified (otool-blind, see F-DC1); 265/2651 codec BL targets unresolved (4 direct + stub mislabels); host codec undisassembled except ~120 spot insns; codec table xrefs unmapped. After: all closed except U-DC1..5.

## 4. Tooling (Phase 2)

| tool | had | installed/verified | opens TARGET |
|---|---|---|---|
| r2 6.2.2 | yes | verified | yes |
| r2ghidra (pdg) | NO (parent claim wrong) | BUILT via r2pm -U + -ci (exit 0) | yes, 903-insn → 778 lines |
| llvm-objdump (xcrun 21.0) | yes | verified | yes |
| otool/nm/lldb/dwarfdump/dyld_info | yes | verified | yes |
| Java Temurin 25 | yes | verified | n/a |
| Ghidra 12.0.4 | YES (Cellar, missed by PATH check — the KICKOFF trap) | analyzeHeadless imports+analyzes TARGET 39s | yes |
| ghidra --cask | — | NOT attempted (redundant; Cellar works) | n/a |
| capstone 5.0.9 | no | pip OK (this pass) | yes (scripts) |
| unicorn 2.1.4 | no | pip OK (this pass) | n/a (unused, available) |
| frida / frida-tools | no | NOT attempted — FORBIDDEN (03 R3.32; boot-args + freeze risk) | n/a |
| DTrace | — | forbidden R3.31, unused | n/a |
| Hopper | no | RECOMMEND (see below) | — |
| IDA Pro + Hex-Rays arm64 | no | RECOMMEND (see below) | — |
| Binary Ninja | no | RECOMMEND (see below) | — |

- Paid unlocks: Hopper (~$100, macOS-native, fast arm64e/PAC flow) → interactive follows on host PAC paths; IDA Hex-Rays (~$2000+, best arm64 decompile + Lumina) → audit-grade pseudo-C for 903/1977-insn giants; Binja (~$300-1000, API-first) → scripted CFG/xref pipelines rivaling this pass's capstone set. None needed for verdicts reached.
- Own harness scripts/dcprobe.c (built -lcompression, ok enc=486) used for all live lldb.

## 5. FULL-ISA census (Phase 3a) — 100% __TEXT × 4, controls green

- Controls: 24 clang-assembled HW insns (SVE/SVE2/SME/CRYPTO/MOPS/SYSREG/TRAP/EVENT/BARRIER/CACHE/NEON/TBL/PAC), capstone-fire 24/24, miss=0. Evidence: logs/controls.txt.
- Method: capstone per-word decode + operand-gated SVE (z/p regs) + exclusive sets. F-DC1: Apple llvm-objdump prints SVE/SME as `.long` → prior otool-regex census structurally blind to them; this pass first real check.
- Full-text hits: SVE 6 + SME 1 per text = ALL data-coincidence, triaged: 0x80808081 div-magic (after `b`, otool .long) + 5× 0x04030201 lz4 index bytes (rotating nibbles, otool .long, M1-runs-it proof). CRYPTO/MOPS/SYSREG/EVENT/BARRIER/CACHE 0 all texts. TRAP = brk-only (8/8/44/115), zero svc/smc/hvc. BTI 11 each, all _lzvn_decode_buffer, 0 codec (capstone `bti` vs otool `hint` naming artifact resolved). AMX ZERO by exhaustion (every word decodes or in 5 attributed data tables; identical 238-fail histogram ×4).
- Codec slices: SVE/SME/CRYPTO/MOPS/SYSREG/TRAP/EVENT/BARRIER/CACHE/TBL/BLR/FAILS all 0 on all 4. NEON_ldst: 270sim 10 (Flush), host 16 (Flush, MORE vectorized), 265/2651 0. PAC: device/host 10 each (prologue/epilogue only). Evidence: logs/isa-*.json, slice.txt, btiscan.txt.
- Codec BL-external = 17 each → 5 stubs → {memcpy, memmove, memset, bzero, stack_chk} ONLY. Sim: otool comments. Device: 3 auth_stubs + 2 DIRECT cross-image (0x2a9ae6a40/50, parity-mapped, dyld_info malformed). Host: GOT-followed → _platform_memmove/__bzero/_platform_memset/__stack_chk_fail (memcpy+memmove folded). Zero Accelerate/vecLib/IOKit/Metal/ANE/CoreML/BNNS/MPS. Full-text sim stub census: 29-30 names, all libc/libSystem/lzma/dispatch. Evidence: logs/lldb-got*.log, stubs-sim.txt, slice.txt.

## 6. Decompile-all (Phase 3b) — 28 decompiles, logs/decomp/

Per function (270sim addr/size; 1-line behavior; HW finding):

- decscratch 0x25d29ffa4/8B: returns 0x10000. HW: none.
- decode_buffer 0x25d29ffac/3612B/903i: block loop → 4 FetchStream calls → token replay w/ rep-distance copy (CopyFirst16 tabs as data). HW: scalar only.
- FetchStream 0x25d2a0dc8/224B/56i: mode switch RAW(memcpy)/REPEAT(memset)/HUFFMAN(HuffDecIO). HW: none.
- encscratch 0x25d2a0ea8/52B/13i: level→size const arithmetic. HW: none.
- encode_buffer 0x25d2a0edc/7908B/1977i: match-parse loop (FilterMatch maxDistance as data) → Flush ×2. HW: scalar only.
- Flush 0x25d2a2dc0/2344B/586i: 4 substreams via AppendStream + u32x4 NEON count fixup (ld1/st1/dup/add/mul/shl/addv; 270+/host only). HW: NEON scalar-class only.
- AppendStream 0x25d2a36e8/184B/46i: HuffEncIO + mode fallback (memcpy/byte-store). HW: none.
- Reachable helpers (decompiled 270sim): HuffDecIO 516B (bit-reader + 11×3b meta + 0x80..0 sentinel, matches S3.4), HuffDecWithLengths 2144B (canonical LUT loop, leaf), HuffEncIO 872B (counts→tree→encode dispatch), CountsCreate 384B (bzero 0x2000 + 4-lane histogram), CreateTree 1556B (length-limited build), EncWithLenghts 2776B (canonical encode loop). HW: none (census-clean).
- r2 "clone" callees = demangled DATA-symbol names (table refs), not hidden code (verified via pdf BL list: decode has exactly 7 BLs).

## 7. CFG walk (Phase 3c) — recursive, depth-unlimited, identical shape ×4

- decode: buffer → Fetch → HuffDecIO → HuffDecWithLengths (leaf). 4 funcs. (270sim/265/2651dev/host all same; BL counts 7/3/4/2.)
- encode: buffer → Flush → Append → HuffEncIO → {CountsCreate, CreateTree, EncWithLenghts}. 7 funcs. BL counts 8/9/2/7/1/5/1.
- Prior hot-routine lists: decode-side COMPLETE except middle layer HuffDecIO (never named; 20% sample leaf correctly WithLengths). Encode-side MISSED 6: Flush, Append, HuffEncIO, CountsCreateWithBuffer (=host sub_0x1963118C0, lldb-confirmed), CreateTree, EncWithLenghts (prior U-HW2: no encode profile). Evidence: logs/cfgwalk-*.txt.

## 8. Data sweep (Phase 3d)

- 4 tables × 3 files, all __TEXT.__const: rep_distance 16B, rep_distance4 16B, rep_distance8 16B+u32-ones (size upper-bound 52/72), maxDistance ~28B (upper-bound 28/72, trailing floats = neighbor overflow). rep_distance* hex IDENTICAL all builds; maxDistance first 28B identical.
- Xrefs (270sim): rep_distance ×2 (0x25d2a0a18/0x25d2a0b84), rep_distance4 ×2, rep_distance8 ×2 + NEON q-load (ldr q2,[#0x370] in Flush), maxDistance ×6 (encode side), + unnamed ones-run @0x25d300318 (ldp q0,q1 prologue spill). GOT-page ADRPs ×4 (stack guard). Zero __DATA/__common refs. LDR-literal 0.
- Host: rep_distance @unslid 0x19174CBBC (+4/+8 siblings adjacent); SECOND copy @0x19176B9F0 count=2 (shared/LZRAVEN copy corroboration, distinct context). Local data syms not in debugger symtab (lldb lookup empty) → found via const-dump pattern search (487057B). Evidence: logs/datasweep.txt, host-const.bin.

## 9. Cross-diff (Phase 3e) — normalized disasm, no version with extra accel

- decode 265vs270 0.76 (sched churn, same fams), 265vsdev 0.99 (PAC-only), 270vshost 0.51 (codegen differs: neg/ldrb/orr shifts, scalar class).
- encode 265vs270 0.93; host adds bfi/movk/neg/ubfiz (baseline bit-pack, NOT accel).
- flush 265vs270 0.68 = vectorization delta (ld1/st1/dup/mul/shl/addv new); host flush MORE (ld1 6→12).
- fetch/append/scratch: identical except PAC. All deltas census-clean (each text independently 0-HW). Evidence: logs/xdiff.txt.

## 10. New-findings evidence lines

- F-DC1 otool-blind: `llvm-objdump -d ctl.o` prints ptrue/smstart/eor3-SVE as `.long` (logs/controls.txt FAIL-before-fix) → prior regex census could not see SVE/SME; capstone recheck 0 real.
- F-DC2 data-coincidences: fmopa@0x80808081 (270sim 0x25d2b1fec, 265 0xd6dc, dev 0x2a2d348d0, host 0x19630ca20) + subr@0x04030201 ×5 each — bytes+context+otool-.long+M1-proof in §5.
- F-DC3 host Flush hottest: NEON_ldst 16 vs 270sim 10 (slice.txt).
- F-DC4 missed routines: HuffDecIO + 6 encode-side (§7; host CountsCreate lldb-confirmed 0x1917558C0).
- F-DC5 shared table: host rep_distance count=2 (0x19174CBBC + 0x19176B9F0).
- F-DC6 unnamed ones-run 0x25d300318 + q-spill xref 0x25d2a0008/0x25d2a0010.
- F-DC7 device direct BLs 0x2a9ae6a40/50 (parity deltas +4..+12/-0x3c) + `dyld_info: indirect symbol table iextdefsym != nlocalsym`.
- F-DC8 `_ZL` vs `__ZL` (270sim ipsw-extraction artifact).
- F-DC9 BTI=11 lzvn-only; TRAP brk-only; HINT=0 = capstone naming (nop/bti/pacibsp).
- F-DC10 Ghidra present (Cellar 12.0.4, 39s auto-analysis); r2ghidra built; frida refused (R3.32).

## 11. Unresolved

- U-DC1 AMX by exhaustion only (no public assembler → no positive control; M1-runs-it + zero-unaccounted-words argue absence).
- U-DC2 host decompiles raw-mode (unreachable-block warnings; file-based primary).
- U-DC3 270-host.dylib extraction malformed (worked around via host-text.bin + live lldb).
- U-DC4 rep_distance8/maxDistance exact sizes (upper bounds; alignment + next-sym).
- U-DC5 paid tools unevaluated (Hopper/IDA/Binja RECOMMEND, §4).

## 12. Manifest (this dir)

- DECOMPCOV.md (this), scripts/ (census/failattr/isacensus/controls/slice/btiscan/cfgwalk/datasweep/xdiff.py, dcprobe.c+bin, lldb-*.txt), logs/ (phase1a/1b, census×3, failattr, isa×4+.json, controls, slice, btiscan, stubs-sim, xdiff, cfgwalk×4, datasweep, lldb-{hostbounds,stubs,got,got2,got3,counts,tables,tabfind,constdump}.log, host-const.bin, decomp/34 files, checkpoint.log), ghidra-proj/ (DC import, scratch).
