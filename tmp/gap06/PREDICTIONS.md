# GAP-06 predictions deck — committed BEFORE probes run
Style: terse fragments. 82 cells R1→R5. Each: forge spec + ACCEPT/REJECT/bytes pred.
Basis: 02 S1-S4 (Part A lines 1-1001) + KICKOFF + 03 method. No other inputs.
Harness: tmp/gap06/forge_decode.py (ctypes dlopen libcompression, forge builders).
Decode: compression_decode_buffer via dlopen. Encode (R4 survey): compression_encode_buffer via dlopen.
Caps: dst cap varied per cell. Ret = decode return. Bytes = dst prefix.
Reject attribution (Cxx) = construction intent; return-code census expects 0-only on reject.
lldb: TEXT-only, no disasm in repo. Breakpoints on codec entry + memcpy/memmove for R5.
Checkpoint: this file frozen pre-probe. Measurements in GAP06.md + logs/.

## Forge primitives (all RAW/REPEAT unless noted; bitstream empty bo==fo)
- V0 baseline (R1-01): lit RAW1 [41], tok RAW1 [07], len RAW1 [05], dist RAW0.
  fo=12, ds=15, out='A'*15. flags=0x0000. block len 22 + FF = 23 src.
  Replay: first 'A', tok07 lit0 rep0 esc len 7+5=12 code → len14 dist1. Total 15.
- Token byte recap: [7:6]lit_short (3 esc), [5]new_dist, new0:[4:3]rep [2:0]len_short (7 esc),
  new1:[4:0]len_short (31 esc). match_len=code+2. len esc: extra byte, FF→+u32le.
- Dist sym recap: [7:3]sb [2:0]low3. D=(8<<sb)+low3+8*suffix-7. sb0: D=1+low3 (1..8, no suffix bits).
- C6: fo<ds. C7: fo+10<remaining. C13: D==0 or D>written_so_far. C14: new_dist but dist exhausted.
  C15: lit copy exceeds lit_cnt. C16: len cursor past end / u32 short. C17-21: end-of-block exactness.
  S4.1.b: first block compressed with lit_cnt==0 → reject. Scratch: round32 buffers +2576 ≤65536.

## R1 multi-token / ordering / exhaustion / w-accum / L2/L3 / ghost / clamp / L0 (30)
| cell | forge (mutations from V0 unless noted) | pred ret | pred bytes | intent |
|---|---|---|---|---|
| R1-01 | V0 exact. cap≥15 | 15 | 'A'*15 | control ACCEPT |
| R1-02 | V0 tok=[00] (len2, no esc), len_cnt=0, ds=15, fo=11 | 0 | — | C17 (out would be 3≠15) |
| R1-03 | tok=[00], len0, ds=3, fo=11 | 0 | — | C6 (11<3 F) |
| R1-04 | L2-C6-ok: lit1, tok10×[00], len0, dist0, ds=21, fo=20 | 21 | 'A'*21 | L2 C6 holds 20<21 |
| R1-05 | L2-bound: lit1, tok9×[00], ds=19, fo=19 | 0 | — | C6 strict 19<19 F |
| R1-06 | L3-C6-ok: lit1, tok5×[01] (len3), ds=16, fo=15 | 16 | 'A'*16 | L3 15<16 |
| R1-07 | L3-bound: lit1, tok4×[01], ds=13, fo=14 | 0 | — | C6 14<13 F |
| R1-08 | C13-first: tok=[20] (lit0 new1 len0), dist RAW1 [01] D2, lit1, ds=20, fo=12 | 0 | — | C13 D2>1 at tok1 |
| R1-09 | w-accum legal: lit1, tok=[07,20], len1 [05], dist1 [07] D8, ds=17, fo=14 | 17 | 'A'*17 | tok1→15, tok2 D8≤15 |
| R1-10 | w-accum C13: lit1, tok=[00,20], len0, dist1 [07] D8, ds=20, fo=13 | 0 | — | tok2 D8>3 C13 |
| R1-11 | C15: lit1, tok=[80] (run2 len2), ds=20, fo=11 | 0 | — | C15 1+2>1 |
| R1-12 | C15-exact: lit3 [41 42 43], tok=[87] (run2, len-esc), len1 [05] →len14, ds=17, fo=14 | 17 | 41 42 43 + 'A'*14? (match dist1 replicates tail) | C15 exact 1+2=3 |
| R1-13 | C16-missing: lit1, tok=[C0] (lit-esc len0), len0, ds=20, fo=11 | 0 | — | C16 no len byte |
| R1-14 | C16-u32short: lit1, tok=[C0], len1 [FF], ds=20, fo=12 | 0 | — | C16 FF needs +4 |
| R1-15 | C16-second: lit6, tok=[C7] (both esc), len1 [02], ds=30, fo=17 | 0 | — | C16 second esc missing |
| R1-16 | C13+C15: lit1, tok=[A0] (run2 new1 len0), dist1 [07] D8, ds=20, fo=12 | 0 | — | both; guess C15-first; PC TBD |
| R1-17 | C13+C16: lit1, tok=[E0] (lit-esc new1 len0), len0, dist1 [07], ds=20, fo=12 | 0 | — | both; guess C16-first |
| R1-18 | C15+C16: lit1, tok=[C7], len1 [0A], ds=20, fo=12 | 0 | — | run13 overrun + 2nd esc missing; guess C15-first |
| R1-19 | C14: lit1, tok=[20], dist0, ds=20, fo=11 | 0 | — | C14 new_dist no dist |
| R1-20 | C14-2nd: lit1, tok=[20,20], dist1 [00] D1, ds=30, fo=13 | 0 | — | C14 at tok2 |
| R1-21 | 3-tok legal: lit1, tok=[07,00,20], len1 [05], dist1 [07] D8, ds=19, fo=15 | 19 | 'A'*19 | w:1→15→17; tok3 D8≤17 |
| R1-22 | clamp: V0 cap=10 | 10 | 'A'*10 | S4.4.b prefix, no error |
| R1-23 | exact: V0 cap=15 | 15 | 'A'*15 | exact cap |
| R1-24 | overcap: V0 cap=16 | 15 | 'A'*15 | returns written |
| R1-25 | L0/S4.1.b: lit0, tok1 [00], ds=20, fo=10 | 0 | — | first-block lit0 reject |
| R1-26 | ghost D8-first-L12: lit1, tok=[2A] (lit0 new1 len10→L12), dist1 [07] D8, ds=20, fo=12 | 0 | — | C13 D8>1; no ghost read |
| R1-27 | term-clamp: R1-21 block cap=18 | 18 | 'A'*18 | mid-terminal-match clamp |
| R1-28 | C18-leftover: lit5, tok=[87] (run2 len-esc), len1 [05], ds=17, fo=16 | 0 | — | lit consume 3≠5 |
| R1-29 | C19-leftover: lit1, tok=[3F] (new1 len31-esc), len1 [05]→L38, dist2 [00,00], ds=39, fo=14 | 0 | — | dist 1≠2 |
| R1-30 | C20-leftover: V0 + len_cnt=2 [05,00], ds=15, fo=13 | 0 | — | len cursor 1≠2 |

