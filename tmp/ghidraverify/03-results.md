# GHIDRAVERIFY checkpoint 3 — headless results (all oracles agree)

## Ghidra program
- import+analyze out/libcompression.dylib: RC=0, "Analysis succeeded", "Import succeeded"
- language: AARCH64 (auto), image base = cache-slid addrs (0x25d...)
- FUNC-TOTAL 537 (nm code syms 504 = 450 t + 54 T; r2 526)

## Msh: Ghidra vs nm — EXACT on all 7
- _msh_decode_scratch_size 25d29ffa4 body 8 insns 2
- _msh_decode_buffer 25d29ffac body 3612 insns 903
- _MshDecoderFetchStream 25d2a0dc8 body 224 insns 56
- _msh_encode_scratch_size 25d2a0ea8 body 52 insns 13
- _msh_encode_buffer 25d2a0edc body 7908 insns 1977
- _MshEncoderFlush 25d2a2dc0 body 2344 insns 586
- _MshEncoderAppendStream 25d2a36e8 body 184 insns 46
- TOTALS body 14332 insns 3583 span 25d29ffa4..25d2a379f; density 4.000 B/insn, zero gaps
- EXTRA-COUNT 0 (no Ghidra-only funcs in span)
- ZEROFUNC x3: 1-byte 0-insn ANALYSIS misfires on __const labels 25d30033c/34c/35c

## Oracles
- otool bounded: 2/903/56/13/1977/586/46 = 3583 EXACT
- r2 6.2.2 aaa: sizes 8/3612/224/52/7908/2344/184 EXACT; nbbs 1/121/11/1/429/57/12; in-span extras 0; unique addrs 3583 EXACT
- r2 callers: decode_scratch<-_compression_decode_scratch_buffer_size@25d2e8a08; decode<-_compression_decode_buffer@25d2e9230; enc_scratch<-_compression_encode_scratch_buffer_size@25d2e8b98; encode<-_compression_encode_buffer@25d2e8e88

## SIMD (Ghidra listing, operand-verified)
- vec-ALU 29: decode 2 movi-zero; encode 2 movi; flush 25 (movi 2, dup 5, mul 1, shl 2, st1 4, add 3, ld1 6, sub 1, addv 1)
- q-reg 16B moves 69 (decode 25, encode 27, flush 17); scalar FP-reg moves 7; FP arith 0; crypto 0; crc 0
- rbit x22 scalar, bic/bfxil/clz scalar

## Verdict: GHIDRA-DIFF NONE-CONFIRMED
