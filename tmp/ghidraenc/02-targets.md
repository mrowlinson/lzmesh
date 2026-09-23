# 02-targets.md — ghidra-enc track, own derivation

- 27.0 primary: extracted `libcompression-270.dylib` from iOS 27.0 sim cryptex DSC
  - DSC: `.../iOS 27.0.simruntime/.../RuntimeRoot/System/Library/Caches/com.apple.dyld/dyld_sim_shared_cache_arm64`
  - cmd: `ipsw dyld macho <DSC> /usr/lib/libcompression.dylib --extract --output ipswextract --force` RC=0
  - 6377472 B; sha256 `010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3`
  - arm64 non-PAC; nm 654 (450 t / 113 s / 54 T); posctl `_compression_decode_buffer` = 1
  - `__text` 396484 `__const` 486961 `__cstring` 311; PAC insns 0; `__AUTH_CONST` absent (non-PAC sim, expected)
  - 27.0 RuntimeRoot `/usr/lib`: 46 entries, libcompression absent (standalone route impossible)
- 26.5 predecessor: standalone `libcompression-265.dylib` from iOS 26.5 sim RuntimeRoot
  - 961088 B; sha256 `5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e`
  - arm64 non-PAC; nm 621 (431 t / 101 s / 54 T); posctl 1; Msh hits 0
  - `__text` 371132 `__const` 485569 `__cstring` 311; PAC 0
- Msh funcs 27.0 (nm next-sym): 8/3612/224/52/7908/2344/184 = 14332 B total, 7 funcs
- Pal funcs 26.5 (nm next-sym): 8/3584/224/56/7900/2184/184 = 14140 B total; delta +192
- encoder subset 27.0: enc_scratch 0x25d2a0ea8 +52; enc_buffer 0x25d2a0edc +7908; Flush 0x25d2a2dc0 +2344; Append 0x25d2a36e8 +184 = 10388 B
- encoder subset 26.5: enc_scratch 0x1bb30 +56; enc_buffer 0x1bb68 +7900; Flush 0x1da44 +2184; Append 0x1e2cc +184 = 10324 B
- tables 27.0: rep_distance 0x25d30033c, rep_distance4 0x25d30034c, rep_distance8 0x25d30035c, maxDistance 0x25d3003a4
- tables 26.5: rep_distance 0x7b46c, rep_distance4 0x7b47c, rep_distance8 0x7b48c, maxDistance 0x7b4c0
- transcripts: 00-sha/file/nmcount-*, 01-needle-*, 01-posctl-*, 01-size-*, 01-nmtypes-*, 01-pac-*, 01-nm-bounds-*