## R2 ceilings / multiblock / bigcap / ret0 (18)
REPEAT-lit large-R template: lit REP R×41, tok1 [C0] (lit-esc len2), len 1-or-5 (extra=R-4),
out=R+2, ds=R+2, fo=11+len_cnt (12 or 16). Scratch≈round32(R)+lenbuf+tokbuf+2576.
| cell | forge | pred ret | pred bytes | intent |
|---|---|---|---|---|
| R2-01 | R=100 REP. extra=96 (1B). ds=102 fo=12 | 102 | 'A'*102 | small control |
| R2-02 | R=1000 REP. extra=996→FF+u32 (5B). ds=1002 fo=16 | 1002 | 'A'*1002 | 5B esc path |
| R2-03 | R=62816 REP. extra=62812 5B. ds=62818 fo=16 | 62818 | 'A'*62818 | ceiling-shape ACCEPT (65456≤64K) |
| R2-04 | R=62817 REP. ds=62819 | 62819 | 'A'*62819 | round 62848 ACCEPT |
| R2-05 | R=62880 REP. ds=62882 | 62882 | 'A'*62882 | max ACCEPT (round 62880) |
| R2-06 | R=62881 REP. ds=62883 | 0 | — | scratch 62912>62896 REJECT |
| R2-07 | R=65534 REP. ds=65536 | 0 | — | scratch REJECT |
| R2-08 | R=65535 REP (u16max). ds=65537 | 0 | — | scratch REJECT |
| R2-09 | RAW R=1000 (region 1000B), tok run999+len2, ds=1002, fo≈1015 | 0 | — | C6 1015<1002 F (RAW C6 wall) |
| R2-10 | RAW R=100 boosted: lit100, tok [C7] both-esc, len2 [60,32] (run99? 3+96=99; len 7+50=57→L59), out=1+99+59=159, ds=159, fo=112 | 159 | 100 lit + 59 match | RAW C6-ok via long match |
| R2-11 | multiblock: blk1 R=40000 (run39999) ds=40002 + blk2 R=40000 (run40000, no first-byte) ds=40002 + FF. total 80004 | 80004 | 'A'*80004 | R65535+ multiblock |
| R2-12 | R2-03 block cap=100000 | 62818 | 'A'*62818 | bigcap returns ds |
| R2-13 | V0 cap=1MB | 15 | 'A'*15 | bigcap tiny |
| R2-14 | R2-07 decode | 0 | — | ret0 census (scratch) |
| R2-15 | R1-08 decode | 0 | — | ret0 census (C13) |
| R2-16 | src=[02] (bad tag) | 0 | — | ret0 census (tag) |
| R2-17 | HUFFMAN-lit empty: lit mode2 cnt1, bo==fo | 0 | — | S3.2.c empty+HUFFMAN |
| R2-18 | HUFFMAN-lit garbage: lit mode2 cnt1, bitstream 16×00 (last 00→ib0) | 0 | — | S3.3.a ib0 reject |

