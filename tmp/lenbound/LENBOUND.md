# LENBOUND — length-cursor boundaries (clean-room, black-box)

Host: macOS 27.0 26A428 arm64. clang 21.0.0. COMPRESSION_LZMESH 0xE05 [APPLE-DOC: MacOSX.sdk compression.h:132].
dec_scratch 65536, enc_scratch 1388428 [MEASURED: compression_*_scratch_buffer_size(0xE05)].
Method: own C harness + scripts in this dir only. Apple encoder → mutate length_bytes+counts → Apple decoder. Framing walk verified first.

Inputs consulted (exhaustive): KICKOFF-CLEANROOM.md; 03-clean-room-re.md full; 02-format-spec.md L1-1001; 10-provenance-and-licensing.md L133-298; Apple compression.h constant; own measurements. No other reads.

## 0. Bases (Apple-produced, MEASURED)

A: in 'A'x100 → 23B: `01 64 00 00 00 0c 00 0c 00 41 07 5a 49 00 01 00 01 00 01 00 00 00 ff`
- ds100 bso12 fso12 flags0x0049 m1,1,1,0 tok1 len1 lit1 dist0. br3 `[41 07 5a]` lit[41] tok[07] len[5a]. bs0.
- tok0x07: lit0 new0 rep0 len7esc. len 0x5a=90. consumption1 [INFERRED: S3.9/S3.10 + 1+99=100=ds + decode ret100 match].
- match_code 7+90=97 match_len99 total1+99=100. Walk PASS slack0. Decode ret100 ACCEPT.

B: in 'A'x1000 → 27B: `01 e8 03 00 00 10 00 10 00 41 07 ff de 03 00 00 09 00 01 00 05 00 01 00 00 00 ff`
- ds1000 bso16 fso16 flags0x0009 m1,1,0,0 tok1 len5 lit1 dist0. br7 len_pay `ff de 03 00 00` u32 990. consumption5 [INFERRED: ff+4 → 7+990=997 → len999 → 1+999=1000=ds + ret1000].
- Walk PASS slack0. Decode ret1000 ACCEPT.

C: in 'ABC'x10 (30B) → 25B: `01 1e 00 00 00 0e 00 0e 00 41 42 43 b9 02 08 02 01 00 00 00 03 00 01 00 ff`
- ds30 bso14 fso14 flags0x0208 m0,1,0,1 tok1 len0 lit3 dist1. br5 `[41 42 43 b9 02]`. tok0xb9: lit2 new1 len25 (no esc). consumption0 [INFERRED: no esc fields + 1+2+27=30=ds + ret30].
- dist sym0x02 → sb0 low3_2 → d=8+2-7=3. Walk PASS slack0. Decode ret30 ACCEPT.

Walk: own S2.8 walk PASS on 14 Apple streams (16,21 RAW; 22,23,50,100,200,264 COMP23B; 265,266,500,1000,5000 COMP27B; abc30 COMP25B). All: sum ds==N, END final byte, trailing0, slack0, C1,C4-C12 true [MEASURED].
Threshold: N21 RAW27B vs N22 COMP23B → stored/compressed 21/22 [MEASURED].
255-redundancy: N264 len `fe` (254,1B) vs N265 len `ff ff 00 00 00` (255,5B) → value255→5B [MEASURED, confirms S3.10.b shape].

All mutants below: walk PASS slack0 C1..C12 true (framing valid). Reject therefore replay/cursor, not framing [MEASURED framing + INFERRED attribution; decoder returns 0 for all rejects, no reason code].

## 1. Escape short tail (non-255, needs1) → 0 reject, 1 accept. Exact.

| file | lenc | mode | len_pay | bso/fso | total | needs/has | ret | verdict |
|---|---|---|---|---|---|---|---|---|
| enc_100.bin (orig) | 1 | REPEAT | 5a | 12/12 | 23 | 1/1 | 100 | ACCEPT [MEASURED] |
| mut_A1raw.bin | 1 | RAW | 5a | 12/12 | 23 | 1/1 | 100 | ACCEPT [MEASURED; mode-equiv control] |
| mut_A0.bin | 0 | RAW | (empty) | 11/11 | 22 | 1/0 | 0 | REJECT [MEASURED] |

Boundary: has0 reject, has1 accept. Cursor+1>end rejects. S3.10.a/C16 hold for 1B escape [INFERRED chain: framing PASS + needs1>has0 → ret0; needs1==has1 → ret100].

## 2. 255-limb (needs4 after ff) → 0..3 reject each. Exact 3/4.

Base B len_pay `ff de 03 00 00` (ff + u32 990). Forged prefixes:

