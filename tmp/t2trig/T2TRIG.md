# T2TRIG — T2-entry trigger probe. evidence + verdict.
wall: clean-room. read: KICKOFF, 03-full, 02/1-1001, 10/133-298(one window). no search on LZMESH docs. tools: own dlopen harness (/usr/lib/libcompression.dylib via dyld cache) + otool TEXT-only attempt. no commits.
harness: t2probe.c v1 (main 53) + v2 (+dump/XMOK content check, follow-ups). build: xcrun clang -g -O0 -o t2probe t2probe.c -ldl.
binary: /usr/lib/libcompression.dylib absent on disk (otool: No such file), dlopen by that path succeeds via dyld cache. scratch positive control every cell: dec=65536 enc=1388428 (match 03 appx).
cells: 132 logs (53 main + 79 follow-up). audit: 126 accepted mok=1 walk=OK; 6 rejected (L2,3,4,6,7,8) enc=0 as pred. fail=0.
preds: PREDICTIONS.md (sha 5facc60c..) before main; FOLLOWUP.md (7d995a..) before F/G; FOLLOWUP2.md (8c5a47..) before H/I; FOLLOWUP3.md (e15ffe..) before J/K; FOLLOWUP4.md (0ade6f..) before M; FOLLOWUP5.md (fb8d7e..) before N. shas in *.sha256.

## verdict (terse)
- H0 DEAD: b1 stop 49161 false for BASE L5. 49161 mid-b2 (b2 partial 17672). fine 49155-49170 all 3 blocks, enc +0-1/step, no jump.
- T2 = second split (b1->b2), fired by B1 budget exhaustion (spend>=0x8000=32768). B1 numerator exact 32768.
- first-T2 n (BASE L5) = 31498, step1-verified (31497->2 blocks, 31498->3). NOT cum+1 (31490): trailing 1-8 absorbed, trailing>=9 splits (H9 parser-lookahead rule, confirmed at T2 and T3).
- first-T3 n = 79893 (same 9-rule). B-chain BASE L5: b0=9455 (spend 16390, +6 over 0x4000), b1=22034 (spend 32768 exact), b2=48395 (spend 62451, +3 over 0xF3F0). abs ends 9455/31489/79884.
- trailing 9-61 -> raw blocks; 70+ -> compressed (threshold in (61,70], C6 fo<raw test). enc non-monotonic at split (K03 36806 -> K04 36801, -5).
- content dependence STRONG (b0: 9455 alph8, 24426 alph2, 16752 alph4, 9896 alph16, 16005 alph64; alph256 whole-raw n+6; run/period single-block).
- level parity NONE (b0+b1: L0 49153, L1 48012, L5 31489, L9 33695). ratio order L0<L1<L9<L5 (KICKOFF monotonicity VIOLATED on PRNG). XDEC content XMOK=1 all accepted (one decoder).
- prefix-causality byte-proven: leading 14807B identical D01 vs D03/D04 (perturb after). refinement: last-vs-middle same-span different bytes (end-lookahead, F06 vs A02 B1).
- cap triggers (tok/len 0x4000) NEVER observed (max tok 10476). T2 is budget, not cap.

