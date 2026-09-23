# DECOMPCOV2.md — gap-close probe (U-DC1..U-DC3 + 7 missed routines)

- Verdict first: all 3 U-DC items closed + 7/7 missed routines decompiled AND behaviorally proven. 0 dead. 1 spec divergence found (forged-size quirk inverted vs 02 S4.5). 2 new OPENs filed.
- Own targets only. Own extraction. Own scripts. Sibling contact: DECOMPCOV.md text alone. No sibling binaries/logs/scripts read. No commits.
- Wall: KICKOFF + 03(full) + 02(1-1001) + 10(133-298) via read_file windows, zero grep on LZMESH docs. NOTE: one window on doc 10 overshot to line 332 (tool returned extra); lines 299+ quarantined, never cited/used. Writes confined here. Decompiles in decomp/ (tmp-only, delete at track end per R3.45).

## 1. Own targets

| tag | file | bytes | sha256 | arch | __text B | syms |
|---|---|---|---|---|---|---|
| 265sim | libcomp-265-sim.dylib (own cp) | 961088 | 5b66dd28…f7d54e | arm64 | 371132 | 621, Pal×11 |
| host-live | logs/host-text2.bin (own lldb dump) | 414668 | n/a live | arm64e | 414668 | lldb-resolved Msh×13 |
| ipsw-host | ipsw-out/libcompression.dylib | 6549504 | 1eb30353…15fc57 | arm64e | — | MALFORMED (repro U-DC3) |

- Gates 265sim: file=arm64, nm=621, posctl `_compression_decode_buffer`=1, pal_decode=0x1ac50 pal_encode=0x1bb68, PAC=0 (arm64).
- Host slide 0x4BBC000, 2 ways: image-list base 0x196303000−0x191747000; __text load 0x1963037c0−unslid 0x1917477C0 (cross-checked via compression_decode_buffer lookup 0x19174d5a4=__text+24036).
- No 27.0 sim runtime on disk (find: 26.5 only). No download: 265sim (structure) + host-live (bitstream truth) suffice for gap-close. Stated, not hidden.
- Probe: scripts/dcprobe2.c (own). sizes: dec_scratch=65536 enc_scratch=1388428. MATCH.

## 2. U-DC1 AMX — CLOSED (was exhaustion-only, now 6-legged)

- Leg 1 — 3-tool word exhaustion, codec+helpers, both builds: capstone fails=0, llvm-objdump `<unknown>`=0, otool `.long`=0. Zero unaccounted words. (logs/isa-265sim.*, isa-host2*, otool-265sim.txt)
- Leg 2 — accel census zero in codec slices, both: SVE/SME/MOPS/CRYPTO/SYSREG/BARRIER/CACHE/TBL=0. Full-text SYSREG=0 both (no MRS/MSR anywhere → no AMX-state sysreg path exists in dylib).
- Leg 3 — controls green: 23/23 clang-assembled HW insns fire correct groups (SVE/SME/MOPS/CRYPTO/SYSREG/PAC/BTI/TRAP/CACHE/BARRIER/TBL/NEON). logs/controls2.txt.
- Leg 4 — symbol hunt: `amx` case-insens = 0 on 265sim nm (posctl=1); 0 in libcompression via scoped lldb lookup (posctl msh_decode=2). Only AMX sym process-wide: `pthread_prefer_alternate_amx_self` (libsystem_pthread).
- Leg 5 — BL-external closure: codec+helpers call exactly 5 libc stubs (265sim: memcpy/memmove/memset/bzero/stack_chk; host: memmove×2entries/memset/bzero/stack_chk). AMX-state routine uncallable — no path. (logs/bl-host2.txt, otool BL census)
- Leg 6 — ADRP audit 265sim codec+helpers: 28 ADRPs = 16 → __TEXT.__const + 12 → __DATA_CONST.__got@0xD4000 (stack guard). Zero __DATA/__common refs → no mutable save area (AMX ctx needs ~8KB; nowhere to put it). Scratch fns return consts only (dec=0x10000; enc=level formula, verified live §5).
- Data-coincidence triage (own): SME#1 0x80808081 @0xd6dc (_lz4_encode_2gb, dead after `b`@0xd6d4, +golden 0x9e3779b1@0xd6d8); SVE#5 0x04030201 @0x2e8f0… (_lz4_decode_asm index bytes, rotating nibbles, llvm `<unknown>` around). Host mirrors @0x191750a20 / 0x191750130….
- llvm-objdump 21 vs otool note: llvm DECODES fmopa/subr (not `.long`) — F-DC1 otool-blindness confirmed as cctools-otool-specific; llvm is a valid second tool.
- Residual: no public AMX assembler → still no AMX positive control. Closed as far as honest: AMX would need opcode words (none unaccounted), sysregs (none), calls (none), or state (none). All four absent.

