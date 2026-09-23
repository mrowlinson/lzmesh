# L1FAST-B — WHY (4,28)? miss-rule forensics (59 cells, 118 encodes)
Style: terse fragments. Black-box Apple encoder only. No disasm. No commits.
TARGET_DYLIB: /usr/lib/libcompression.dylib (host macOS 27, dlopen OK). L1=0xE01 L5=0xE05. DS=65536 ES-L1=1372044 ES-L5=1388428 (every log).
Harness: probe.c fresh (dlopen+dlsym enc/dec/scratch, NULL scratch, block-walk S2.8, footer S2.5, byte-region S3.2 RAW/REP + full HUFFMAN S3.7/S3.8 via i%8 lanes, lane index S3.3/S3.4 + suffix S3.11 LSB-first, token S3.9 + len-escape S3.10, per-token MOK memcmp vs src, fnv1a64, roundtrip). Build: TMPDIR=$PWD/cctmp xcrun clang -g -O0 -o probe probe.c -ldl.
Inputs: gen.py/gen2.py deterministic (seeds 61xx-69xx). Layout pre(P random)+test(L copy at d)+tail(1000 zeros). Guards: occ assert (V exactly at sources+test), pre[P-d+L]!=0, pre[P-d-1]!=pre[P-1]. All single-COMP-block (BLK0), all TOKDEC exact, all MOK=1, all roundtrip=1, zero decode errors.

## VERDICT
- L1 miss RULE = LENGTH rule (crisp, decisive): L1 fast path (single hash probe, no lazy) blind to matches with L<=6 at ANY d/position/crowding; takes iff L>=7 (adjacent L6-miss/L7-hit same d28/P500, seeds 6206/6207). NOT d-range (miss d8..d512), NOT hash-bucket (19 seeds miss L4), NOT chain-depth (miss N=0..8 crowd). WHY (4,28): 4 < L1 7B hash granularity; L5 short-hash+lazy sees it.
- L5 short-take rule (empirical, mechanism unresolved): L4 takes at d8..d512 (13/13 near-d takes incl D512-new), skips d1024 (A). Position: coarse take-early/skip-late (P<=510: 17/17 take; P>=515: 4/21 take) BUT non-monotonic: P510Y/P515N/P520N/P530Y(3/3 seeds)/P540N — no monotonic boundary exists. Decoy/prior-hash-match overrides skip->take (E1 vs x5 same-seed 6811 decisive).
- L1-path port MUST: YES, MUST port L1-path reproduce misses for byte-identity (L1 vs L5 bytes differ: enc +0..+3, token streams differ; L5-only port fails byte-identity at L1).
- Port-harness MUSTs: (1) L1 hash probe min-length 7 (L<=6 invisible; L3 both-skip oracle); (2) L1 rep0-2B check real (L1 emits m2/D1: x5_P800 T0 c0, x8_s6901 T0 c0); (3) assert token bytes + D + MOK, never sizes (tail rep-vs-new shifts enc +-1); (4) L1 SKIP oracle ALL L4 d8..d512 (not just d28); (5) L5 short-take has NO simple rule — harness compares vs APPLE bytes per-cell, never vs rule; (6) lane-index u32 loads use region-offset arithmetic (double-add-payload bug bit us: false D36/D28) + enc-buffer look-ahead (S3.3.f/S3.4.a); (7) per-token MOK (memcmp vs src) mandatory — caught the D bug TOKDEC-exactness missed.
- Spec findings (for spec-queries): (i) S3.9.b/S5.3.a "exactly one m2 per block as terminator" FALSIFIED: d_N4-L5 block has natural mid-block m2 (T2 c0 R0 m2 D64) + NO artificial terminator (last T6 m999); natural m2 also x5_P800-T0, x8_s6901-T0 (both levels). (ii) S3.9.c "never fresh match <9" falsified L1 too (x3 L7) + L5 L4 x20. (iii) Crowding: L5 chains decoys D64 + rep slots; test via rep-D64 (N>=2) — parser prefers rep over new (cost). (iv) x6: L1 misses even L8 at P1000 — L1 main hash also position/content-limited (not just short-blind).