| file | lenc | len_pay | bso/fso | total | has-after-ff | ret | verdict |
|---|---|---|---|---|---|---|---|
| mut_B1.bin | 1 | ff | 12/12 | 23 | 0 | 0 | REJECT [MEASURED] |
| mut_B2.bin | 2 | ff de | 13/13 | 24 | 1 | 0 | REJECT [MEASURED] |
| mut_B3.bin | 3 | ff de 03 | 14/14 | 25 | 2 | 0 | REJECT [MEASURED] |
| mut_B4.bin | 4 | ff de 03 00 | 15/15 | 26 | 3 | 0 | REJECT [MEASURED] |
| enc_1000.bin (orig) | 5 | ff de 03 00 00 | 16/16 | 27 | 4 | 1000 | ACCEPT [MEASURED control] |

Boundary: has3 reject, has4 accept. 4B read needs 4 available. S3.10.a 4B rule confirmed [INFERRED chain: framing PASS + truncated u32 → ret0 ×4; full u32 → ret1000].

## 3. C20 exact-end (±1, +2, zero-consumption) → all reject. ==, not <=.

Consumption1 (A, needs1):
- count0 (A0, -1): ret0 REJECT [MEASURED §1].
- count1 exact: ret100 ACCEPT [MEASURED].
- count2 leftover1: A2rep (REPEAT, decoded [5a,5a], bso12 total23) ret0; A2raw0 (RAW [5a00], bso13 total24) ret0; A2rawFF (RAW [5aff]) ret0. All REJECT [MEASURED, value/mode-independent].
- count3 leftover2: A3rep (REPEAT decoded [5a×3]) ret0 REJECT [MEASURED].

Consumption5 (B, needs5):
- count4 (B4, -1, has3): ret0 REJECT [MEASURED §2].
- count5 exact: ret1000 ACCEPT [MEASURED].
- count6 leftover1: B6 ([ffde03000000], bso17 total28) ret0; B6b ([ffde030000ff]) ret0. REJECT [MEASURED].
- count7 leftover2: B7 ([ffde0300000000], bso18 total29) ret0 REJECT [MEASURED].

Consumption0 (C, needs0):
- count0 exact: orig ret30 ACCEPT [MEASURED].
- count1 leftover1: C1 ([00], br `41 42 43 b9 00 02`, bso15 total26) ret0; C1b ([ff]) ret0. REJECT [MEASURED, value-independent].

Verdict: leftover1 and leftover2 both reject at consumptions 0,1,5; exact accepts at all three. Cursor==end required. C20 == confirmed, <= falsified [INFERRED chain: 8 leftover cases ret0 + 3 exact cases accept, framing PASS throughout].

## 4. length_count=0 + escape → reject. Empty legal iff consumption0.

- A0: count0 needs1 → ret0 REJECT [MEASURED].
- B0: count0 needs5 (pay[] bso11 total22 `01 e8 03...0b000b00 41 07 09...0000...ff`) → ret0 REJECT [MEASURED].
- C0 (control): count0 needs0 → ret30 ACCEPT [MEASURED].

Verdict: C16 vs empty: empty lengths accepted only when no escape consumes. Any escape with count0 rejects [INFERRED chain: A0+B0 ret0 vs C0 ret30, framing PASS].

## Verdicts on hypotheses

- S3.10.a "cursor MUST NOT pass end; 4B read MUST have 4 available" → CONFIRMED [INFERRED: §1 0/1 + §2 0..3/4 boundaries, all framing PASS, ret0 vs accept exact].
- C16 "length cursor would pass end → reject" → CONFIRMED [INFERRED: A0,B0,B1-B4 ret0, framing PASS].
- C20 "length cursor exactly at end" → CONFIRMED as == [INFERRED: §3, 8 leftovers ret0 + 3 exacts accept].

Caveat: decoder emits no reason (0 for all rejects). C16/C20/S3.10.a attribution via elimination (framing PASS + consumption math), not direct signal [INFERRED, not MEASURED].

## Unresolved

- lit_short escape direct: pure runs litc1 blocks lit>0 via C15; ABC base litc3 filled (1+2). Needs base with litc headroom + lit esc. Same decode_len cursor per S3.10, expected same bounds, unprobed.
- HUFFMAN lengths: bitstream surgery needed. Same cursor post-decode per S3.6/S3.10, unprobed.
- Multi-escape order: singles (needs1/needs5) + zero covered. Dual-escape token (lit+len) needs2, multi-token (e.g. a30b30 tok2 len2 observed, unparsed) unprobed.
- REPEAT count0 framing: used RAW for empty per S5.5. REPEAT+0 payload 0-vs-1 expectation untested.
- Second Apple build: single-build only (macOS 27.0 26A428). R3.41 two-build rule unsatisfied.
- C14/C15/C17-C19, distance/literal cursors: out of scope, untested.

## Repro (all files this dir)

enc_dump.c dec_test.c dec_file.c enc_any.c walk_verify.py mutate.py search_zero.py + enc_*.bin srch_* mut_*.
Build: `xcrun clang -g -O0 -o enc_dump enc_dump.c -lcompression` (same dec_test dec_file enc_any).
Walk: `python3 walk_verify.py <file> <N>...`. Forge: `python3 mutate.py <orig> <newcount> <newmode> <hex|empty> <out>`. Decode: `./dec_test <mut> <expN>` / `./dec_file <mut> <expfile>`.