## evidence A: boundary (pred vs meas)
- A01 30000 BASE L5: pred nb=2. meas nb=2 enc=14130 dec=30000 mok=1. B0 raw9455 B1 raw20545(partial). PASS.
- A02 35000: pred H0:2 / H_S5:3. meas nb=3 enc=16497. B0 9455 B1 22034(full) B2 3511. H0 FALSIFIED (F1). H_S5 lives.
- A03 40000: meas nb=3 enc=18774. B2 8511. (H0 said 2.) FAIL-H0.
- A04 45000: nb=3 enc=21050 B2 13511. FAIL-H0.
- A05 48000: nb=3 enc=22407 B2 16511. FAIL-H0.
- A06 49161: pred H0 nb=2 b1end=49161. meas nb=3 enc=22934. B0 9455 B1 22034 B2 17672. FAIL-H0.
- A07 52000: nb=3 enc=24217 B2 20511. A08 62000: nb=3 enc=28742 B2 30511. A09 75000: nb=3 enc=34605 B2 43511. A10 85000: pred H0:3/H_S5:4. meas nb=4 enc=39161. B2 48395(full) B3 5116. H_S5 PASS.
- A11-A16 49155-49160: all nb=3 enc 22932-22934. pred H0 nb=2. FAIL-H0.
- A17 49161 (A06 rerun): enc=22934 nb=3. diff vs A06: CELL line only. determinism PASS (F2 not fired).
- A18-A26 49162-49170: all nb=3 enc 22934-22936 (+0-1/step). pred H0: 3 with jump>=30 at A18. transition absent (F3). enc deltas 0-1. FAIL-H0.
- B0 stable 9455 all A (B0 foot: bo9 fo4503 flags0x0492 modes2222 tok2701 len31 lit378 dist2656). B1 stable 22034 (bo9 fo10284 flags0x0412 modes2202 tok5492 len0 lit206 dist5414) all n>=35000.
- spend math: B0 num=31+378+2701+5*2656=16390 (+6 over 16384). B1 num=0+206+5492+5*5414=32768 EXACT. B2full num=0+390+10476+5*10317=62451 (+3 over 62448). budgets S5.4.a confirmed behaviorally.

## evidence F/G/J/K: exact T2/T3 (post-hoc preds, pre-reg per phase)
- F01-F06 31484-31489: nb=2. F06 (cum exact): B1 22034 last-block footer (tok5491 len1 lit214 dist5412 modes2212 fo10293).
- F07-F11 31490-31494: nb=2 (ABSORBED, pred 3). F07 B1 22035, F11 B1 22039. cum+1 does NOT split.
- G01-G06 79879-79884: nb=3. G06 B2 48395 last-footer (tok10475 len1). G07-G11 79885-79889: nb=3 absorbed.
- H01 31550 (trail61): nb=3. B2 tag00 raw61 (RAW trailing). H02-H05 all nb=3. I01 79950 (trail66): nb=4 B3 tag00 raw66. I02-I04 all nb=4.
- J01-J03 31495-31497 (trail6-8): nb=2 enc 14819/14819/14821. J04 31498 (trail9): nb=3 enc=14822 B2 tag00 raw9. FIRST-3 = 31498 EXACT (H9 PASS). J05-J16 31499-31510: nb=3 enc +1/byte (raw trailing).
- K01-K03 79890-79892 (trail6-8): nb=3 enc 36806/36806/36806. K04 79893 (trail9): nb=4 enc=36801 B3 tag00 raw9. FIRST-4 = 79893 EXACT (H9 PASS). K04 enc -5 vs K03 (non-monotonic). K05-K16 +1/byte.
- jump pred (>=20) MISSED both (J +1, K -5). transition pred EXACT both.
- last-vs-middle: F06 B1 (last, n=31489) vs A02 B1 (middle, n=35000): same raw 22034, footers differ (last: tok5491 len1 lit214 dist5412 fo10293 modes2212; middle: tok5492 len0 lit206 dist5414 fo10284 modes2202). same G06 vs A10 B2. end-lookahead refinement to S2.9.b.

