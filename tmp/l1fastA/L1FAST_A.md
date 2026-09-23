# L1FAST-A — L1 vs L5 miss grid (12 cells)
Style: terse fragments. Black-box Apple encoder only. No disasm. No commits.
TARGET_DYLIB: /usr/lib/libcompression.dylib (host macOS 27, dlopen OK). L1=0xE01 L5=0xE05.
Harness: probe.c (dlopen+dlsym enc/dec/scratch, NULL scratch, block-walk S2.8, footer S2.5, byte-region S3.2 order 0/1/2/3 RAW/REP only, lane index S3.3 + suffix S3.11 LSB-first, token S3.9 + len-escape S3.10, fnv1a64, roundtrip). Build: TMPDIR=$PWD/cctmp xcrun clang -g -O0 -o probe probe.c -ldl.
Inputs: gen.py deterministic (seeds 5041-5164). Layout pre(P random)+test(L copy at d)+tail(zeros 1K/10K; ABx500 for d1). Guards: pre[P-d-1]!=pre[P-1], pre[P-d+L]!=tail0, d1 X=0x5A!=A. P: d1/d28=500, d1024=1500, d65536=65536. All match=1, rawsum OK, ds=65536, es L1=1372044 L5=1388428.

## VERDICT
- Miss pattern: 1/12 cells L1 misses. Only (L4,d28): L1 SKIP vs L5 TAKE. All other 11 cells level-identical on test (TAKE/TAKE x2, SKIP/SKIP x5, PARTIAL/PARTIAL x4 same split).
- Grid (L1 vs L5 on test): (4,1) PART1+3/PART1+3; (4,28) SKIP/TAKE-m4 MISS; (4,1024) SKIP/SKIP; (4,65536) SKIP/SKIP; (8,1) PART1+7/PART1+7; (8,28) TAKE-m8/TAKE-m8; (8,1024) SKIP/SKIP; (8,65536) SKIP/SKIP; (16,1) PART1+15/PART1+15; (16,28) TAKE-m16/TAKE-m16; (16,1024) SKIP/SKIP; (16,65536) PART3+13/PART3+13.
- Rule hint: L1 fast-path (rep0-2B + single hash, no lazy per S5.7) needs L>=8 for hash hit at D28 (8B word); L4 needs L5 full-find+lazy. D1 runs via R0 both, always 1B split (1+(L-1)). D28 L>=8 both full-TAKE. D1024 systematic miss both all L (unknown, not length). Far D65536 needs L>=16 both (partial 3+13); L4/L8 SKIP both. Tail shows sibling MTF rule (L1-new-D1 vs L5-R1) in 3 cells where test taken, test verdicts unaffected.
- Port-harness MUSTs: (1) assert token bytes + D values, never sizes (tail rep-vs-new shifts enc +-1 hiding test); (2) d1 always split 1+(L-1) R0 both — expect partial, not full; (3) D1024 expect SKIP both even L16 (do not assert TAKE); (4) D65536 L16 expect 3+13 N1 partial both (lit16386 m13 D65536), not full; (5) lane index loads may over-read region into footer (small bitstream 6B) — allow look-ahead within enc buffer per S3.4.a or D decodes 0.

## CELLS (evidence)
- (4,1) L1: src1504 enc536 fnv c5f85ac28945fc03 tc2 lc10 litc503 dc1 toks c1 bf dists 2. T0 c1 R0 lit500 m3; T1 bf N1 lit2 m998 D2. PARTIAL 1+3.
- (4,1) L5: identical (enc536 fnv c5f85ac28945fc03 toks c1 bf). PARTIAL 1+3. No miss.
- (4,28) L1: src1504 enc536 fnv 608c87302ef8c2a5 tc1 lc10 litc505 dc0 tok REP c7. T0 c7 R0 lit504 m999. SKIP (test as lits).
- (4,28) L5: src1504 enc539 fnv 80ae1d763b9d9815 tc2 lc10 litc501 dc1 toks e2 4f dists 28. T0 e2 N1 lit499 m4 D28; T1 4f R1 lit1 m999. TAKE full m4. MISS (+3 enc).
- (4,1024) L1/L5 identical: src2504 enc1541 fnv 854bb644cac51a27 tc1 lc10 litc1510 dc0 tok REP c7. T0 c7 R0 lit1509 m994. Both SKIP.
- (4,65536) L1/L5 identical: src75540 enc65583 fnv 2b98cb762e82d64f BLK0 RAW16385 BLK1 RAW32764 BLK2 COMP26391 tc1 dc0 T0 c7 R0 lit16393 m9998. Both SKIP (test in BLK2 lits).
- (8,1) L1/L5 identical: src1508 enc536 fnv 5f191e91ab05be21 tc2 litc503 dc1 toks c5 bf dists 2. T0 c5 R0 lit500 m7; T1 bf N1 m998 D2. PARTIAL 1+7.
- (8,28) L1: src1508 enc540 fnv bf6ae4f8643528a0 tc2 litc501 dc2 toks e6 7f dists 28 1. T0 e6 N1 lit499 m8 D28; T1 7f N1 lit1 m999 D1. TAKE full.
- (8,28) L5: src1508 enc539 fnv 4ad02df9b33003a9 tc2 dc1 toks e6 4f dists 28. T0 e6 N1 m8 D28; T1 4f R1 m999. TAKE full. Test no miss (tail new-vs-R1 only).
- (8,1024) L1/L5 identical: src2508 enc1541 fnv 96f97cba37b679f6 tc1 dc0 T0 c7 R0 lit1509 m998. Both SKIP.
- (8,65536) L1/L5 identical: src75544 enc65587 fnv 99f1583a7ebb4ed4 RAW16385 RAW32768 COMP26391 tc1 dc0 T0 R0 m9998. Both SKIP.
- (16,1) L1/L5 identical: src1516 enc537 fnv d6c3cea22a3a2425 tc2 lc11 litc503 dc1 toks c7 bf dists 2. T0 c7 R0 lit500 m15; T1 bf N1 m998 D2. PARTIAL 1+15.
- (16,28) L1: src1516 enc540 fnv 8382ae1a41cf7d87 tc2 dc2 toks ee 7f dists 28 1. T0 ee N1 lit499 m16 D28; T1 7f N1 m999 D1. TAKE full.
- (16,28) L5: src1516 enc539 fnv 884fb355b6f86f80 tc2 dc1 toks ee 4f dists 28. T0 ee N1 m16 D28; T1 4f R1 m999. TAKE full. No miss.
- (16,1024) L1/L5 identical: src2516 enc1553 fnv 814b37832df0f6b2 tc1 lc10 litc1522 dc0 tok REP c7. T0 c7 R0 lit1521 m994. Both SKIP.
- (16,65536) L1: src75552 enc65590 fnv 1996cb14e6c2c9bc RAW16385 RAW32768 COMP26399 tc2 lc10 litc16387 dc2 toks eb 7f dists 65536 1. T0 eb N1 lit16386 m13 D65536; T1 7f N1 m9999 D1. PARTIAL 3+13.
- (16,65536) L5: src75552 enc65589 fnv 96a316ac268284e0 COMP26399 tc2 dc1 toks eb 4f dists 65536. T0 eb N1 m13 D65536; T1 4f R1 m9999. PARTIAL 3+13. No miss (tail new-vs-R1 only).

