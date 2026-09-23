# rep3src CHECKPOINT 1 — targets (own acquisition)
Style: terse fragments.

## T-27.0 sim (TARGET_DYLIB, primary)
- src: cryptex mount iOS 27.0.simruntime dyld_sim_shared_cache_arm64 (2 files 2043297792+1786019840 B) + .atlas/.map
- route: ipsw 3.1.666 `dyld macho --extract` (r2 dsc:// FAILED: unsupported subcache entry format; log r2cache-libs.txt)
- file: tmp/rep3src/msh270.dylib, 6377472 B
- sha: 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3
- macho: arm64 plain, PAC instrs 0, nm 654 (450t 113s 54T 5d 32U), control _compression_decode_buffer 1
- size: __text 396484 __const 486961 __cstring 311 __DATA_CONST.const 4616
- addrs (cache VMA): msh_decode_buffer 0x25d29ffac; msh_decode_scratch_size 0x25d29ffa4
- MshDecoderFetchStream 0x25d2a0dc8; msh_encode_scratch_size 0x25d2a0ea8; msh_encode_buffer 0x25d2a0edc
- MshEncoderFlush 0x25d2a2dc0; MshEncoderAppendStream 0x25d2a36e8
- tables: rep_distance 0x25d30033c; rep_distance4 0x25d30034c; rep_distance8 0x25d30035c; maxDistance 0x25d3003a4
- gate: R3.9 checks 1,2,3,5 PASS (log msh270-gate.txt)

## T-26.5 sim (Pal, structure cross-check)
- src: /Library/Developer/CoreSimulator/Volumes/iOS_23F77/.../iOS 26.5.simruntime/.../RuntimeRoot/usr/lib/libcompression.dylib (standalone)
- file: tmp/rep3src/pal265.dylib, 961088 B
- sha: 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e
- macho: arm64 plain, nm 621 (431t 101s 54T 4d 31U), control 1
- size: __text 371132 __const 485569 __cstring 311
- addrs: pal_decode_buffer 0x1ac50; pal_decode_scratch_size 0x1ac48; pal_encode_buffer 0x1bb68; pal_encode_scratch_size 0x1bb30
- tables: rep_distance 0x7b46c; rep_distance4 0x7b47c; rep_distance8 0x7b48c; maxDistance 0x7b4c0

## Wall log
- LZMESH reads: KICKOFF (1 win 500L); 03 (1 win 2000L, full 1200L); 02 (1 win L1-1001); 10 (1 win L133-298 ONLY, never again)
- Sibling: CONSISTENCY_A/B/B1a/B1b/B2a/B2b/B2c/B2d heads (40L each, read-only)
- No LZMESH-doc search. No sibling FINDINGS reads (rep3use dir NOT opened; own hunt input to be crafted).
- ipsw used ONLY as cache extractor per R3.13 (r2 path failed, logged). Analysis tools: r2/rz-ghidra, llvm-objdump, otool, lldb, nm.
- Decompiler output stays under tmp/rep3src/ only (R3.45). No commits.
