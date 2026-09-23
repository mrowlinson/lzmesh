## checkpoint 1 targets+gate PASS
- 27.0 sim cache: dyld_sim_shared_cache_arm64 (iOS 27.0 24A434, UUID 5827BB56...), 1826 imgs
- extracted $B/out/libcompression.dylib: sha 010fdddf...75ae3, 6377472B, arm64, nm 654 (450t/113s/54T/5d/32U), PAC 0 (see gate log)
- enc symbols: _msh_encode_buffer 0x25d2a0edc, _MshEncoderAppendStream 0x25d2a36e8, _MshEncoderFlush 0x25d2a2dc0
- tables: rep_distance 0x25d30033c, rep4 0x34c, rep8 0x35c, maxDistance 0x3a4
- 26.5 sim: sha 5b66dd28...f7d54e, 961088B, nm 621 (Pal struct fallback)
- host: macOS 27.0 26A428 arm64 (dynamic oracle)
