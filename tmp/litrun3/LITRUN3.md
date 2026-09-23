# LITRUN3 — lit_run R>260 ceiling probe (LITR2-U1)
Style: terse fragments. Depth max.
Wall: clean-room; LZMESH docs read_file offset+limit only; no search LZMESH docs; no writes LZMESH.
Scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/litrun3/
Oracle: black-box Apple decoder only. dlopen TARGET_DYLIB (unset → /usr/lib/libcompression.dylib), dlsym compression_decode_buffer, selector 0xE05. Host only.

## Design (2-token all-RAW, same as LITRUN2_A, long form throughout)
- flags 0x0000 (RAWx4). tokc=2. distc=1. litc=R+1. lenc=5 always (extra=R-3>=255).
- T0=0x00: lit0 rep0 mc0→L2. T1=0xEE: lit esc(3) new1 len14→L16.
- dist payload 0x07: sb0 low3=7 → d8 ((8<<0)+7+0-7). No suffix. Empty bitstream.
- lits 0x41×(R+1). lb ff+u32le(extra). ds=R+19. bo=fo=R+18. blen=fo+10. slen=blen+1 (ff END).
- replay 1+0+2+R+16=ds. C6 fo=ds-1 holds. C7 blen=slen-1 holds. dstcap=ds exact.
- expect out all 0x41×ds. verdict ACCEPT-EXACT iff ret==ds + all41. REJECT iff ret0.
- harness.c → ./harness (xcrun clang -g -O0 -o harness harness.c -ldl). forge.py R out.
- harness sha256 da294fd9bdb6b732618d7736c846933979fdd4855cc81501492f12ac7382fbaa (harness.c), 85ea5de49f3937f06ed8be3f5dcb82bac2c4eba00a9fde8e3d8f1595e5e2de52 (forge.py), a8c9a66369e3626b9d788b6d511ac9889f72497026b25daefef5b1f2558bc5c3 (harness bin).

## Grid 9 (specified): 7 ACCEPT-EXACT + 2 FORGE-FAIL. REJECT 0 in grid.
| R | ds | litc | extra | lb hex | bo=fo | blen | slen | ret | verdict |
|---|---|---|---|---|---|---|---|---|---|
| 261 | 280 | 262 | 258 | ff02010000 | 279 | 289 | 290 | 280 | ACCEPT-EXACT |
| 300 | 319 | 301 | 297 | ff29010000 | 318 | 328 | 329 | 319 | ACCEPT-EXACT |
| 511 | 530 | 512 | 508 | fffc010000 | 529 | 539 | 540 | 530 | ACCEPT-EXACT |
| 512 | 531 | 513 | 509 | fffd010000 | 530 | 540 | 541 | 531 | ACCEPT-EXACT |
| 1000 | 1019 | 1001 | 997 | ffe5030000 | 1018 | 1028 | 1029 | 1019 | ACCEPT-EXACT |
| 4095 | 4114 | 4096 | 4092 | fffc0f0000 | 4113 | 4123 | 4124 | 4114 | ACCEPT-EXACT |
| 4096 | 4115 | 4097 | 4093 | fffd0f0000 | 4114 | 4124 | 4125 | 4115 | ACCEPT-EXACT |
| 65535 | 65554 | 65536 | 65532 | — | 65553 | — | — | — | FORGE-FAIL litc+fo+bo>65535 |
| 65536 | 65555 | 65537 | 65533 | — | 65554 | — | — | — | FORGE-FAIL litc+fo+bo>65535 |

## Edge hunt (REJECT found, bisected ±2, far-beyond confirmed)
| R | ds | litc | fo | ret | verdict | note |
|---|---|---|---|---|---|---|
| 10000 | 10019 | 10001 | 10018 | 10019 | ACCEPT-EXACT | mid |
| 20000 | 20019 | 20001 | 20018 | 20019 | ACCEPT-EXACT | mid |
| 40000 | 40019 | 40001 | 40018 | 40019 | ACCEPT-EXACT | mid |
| 60000 | 60019 | 60001 | 60018 | 60019 | ACCEPT-EXACT | below scratch edge |
| 62813 | 62832 | 62814 | 62831 | 62832 | ACCEPT-EXACT | edge-2 |
| 62814 | 62833 | 62815 | 62832 | 62833 | ACCEPT-EXACT | edge-1 |
| 62815 | 62834 | 62816 | 62833 | 62834 | ACCEPT-EXACT | LAST ACCEPT |
| 62816 | 62835 | 62817 | 62834 | 0 | REJECT | FIRST REJECT |
| 62817 | 62836 | 62818 | 62835 | 0 | REJECT | edge+1 |
| 62818 | 62837 | 62819 | 62836 | 0 | REJECT | edge+2 |
| 65000 | 65019 | 65001 | 65018 | 0 | REJECT | far-beyond |
| 65517 | 65536 | 65518 | 65535 | 0 | REJECT | max-forgeable (fo=65535, blen=65545) |
| 65518 | 65537 | 65519 | 65536 | — | FORGE-FAIL fo+bo>65535 | first forge-fail above max |

