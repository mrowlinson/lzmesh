# ghidra-xref checkpoint 00 — targets + nm bounds (independently derived)

- 27.0: ghidraverify/out/libcompression.dylib, 6377472 B, sha 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3, nm 654
- 26.5: inputs/libcompression-265.dylib (copy of iOS 26.5 sim RuntimeRoot), 961088 B, sha 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e, nm 621
- Ghidra 12.0.4 analyzeHeadless present; no timeout(1) -> timeout_run.py (300s)

## nm bounds 27.0 (next-symbol; TOTAL-TEXT 14332)
- _msh_decode_scratch_size 0x25d29ffa4 +8
- _msh_decode_buffer 0x25d29ffac +3612
- _MshDecoderFetchStream 0x25d2a0dc8 +224
- _msh_encode_scratch_size 0x25d2a0ea8 +52
- _msh_encode_buffer 0x25d2a0edc +7908
- _MshEncoderFlush 0x25d2a2dc0 +2344
- _MshEncoderAppendStream 0x25d2a36e8 +184
- tables: rep_distance 0x25d30033c +16, rep_distance4 0x25d30034c +16, rep_distance8 0x25d30035c +72, maxDistance 0x25d3003a4 +28
- neighbors: prev _zcfree @25d29ff9c; next _HuffmanBufferEncodeIO @25d2a37a0, _CountsCreateWithBuffer @25d2a3b08, _HuffmanCreateTreeWithCounts @25d2a3c88

## nm bounds 26.5 Pal (TOTAL-TEXT 14140, delta 27-26 = +192)
- _pal_decode_scratch_size 0x1ac48 +8; _pal_decode_buffer 0x1ac50 +3584; _PalDecoderFetchStream 0x1ba50 +224
- _pal_encode_scratch_size 0x1bb30 +56; _pal_encode_buffer 0x1bb68 +7900; _PalEncoderFlush 0x1da44 +2184; _PalEncoderAppendStream 0x1e2cc +184
- tables: rep_distance 0x7b46c +16, rep_distance4 0x7b47c +16, rep_distance8 0x7b48c +52, maxDistance 0x7b4c0 +72
- neighbors: prev _realloc_stream_state_typed @1abb0; next _HuffmanBufferEncodeIO @1e384

## notable
- no MshCopyFirst16/MshFilterMatch *function* symbols in nm (either build). tables only. unnamed-helper hunt required.
- r2 dispatcher XREFs known (decode/encode buffer+scratch <- compression_*); must confirm + find any missed.
