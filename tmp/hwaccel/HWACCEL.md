# HWACCEL.md — hardware-acceleration extraction pass (clean-room)

- Verdict first: NO hardware acceleration in LZMESH codec. Plain ARM64 + NEON 16B moves + u32x4 arith (encode Flush only). No driver/file/socket IO during ops. No accel frameworks linked/loaded/mapped. 12 findings below, each with proves/not-proves.
- Targets (own copies in this dir, never committed): 265-sim arm64 Pal 961088B sha 5b66dd28…; 270-sim arm64 Msh 6377472B sha 010fdddf… (own ipsw extract, gates PASS: 654 syms, control x1, arm64); 2651-device arm64e Pal 913408B sha d87c77a0…. Host dynamic = macOS 27.0 26A428 arm64e Msh (slide 0x4BBC000 this boot).
- Box: M1 Max MacBookPro18,4, SIP disabled, FEAT_AES/SHA/PMULL/DotProd=1, SME/SVE/BF16/I8MM all 0.

## Phase 1 — tooling gap audit

### 1a. Used so far (from DERIVATION + FINDINGS CR-001..114 + tmp/ names) + what each proved
- lldb in-process own harness: dispatch maps (CR-022/110), copy loops 9 host/5 sim (CR-023/111), cursor FORWARD (CR-024/112), scratch extents+Kraft-1 tables (CR-020/021/025/113/114), poison layout (CR-118/119).
- nm/objdump + stdlib python: table inventory (CR-014..018), tbl-zero census + read-width verdicts (CR-115..117), census/diff (CR-026..035/059..062).
- Direct-link C harnesses (mesh_probe, selectors, forges): every black-box CR-040..114. No dlopen harness exists — always -lcompression link.
- Mutation grids: resbits/modesel/padding(4128 decodes)/term2/xcodec/distmax/grammar — reserved bits, modes, padding-1, termination, forged sizes, distances.
- Wall-ns timing in probes: relative enc/dec only. No sampler, no counters.
- ipsw/vtool/lipo/otool/size/dyld_info/file/shasum/simctl/strings/xxd: acquisition + F1/F2/F3 gates.
- Ghidra (ghidraprep/ghidradec dirs), capstone scripts (capstone dir): orientation only.
- NEVER used before this agent: sample, vmmap, xctrace/Instruments, heap, leaks.
- Forbidden, never used: DTrace (R3.31 freeze risk), Frida (R3.32), boot-args.

### 1b. Available on this Mac
- Present: otool nm strings lldb sample dtrace dwarfdump codesign dyld_info vmmap heap leaks objdump vtool ipsw(3.1.666) xxd xctrace(27.0) Instruments.app xcrun/simctl. Ghidra 12.0.4 Cellar-only (/opt/homebrew/Cellar/ghidra/12.0.4, NOT on PATH). idb-companion in Cellar.
- Missing: r2/radare2 hopper ida binary-ninja frida class-dump llvm-objdump capstone-py Instruments-CLI. SIP disabled (dtrace would attach, still forbidden).

### 1c. Gap verdict
- Used now, first time: sample (hot-path proof), vmmap (mapping proof), lldb attach-to-live (hot-PC disasm), lldb IO-breakpoint audit (syscall proof).
- Available-unused, marginal: xctrace Time Profiler (sample sufficed), heap/leaks (malloc trivia), dwarfdump (no DWARF shipped), codesign (provenance only), Ghidra headless CFG (objdump census complete).
- INSTALL: nothing. r2/Hopper/IDA/Binja add zero (census complete via objdump). class-dump useless (pure C). llvm-objdump redundant. Frida/DTrace forbidden (R3.31/R3.32) + freeze risk.
- Only run worth adding: powermetrics ANE/GPU rails during decode (needs root) — physical-layer corroboration. Listed U-HW3.

## Phase 2 — passes (artifacts: logs/ + scripts in this dir)