## UNRESOLVED
- U1 D1024 systematic miss both levels all L (4/8/16 SKIP) while D28 found, D65536-L16 partial-found. Non-monotonic in d. Not length (L16>=9 missed), not window (65536 found). Needs seed sweep (3 seeds all miss — hash-bucket artifact?) + pos sweep (source 476 vs 472 vs 0) + P sweep (1500 vs 500 vs 65536; hash_bits 16 vs 15 vs 18).
- U2 d1 1-byte split both levels all L (1+(L-1) R0). Why first test byte as lit when rep0-2B matches at pos500 with run L? Parser skip or lazy emit-1? Needs pos-1 shift test (vary pre tail bytes, map split vs X/prev).
- U3 D65536-L16 3+13 split both (lit16386 m13, not full m16). Why 3B skipped? Hash-found position (first hit in chain, not earliest)? Needs pos sweep (move test +-16B, map split).
- U4 L5 takes L4/D28 (m4 new) contradicting S3.9.c "never selects fresh-distance match shorter than 9 / sharp step at 9". Min9 heuristic falsified for short-d? Or D28 special (3-hash short-D path)? Needs L sweep 1-12 at D28 L5 to map true min.
- U5 L1 hash threshold: L4/D28 miss but L8/D28 hit. Boundary L5/L6/L7? Single probe = 8B-word hash (needs L>=8)? Needs L5/6/7 cells at D28 L1.
- U6 Tail MTF confound: test-taken cells show L1-new-D1 vs L5-R1 tail (slot1). Expected per sibling (L1 slot0-only). Test verdicts clean (T0 identical), but size-only compare would misread +-1. Noted, no action.
- U7 Probe fix mid-grid: lane index-load bound changed (region-only -> enc-buffer look-ahead) before CKPT4 refix of 2 cells. Other 22 logs from pre-fix binary (index loads within region there, unaffected; verified: no SUF errors, DISTS present, TOKDEC-END clean). Rebuild logged in run.log.

## PROVENANCE (inputs consulted, exhaustive)
- READ: LZMESH/KICKOFF-CLEANROOM.md (offset1 limit500); docs/03-clean-room-re.md (full, windows 1/501/1001 limit500); docs/02-format-spec.md lines 1-1001 ONLY (windows offset1 limit500 + offset501 limit501); docs/10-provenance-and-licensing.md ONE WINDOW offset133 limit166 ONLY (no second); LZMESH-cleanroom/tmp/repmtfB/REPMTF_B.md (offset1 limit120; VERDICT/CELLS/MTF/MINIMAL sections for TARGET_DYLIB + harness shape + MTF rule context only). No search/grep/rg on LZMESH docs. No other LZMESH files. No repmtfB probe/gen/logs/bins (only REPMTF_B.md). Own files created in tmp/l1fastA/ only. No commits. No outside writes (TMPDIR=$PWD/cctmp).
- Black-box only: compression_encode_buffer/decode via dlopen host lib. No disasm, no nm/otool/ipsw/Ghidra/lldb, no Apple binary bytes (sizes/FNV only). Token/lane decode per docs/02 Part A S2/S3 (allowed lines 1-1001).

## FILES (all under tmp/l1fastA/)
probe.c, probe (+dSYM), gen.py, cell_L{L}_d{d}.bin (12), cell_L{L}_d{d}.0xE0{1,5}.lz + .log (24+24), run.log (ckpt every 3 cells + refix note), L1FAST_A.md (this), cctmp/.