## evidence B: content (n=49161 L5 unless noted)
- B01 alph2: pred nb=2 enc 8-15k. meas nb=2 enc=8605. B0 24426 B1 24735. PASS (nb, range).
- B02 alph4: nb=2 enc=15036. B0 16752 B1 32409. PASS.
- B03 alph16: nb=3 enc=28514. B0 9896 B1 19100 B2 20165. PASS (nb=2 pred? pred said 2 — meas 3. MISS nb, range PASS 22-33k).
- B04 alph64: nb=3 enc=37352. B0 16005 (tok86 len136 lit15750!) B1 31800 B2 1356. pred nb=2. MISS nb (meas 3). range PASS.
- B05 alph256: pred 1 raw enc=49167 exact. meas nb=1 enc=49167 B0 tag00 raw49161. EXACT PASS (F4 not fired).
- B06 runA: pred 1 comp enc 25-60. meas nb=1 enc=27. B0 bo16 fo16 flags0x0009 modes1100 tok1 len5 lit1 dist0 (matches S3.13 shape, decoded 49161 vs 16M). PASS.
- B07 perAB: pred 1 enc 100-1500. meas nb=1 enc=29. B0 flags0x0208 modes0101 tok1 len5 lit2 dist1. PASS (nb; enc below range — record, more compressible than guessed).
- B08 per64: pred 1 enc 500-5000. meas nb=1 enc=97. B0 tok1 len6 lit64 dist1. PASS nb; enc below range (record).
- B09 24580: nb=2 enc=11591. B0 9455 B1 15125. PASS.
- B10 73741: nb=3 enc=34038. B2 42252. PASS.
- B11 98322: pred H0:3/H_S5:4. meas nb=4 enc=45133. B2 48395 B3 18438. H_S5 PASS.
- b0 content dependence: alph2 24426, alph4 16752, alph8 9455, alph16 9896, alph64 16005. NON-MONOTONIC (min at alph8-16). budgets fixed, spend rate varies.
- B12 flip0: pred stable-or-shift+-100, delta<20. meas nb=3 enc=22941 (+7). B0 9455 B1 22034 B2 17672 SAME raws; B0 fo 4510 (+7 vs 4503), counts same. boundaries stable, B0 bytes differ (HEAD differs). PASS.
- B13 flipmid: meas enc=22938 (+4). B0 9455 stable, B1 22040 (+6), B2 17666. pred b0 stable, b1 shift+-50. PASS.
- B14 fliplast: meas enc=22935 (+1). B0/B1 identical (HEAD+footers). pred stable. PASS.
- B15 ovr0-100B: meas enc=23038 (+104). B0 9502 (+47) B1 22038 (+4) B2 17621. pred shift+-500, +50-150. PASS.
- B16 ovrmid: meas enc=23058 (+124). B0 stable, B1 22077 (+43, modes flip 2202->2212, len 0->1). pred. PASS.
- B17 ovrend: meas enc=23042 (+108). B0/B1 identical. pred stable+-10. PASS.
- byte proof (L): lead 14807B (B0 4513 + B1 10294) D01 vs D03/D04 IDENTICAL (cmp). full differ char 14815 (8B into B2). D01==D02 full (determinism). prefix-causality byte-confirmed.

## evidence C: levels (n=49500 BASE)
- C01 L0: meas nb=3 enc=18710. B0 16385 (tok1 len5 lit16385!) B1 32768 B2 347. XDEC 49500 XMOK=1 (D05). pred multi, distinct b1, largest enc. nb PASS; b1 distinct PASS (49153 vs 31489); enc LARGEST pred FAIL (meas SMALLEST).
- C02 L1: nb=3 enc=19799. B0 16197 B1 31815 B2 1488. XMOK=1 (D06). pred 2nd largest. meas 2nd smallest. order FAIL.
- C03-C05/C07-C09 L2,3,4,6,7,8: enc=0 dec=0 mok=-1 walk=NOENC. pred REJ. ALL PASS (F6 not fired).
- C06 L5: nb=3 enc=23083. B0 9455 B1 22034 B2 18011. ref.
- C10 L9: nb=3 enc=22905. B0 9985 B1 23710 B2 15805. XMOK=1 (D07). pred smallest, b1 close to L5. enc: 2nd largest (not smallest). b1 cum 33695 vs L5 31489 (+2206) vs L0/L1 (>14k). closeness PASS, order FAIL.
- order meas: L0 18710 < L1 19799 < L9 22905 < L5 23083. pred L0>L1>L5>L9 (KICKOFF). VIOLATED (F7 FIRED). interpretation: match-finding wastes bits on PRNG (spurious matches cost distance codes); L0 literals+Huffman optimal here. S5.7.c ratio 0.53 text-only; PRNG ratios: L0 0.378, L1 0.400, L9 0.463, L5 0.466.
- parity: NO (primary PASS). b0+b1: L0 49153, L1 48012, L5 31489, L9 33695. pairwise >2k apart (L5-L9 2206 min).
- L0 B0 16385 = 0x4000+1, B1 32768 = 0x8000 exact. literals-only blocks cut at budget+1/budget. note: L0 cum 49153 vs H0 hint 49161 (off 8). closest H0 match in data; H0 may have been L0-derived (record, do not chase).

