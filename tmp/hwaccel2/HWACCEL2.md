# HWACCEL2.md — gap-close probe (U-HW1/U-HW2/U-HW4; U-HW3 parent-side; U-HW5 record)

- Verdicts: U-HW1 CLOSED (caller `_get_default_nthreads`, key `hw.physicalcpu` only, fail-default-1 gating, unreachable dead code — thread-pool sizing confirmed, accel-path corrected to none). U-HW2 CLOSED (encode profile 1KB..8MB × L1/L5/L9 × 4 corpora; no sharp knees; 90.3% in `msh_encode_buffer`; top-2 routines scalar, zero HW insns). U-HW4 CLOSED (census re-run on current bytes: same verdict both targets; 3 minor refinements). U-HW5 recorded as LIMITATION. U-HW3 no action (needs root).
- Box: M1 Max, macOS 27.0 26A428, slide 0x4BBC000 this boot (stable across 15+ lldb runs), hw.physicalcpu=10.
- Targets (own acquisition, this dir): 265-sim arm64 961088B sha 5b66dd28… (621 syms, from 26.5 simruntime path); 270-host arm64e via live cache (slide + debugger-visible syms) + malformed ipsw extract 6549504B sha 1eb30353… (kept as evidence of extraction failure). No 27.0 standalone sim dylib exists on box (see U-HW5).
- Method note: host cache extraction unusable for nm/objdump/size/otool-tv (LC_SEGMENT past EOF). All host static work via lldb live-disasm (103,667/103,667 words, 0 gaps) + ipsw inspect (symbols/starts/strings) + live memory dumps. Positive controls throughout.

## U-HW1 — sysctlbyname caller: CLOSED