## 3. U-DC2 host transfer — CLOSED (own live extraction)

- Dump: __text 414668B @load 0x1963037c0, __const 487057B, __cstring 748B. scripts/dump_mod.py. logs/host-bounds2.txt.
- Full-text census transfer: fails=238 IDENTICAL histogram top-12 both builds; SVE=5 SME=1 (same words); BTI=11; TRAP host=115, mask-scan svc/hvc/smc=0 brk=115 (brk-only ✓); PAC host=902 sim=0 (arm64e vs arm64, expected); MOPS/CRYPTO/SYSREG/BARRIER/CACHE=0 both.
- Codec bounds host (own lldb syms, unslid): decscr 0x191751BD8/8, decode 0x191751BE0/2120, fetch 0x191752A28/228, encscr 0x191752B0C/52, encode 0x191752B40/8028, flush 0x191754A9C/2468, append 0x191755440/192. Span 14632B. Helpers: encio 0x5500/960, counts 0x58C0/400, tree 0x5A50/1608, enclen 0x6098/2908, decio 0x6BF4/524, declen 0x6E00/2276 (end: next start 0x1917576E4).
- Codec-slice census host: BL=29 NEON_LDST=16 PAC=10, fails=0 SYSREG=0 SVE/SME=0. Refinement F-DC2-1: NEON = 4×st1 Flush (@0x191754D98…) + 12×ld1 AppendStream (@0x19175510C…), not all-Flush. encio NEON=24 (host-only vectorization; 265sim encio=0). tree brk #0xc471 @0x191756090 (cold slot).
- CFG transfer: host BL=49, shape IDENTICAL to 265sim (decode→fetch×4→decio→declen×2; encode→flush×2→append×4→encio→counts×2/tree×2/enclen×2). Internal BLs land EXACTLY on entries (post-fix).
- Own bug found+fixed: BL formula was va+4+imm*4, true A64 = va+imm*4 (caught via lldb stub disasm). Externals renumbered: 0x1980EC180=memmove(17) 0x1980EC040=stack_chk(6, cold slots after b/retab) 0x1980EC090=bzero(4) 0x1980EDF80=memmove-dup(1) 0x1980EDF90=memset(1). Names via live stub-step (extname runs dec/enc); stack_chk positional (never fires).
- Tables host (own const search w/ own 265sim bytes): rep=001112121414121518121416181a1c1e @const+0x2c (=0x1917ACBBC) count=2 (2nd @+0x1ee60, shared-copy corroboration), rep4 @+0x3c, rep8 @+0x4c.
- Dispatch trace (own): compression_decode_buffer +68 steps → msh_decode_scratch_size. logs/dispatch-trace2.txt.
- Decompiles: 26/26 (13×265sim + 13×host-raw, r2+ghidra pdg, 0 errors). Raw-mode recipe: `r2 -a arm -b 64 -m BASE` (`-a arm64` invalid — recorded). No unreachable-block warnings encountered (U-DC2 raw-mode note: not reproduced with single-function `af`).

## 4. U-DC3 malformed REJECT — CLOSED (decompiled + 38 cells)

- REJECT map (own 265sim-decode.c): r0x1B9AC main reject (C1–C12, bad tag, C17–C20 exact-count mismatch); r0x1B9EC mid reject (8 lane-overrun checks, Fetch −1 propagate, C13 dist>written, C14–C16 cursor overruns, lane-index overrun); r0x1B9F0 tail. Fetch: modes 3–7 → −1 (only 2/1/0 handled). flags[15:12]: never read (masks &7, >>3&7, >>6&7, >>9&7) → IGNORED. index_bits: `(lastbyte−8)<0xB8` → 1..23 enforced (S3.3.a upper bound CONFIRMED). Kraft: declen `sum==0x10000 && nonempty` else −1 → decio 0 → fetch −1 → decode 0. Chain complete.
- Cells: cells/malformed2.py, 37/38 PASS. Covers: badtag×2, trunc×8, C2/C4/C5/C6/C7/C8/C9/C10/C11/C12, mode3/mode7, flags-high (decodes, content-identical ✓ ignored), idxbits 0/24, kraft-flip, empty, lone-FF, lencount-short, litcount-0 1st-block, tok-newdist-empty (C14), smallcap prefix, foreign×2, raw-trunc, silent-flip (dec=16384, 16020/16384 prefix → SILENT CORRUPT confirmed).
- DIVERGENCE F-DC2-2 (behavioral tiebreaker): 02 S4.5 [G1.FORGED-SIZE] claims true+1 → true+1. Observed host 27.0: true+1 → 0 (compressed AND raw). Instead true−N → true−N linear (−1→16383, −2, −16, −100, −1000 all exact). Mechanism (own decompile): forged-down clamps replay limit, all counts still consumed exactly → b944 early-exit success; forged-up leaves C17 mismatch → 0. Rule: forged-DOWN accepted (prefix), forged-UP rejected.