## CELLS (a) d-neighborhood L4 P500 src1504 — 7/7 MISS
- d20 s6120: L1 enc536 fnv dad6d6269d1672f5 T0 c7 R0 lit504 m999 SKIP. L5 enc539 a8faf00e1205dc00 toks e2 4f D20, T0 m4 D20 TAKE. MISS.
- d24 s6124: L1 536 c8ba55b68b4df6d5 c7 SKIP. L5 539 50f6044d4e14b71e D24 TAKE. MISS.
- d26 s6126: L1 536 df7987e80f88edfa c7 SKIP. L5 539 532ad6addf5ae76a D26 TAKE. MISS.
- d28 s6128: L1 536 eb6989eafad08552 c7 SKIP. L5 539 0ee7cc9a93dbce99 D28 TAKE. MISS (A-anchor reproduced).
- d30 s6130: L1 536 018e6b5329494610 c7 SKIP. L5 539 b94aff97ac8bb119 D30 TAKE. MISS.
- d32 s6132: L1 536 91d78a28d52c5005 c7 SKIP. L5 539 39f473151dd2aac7 D32 TAKE. MISS.
- d36 s6136: L1 536 27bab2fd33d94e21 c7 SKIP. L5 539 7e5eff9cff368f0e D36 TAKE. MISS.

## CELLS (b) L-neighborhood d28 P500 — L3 none; L5/L6 miss; L7 hit
- L3 s6203 src1503: L1 536 4f934755f5842a3c c7 SKIP. L5 IDENTICAL (536 same fnv) SKIP. NO MISS.
- L5 s6205 src1505: L1 538 5eebba8a8ca859a9 c7 lit506 SKIP. L5 539 1f18ed70864ce64d toks e3 4f D28, T0 m5 D28 TAKE. MISS.
- L6 s6206 src1506: L1 538 ae8f2b8bd99c331a c7 SKIP. L5 539 d544c32e6da43fdb toks e4 4f D28, T0 m6 D28 TAKE. MISS.
- x3 L7 s6207 src1507: L1 540 b8b0613a0ec32ba9 toks e5 7f D28 1, T0 m7 D28 TAKE. L5 539 ef35dafb3cf47c3e toks e5 4f D28, T0 m7 TAKE. NO MISS (tail new-D1 vs R1 only).

## CELLS (c) position L4/d28 — miss follows NEITHER content NOR position alone
- P64 s6301 src1068: L1 96 f1b7c52853344c41 c7 lit68 SKIP. L5 99 f42006b857b81887 e2 4f D28 m4 TAKE. MISS.
- P500 s6302 src1504: L1 536 113e2686d53cf5cc c7 SKIP. L5 539 7bd87701d26f9dd9 e2 D28 TAKE. MISS.
- P1000 s6303 src2004: L1 1038 252884536b280592 c7 SKIP. L5 IDENTICAL SKIP. NO MISS.

## CELLS (d) crowding P600 src1604 (4,28)+N decoys d64.. — L1 blind all N; L5 takes all N
- L1 ALL N1..N8: enc637 T0 c7 R0 lit605 m998 SKIP (fnv N1 212215780faaf15e, N2 caaf7ad75144150b, N3 d2d105db633edc93, N4 4746d9d95e2f698c, N5 745cb5a5f07d7e38, N6 951e61ce8d1cc6ac, N7 4620988dbd595a31, N8 c3b7b33a9d3271bf). NO threshold — L1 never sees L4.
- N1 s6401 L5: enc638 a36b0a961aaf50ad toks e2 e2 57 D36 28. T0 m4 D36@572 (source<-decoy); T1 m4 new-D28@600 TEST TAKE. MISS.
- N2 s6402 L5: enc637 7e77fb5700eb6f7b toks e2 e2 ca 57 D64 36. T0 m4 D64@536; T1 m4 D36@572; T2 ca R1 m4 D64@600 TEST TAKE-via-rep. MISS.
- N3 s6403 L5: enc635 c83cfee7f7061fa0 toks e2 c2 e2 ca 57 D64 36. T3 ca R1 m4 D64@600 TEST TAKE-via-rep. MISS.
- N4 s6404 L5: enc632 ed8c7437bfdd5b7b toks e3 c2 c0 c2 e2 ca 57 D64 36. T2 c0 R0 m2 D64 NATURAL mid-block m2; T5 ca R1 m4 D64@600 TEST TAKE-via-rep. MISS.
- N5 s6405 L5: enc630 875290c2d5e7f953 toks e2 c2 c2 c2 e2 ca 17 D64 36. T5 R1 m4 D64@600 TAKE. MISS.
- N6 s6406 L5: enc629 f3f117f88660164d toks e2 c2x4 e2 ca 57. T6 R1 D64@600 TAKE. MISS.
- N7 s6407 L5: enc623 060767a233e25474 toks e2 c2x5 e2 ca 57. T7 R1 D64@600 TAKE. MISS.
- N8 s6408 L5: enc621 6e0bbfc640532a0b toks e2 c2x6 e2 ca 57. T8 R1 D64@600 TAKE. MISS.