### Caller fully disassembled (own live disasm, 20 insns)
- Symbol `_get_default_nthreads`, unslid 0x19177d8bc, slid 0x1963398bc, [0x19177d8bc,0x19177d90c) 80B. Next func `_lzma1_model_reset`; neighbors `_get_real_time`, `_parse_size` (LZMA region).
- Single sysctlbyname call site in whole lib: 1 of 729 external BLs (49 stubs), 1847 total BLs. Site slid 0x1963398f0 (+52) → stub 0x19ccaa8d0 → GOT 0x1ecbae7d0 → 0x1852d6cc8 `libsystem_c`sysctlbyname`. Full 49-stub→import map resolved live (logs/stub-gotvals.txt).
```
+0  pacibsp | +4 sub sp,sp,#0x20 | +8 stp x29,x30,[sp,#0x10] | +12 add x29,sp,#0x10
+16 stur wzr,[x29,#-4]            ; int out = 0
+20 mov w8,#4 | +24 str x8,[sp]   ; size_t len = 4
+28 adrp x0,166 | +32 add x0,x0,#0xcfb  ; x0 = "hw.physicalcpu" @0x1963dfcfb (byte-verified)
+36 sub x1,x29,#4 | +40 mov x2,sp | +44 mov x3,#0 | +48 mov x4,#0
+52 bl sysctlbyname               ; ret = sysctlbyname(key, &out, &len, NULL, 0)
+56 cmp w0,#0 | +60 ldur w8,[x29,#-4] | +64 csinc w0,w8,wzr,eq  ; return ret==0 ? out : 1
+68 ldp x29,x30,[sp,#0x10] | +72 add sp,sp,#0x20 | +76 retab
```

### Keys queried: exactly one
- `hw.physicalcpu` @unslid 0x191823cfb. Sole sysctl-ish string of 94 cstrings (no hw.model/machdep/kern.*). Sole ADRP user of 685 ADRPs. Sole sysctl* import of 52 undefined. Sole call site.

### Gating: fail-default-1, no chip logic
- `csinc w0,w8,wzr,eq`: success → cpu count; failure → 1. No model/chip comparison, no feature branch, no accel path. Purpose = default thread count. CONFIRMS sibling inference (pthread + gettimeofday co-imports → pool sizing).

### Upstream caller: none found — dead code in this build (CORRECTS scope)
- Static zeros: 0 direct BL (1847 scanned) / 0 ADRP address-taken (685) / 0 pointers in DATA_CONST 640B, AUTH_CONST 4256B (531 nonzero), auth_got 392B (all zeros), DATA 1152B, TEXT.const 487057B (any-align, plain+PAC-stripped), COMMON 4608B. Cross-image impossible (private-external). libParallelCompression has own `_getDefaultNThreads`, imports only public API.
- Dynamic zeros: resolved bp on caller + 9 codec encodes (lzmesh L1/L5/L9, zlib, lzma, lzfse, lzvn, lz4, lzbitmap, all nonzero out) → 0 hits. sysctlbyname bp → 4 hits, all process-init (3 libxpc initializer, 1 libsystem_darwin), 0 from libcompression.
- Residual U-HW1-R: trigger (if any) unidentified — likely vestigial xz-import or post-main wiring never observed. No impact: helper itself gates nothing accel-related; Msh codec has zero sysctl refs.

## U-HW2 — encode-side profile: CLOSED

### Sweep (encsweep.c; medians; full tables in logs/encsweep-{text,mixed,random,alpha4}.txt)
- text corpus DEGENERATE (period-446 → 284B L1 / 315B L5/L9 out at ALL sizes 1K..8M; timing = fixed parse cost). Kept as control; knees judged on mixed/alpha4/random.
- mixed (realistic, ratio 0.13–0.45) ns/B: 1K L1/L5/L9 = 23.4/25.4/108.4; 32K = 3.2/3.5/10.0; 1M = 2.60/3.73/4.22; 8M = 4.08/4.26/7.35.
- alpha4 (match-rich, ratio ~0.29–0.42) ns/B: 1M = 2.86/4.76/5.69; 8M = 3.78/4.64/5.20.
- random (raw fallback size+6) ns/B: 1M rerun = 1.06/1.60/1.96 (parse-only floor).
- Noise floor ±20–30% run-to-run (5× same-size repeats: e.g. alpha4-64K L1 3.16–5.25, L9 6.04–11.00; logs/encnoise-*.txt). Median-of-21 does not beat a busy box.
- Knees: NO sharp non-linear knees. (a) Fixed-overhead amortization 1K→32K (~20+ → ~3 ns/B, ~7×, far above noise). (b) Mild large-size rise (mixed L9 4.22@1M → 7.35@8M). (c) Candidates falsified: mixed-L9 32K bump, alpha4 64K bump → fine sweeps (8K steps, logs/encfine-*.txt) show no steps, variance only; random-L1 512K→1M 2× bump (1.06→2.10) → rerun 1.06, not reproduced.
- Determinism: enc_bytes bit-identical across all repeats (e.g. 19707/19817/19740 ×5).
- Level/ratio NOT monotonic per-input: mixed ≥128K L9 output > L5 (8M: 1157504 vs 1122983, +3.1%); alpha4 small sizes L1 < L5/L9 (1K: 374 vs 428/419). Monotone-levels claim fails per-input (hash-size/behavioral, not grammar).

### Sample attribution (5s, 1MB alpha4 L9 spin; 2377 samples; logs/sample-encode.txt)
- Top-of-stack: msh_encode_buffer 2147 (90.3%), __bzero 50, HuffmanBufferEncodeWithLenghts 47 (2.0%), CountsCreateWithBuffer 39, MshEncoderFlush 30, stub-free 24, HuffmanCreateTreeWithCounts 16, memmove 7, HuffmanBufferEncodeIO 5. Zero outside libcompression/libsystem/malloc.
- Dispatch: compression_encode_buffer+588 → PAC-signed ptr → msh_encode_buffer. Leaf offsets +4596 (hash mul/lsr/str loop), +6364 (cost csel/cmp), +7744 (flush path).
- Caveat: spin 21.5ms/iter under sample+a2s load vs 6.04 standalone — relative attribution unaffected.

### Top-2 hot routines disassembled (expect none — verified)
- msh_encode_buffer [0x191752b40,0x191754a9c) 2007 insns: SVE/SME/CRYPTO/SYSREG/TRAP/EVENT/BARRIER/BTI all 0; PAC ×2 (pacibsp/autibsp only); NEON 27 q-loads/stores + 2 movi (bulk zeroing, 0 arithmetic — verified all 27 are moves).
- HuffmanBufferEncodeWithLenghts [0x191756098,0x191756bf4) 727 insns: all HW 0; PAC ×2; NEON 0. Pure scalar.

## U-HW4 — drift re-run: CLOSED (same verdict)

- census-2b.py copied pristine (cmp clean). census-hw4.py = identical PATS + reporting; 265-sim via nm+objdump (identical method), 270-host via inspect-starts + lldb live-disasm (103,667/103,667 words, 0 dups, 0 gaps; +4 log lines = harness main echo).
- 265-sim Pal (92783 insns, 7 syms) FULL-TEXT: p=0 z=0 sme_mnem=120 (same known comment-text false-pos) bare=0 CRYPTO=0 PAC=0 BTI=0 SYSREG=0 TRAP=8 (all brk: 1×#0x1 + 7×#0x5519; svc/smc/hvc 0) EVENT=0 BARRIER=0 CACHE=0 UNKNOWN=118 (84 udf#0x0 zeros + 33 small-imm; note: `\b\.long` can never match so .long excluded from count — same in original) NEON_ldst=22 HINT=11 (all hint#0x24 BTI-J, lzvn region). Codec ranges clean except 4 comment-text false-pos. 430 local `t` (~431).
- 270-host Msh (103667 insns, 7 syms) FULL-TEXT: p=6 z=6 REAL 0 (5× subr = 0x04030201 shuffle-table words in _lz4_decode_asm data island; 1× fmopa = 0x80808081 magic after _lz4_encode_2gb retab — all byte-verified DATA aliases, new false-pos class) bare=0 CRYPTO=0 PAC=902 (pro/epilogue + 15 braa/blraa, all outside Msh) BTI=11 (bti-j, lzvn 0x196309b88–40; lldb alias of hint#0x24 — same 11 sites) SYSREG=0 TRAP=115 (all brk 1/7/38/69; svc 0) EVENT=0 BARRIER=0 CACHE=0 UNKNOWN=413 (udf/`<unknown>` pads elsewhere) NEON_ldst=68 HINT=0. Codec ranges: PAC×2 each, nothing else.
- Refinements vs HWACCEL.md §2b: (1) 265 UNKNOWN = 84 zeros + 33 small-imm, not all zeros; (2) nonzero .long shuffle-mask tables exist in text but outside regex + codec; (3) host SVE/SME alias false-pos class documented+byte-cleared; (4) BTI/HINT flip between objdump/lldb = aliasing, same sites. Verdict unchanged: zero accel ISA in codec.

## U-HW5 — LIMITATION clause input (record only, no action)

- iOS 27.0 simruntime cryptex mount ships NO standalone libcompression (RuntimeRoot/usr/lib = 46 libs, none compression; no 27 dyld cache built; only .tbd stubs in Xcode SDK). Only standalone on box = 26.5 (Pal). Any symbolized arm64 Msh-byte evidence rests on ipsw extraction (single provenance).
- Host cache `ipsw dyld macho --extract` output unusable for nm/objdump/size/otool-tv (LC_SEGMENT past EOF; sha 1eb30353… kept as failure evidence). Mitigated here via live-disasm method (full 103,667-word coverage + debugger-visible Msh syms + 552 function starts).
- LIMITATION: drift story still wants a second symbolized 27.0 build (device IPSW RestoreRamDisk arm64e, tens-of-GB download, not attempted).

## U-HW3 — parent-side (no action)

- powermetrics ANE/GPU rails during decode needs root. Not attempted.

## Unresolved (residuals)

- U-HW1-R: upstream trigger of `_get_default_nthreads` unidentified (unreachable in all tests; likely vestigial). Zero impact on verdict.
- U-HW2-R: 8M mild uptick cause (cache/bandwidth/allocator) below knee threshold; needs isolated box + counters.
- U-HW4-R: second symbolized 27.0 build (see U-HW5).

## File manifest (this dir; no commits)

- HWACCEL2.md (this). Scripts: census-2b.py (pristine copy), census-hw4.py, blscan.py, stubdecode.py, addrtaken.py, sample_encode.py. Harnesses: encsweep.c/encspin.c/trigger.c (+binaries). lldb scripts: lldb-*.txt (21). Dylibs: libcomp-265-sim.dylib (own), libcomp-270-host.dylib (malformed extract, failure evidence), out-host/. logs/: sweeps (text/mixed/random/alpha4 + rerun + fines + noise), sample-encode.txt, host-inspect.txt, host-disasm-full.txt (104,789 lines), host-text/const/common/data/auth bins, blscan.txt, stub-gots/gotvals, gotnames, addrtaken.txt, hot-*.txt, census-hw4.txt, disasm-265-sim.txt, lldb-*.log, pcomp-symbols.txt, a2s-test.txt (killed, redundant).
- Wall: read KICKOFF + 03(full) + 02(1–1001) + 10(133–298) via read_file offset+limit only + sibling HWACCEL.md/census-2b.py; zero search on LZMESH docs; zero reads of any other LZMESH/LZMESH-cleanroom file (sibling dylibs never touched — own acquisition). No commits. All writes under tmp/hwaccel2/.