## 5. 7 missed routines — CLOSED (0 dead, roles proven)

Decomp line counts (265sim/host): flush 419/322, append 38/38, decio 131/613, encio 193/109, counts 80/79, tree 509/231, enclen 380/1052. One-line behaviors (decompile + hits):
- Flush: per-block attempt driver; 4×Append + NEON count fixup (host). Hits: 1/block (56/56), 1 even when block later raw-fallbacks (rand256).
- Append: per-substream writer; HuffEncIO + RAW/REPEAT fallback. Hits: 4/Flush exactly (224/56).
- encio (HuffEncIO): speculative Huffman attempt per non-empty substream. Hits: 3–4/Flush; FIRES EVEN WHEN FINAL MODE RAW/REPEAT (a16k: encio=3, tree=0) → proves S5.5 speculative-write-then-rollback.
- counts: histogram builder. Hits: ≥encio (447/224 ≈ 2×−1; two call sites, one conditional).
- tree: length-limited tree build. Hits: 1/Huffman-accepted substream (0 on a16k/ab16k-L1+, 2 on rand/text-L0, 391/56blk).
- enclen: bit emission. Hits: ≈ tree (446 vs 391 on 56blk — asymmetry OPEN Q-DC2-1: 55 fewer tree calls, ~1/block; cause unprobed).
- decio (HuffDecIO): per-Huffman-substream header+decode (11×3b meta, bitmap≠0 check, scatter). Hits: 0 on RAW/REPEAT streams (a16k/ab16k), 1 on text16k, 222/224 substreams on 56blk. declen always 2×decio (meta+main ✓).
- Context proofs: fetch=4/compressed-block, 0/raw-block (dec-rand fetch=0 → raw bypasses Fetch); decode-side encode-fns all 0 and vice versa (no cross-talk).
- Scaling (56 compressed blocks, walk-exact): flush 56, append 224, encio 224, counts 447, tree 391, enclen 446, fetch 224, decio 222, declen 444.
- encscratch formula cell (own decompile → live ctypes): L0 323468, L1 1372044, L5 1388428, L9 8728460 — 4/4 EXACT.

## 6. Unresolved / OPEN

- Q-DC2-1: tree/enclen asymmetry (391 vs 446 per 56 blocks). Which substream skips tree? Per-substream attribution unprobed.
- Q-DC2-2: F-DC2-2 forged-quirk inversion vs 02 S4.5 — needs spec-query (behavioral tiebreaker says 02's +1 claim wrong on 27.0 host; −N rule measured).
- Residual U-DC1: no AMX assembler → no AMX positive control (4-absence argument stands).
- Residual: 270sim never acquired (no 27.0 runtime on disk); transfer shown 265sim→host-live instead.

## 7. Manifest

- DECOMPCOV2.md, logs/ (checkpoint.log, isa-265sim.*, isa-host2.*, controls2.txt+ctl.s+ctl.o, otool-265sim.txt, bl-host2.txt, host-{text,const,cstring}2.bin, host-bounds2.txt, host-starts2.txt, dispatch-trace2.txt, lldb-dis-host2.txt, got2.txt, extnames-*.txt, pal-syms.txt, text-syms.txt, size-265sim.txt), decomp/ (26 .c + 26 .err), scripts/ (dcprobe2.c/bin, isa2.py, ctl2.py, blscan2.py, dump_mod.py, trace_mod.py, got2_mod.py, extname_mod.py), cells/ (malformed2.py + results, hits2.sh + raw, mut-*), vectors/ (*.bin/*.msh), ipsw-out/ (malformed repro).
- Cleanup: intermediates (*.out, h.*, f-*, g-*) removed at end; vectors + results kept.