## evidence M/N: trailing type
- J04/K04/H01/I01 trail 9/9/61/66 -> RAW (tag00). M01-M06 trail 100/200/500/1000/2000/3000 -> COMPRESSED (tag01). N01-N03 trail 70/80/90 -> COMPRESSED. threshold in (61,70].
- N01 trail70: B2 fo=69 blen=79 raw=70. compressed TOTAL (79) > raw (70) yet emitted: per-block test is C6 fo<raw (69<70), not total<raw. S5.3 step3 refined.
- M01 B2 modes0210 (lit RAW); M04+ modes2212. small trailing mixed modes.

## unresolved
- U1 cap triggers (tok/len 0x4000, S5.4.c): never hit (max tok10476 len563). reachable? which content? T2 is budget, not cap, for all tested. cap may be unreachable steady-state (spend/token ~6 -> max tok ~10.4k <16k). adversarial content (high rep reuse, low spend/token) untested.
- U2 exact raw/compressed trailing threshold single-byte: bracketed (61,70] BASE L5. content-specific (C6 test). not chased (low value).
- U3 avg match puzzle: B2full raw/tok = 48395/10476 = 4.62; B0 9455/2701 = 3.50. below S3.9.c encoder-min-9 for fresh (98% new_dist). either footer semantics subtly off (but spend math exact), or min-9 conditional (planted-match regime vs dense-PRNG regime), or short fresh matches common. needs token-level decode (out of scope).
- U4 T1 (first split b0->b1, n~9456): sibling territory. not probed (min n 24580 main, 31484 FUP). first-2-block n + absorb rule at T1 (9-rule apply? first block no 9-min for n<9 single blocks — SMOKE n=100 1 block; boundary case n=9456..9464 untested by us).
- U5 hash_bits steps (S5.7.d): all cells hash_bits 18 (L5, n<=98322) — same clamp. size-dependent bytes across steps (e.g., n crossing 2^10..2^16) untested.
- U6 L0/L1/L9 B-chains beyond single n: only n=49500 sampled. 9-rule + budgets per level untested (L0 cum 49153 suggests same budget machine, different spend rate).
- U7 text/real-corpus: PRNG + synthetic only. no natural text. ratios/blocks may differ (L0-vs-L5 order may flip on text per S5.7.c).
- U8 XDEC length-only in v1 C-cells; v2 D05-D07 XMOK=1 content-verified (closes v1 gap for 0/1/9; L5 trivially self).

## files (this dir ONLY)
- PREDICTIONS.md + .sha256; FOLLOWUP.md/2/3/4/5 + .sha256 (pred-before-meas chain).
- t2probe.c (v2), t2probe (binary, rebuilt; v1 outputs compatible — D01 reproduces A06 enc/HEAD/blocks).
- cell_*.log 132 (A01-A26 B01-B17 C01-C10 F01-F11 G01-G11 H01-H05 I01-I04 J01-J16 K01-K16 M01-M06 N01-N03 D01-D07).
- cells.log (53 main summary), Fcells.log, HIcells.log, JKcells.log, Mcells.log, Ncells.log, run_transcript.txt.
- d01-d04.enc (dumps), lead01/03/04.bin (14807B heads), otool_text.txt (cache-only proof), smoke.log.
- T2TRIG.md (this file).

