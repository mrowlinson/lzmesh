# CHAINLEN — match-chain length caps + slot reuse (clean-room black-box)
Style: terse fragments. Depth MAX. Wall intact.
Role: narrowed probe chainlen. Decoder black-box ONLY. No lldb/disasm. Artifacts local.

## Wall / provenance
- READ-ALLOW used: LZMESH/KICKOFF-CLEANROOM.md (1-151); docs/03-clean-room-re.md full (1-1200); docs/02-format-spec.md L1-1001; docs/10-provenance-and-licensing.md L133-298. All via read_file offset+limit.
- Sibling ONLY via CONSISTENCY heads 20-line cap/doc: consistencyA/CONSISTENCY_A.md L1-20; consistencyB/CONSISTENCY_B.md L1-20; B1a L1-20; B1b L1-20; B2a L1-20; B2b L1-20; B2c L1-20; B2d L1-20. No more.
- No search/grep/rg on LZMESH docs. No commits. No writes outside tmp/chainlen/.
- Craft derived from 02 Part-A allowed windows (S2-S5): container, footer, token grammar S3.9, escape S3.10, distance S3.11, recent S3.12, replay S4. Naive from same + observed Apple behavior. No port sources.
- Harness: chainlen_decode.c (dlopen TARGET_DYLIB default /usr/lib/libcompression.dylib, fallback libcompression.dylib/RTLD_DEFAULT). Calls compression_decode_buffer(0xE05) + scratch-size. Prints ret/fnv/allA/distinct. Build: xcrun clang -g -O0 -o chainlen_decode chainlen_decode.c -ldl
- Lib: chainlen_lib.py (craft + naive). Drivers: run_all.py (69 cases), run_fix.py, run_huge.py, wrap/final probes. Logs: raw.log, verdicts.log, run_*.stdout.log.
- Host: Darwin 27.0.0 arm64, Xcode clang 21.0.0, Python 3.14.6. dss=65536 observed (all decodes).

## Method notes (naive)
- RAW-only, empty bitstream, sb0-new (d1-8) + rep. HUFFMAN/sb>0 => UNSUPPORTED/NEED-BITSTREAM (not used in grid except S3.13 REPEAT control which naive supports).
- First-byte rule S4.1, MTF recent[4] init {1,1,1,1}, C1-C21, overlapping forward copy, C13 after literals, 32B-roundup scratch check.
- Two Apple behaviors learned + encoded: (1) match overshoot clamp-down to block_start+ds (last token) else C21; undershoot REJECT. (2) 32-bit length cap: match_len>=0x100000000 or lit_run>=0x100000000 => REJECT (LEN32). Else clamp.
- Exact-cap naive reason TRUNC-cap-filled = ACCEPT ret==cap (loop exits written==cap per S4.8.a). Big-cap naive reason END. Both ACCEPT. Compared as ACCEPT + byte-exact.

## (a) longest-match sweep — single match L, rep0 d1, lit0, ds=L+1
- Craft: lit b'41', tok 0x07 (lit0/new0/rep0/esc7), lens per L, dist0, RAW flags0, empty bitstream.
- All 8/8 ACCEPT exact, allA=1, naive AGREE-ACCEPT-EXACT, exact + bigcap(+100) same ret.
- L=64 ds65 pay37 len1 blk22 ret65 fnv0adda8df032d2fac
- L=128 ds129 pay77 len1 blk22 ret129 fnv8a20904e1787aa6c
- L=256 ds257 payf7 len1 blk22 ret257 fnvd20b68b25adc31ec
- L=512 ds513 payfff7010000 len5 blk26 ret513 fnvc72c82236ef240ec
- L=1024 ds1025 payfff7030000 len5 blk26 ret1025 fnv8cc03d4b14d25eec
- L=4096 ds4097 payfff70f0000 len5 blk26 ret4097 fnv68581b7c77c312ec
- L=16384 ds16385 payfff73f0000 len5 blk26 ret16385 fnvf33edce7b505e2ec
- L=65535 ds65536 payfff6ff0000 len5 blk26 ret65536 fnv12a4c7311a572325
- Bonus exact: L=1000000 ds1000001 payff37420f00? (mc999998) ret1000001 fnv521a6b07e9600dac AGREE. L=16777215 ds16777216 (S3.13 27B) ret16777216 fnva407ff7ab9222325 AGREE.
- Verdict: no length cap to 65535. No cap to 1M exact, 16M exact. Max exact tested 16777215 ACCEPT. Clamp tests show match_len to 4294967295 ACCEPT (clamped), 4294967296 REJECT (LEN32). So cap = 2^32-1 (u32 max), not chainlen.