## R3 entry-gate / raw-advance / boundary / cap-prefix (16)
| cell | forge | pred ret | pred bytes | intent |
|---|---|---|---|---|
| R3-01 | V0 + FF (control) | 15 | 'A'*15 | C7 22<23 pass |
| R3-02 | V0 no FF (src 22B) | 0 | — | C7 22<22 F |
| R3-03 | V0 fo patched 12→13 (footer shift) + FF | 0 | — | footer-corrupt (counts) |
| R3-04 | V0 fo patched →0xFFFF | 0 | — | C7 huge-fo reject |
| R3-05 | raw ds=5 [41 42 43 44 45] + FF | 5 | 41..45 | raw control |
| R3-06 | raw ds=0 + FF | 0 | — | raw ds0 reject |
| R3-07 | raw ds=10 + 5B + FF (trunc) | 0 | — | trunc reject |
| R3-08 | raw ds=100 + 100B + FF (106 src) | 100 | 100B | boundary-exact |
| R3-09 | raw ds=100 + 99B + FF-as-data (105 src, no term) | 0 | — | off-by-one, no END |
| R3-10 | HUFFMAN ib23 tiny: lit mode2 cnt1, region22 (pay1+idx21), ib=23 (last byte B8+?) garbage header | 0 | — | Kraft fail (overread attempt inconclusive) |
| R3-11 | raw10 + tag02, cap=5 | 5 | 'A'*5 | cap stops before bad tag |
| R3-12 | raw10 + tag02, cap=20 | 0 | — | bad tag reached |
| R3-13 | V0 cap=5 | 5 | 'A'*5 | cap-lt-prefix clamp |
| R3-14 | V0 bo patched 12→8 | 0 | — | C4 bo<9 |
| R3-15 | V0 bo 12→13 (bo>fo) | 0 | — | C5 bo>fo |
| R3-16 | V0 ds patched →0 | 0 | — | C2 ds0 |

## R4 encoder-behavior / dist-HUFF / OVER-clamp (10)
R4-01..03,07..10 use Apple encode (survey, not forge). Preds = expectations, verify vs meas.
| cell | probe | pred ret/bytes | intent |
|---|---|---|---|
| R4-01 | enc 1MB text (E05), walk blocks, decode roundtrip | enc>0, dec==1MB exact | mixed? record raw/cnt |
| R4-02 | enc random 10KB (E05), walk | single raw + FF (size+6) | incompressible fallback |
| R4-03 | enc 'A'×10000 (E05), walk + footer modes | REPEAT-only block(s) like S3.13; roundtrip exact | encoder-direction run |
| R4-04 | forge: dist mode2 cnt1 isolated, others RAW, bitstream minimal-hand-header | 0 | hand-HUFFMAN likely invalid; attempt + record |
| R4-05 | V0 cap=7 | 7 / 'A'*7 | OVER-clamp mid-match |
| R4-06 | R2-03 cap=60000 | 60000 / 'A'*60000 | OVER-clamp large |
| R4-07 | enc 'AB'×5000 (E05), walk + roundtrip | compressed; exact | periodic survey |
| R4-08 | enc empty (E05) | 1 byte FF | S2.7 empty |
| R4-09 | enc 'A' (E05) | 7 bytes 00 01 00 00 00 41 FF | S2.7 1-byte |
| R4-10 | enc repeated-1KB×10 (E05), walk dist modes | roundtrip exact; record dist mode | dist-rich survey |

## R5 ABI-overlap / memcpy / in-place (8)
Raw5 = R3-05 src (11B: 00 05 00 00 00 41 42 43 44 45 FF). V0src = R1-01 src (23B).
| cell | probe | pred ret | pred bytes | intent |
|---|---|---|---|---|
| R5-01 | raw5 dst==src (same buf, cap11) | 5 | 41..45 at dst[0..4] | no data overlap; safe |
| R5-02 | raw5 dst=src+2 (overlap 2B, dst<src-data) | 5 | 41..45 | forward overlap; guess memmove-safe |
| R5-03 | raw5 dst=src+6 (overlap 4B, dst>src-data) | 5 | 41..45? or corrupt | backward overlap; record actual |
| R5-04 | V0 dst==src in-place cap23 | 15? or 0 | 'A'*15? | scratch-decoupled? record |
| R5-05 | lldb bkpt memcpy+memmove during raw5 decode | memcpy hits | — | bl-target = memcpy |
| R5-06 | lldb call census during V0 decode | ≥0 calls | — | CLIT log; UNRESOLVED if no lldb |
| R5-07 | raw5 separate bufs (control) | 5 | 41..45 | far-overlap control |
| R5-08 | random 100B as LZMESH, cap1KB | 0 | — | garbage reject |

## Census preds
- All REJECT cells return exactly 0 (no nonzero errcodes; API returns size_t only).
- All clamp cells return exactly cap with correct prefix bytes.
- No crashes, no nonzero garbage returns.