## CELLS (X) edges + isolation
- d-edges (all MISS): d8 s6508 L1 536 7720263d23cab27b c7 / L5 534 7c73d5b5724fd793 e2 D8. d12 s6512 L1 536 f511e1e88712732f / L5 539 0893ecea45835072 D12. d16 s6516 L1 536 951b0d1a1620feb2 / L5 539 29e354f8bdebb7f2 D16. d64 s6564 L1 536 3bbb414862b9905b / L5 539 aff0a48369dbeb69 D64. d256 s6656 L1 536 133ac2561e519eb7 / L5 539 d92bcceb1bb3dc2f D256. d512 s6513 P600: L1 637 604754028b7c78f3 c7 / L5 639 0c79cfdb3c614649 e2 D512.
- x1 P1000 s6304/5/6: ALL both-SKIP identical (1038; fnv ec8d082e744d1d11, a351274fca04635b, cfa0910538a46bfd). NO MISS x3.
- x2 fixed-V: P64 MISS (L1 96 a9b29d0c4be9c165 c7 / L5 99 2779dd0820b36143 e2 D28). P500 MISS (L1 536 fbb2855738486d6e / L5 539 89948ea450236fa2). P1000 both-SKIP identical (1038 b9fb530c87a46c83). NO MISS.
- x5 P-sweep (all NO MISS): P540 s6810 both 577 c8765325752ef9a7. P600 s6811 both 637 3a609c3269903f76. P700 s6812 both 736 34ad9c32b1cdcc6c. P800 s6813 both 836 672652390acc9472 (T0 c0 m2 D1 BOTH — prior m2 does NOT enable). P900 s6814 both 938 ccaefd8ca72f5794.
- x6 L8 P1000 s6900 src2008: L1 1042 d0cd1cb3155ce78c c7 SKIP. L5 1039 395bfe7d3a1b4041 e6 D28 m8 TAKE. MISS.
- x7 identical-local P500/P1000 (CTX-repeat confound: T0 m8 D8 both): P500 L1 532 fbef700e3383b23e e6 7f (test SKIP) / L5 534 a3d06deb5d67edb2 e6 e2 D8 28 (T1 m4 D28 TAKE). MISS. P1000 L1 1038 77ccb3cc31c18c2b c7 SKIP / L5 1034 f5c1876fab6807b7 e6 e2 (T1 m4 D28 TAKE). MISS.
- x8: P500 s6901 MISS (L1 537 be42a70b5482f463 c0 c7, T0 accid m2, test SKIP / L5 539 7d280729e5e904c0 c0 e2 D28 TAKE). s6902 MISS (L1 536 df3602f3a1aa65f6 / L5 539 473d4234a854c19d). s6903 MISS (29bd148fea39d40b / 3f829c72373e9cca). s6904 MISS (e69b8fb05053523b / a047dacfdce846ac). P600 s6911 both-skip 637 844a8f0ef98b1114. s6912 both-skip 637 3768b92cb8ab09d4. NO MISS x2.
- E decouple: E1 s6811+decoy MISS (L1 637 96d1b21ad2b45373 c7 / L5 638 8e6cc6a3e50ac462 e2 e2 57 D36 28, T1 m4 D28 TAKE — decoy flips same-seed skip->take). E2 s6401-nodecoy both-skip 637 7dbdf75ec8d512a9 NO MISS. E3_P520 s6820 both-skip 556 1e8d1f91996b38ef NO MISS. E3_P530 s6830 MISS (L1 568 b8b024e8f00c1929 / L5 569 996a570435de6dc0 e2 D28 TAKE). E4 s6513-d28 both-skip 637 af42cd889daf3d00 NO MISS (same seed takes d512, skips d28). E6 s6811-d128 both-skip 637 30684a03887730a2 NO MISS (source 472<512 insufficient). E7 s6811-d64 both-skip 637 c09de0780f606dff NO MISS.
- E9 bisect: P510 s6840 MISS (L1 547 ce3a1ef3f3c29179 / L5 549 76bda43a117c66ba e2 D28 TAKE). P515 s6841 both-skip 553 4f21475946840187 NO MISS. P530b s6842 MISS (L1 568 b2c200cc0327f2ca / L5 569 8e718c9e2b0f50f6 TAKE). P530c s6843 MISS (L1 568 cd6ad3b3bcfdc9b9 / L5 569 d0f58991036cea23 TAKE).

