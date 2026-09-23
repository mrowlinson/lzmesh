# GHIDRAVERIFY checkpoint 2 — TARGETS + nm bounds (re-derived, not trusted)

## Target 27.0 (primary, Msh)
- source: iOS 27.0 sim cryptex dyld_sim_shared_cache_arm64 (dyld_v1 arm64 iOsSimulator, 1826 images)
  /private/var/run/.../iOS 27.0.simruntime/.../System/Library/Caches/com.apple.dyld/
- extraction: `ipsw dyld macho <DSC> /usr/lib/libcompression.dylib --extract --output out --force`
- file: out/libcompression.dylib, 6377472 B (5.4 MB __LINKEDIT = extraction artifact)
- sha256: 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3
- file/lipo: Mach-O 64-bit dylib arm64 (plain, non-PAC)
- nm -a: 654 (450 t / 113 s / 54 T); positive control _compression_decode_buffer = 1
- size: __text 396484, __const 486961, __cstring 311
- PAC insn count: 0
- fixups: dyld_info shows SG_READ_ONLY artifact + 2 lines (extraction rebuild; sim = no AUTH_CONST by design)
- Msh needles: 7 funcs + 4 tables (rep_distance, rep_distance4, rep_distance8, maxDistance)

## Target 26.5 (predecessor, Pal)
- source: /Library/Developer/CoreSimulator/Volumes/iOS_23F77/.../iOS 26.5.simruntime/.../RuntimeRoot/usr/lib/libcompression.dylib
- sha256: 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e, 961088 B
- file/lipo: arm64; nm -a: 621 (431 t / 101 s / 54 T); posctl = 1; Msh count = 0
- size: __text 371132, __const 485569, __cstring 311 (exact 03 predictions)
- PAC insn count: 0

## nm bounds, 27.0 Msh (next-symbol distance, contiguous span, flanked by _zcfree / _HuffmanBufferEncodeIO)
- _msh_decode_scratch_size 0x25d29ffa4 +8 end=0x25d29ffac
- _msh_decode_buffer 0x25d29ffac +3612 end=0x25d2a0dc8
- _MshDecoderFetchStream 0x25d2a0dc8 +224 end=0x25d2a0ea8
- _msh_encode_scratch_size 0x25d2a0ea8 +52 end=0x25d2a0edc
- _msh_encode_buffer 0x25d2a0edc +7908 end=0x25d2a2dc0
- _MshEncoderFlush 0x25d2a2dc0 +2344 end=0x25d2a36e8
- _MshEncoderAppendStream 0x25d2a36e8 +184 end=0x25d2a37a0
- TOTAL: 7 funcs, 14332 B — parent's "7 funcs 14332B" CONFIRMED by independent nm derivation

## nm bounds, 26.5 Pal (contiguous, flanked by _realloc_stream_state_typed / _HuffmanBufferEncodeIO)
- _pal_decode_scratch_size 0x1ac48 +8
- _pal_decode_buffer 0x1ac50 +3584
- _PalDecoderFetchStream 0x1ba50 +224
- _pal_encode_scratch_size 0x1bb30 +56
- _pal_encode_buffer 0x1bb68 +7900
- _PalEncoderFlush 0x1da44 +2184
- _PalEncoderAppendStream 0x1e2cc +184
- TOTAL: 7 funcs, 14140 B (delta 27.0 - 26.5 = +192: decode +28, enc_scratch -4, encode +8, flush +160)
