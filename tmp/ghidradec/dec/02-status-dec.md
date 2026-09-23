# 02-status-dec — checkpoint 2 (inventory + oracles + decompiles)
- Ghidra 12.0.4 analyzeHeadless RC=0 both binaries. Analysis succeeded + Import succeeded.
- logs: dec/10-import27.log, dec/10-import265.log
- program totals: 27.0 = 537 funcs (DECINV-TOTAL), 26.5 = 510 funcs
- decoder rows 27.0 (Ghidra body bytes / insns): scratch 8/2, decode 3612/903, fetch 224/56, dispatcher 1000/250, scratchsize 332/83
- decoder rows 26.5: scratch 8/2, decode 3584/896, fetch 224/56, dispatcher 940/235, scratchsize 304/76
- decode_buffer delta 27.0-26.5: +28 B, +7 insns

## oracles (27.0, nm-bounded)
- otool -tv full: 99618 lines 3538825 B (same byte count as sibling verify run). Per-func: 2/903/56/250/83 EXACT. only_otool=0 only_ghidra=0 all five. Contiguous, no gaps.
- r2 6.2.2 aaa afl sizes: 8/3612/224/1000/332 EXACT; nbbs 1/121/11/48/27. pdfj ops 2/903/56/250/83 uniq same, spans exact.
- note: r2 file arg must NOT use `--` separator on this build (else "No file selected"). Also /tmp redirect slip: 5 JSONs landed /tmp, moved into dec/, /tmp clean.
- llvm-objdump: absent from PATH; Xcode toolchain copy lacks --start-address (cctools lineage). otool+r2 used instead.

## Ghidra-listing vs r2 1:1 (addr+bytes+mnemonic, dec/22-rdiff-report.txt)
- TOTAL addr/bytes divergences: 0. Mnemonic-alias only: 29 (b.cs/b.hs, b.cc/b.lo — identical cond codes).
- decode 21, fetch 1, dispatcher 4, scratchsize 3, scratch 0.

## decompiles
- headless DecDecomp: 5/5 ok both binaries, 0 failures. dec/13-decomp27.txt (926 lines), dec/13-decomp265.txt.
- rz-ghidra pdg live in r2 (native, colorized). dec/23-rzpdg-run.log 1034 lines, 5/5 funcs.
- pdg vs headless constants: ALL match (0x1f gate, +5/+9/+7, +0xb, 8<, 0xa10/0x10000, 0x8000000000000000 x8, fetch >>0/3/6/9 &7, 0xe00/10/0x223, MshCopyFirst16 x6 sites, memcpy/memset).
- DIVERGENCE-1 (naming resolution, not bytes): 3 small-distance table loads rendered `MshCopyFirst16[x]` in headless (ambiguous, collides with 3 bogus 1-byte funcs at table addrs); r2 pdg resolves rep_distance8 (8-copy adjust), rep_distance (distance rewrite), rep_distance4 (4-copy adjust). Ground truth next: adrp/ldr addrs from listing.

## transcripts
- dec/11-inv27.txt, 11-inv265.txt, 12-list27.txt (1294 I), 12-list265.txt (1265 I), 13-decomp*.txt
- dec/20-llvm-oracle27.txt (void: tool absent), 21-otool-full27.txt, 21-oracle-report.txt, 22-r2-afl2.log, 22-pdf-*.json, 22-r2-oracle-report.txt, 22-rdiff-report.txt, 23-rzghidra-probe.log, 23-rzpdg-run.log