## (b) chained matches — 64KB output, depth D, rep0, lit0
- Craft: lit b'41', D toks 0x07, lens 5B each (all large), dist0, ds65536. Ms split (65535//D, remainder first).
- D=2 Ms32768/32767 len10 ret65536 fnv12a4c7311a572325 AGREE
- D=3 Ms21845/21845 len15 ret65536 same-fnv AGREE
- D=4 Ms16384/16383 len20 ret65536 AGREE
- D=5 Ms13107/13107 len25 ret65536 AGREE
- D=6 Ms10923/10922 len30 ret65536 AGREE
- D=7 Ms9363/9362 len35 ret65536 AGREE
- D=8 Ms8192/8191 len40 ret65536 AGREE
- D=9 Ms7282/7281 len45 ret65536 AGREE
- D=10 Ms6554/6553 len50 ret65536 AGREE
- D=11 Ms5958/5957 len55 ret65536 AGREE
- D=12 Ms5462/5461 len60 ret65536 AGREE
- D=13 Ms5042/5041 len65 ret65536 AGREE
- D=14 Ms4682/4681 len70 ret65536 AGREE
- D=15 Ms4369/4369 len75 ret65536 AGREE
- D=16 Ms4096/4095 len80 ret65536 AGREE
- D=17 Ms3855/3855 len85 ret65536 AGREE
- D=18 Ms3641/3640 len90 ret65536 AGREE
- D=19 Ms3450/3449 len95 ret65536 AGREE
- D=20 Ms3277/3276 len100 ret65536 AGREE
- D=21 Ms3121/3120 len105 ret65536 AGREE
- D=22 Ms2979/2978 len110 ret65536 AGREE
- D=23 Ms2850/2849 len115 ret65536 AGREE
- D=24 Ms2731/2730 len120 ret65536 AGREE
- D=25 Ms2622/2621 len125 ret65536 AGREE
- D=26 Ms2521/2520 len130 ret65536 AGREE
- D=27 Ms2428/2427 len135 ret65536 AGREE
- D=28 Ms2341/2340 len140 ret65536 AGREE
- D=29 Ms2260/2259 len145 ret65536 AGREE
- D=30 Ms2185/2184 len150 ret65536 AGREE
- D=31 Ms2115/2114 len155 ret65536 AGREE
- D=32 Ms2048/2047 len160 ret65536 AGREE
- All 31/31 D2-32 ACCEPT exact, allA=1, fnv12a4c7311a572325 constant (same 64K A-run), 0 divergence vs naive.
- Slot-reuse variants (same 64K, D in {4,8,16,32}):
  - ROT cycle rep0-3 (toks 07/0f/17/1f...): D4/D8/D16/D32 all ret65536 fnv12a4c7311a572325 AGREE. MTF sel0-3 reuse OK.
  - NEW4 first4 new_dist d1-4 (tok3f, dist syms 00/01/02/03, dist_c4) + rest rep0: D4/D8/D16/D32 all ret65536 same-fnv AGREE. Insertion (sel4 shift) + reuse OK.
- Bonus depth: D64 ret65536 same-fnv AGREE. D128 ret65536 same-fnv AGREE. No cap to 128.
- Verdict: no depth cap 2..32 (and to 128). No output divergence. Slot reuse (same-slot, rotation, new-insert) all exact.

## (c) match crossing block boundary — spill K into next block
- Overshoot single-match (start at output+1, spill K past ds):
  - K1 N1024 L1024 cap1025 ret1024 naiveEND AGREE-ACCEPT (clamp)
  - K1 N1024 +raw16 cap1040+ ret1040 AGREE (clamp, next block intact)
  - K6 N1024 L1029 ret1024 AGREE; +next ret1040 AGREE
  - K16 N1024 L1039 ret1024 AGREE; +next ret1040 AGREE
  - K1 N64 L64 ret64 AGREE; +next ret80 AGREE
- Late-start (match start at ds-10=1014, last 10B, spill K):
  - K1 L0=1013 L1=11 ret1024 AGREE; +next ret1040 AGREE
  - K6 L0=1013 L1=16 ret1024 AGREE; +next ret1040 AGREE
  - K16 L0=1013 L1=26 ret1024 AGREE; +next ret1040 AGREE
- Controls: exact-single N1024 ret1024 fnv14dbf96ffd1af725 AGREE. exact+raw16 ret1040 fnv5983c18bc9027325 AGREE. Undershoot produce1000 ds1024 ret0 naiveC17-under AGREE-REJECT.
- E-thresh ds17 (overshoot 0..999984): L16/17/18/32/64/256/1024/10000/100000/1000000 all ret17 AGREE (clamp). Huge to 4G-1 ret17 (see e).
- Verdict: spill ACCEPT with clamp-down to block end. Next block unaffected. Undershoot REJECT. No subblock boundary effect (byte_region/bitstream empty; lane N/A). Start-within-last-16B + spill ACCEPT.

## (d) cross-block distance — distance into previous block
- D1 raw1024x42 + comp rep0-d1-L64 ds64 cap1088 ret1088 tailB=True AGREE-ACCEPT. First byte from prev block tail.
- D2 variants (pat1024 00..ff + new-d8):
  - Orig L8 ds8 fo11 => C6 fail (11<8 false) ret0 naiveC6 AGREE-REJECT (invalid craft, too small for COMP; use raw for tiny).
  - Fixed L16 ds16 s5=14 pay empty ret1040 first8ok=True AGREE. L12 ds12 s5=10 ret1036 first8ok=True AGREE. L64 ds64 s5=31 pay1f ret1088 first8ok=True AGREE. Non-overlap L8 portion exact (last8 pat f8..ff).
- D3 pat1024 + new-d8-L64 ds64 ret1088 fnvdeb45108e4be54e5 nfnv same AGREE. Overlap periodic correct.
- D4 comp1024x43 + rep0-d1-L64 ret1088 tailC=True AGREE. Prev-comp cross-block OK.
- D5 C13: tiny-raw4 + new-d8-L16 ds16 (written4 d8>4) ret0 naiveC13 AGREE-REJECT. Control raw16+d8 ret32 AGREE-ACCEPT.
- Verdict: cross-block ACCEPT (rep + new, raw-prev + comp-prev). C13 enforced (d>written REJECT).

## (e) zero-length + 32-bit edge
- Grammar min: match_len=match_code+2, min2 (code0). Zero not encodable as short.
- E0b min2 terminator ds64 (tok0 L61 + tok1 min2 0x00, no pay) ret64 fnv7f4bd47636bd03e5 AGREE-ACCEPT. Proves min2 legal.
- E0 orig ds3 tok00 (fo11<3 C6) ret0 naiveC6 AGREE-REJECT (invalid tiny COMP, not grammar). E0c ds12 lit9+min2 fo21<12 C6 ret0 AGREE-REJECT (same).
- E1 overflow-zero attempt ds1 fo16 (extra0xFFFFFFF7, mlen2^32) ret0 naiveC6 AGREE-REJECT (C6 first).
- E2 mlen2^32 ds17 cap17 ret0 naiveLEN32 AGREE-REJECT. cap4096 ret0 AGREE-REJECT.
- Wrap edge ds17: L4294967294 payfff5ffffff ret17 ACCEPT. L4294967295 payfff6ffffff ret17 ACCEPT. L4294967296 payfff7ffffff ret0 REJECT. L4294967297 payfff8ffffff ret0 REJECT. L4294967312 (u32 wrap to mlen16) payff07000000 ret17 ACCEPT (decoded as 16). L8589934592 (wrap to 2^32) ret0 REJECT.
- Huge sweep ds17 clamp ACCEPT to 4G-1: 1M/10M/100M/500M/1G/2G-1/2G/3G/4G/4294967289 all ret17 (exact+bigcap4096 same for 1M/10M). Threshold exactly 2^32: max ACCEPT mlen 4294967295 (0xFFFFFFFF), min REJECT 4294967296 (0x100000000).
- E3 tok0 ds11 ret0 naiveC8 AGREE-REJECT (boundary: no tokens).
- E4 S3.13 27B 16M ret16777216 fnva407ff7ab9222325 allA1 AGREE-ACCEPT.
- Verdict: zero-length not encodable; nearest (mlen0 mod 2^32 = 2^32) REJECT code 0. Min2 ACCEPT. Cap = u32 (2^32-1 ACCEPT, 2^32 REJECT).

## Evidence lines (all values; logs hold full)
- See verdicts.log 69 lines (A8 B39 C11 D5 E6) + run_fix.stdout.log 32 lines + run_huge 13 + run_wrap 6 + run_final_checks 7. Raw decoder prints in raw.log (584 lines) + raw_fix.log (174).
- FNVs: 64B-run 0adda8df032d2fac; 128 8a20904e1787aa6c; 256 d20b68b25adc31ec; 512 c72c82236ef240ec; 1K 8cc03d4b14d25eec; 4K 68581b7c77c312ec; 16K f33edce7b505e2ec; 64K-A 12a4c7311a572325 (all B + A65535); 1M-A 521a6b07e9600dac; 16M-A a407ff7ab9222325; 1K-A 14dbf96ffd1af725; 1K-A+16B 5983c18bc9027325; pat+d8-64 deb45108e4be54e5; min2-term-64 7f4bd47636bd03e5.
- Counts: 69/69 AGREE (no DIVERGE after clamp+LEN32). A8/8 ACCEPT. B31/31 +8 variants +2 bonus all ACCEPT. C overshoot 14/14 ACCEPT-clamp (incl late-start), undershoot 1/1 REJECT. D valid 6/6 ACCEPT (D1/D2fix3/D3/D4/D5b), invalid C6 2/2 REJECT, C13 1/1 REJECT. E min2 1/1 ACCEPT, zero/overflow 4/4 REJECT (E1/E2/E2b + wrap2^32), wrap-max 2/2 ACCEPT, tok0 1/1 REJECT, S3.13 1/1 ACCEPT.

## Unresolved / not tested
- Far cross-block (d>8, e.g., d1024 to block start) needs suffix-bits bitstream writer (lane payload+index). Near cross-block (d1-8) ACCEPT proven; far predicted ACCEPT per S4.2.a + G1.CROSS-BLOCK but not crafted here (requires ib1 suffix-only lanes; sibling notes RAW-dist suffix-only ib1 exists).
- HUFFMAN-mode chains (HUFFMAN lit/tok/len/dist + multi-lane). All tests RAW/REPEAT empty-bitstream. Huffman chain depth/batch interaction (40/16) untouched.
- Literal_run overflow >=2^32 (LEN32-lit in naive) not Apple-tested (only match_len). Predicted REJECT same as match, unproven.
- Match copy with d>written mid-chain after literals (C13 timing) only tested at block start (D5). Mid-block C13 after large lit_run untested.
- Subblock = lane payload? If subblock means bit-lane boundary, N/A (empty bitstream). If means encoder budget subblock (16K/32K/62K), not probed (encoder-only).
- Two-build validation (03 R3.41): host only (27.0 arm64e via /usr/lib). Sim 27.0 arm64 + ramdisk arm64e not run.
- Slot reuse beyond 4 recent + 8 sb0-new (e.g., rep3 heavy, dist churn >tok_count, scratch pressure near 64K) not stressed. Scratch-near-limit chains (tok11373+ per BUDGET) untested.
- Zero-length via lit_run=0 + match_len=0 in one token with corrupted length_bytes (truncated u32) covered as C16 (sibling LENBOUND), not re-run here.

## Repro
- cd LZMESH-cleanroom/tmp/chainlen; xcrun clang -g -O0 -o chainlen_decode chainlen_decode.c -ldl; python3 run_all.py; python3 run_fix.py; python3 run_huge.py; python3 run_all.py (after lib clamp+LEN32) — all logs local.
- No forbidden contact. STOP conditions never hit. No writes outside tmp/chainlen/. No commits.

## Files
- chainlen_decode.c, chainlen_decode, chainlen_lib.py, run_all.py, run_fix.py, run_huge.py, CHAINLEN.md, verdicts.log, raw.log, raw_fix.log, run_*.stdout.log, _t.bin/_o.bin (last probe).