## Verdict
- Decoder ceiling (all-RAW 2token): last ACCEPT R=62815, first REJECT R=62816. Single-step. Bisected ±2 closed: ACCEPT 62813,62814,62815 | REJECT 62816,62817,62818.
- Matches S4.2.e scratch exactly: total=32+32+32+round32(R+1)+32+2576=2704+round32(R+1). R62815: 2704+62816=65520≤65536 pass. R62816: 2704+62848=65552>65536 fail. No other constraint explains (C6/C9-C11/fo/litc all hold at edge).
- REJECT persists 62816..65517 (max forgeable). No resumption.
- Container ceiling (all-RAW 2token): max FORGE R=65517 (fo65535). First FORGE-FAIL R=65518 (fo65536). Grid R65535/65536 both beyond container, unforgeable in this design.
- NOT "no ceiling within u16". Ceiling well within u16: decoder 62815/62816, container 65517/65518.
- R=1000000 spot NOT attempted (moot: REJECT already found; all-RAW unforgeable at that R by fo/litc u16).

## Evidence lines (raw log LITRUN3_raw.log, 81 lines)
- R261 ds280 ret280 ACCEPT-EXACT fnv6fe18995f0e68c9d out41x16 sha-out42623894665dae2bad129fa3a6180dbf4843c18fa69ccf06c55373009f08b39a sha-bin5c49a4f85c8b923401c4ad993f74b04c017191d4f03e820788dad7f3c29747a0
- R300 ds319 ret319 ACCEPT-EXACT fnveaff22b2a64c9f46 out41x16 sha-outf31d0f13b952c05d8e2f8b5370003ac1a772e80845b74ecd390b0ff47905eade sha-binb4cd5ab2dcd5fa1057169187c91489defa233c1d40dbf9af2ba0038872b9ae42
- R511 ds530 ret530 ACCEPT-EXACT fnv40f495d2e069ed47 out41x16 sha-out641e7c0dff35f820e346d87a0994e14d95e1ea2ae58db1a27805d8a348919168 sha-binc884b71da5147cafad5e74f9fca497c364010c6fac201285273902d15ff545aa
- R512 ds531 ret531 ACCEPT-EXACT fnvc9879b5353fdc132 out41x16 sha-out7eb1d9a2de74030f594e0ca1df6c58c20c5995429205ed92b26918764d9f5fe2 sha-bind500da7e1745da21d50424522207f4528b937b0a6bf0fa3d71dad176e69414cc
- R1000 ds1019 ret1019 ACCEPT-EXACT fnv5330b3eb6bf3fa0a out41x16 sha-out83d062b75f002d8767193b03bbb7bae26e944b405e09a1e9066fa5e18b33de74 sha-bin7567398009fd6592da7e1feb2d5e6f5e981e57437802e7bc34af167ff948cc2c
- R4095 ds4114 ret4114 ACCEPT-EXACT fnv5bfc397712844347 out41x16 sha-out7394b1175977ebf7a85b5109c7d0459a7ff60c911e51a5312b91f0127ccb7ad9 sha-binbde11d8f8c4f582988e6ffa779d60fcc744a8cd6bfc01ec102c1cac27e4ca425
- R4096 ds4115 ret4115 ACCEPT-EXACT fnvd1d8ab5476bde332 out41x16 sha-out23ed4eacdba08097fdd07815272d0183818ede928a1b159f44deb2d8d5eead69 sha-bin0078aadfc461bf37cc37b9a1466b8232e44dcf08a0140226ba8833ce69678de8
- R65535 ds65554 ret— FORGE-FAIL litc65536 bo65553 fo65553 overflow u16 (no bin, no decode)
- R65536 ds65555 ret— FORGE-FAIL litc65537 bo65554 fo65554 overflow u16 (no bin, no decode)
- R10000 ds10019 ret10019 ACCEPT-EXACT fnvbf25828d36ae7ba2 sha-outc5e4c2a1fad191f3d3241ea54965a29fde84b9fbc7d17b71c70a7ae2b5be12d9 sha-bin60cd218736e4af47d9d4e4e4b146be97ff440f72be359869a13042f4249b88cc
- R20000 ds20019 ret20019 ACCEPT-EXACT fnvf262a358d976a492 sha-outa37711b9139ff6154a173687652bb46d959f77e5323b128b0d94105fa6e5faa8 sha-bin05fa333425673758e870099c826c89ef57b6360d22564bc032bf0034f26076ab
- R40000 ds40019 ret40019 ACCEPT-EXACT fnv4637d2488b1a8ef2 sha-out0b4d8730f8e6d63db9c7691acd4d2eb1e0dab2a78df3d58c5f21031484e8f70e sha-bin02f05d9a04ff310b5f7dab2f5289a650a62221fad4fd20971bf5ea4f290f613a
- R60000 ds60019 ret60019 ACCEPT-EXACT fnv2e8271e952ffbb52 sha-outc1f37249ed6416a39c7aff37d632942d848e804fe3d693246a8935d7cea4dbb3 sha-binc9390a637006732cc1aaeaf630b277cf594be9aa0aa8bf64a41cf977d317d671
- R62813 ds62832 ret62832 ACCEPT-EXACT fnv7110daa39b027d55 sha-out9b102ea75374460a4294fe6b499735c1e2fc4807be9091462f43e32c1865b3cb sha-bin887edf2523697a6e4ff0e727d9ef386a32a065a8448d06da4b85ba61c56e17cf
- R62814 ds62833 ret62833 ACCEPT-EXACT fnv22209800653a88fc sha-outed667180b732369f4e03bbfdd345d1368d51bf0a432ce4200ba72925e817cc48 sha-bin1029875608b1d3499cbeee192f9e0717b869f72518a5648b90d85fc76de17c58
- R62815 ds62834 ret62834 ACCEPT-EXACT fnv37eb05ac02765927 sha-oute134698c9a1488d4eaade53d03592d705e3f5cd215c75ab935213671987f106a sha-bine78caaab87ea9c9fed86f5f378ab29ef8146dc6fb9f9ef3d5e558ebaace3c0e3
- R62816 ds62835 ret0 REJECT fnvcbf29ce484222325(empty) out-N/A sha-bin4eda7e8fb99f2f528dbaa6652b14b017b4b8d8e35254e259701c93540d8106b9
- R62817 ds62836 ret0 REJECT fnvcbf29ce484222325(empty) out-N/A sha-bin926fca86121c466e2a7b8a1720a5662206e9942166b30da6cf7e418e24338991
- R62818 ds62837 ret0 REJECT fnvcbf29ce484222325(empty) out-N/A sha-bin7db263ee2026a8a270965c24d67bdde7d19e83aafef5db9434ae8da1533cc659
- R65000 ds65019 ret0 REJECT fnvcbf29ce484222325(empty) out-N/A sha-binc65a09fbd44f1a241c63c8f64ec0a7db3da2fd02261cd424cd57ce7d36f4239a
- R65517 ds65536 ret0 REJECT fnvcbf29ce484222325(empty) out-N/A sha-bin239868418d84e7ebb2a8bc40919b2e2187421c54e05811a23b07f6c93b5d8f09
- R65518 ds65537 ret— FORGE-FAIL litc65519 bo65536 fo65536 overflow fo+bo (litc holds) (no bin)