## UNRESOLVED
- U1 L5 short-take mechanism: repeatable per (P,seed), coarse position correlation, non-monotonic zone (510Y/515N/520N/530Y/540N), decoy override. Consistent with small direct-mapped short-hash (position-slot artifacts) + content buckets + parser-state enabling; NOT proven. Needs: seed-sweeps per P (p(take|P)), P-mod-stride analysis, head-content isolation (X7-style without CTX repeat).
- U2 L1 hash word vs minlen: L7-hit/L6-miss fits 7B-word hash OR <=6B-word + minlen-7 filter. Black-box indistinguishable here. Needs: L7 with controlled 8th-byte (done implicitly — guard forces 8th-byte differ, so 8B-word ruled OUT; 7B-word vs minlen-filter open).
- U3 x6: L1 misses L8 at P1000 while A-(8,28)-P500 hits. L1 main-hash position/content limits unmapped. Needs: L8 P-sweep.
- U4 d512-vs-d28 same-seed flip (E4 vs x4_d512): short-hash d-preference vs bucket luck. Needs: d-sweep same-seed.
- U5 P530-window: takes 3/3; width/bounds of (528,540)-ish take-window unknown. Needs: P525/P535/P532 + fresh seeds.
- U6 L5 L4-d1024 skip (A) vs d512 take: upper d-bound in (512,1024). Needs: d640/d768/d896 bisect.
- U7 Modulus-fishing warning: post-hoc mod-disjointness at n<=12 is ~50% likely noise (computed C(56,4)/C(64,4)=0.578 for mod64). Do NOT cite mod patterns as rules without fresh-seed confirmation.

## PROVENANCE (inputs consulted, exhaustive)
- READ: LZMESH/KICKOFF-CLEANROOM.md (offset1 limit500); docs/03-clean-room-re.md full (windows 1/801 limit800); docs/02-format-spec.md lines 1-1001 ONLY (windows offset1 limit500 + offset501 limit501); docs/10-provenance-and-licensing.md ONE WINDOW offset133 limit166 ONLY (no second); LZMESH-cleanroom/tmp/l1fastA/L1FAST_A.md (offset1 limit500; grid + (4,28) miss cell + harness-shape context only). No search/grep/rg on LZMESH docs. No other LZMESH files. No l1fastA probe/gen/logs/bins (only L1FAST_A.md). Own files created in tmp/l1fastB/ only. No commits. No outside writes (TMPDIR=$PWD/cctmp; build + __pycache__ inside l1fastB).
- Black-box only: compression_encode_buffer/decode via dlopen host lib. No disasm, no nm/otool/ipsw/Ghidra/lldb, no Apple binary bytes (sizes/FNV only). Token/lane decode per docs/02 Part A S2/S3 (allowed lines 1-1001).

## FILES (all under tmp/l1fastB/)
probe.c, probe (+dSYM), gen.py, gen2.py, run.log, L1FAST_B.md (this), cctmp/, __pycache__/, 59x .bin + 59x2 .lz + 59x2 .log (cells a_* b_* c_* d_* e* x*).
