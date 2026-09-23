# CHECKPOINT-1 — target acquired + gated
27.0-sim dylib extracted by me via ipsw 3.1.666 from dyld_sim_shared_cache_arm64
(primary: /private/var/run/.../iOS 27.0.simruntime/.../com.apple.dyld/dyld_sim_shared_cache_arm64).
Out: tmp/boundsrcA/cache-out/libcompression.dylib (my extraction, stays in tmp).

Gate (all pass):
- file: Mach-O 64-bit dynamically linked shared library arm64
- sha256: 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3
- size 6377472; nm -a 654; control _compression_decode_buffer 1
- Msh tables: rep_distance 0x25d30033c, rep_distance4 0x25d30034c,
  rep_distance8 0x25d30035c, maxDistance 0x25d3003a4
- sections: __text 396484, __const 486961, __cstring 311
- Msh codec syms: msh_decode_scratch_size 0x25d29ffa4, msh_decode_buffer 0x25d29ffac,
  MshDecoderFetchStream 0x25d2a0dc8, msh_encode_scratch_size 0x25d2a0ea8,
  msh_encode_buffer 0x25d2a0edc, MshEncoderFlush 0x25d2a2dc0,
  MshEncoderAppendStream 0x25d2a36e8
- 26.5-sim fallback gated: 621 syms, control 1, Pal tables present (not needed further).

Next: (a) const hunt — full nm + otool __text disasm, grep imm forms,
attribute via sorted nm; dump maxDistance table.
