# TARGETS (own acquisition, minlensrc)
## 27.0 sim (primary, Msh)
- src: /private/var/run/com.apple.security.cryptexd/mnt/com.apple.iPhoneOS.SimulatorRuntime-v24.1.434.0.OkI0pG/.../iOS 27.0.simruntime/Contents/Resources/RuntimeRoot/System/Library/Caches/com.apple.dyld/dyld_sim_shared_cache_arm64
- route: ipsw 3.1.666 dyld macho /usr/lib/libcompression.dylib --extract (own run)
- file: Mach-O 64-bit dynamically linked shared library arm64 (NOT arm64e)
- sha256: 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3
- size: 6377472
- nm -a: 654 = 450t+113s+54T+5d+32U
- control _compression_decode_buffer: 1
- Msh gate: _msh_decode_scratch_size 0x25d29ffa4, _msh_decode_buffer 0x25d29ffac,
  _MshDecoderFetchStream 0x25d2a0dc8, _msh_encode_scratch_size 0x25d2a0ea8,
  _msh_encode_buffer 0x25d2a0edc, _MshEncoderFlush 0x25d2a2dc0, _MshEncoderAppendStream 0x25d2a36e8
- tables: rep_distance 0x25d30033c, rep_distance4 0x25d30034c, rep_distance8 0x25d30035c, maxDistance 0x25d3003a4
- PAC insns: 0
- size -m: __text 396484, __const 486961, __cstring 311
- note: iOS27 sim ships libcompression ONLY in dyld_sim cache (usr/lib has 46 files, no libcompression). No standalone dylib.
## 26.5 sim (structure-only, Pal)
- src: /Library/Developer/CoreSimulator/Volumes/iOS_23F77/.../iOS 26.5.simruntime/.../RuntimeRoot/usr/lib/libcompression.dylib (standalone)
- sha256: 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e
- size: 961088, nm 621, control 1
- _pal_decode_buffer 0x1ac50, _pal_encode_buffer 0x1bb68
- use: structure/xref analog only, NOT bitstream truth (R3.6).
