# OF-02 MAX_SIZE boundary — clean-room measurement

Host: macOS 27.0 26A428 arm64, 32GiB (34359738368), Xcode clang 21.0.0.
Selector: 0xE05 via compression_encode/decode_buffer, NULL scratch.
Scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/maxsize/ only.
WEB: none. Binary/symbols: not read. Spec-queries: none filed.

## 0. Own framing walk first — PASS [MEASURED]

Own walk: tag 0x00 -> 5+u32le; 0x01 -> u16le@+7 +10; 0xFF end, must land final byte.
14 cases: empty..1M, raw+compressed, all sum==input, terminator exact, round-trip match.
- dec_scratch 65536, enc_scratch 1388428 [MEASURED]
- empty -> 1 byte `ff`; "A" -> 7 bytes; "AB" -> 8 bytes [MEASURED]
- A21 raw (ds 21), A22 compressed (ds 22, bso 12 fo 12) — threshold 21/22 [MEASURED]
- A1k/A10k/A1M all 27 bytes single compressed block [MEASURED]
Tool: walk_verify.c, walk_verify (PASS 0 fails).

## 1. Small-block forged decoded_size ladder — all ZERO [MEASURED]

Real blocks:
- raw1: "A" 1B -> 7B `00 01 00 00 00 41 ff`, true ds 1
- cmp4k-A: 'A'x4096 -> 27B tag 01 ds 4096
- cmp8k-ctr: pattern 8192B -> 289B tag 01 ds 8192
- raw5: "Hello" 5B -> 11B tag 00 ds 5
Caps generous (4096/16384), dst fresh per try.

| block | forged | dec |
|---|---|---|
| raw1 true1 | 0x7FFFFFFE 2147483646 | 0 |
| raw1 | 0x7FFFFFFF 2147483647 | 0 |
| raw1 | 0x80000000 2147483648 | 0 |
| raw1 | 0x80000001 2147483649 | 0 |
| raw1 | 0xFFFFFFFE 4294967294 | 0 |
| raw1 | 0xFFFFFFFF 4294967295 | 0 |
| cmp4k-A true4096 | 0x7FFFFFFE | 0 |
| cmp4k-A | 0x7FFFFFFF | 0 |
| cmp4k-A | 0x80000000 | 0 |
| cmp4k-A | 0x80000001 | 0 |
| cmp4k-A | 0xFFFFFFFE | 0 |
| cmp4k-A | 0xFFFFFFFF | 0 |
| cmp8k-ctr true8192 | 0x7FFFFFFE | 0 |
| cmp8k-ctr | 0x7FFFFFFF | 0 |
| cmp8k-ctr | 0x80000000 | 0 |
| cmp8k-ctr | 0x80000001 | 0 |
| cmp8k-ctr | 0xFFFFFFFE | 0 |
| cmp8k-ctr | 0xFFFFFFFF | 0 |

Near-true baseline [MEASURED]:
- raw1: 0->0, 2->0, 1->1, 2->0. true+1 returns 0 (not true+1).
- cmp4k-A: 4095->4095, 4096->4096, 4097->0, 4098->0, 0->0. true-1 returns forged (truncated success); true+1 returns 0.
- cmp8k-ctr: 8192->8192, 8193->0.
- Verdict: small-block huge forgery always oversize (true KB vs forged GB) -> shortfall 0 regardless of MAX check. Ladder alone CANNOT isolate C3. Masking noted, decisive test in §3.

Tool: forge_test.c.

## 2. Bit-31 health — bit31 NOT ignored [MEASURED]

- raw1 true1: 0x80000005 -> 0; 5 -> 0 (both mismatch, 0).
- cmp4k-A true4096: 0x80000005 -> 0; 5 -> 0 (5 fails C6 fo16<5 false).
- cmp8k-ctr true8192: 0x80000005 -> 0.
- raw5 true5: 5 -> 5 SUCCESS; 0x80000005 -> 0; 0x80000000 -> 0; 0x7FFFFFFF -> 0.
Separates: low bits 5 identical, bit31 0 vs 1 -> 5 vs 0. Bit31 respected, not masked. [MEASURED]
Sign-bit vs magnitude: any u32 with bit31 set is >0x7FFFFFFF unsigned, so bit-test and magnitude-compare predict same verdicts; black-box return alone cannot separate mechanism. See unresolved.

## 3. Decisive: consistent huge blocks — boundary EXACT [MEASURED]

Craft: 27B pure-run template, ds + length_bytes u32 (extra=ds-10, ff+u32le) patched together, counts unchanged (tok1 len5 lit1 dist0, bso16 fo16). Validated byte-identical to encoder for ds 1000/4096/10000/1000000. [MEASURED]
Decode cap exact = ds, fresh mmap per try.

| consistent ds | cap | dec | time |
|---|---|---|---|
| 0x7FFFFFFF 2147483647 | 2147483647 | 2147483647 SUCCESS | 0.7858s |
| 0x80000000 2147483648 | 2147483648 | 0 ZERO | 0.0000s |
| 0x80000001 2147483649 | 2147483649 | 0 ZERO | 0.0000s |
| 0x80000005 2147483653 | 2147483653 | 0 ZERO | 0.0000s |
| 0xFFFFFFFE 4294967294 | 4294967294 | 0 ZERO | 0.0000s |
| 0xFFFFFFFF 4294967295 | 4294967295 | 0 ZERO | 0.0000s |