## Counts
- attempted 22. forged 19. decoded 19. ACCEPT-EXACT 14. REJECT 5. FORGE-FAIL 3. ret!=ds (nonzero) 0. CORRUPT 0. MISMATCH 0.
- grid 9: 7A+2F. edge mids 4A. scratch ±2: 3A+3R. far-beyond 2R+1F.
- checkpoints: 02/04/06/08/10/12/14/16/18/20 flushed.

## Unresolved
- U1 (LITR2-U1): CLOSED for all-RAW 2token (ceiling 62815/62816 scratch; container 65517/65518). OPEN for other modes: REPEAT/HUFFMAN literals keep fo small + scratch still holds R+1 decoded bytes → same scratch ceiling predicted but unprobed. Lit_run semantic ceiling beyond scratch (u32 extra) unprobed, needs multi-block or REPEAT design.
- U2: big-cap / undersize on these forgeries unprobed (exact-cap only).
- U3: second Apple build absent (host only, R3.41 unmet).
- U4: content check full-memcmp in harness (all41 over ret) + fnv + sha-out. Prefix-only concern from LITRUN2 closed: harness loops full ret.
- U5: decoder scratch formula corroborated black-box at single-step edge. Exact HUFFMAN_SCRATCH 2576 + round32 layout assumed from 02 S4.2.e; alternative layouts yielding same edge not excluded.
- U6: grid R65535/65536 unforgeable all-RAW. No decoder verdict possible in this design. Needs REPEAT-literals design to probe lit_run 65535+ (litc still u16-capped at 65535 → Rmax 65534 even then).
- U7: R1000000 not run (moot + unforgeable all-RAW).

## Files
- harness.c, harness, harness.dSYM/, forge.py, LITRUN3_raw.log (81 lines), LITRUN3.md, CHECKPOINT_*.md (02-20 even)
- bins: r261 r300 r511 r512 r1000 r4095 r4096 r10000 r20000 r40000 r60000 r62813 r62814 r62815 r62816 r62817 r62818 r65000 r65517 (.bin; .out only for ACCEPT 14)
- no r65535/r65536/r65518 bins (forge-fail, no file).