### 2a. Symbol/import audit (logs/phase2a-imports.txt, phase2a-undefined.txt)
- otool -L all 3: /usr/lib/liblzma.5.dylib + /usr/lib/libSystem.B.dylib ONLY. Absolute paths, no @rpath, no weak/reexport.
- Undef 31/32/51: libc mem*/malloc/mmap/open/stat, dispatch_apply, log2, memset_pattern, 6x lzma. Device adds pthread_x14, read/write, gettimeofday, strlen/strtoll, sysctlbyname, calloc/malloc, __chkstk_darwin.
- Zero: IOConnect*/IOKit, Metal/MPS, BNNS/cblas/vDSP/Accelerate, CoreML, dlopen/dlsym, mach_msg/MIG, sysctl(non-byname), MGGet, sysctlbyname on sim builds.
- F-HW1: no accel framework linked. Proves link-level clean. Not dlopen (see F-HW5/F-HW6).

### 2b. Disassembly sweep, codec ranges (logs/disasm-*.txt, phase2b-census.txt, phase2b-neon.txt)
- SVE/SME: p-regs 0, z-regs 0, bare SME/SVE mnems 0, full-text all 3. (265 "SVE_sme_mnem=120" = regex false-pos on ldr+comment text; real count 0.)
- CRYPTO 0 full-text all 3 (no aese/sha/pmull/eor3). SYSREG(mrs/msr) 0. svc/smc/hvc 0. wfe/sev/wfi/yield 0. dmb/dsb/isb 0. dc/ic 0.
- PAC: sim 0. Device 766 = pacibsp/retab/autibsp prologue/epilogue everywhere + 56 braa/blraa in Brotli/zlib/LZVN/LZFSE (owners logged), 0 in Pal ranges (only pacibsp/retab/autibsp x2 each).
- BTI: hint #0x24 x11 = BTI-J landing pads after `br x17` in _lzvn_decode_buffer (0x25d2a5c84 etc, 270). 0 in codec.
- UNKNOWN (udf/.long) 107-173/build = 0x00000000 zero pads between funcs (byte-verified 3 sites). 0 in codec ranges.
- Coverage: Msh decode 903 insns = 0xE1C/4 exact, encode 1977 = 0x1EE4/4 exact — every word decodes, no data-in-text, no AMX hiding place.
- SIMD in codec: q-moves only (ldr/str/ldp/stp/ldur/stur q0, ~69 sites, identical counts 3 builds) + 270-Flush .4s u32 arith (29 v-insns: ld1/st1/dup/add/mul/sub/shl/addv/movi; 265 Flush has movi only — 26.5→27.0 vectorization delta, still scalar-NEON class). tbl/tbx 0 (confirms TBL.md).
- F-HW2: zero accel ISA in codec; full-decode excludes AMX. Proves ISA-level clean. Not behavior (dynamic covers).

### 2c. Dyld chain + loaded libs (logs/lldb-ioaudit.log image list)
- Static: 2 deps (2a). Runtime image list 82 images: libSystem* + liblzma + objc stubs only. Zero IOAccelerator/Metal/ANE/GPU/private-accel/XCODEC bundles.
- F-HW3: nothing accel-adjacent even loaded. Proves load-level clean. Not lazy dlopen (no import + 0 dynamic hits).

### 2d. Dynamic: dispatch, profile, hot PCs, vmmap (hwprobe.c, logs/sample-decode.txt, lldb-targets/hotpcs.log, vmmap-spin.txt)
- Dispatch host: compression_decode_buffer+524 bl → msh_decode_buffer 0x19630DBE0; encode +588 → 0x19630EB40. x5 0xE05→0x5. Direct, no detour. lldb resolves msh_* names on host (in-cache symtab debugger-visible).
- sample 2783 hits/5s, 16MB spin: msh_decode+2564/+2596 leaf 1885 (68%), HuffmanWithLengths 551 (20%), harness memcmp/bzero, memmove 26. Zero outside libcompression+libsystem_platform+malloc.
- Hot PCs disassembled live: +2564 ldrb/csel/cmp/b.eq byte loop; +868/+900/+932 ubfx mode-bits + bl FetchStream; FetchStream+216 cmp/csetm tail; Huffman +524 strb loop, +1064 bit-window refill with 0x8000000000000000 sentinel (S3.4 shape), +1892 loop ctl. All scalar GPR. No NEON in hot decode path.
- vmmap 417 lines mid-spin: 0 accel mappings (IOAccelerator/ANE/GPU/Metal/DriverKit/IOKit/BNNS/CoreML/AGX/IOSurface all 0).
- F-HW4: hot path scalar, no hidden accel routine, no accel mappings. Proves time+memory clean for decode. Not encode profile (static covers; low value).