- 0x7FFFFFFF block bytes: `01 ff ff ff 7f 10 00 10 00 41 07 ff f5 ff ff 7f 09 00 01 00 05 00 01 00 00 00 ff`, decodes full, memcmp MATCH. [MEASURED]
- 0x80000000 block: `01 00 00 00 80 10 00 10 00 41 07 ff f6 ff ff 7f ...`, 0 immediate. [MEASURED]
- Truncation at huge still CAP (no error): ds 0x7FFFFFFF cap 1073741824->1073741824, cap100->100. [MEASURED]
- Timing: SUCCESS 0.79s (2GB copy); all rejects 0.0000s (no copy). [MEASURED]
- Inference: explicit pre-decode size guard, not post-copy shortfall. Chain: consistent blocks would succeed if attempted (tokens match ds, C17 would pass, C6/C9-C12/scratch all pass); observed 0 in 0.00s with no 2-4GB copy time -> reject precedes copy. [INFERRED: consistent-craft + exact-cap + 0.00s-vs-0.79s timing]

Tools: craft_decode.c, timing_decode.c, biground.c, trunc_huge.c.

## 4. Encode-side — input MAX exact, immediate ZERO [MEASURED]

Pattern 'A' runs (single 27B block when accepted), mmap in+dst, munmap per try, free-mem checked (vm_stat), no OOM. Encode time measured inside harness (excludes fill/mmap).

| n input | hex | enc | time(enc only) | note |
|---|---|---|---|---|
| 1048576 | 0x100000 | 27 OK ds1048576 | 0.00s | |
| 10485760 | 0xA00000 | 27 OK | 0.00s | |
| 104857600 | 0x6400000 | 27 OK | 0.01s | |
| 536870912 | 0x20000000 | 27 OK | 0.09s | |
| 1073741824 | 0x40000000 | 27 OK | 0.20s | |
| 2147483647 | 0x7FFFFFFF | 27 OK ds2147483647 `01 ff ff ff 7f...` | 0.41s | MAX exact accepted |
| 2147483648 | 0x80000000 | 0 ZERO | 0.00s | MAX+1 immediate reject |
| 2200000000 | 0x83126E00 (~2.049GiB) | 0 ZERO | 0.00s | tasked ~2.2GB |
| 4500000000 | 0x10C388D00 (~4.191GiB) | 0 ZERO | 0.00s | tasked ~4.5GB, RAM/time sane (0.74s total, free 129k pages pre, 184k post) |

- Boundary exact at encode: 0x7FFFFFFF OK vs 0x80000000 ZERO, 0.41s vs 0.00s. [MEASURED]
- 2.2GB/4.5GB both immediate ZERO, no scan. [MEASURED]
- Round-trip 2147483647: enc27 -> dec2147483647 MATCH. [MEASURED]
Tool: encode_big.c, biground.c.

## Verdicts

- MAX_SIZE 0x7FFFFFFF enforced BOTH encode-input and decode-ds, boundary EXACT. [MEASURED §3 §4]
- Small-block ladder 6/6 ZERO each (18/18 total) but MASKED by shortfall; not boundary proof alone. Decisive proof is consistent-huge §3 + encode §4. [MEASURED+INFERRED]
- Bit31 respected (raw5 5->5 vs 0x80000005->0). [MEASURED]
- Apple prose "up to 4 GB" [APPLE-DOC via S1.6 quote; WEB none, not fetched directly] vs measured max 2147483647 (2GiB-1). Discrepancy CONFIRMED: architectural u32le ceiling 4294967295, enforced ceiling 2147483647. Consistent 0xFFFFFFFF (max u32) rejected 0.0000s. [MEASURED vs APPLE-DOC]
- OF-02 S1.6/S2.4-C3: was UNPROVEN/TBC, now MEASURED-confirmed on live host codec (single build macOS 27.0 26A428; second-build cross-check not done here).

## Unresolved

1. Guard mechanism: explicit `ds>0x7FFFFFFF` vs signed `ds<=0` vs bit-test — all predict same 0 verdicts + 0.00s timing. Needs binary/symbol read (out of scope, SYMBOL not attempted).
2. Per-block vs total-stream: multi-block total >MAX with each block <=MAX? Encoder cannot produce (input guard), craft not attempted (2x1.2GB blocks). Unknown if decoder sums or per-block only.
3. Raw consistent huge: would need 2GB+ src payload, not attempted (compressed decisive suffices).
4. Second Apple build cross-check (R3.41): only macOS 27.0 26A428 measured here.
5. True+1 anomaly vs spec S4.5 cites: here raw true+1->0, cmp true-1->forged, true+1->0. Spec table says true+1->true+1 (cites G1, forbidden). Difference may be cap/method; not reconciled, no G1 contact.
6. 4GB prose exact meaning (decimal GB vs GiB, block vs stream): not fetched (WEB none).

## Files (mine only)

- walk_verify.c, forge_test.c, encode_big.c, biground.c, craft_decode.c, timing_decode.c, trunc_huge.c, build.sh
- binaries: walk_verify, forge_test, encode_big, biground, craft_decode, timing_decode, trunc_huge
- enc_2147483647.bin (27B real 2GB-1 block), MAXSIZE.md (this)
