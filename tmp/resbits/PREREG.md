# PREREG — reserved-bits + validity-constraint probing
Dir: /Users/mrowlinson/Projects/LZMESH/tmp/re/resbits/
Status: PRE-REGISTERED — written before any encode/decode run in this dir.
Host: macOS 27.0 26A428 arm64, COMPRESSION_LZMESH=0xE05 (SDK header).
Codec: live Apple libcompression via compression_encode_buffer/decode_buffer.

## H0 hypotheses under test (UNPROVEN, from Part A — NOT cited as fact)
- H-HEADER: compressed block = tag 0x01 + u32le decoded_size @1 + u16le F1 @5 + u16le F2 @7,
  block_len = F2+10. F1 name bitstream_offset, F2 name footer_offset (labels only).
- H-FOOTER: 10 bytes at F2: u16le flags @+0, u16le Ctok @+2, u16le Clen @+4,
  u16le Clit @+6, u16le Cdist @+8.
- H-FLAGS: bits 2:0 mode0, 5:3 mode1, 8:6 mode2, 11:9 mode3; 15:12 reserved-zero.
  Mode values claimed 0=RAW,1=REPEAT,2=HUFFMAN,3..7 reserved.
All above TESTED, never assumed true. Mutations assume layout only to locate bytes;
verdicts MEASURED.

## Inputs (small, via 0xE05)
- I1: 64 x 0x41
- I2: 1000 x 0x41
- I3: 1000 bytes ABAB... (500 x "AB")
- I4: 4096 bytes 0x00..0xFF x16 (alphabet 256)
- I5: 512 bytes xorshift32(seed 1) low bytes (deterministic pseudo-random)
Encode each, hexdump, walk tags self, verify: sum(decoded_size)==input_len,
terminator 0xFF on final byte, 0 trailing. Only streams passing walk used for mutation.
Mutate FIRST compressed block (tag 0x01) only. If multi-block, record block index + offsets.

## Walk verification (YOU verify, not imported)
- W1: tag 0x00 -> len 5+u32le@1; tag 0x01 -> len u16le@7 +10; tag 0xFF -> end, must be last byte.
- W2: all other tags -> invalid (record, do not walk past).
- W3: sum check + terminator-position check per input. Log PASS/FAIL per input.

## Task1 matrix — footer reserved bits + reserved modes
Baseline:
- B0: no mutation, decode, expect accept (control). Record out_len + memcmp.

Flags high bits (flags = u16le at footer+0; XOR=flip, OR=set):
- M-F12: flags ^= 0x1000
- M-F13: flags ^= 0x2000
- M-F14: flags ^= 0x4000
- M-F15: flags ^= 0x8000
- M-FALL-OR: flags |= 0xF000
- M-FALL-XOR: flags ^= 0xF000

Mode fields (preserve other bits, set field to value):
- M-MLIT-3, M-MLIT-4, M-MLIT-5, M-MLIT-6, M-MLIT-7 (bits 2:0)
- M-MTOK-3, M-MTOK-4, M-MTOK-5, M-MTOK-6, M-MTOK-7 (bits 5:3)
- M-MLEN-3, M-MLEN-4, M-MLEN-5, M-MLEN-6, M-MLEN-7 (bits 8:6)
- M-MDST-3, M-MDST-4, M-MDST-5, M-MDST-6, M-MDST-7 (bits 11:9)
Total Task1: 6 + 20 = 26 mutations x N inputs (min I2,I3,I4). Verdict per cell:
ACCEPT out_len=<n> match=<y/n> vs REJECT 0. Also record non-zero-but-short (truncation-like).

## Task2 matrix — constraint probes (first compressed block)
- C-DEC0: decoded_size := 0
- C-DEC-P1: decoded_size := true+1
- C-DEC-P1K: decoded_size := true+1000
- C-DEC-MAX: decoded_size := 0x7fffffff
- C-BO-0: F1 := 0
- C-BO-1: F1 := 1
- C-BO-8: F1 := 8
- C-BO-EQ9: F1 := 9 (boundary control, expect accept if H true)
- C-BO-GT1: F1 := F2+1
- C-BO-GT10: F1 := F2+10
- C-BO-FFFF: F1 := 0xFFFF
- C-FO-EXACT: truncate src_len to blk_off+F2+10 (footer fits, 0 bytes follow, no 0xFF)
- C-FO-TR1: truncate to blk_off+F2+9 (footer missing 1 byte)
- C-FO-TR5: truncate to blk_off+F2+5 (footer half)
- C-FO-TR0: truncate to blk_off+F2 (footer fully cut)
- C-FO-BIG: F2 := remaining-5 (F2+10 = remaining+5, footer overruns buffer)
- C-TOK0: Ctok := 0
- C-TOK1: Ctok := 1 (control: nonzero small)
- C-TR-F0..F10: truncate to blk_off+F2+k for k=0,1,2,3,4,5,6,7,8,9,10 (11 cuts, overlaps above but full sweep)
Note C-FO-* overlaps C-TR-* by design: two views same boundary.

## Task3 matrix — header reserved bit (decoded_size bit31)
- R31-OR-C: compressed blk decoded_size |= 0x80000000 (true | bit31)
- R31-VAL1-C: compressed blk decoded_size := 0x80000001
- R31-ZERO-C: compressed blk decoded_size := 0x80000000
- R31-OR-R: raw blk (tag 0x00) decoded_size |= 0x80000000 (need raw-block stream: I0=single byte "A" or small incompressible; encode then mutate)
- R31-VAL1-R: raw blk decoded_size := 0x80000001
All with dst = 1<<20 (large) + dst = true_len, record both (detect size-driven reject vs bit-driven reject).

## Decode harness rules
- Encode: compression_encode_buffer(enc, cap, in, len, NULL, 0xE05). Cap = len+1024 min 64K.
- Decode: compression_decode_buffer(dec, dstcap, src_mut, srclen_mut, NULL, 0xE05).
  dstcap = input_len (exact) for main verdict; + oversize run (input_len+1024) for Task3/dbg.
- Scratch NULL (system). No custom scratch.
- Verdict classes: REJECT if ret==0; ACCEPT-EXACT if ret==input_len && memcmp==0;
  ACCEPT-SHORT/LONG/CORRUPT otherwise (record ret + first-diff offset).
- Positive controls per batch: B0 must ACCEPT-EXACT else batch void.
- Negative control: foreign tag 0x02 at pos0 -> expect 0 (validates reject path works).

## Outputs
- RESBITS.md (matrix + verdicts, tagged MEASURED/APPLE-DOC/INFERRED+chain)
- raw logs: encode-*.hex, walk.log, task1.log, task2.log, task3.log
- sources: this file + *.c + *.py in this dir only