### 2e. Syscall/driver audit (logs/lldb-ioaudit.log)
- 12 breakpoints (mmap/munmap/open/close/read/write/ioctl/sysctlbyname/dlopen/dlsym/socket/connect), full 1MB encode+decode: 13 hits, ALL init-phase (dyld/xpc/featureflags/malloc), ZERO with libcompression frames, ZERO during ops. munmap/read/write/dlopen/dlsym/socket/connect x0 total.
- Static zero-svc closes the direct-syscall gap; zero mach_msg import closes MIG gap.
- F-HW5: codec performs no driver/file/socket IO. Proves IO-level clean. Not transient behavior on other inputs (same code paths; static call graph has no IO imports at all).

### 2f. Feature gating (logs/phase2f-blcensus.txt, phase2g-*)
- Full Msh call graph (29 bl, 270): internal Fetch x4/Append x4/Flush x2/HuffmanIO x2; external memcpy x11/bzero x2/stack x2/memset x1/memmove x1. blr x0 all 3 targets. No malloc/free (caller scratch only).
- 2651 stub labels broken (all index 110) but call pattern 1:1 with 265 by offset → same mem*/stack set. sysctlbyname NOT callable from Pal (all stub slots identified).
- sysctl key inventory: sim builds none; device __cstring has hw.physicalcpu @0x2a2e071db ONLY. No hw.model/machdep/kern keys anywhere. Co-imports pthread_x14+gettimeofday device-only → thread-pool sizing (Brotli), not codec.
- F-HW6: no per-chip accel paths; device sysctl = CPU-count for threads. Proves gating-level clean. Not sysctlbyname caller func (stripped indirect syms; inference only → U-HW1).

### 2g. Strings sweep (logs/phase2g-cstring.txt, phase2g-strings.txt)
- __cstring 311/311/748B: zlib errors, lzbitmap msgs, 1.2.5, Brotli state names (device), hw.physicalcpu (device). Nothing else.
- Accel regex 15 hits/build = ALL Brotli-dictionary web-text false positives (metallouismeant/frame/pluginspage…). Zero standalone ane/amx/xcodec/iokit/ioaccelerator/coreml/agx/iosurface/videotoolbox/gpu/firmware/.bin/.bundle tokens.
- F-HW7: no accel plugin names, keys, firmware refs. Proves string-level clean. Not obfuscated refs (no dlopen/IO path to use them).

## Unresolved
- U-HW1: sysctlbyname caller func on device build (structural inference: thread_pool_*; needs device-run lldb or host-cache bind info).
- U-HW2: encode-side time profile (brief asked decode; static encode census complete).
- U-HW3: powermetrics ANE/GPU rails during decode (needs root; physical corroboration).
- U-HW4: future-build drift (re-run census-2b.py per new Apple build; M4+ SME latent path impossible here — none in binary).
- U-HW5: 270 evidence rests on ipsw extraction (code/text unaffected; host-dynamic corroborates behaviorally).

## File manifest (this dir)
- HWACCEL.md (this), hwprobe.c/hwprobe(+dSYM), census-2b.py, owners.py, stepout.py, run-2a-imports.sh, lldb-*.txt (5), libcomp-*.dylib (3, analysis copies), logs/ (disasm x3+err, phase2a/2b/2f/2g, owners, sample-decode, vmmap-spin, lldb-ioaudit/dispatch/targets/hotpcs).
- Wall: read KICKOFF + 03(full) + 02(1-1001) + 10(133-298) + DERIVATION/FINDINGS(heads/tails) only, read_file windows, zero grep on LZMESH docs. No commits. Scratch only here.
