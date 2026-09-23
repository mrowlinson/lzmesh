# GAP07B5 — T2/T1/C9 predictor battery — FRESH — 84 cells
Style: terse fragments. Depth max. Pred deck: PREDICTIONS.md (committed BEFORE probes).
Harness: harness.py (own ctypes dlopen /usr/lib/libcompression.dylib, NULL scratch).
Parser: own S2.8 walk + S2.5 footer. MOK: dec_len==in_len AND bytes equal.
Leg: host27 single-build. All 84 MOK PASS. nfail=0. Transcript: run.log + run_stdout.txt.
Results: results.jsonl (84 rows). Analysis: analysis.txt (602 lines). This file: GAP07B5.md.
Seed bug: gen_U seed|1 aliases 2/3→3. B5-018/019 duplicate input (identical sha). Determinism control, not variance. All other seeds distinct (|1: 1→1,7→7,11→11,21→21,31→31,32→33? 32|1=33, 41→41,51→51,61→61,99→99 — only 2/3 collide).
Proxy: px=tok+len+lit+5*dist. If len counts bytes, px=true S5.4b spend. Flag PROXY throughout.
Avg-match proxy: (ds-lit)/tok. Includes term len2 (negligible). Newdist-frac: dist/tok.

## W1 trail bisection (61,70] — 12 cells — NO FLIP — pred FAIL (carrier too compressible)
Carrier: TEXT(20000)+U256(trail,seed B5) E05. Pred: nblocks=2, T1≈9500, flip at 64/65.
Meas: all nb=1 COMP, T1=total (20060..20071), no flip. enc=140..151 linear +1B/trail-B.
tok=3 len=8 dist=2 fl=0000 all. lit=101..112 (+1/trail-B). px=122..133 (+1/B).
avg-match 6653.0 (19959/3) stable. sha distinct per trail (payload differs).
Evidence (pred → meas):
- B5-001 trail60: pred nb2 T1~9500 → meas nb1 T1=20060 enc140 lit101 px122 sha379fd81b MOK PASS. run.log:1.
- B5-002 trail61: pred same → nb1 T1=20061 enc141 lit102 px123 sha2f6fd5d9 PASS. :2.
- B5-003 trail62: → nb1 T120062 enc142 lit103 px124 sha4084e8d1 PASS. :3.
- B5-004 trail63: → nb1 T120063 enc143 lit104 px125 sha0d82ba47 PASS. :4.
- B5-005 trail64: pred last-low → nb1 T120064 enc144 lit105 px126 sha2c1a18d1 PASS. :5.
- B5-006 trail65: pred FLIP → meas NO FLIP nb1 T120065 enc145 lit106 px127 sha4079661b PASS. :6. FAIL flip.
- B5-007 trail66: → nb1 T120066 enc146 lit107 px128 shafc0b15114 PASS. :7.
- B5-008 trail67: → nb1 T120067 enc147 lit108 px129 sha6e71b17e PASS. :8.
- B5-009 trail68: → nb1 T120068 enc148 lit109 px130 sha54a668b4 PASS. :9.
- B5-010 trail69: → nb1 T120069 enc149 lit110 px131 sha9d9205a5 PASS. :10.
- B5-011 trail70: → nb1 T120070 enc150 lit111 px132 sha8a1985cc PASS. :11.
- B5-012 trail71: pred stable-high → nb1 T120071 enc151 lit112 px133 shacef865d7 PASS. :12.
Verdict: threshold NOT in (61,70] on this carrier. TEXT(20000) single-block (spend ~130 <<16384). Trail cost exactly 1B enc +1 lit per B (incompressible tail as literals). T1 stable trivially (single). Prefix-causal vacuous here. NEED multi-block carrier (U3/S256) for true bisection. Unresolved: U-TRAIL-1.

## W2 U3 census at T2 boundary — 8 cells — T1=20182 stable, avg 7.25 puzzle
Carrier: U3(n,seed) E05. Pred: T1≈9500, nb2→3 flip near 31500, avg-match 10-12.
Meas: T1=20182 (s1) / 20037 (s2/3) stable across n. nb=2 for 28K..60K (no 3rd block; 2nd budget 32768 covers to 60K). Avg-match 7.19-7.51 (<9 puzzle). Newdist-frac 0.965-0.973.
Evidence:
- B5-013 n28000 s1: pred nb2 T1~9500 avg10-12 → meas nb2 T1=20182 (b0 tok2717 len3 lit476 dist2638 fl0412 px16386 avg7.25 nd0.971) b1 ds7818 tok1024 avg7.47 enc7236 sha2610f7b6 PASS. :13.
- B5-014 n30000 s1: → nb2 T1=20182 same b0 bytes (prefix-causal) b1 ds9818 enc7726 sha6eea33c1 PASS. :14.
- B5-015 n31500 s1: pred boundary flip? → nb2 T1=20182 b1 ds11318 enc8097 sha2a2f0c3d PASS. :15. No flip.
- B5-016 n33000 s1: → nb2 T1=20182 b1 ds12818 enc8472 shab228db9f PASS. :16.
- B5-017 n35000 s1: pred nb3? → nb2 T1=20182 b1 ds14818 enc8961 sha205fbece PASS. :17. FAIL nb3.
- B5-018 n31500 s2: → nb2 T1=20037 (Δ-145 vs s1) b0 tok2727 len0 lit421 dist2648 px16388 avg7.19 enc8117 shad40d25ef PASS. :18.
- B5-019 n31500 s3: pred variance vs 018 → meas IDENTICAL to 018 (seed alias 2|1=3|1=3, same input) sha d40d25ef PASS. :19. Harness artifact, determinism PASS.
- B5-020 n60000 s1: pred nb3 → nb2 T1=20182 b1 ds39818 px31259 (<32768 budget, fits) enc15112 shab41178f8 PASS. :20. FAIL nb3.
Census: b0 avg 7.25 (s1) / 7.19 (s2). b1 avg 7.47-7.51 stable. Newdist 0.97. Lit/token ≈0.175 (476/2717). Len tiny (0-3, RAW per S5.5 n≤10). Flags 0412 (litH tokH lenR distH) / 0452 (lenR? 0452=litH tokH lenR distH? 0x452: bits 8:6=001? Actually 0x452=010001010010: bits8:6=001=1 REPEAT? Hmm len1 with REPEAT? len count1 single-value? Possible. Record.)
Puzzle: fresh avg ≈7.4 <9 contradicts S3.9c min9 (fresh≥9). Weighted: fresh≈(19706-158)/2638≈7.41. Expect ≥9. Meas 7.41. FAIL min9. Unresolved: U3-PUZZLE-1 (needs B2 tokdump len-hist + finder lldb).
Prefix-causal: T1 identical 20182 across 013-017+020 (same prefix s1). PASS S2.9b. Seed variance: T1 20182 vs 20037 (Δ145, 0.7%). Stable.
Cap-reachability (W2): maxtok 5188 (b1 020) <16384. Not reached.
T2: cumulative b0+b1 = n (2nd block tail, input-exhausted). T2=n for all (no 3rd block). T2-boundary census = b1 avgs above.

## W3 cap-reachability — 8 cells — caps UNREACHABLE, budget caps HIT
Pred: all tok<16384, NOT reached. Meas: PASS. Maxtok 10459 (U8), 11318? No W3 max 10459 (023) / 10426 (027). Maxlen 30 (023 b0). All <16384.
Evidence:
- B5-021 U256 200K E05: pred nb≥3 tok<4K → meas nb1 RAW ds200000 enc200006 sha505d7cbd PASS. :21. FAIL nb (single RAW fallback, not multi).
- B5-022 U256 200K E00: → nb1 RAW identical sha505d7cbd PASS. :22. E00=E05 bytes identical on incompressible.
- B5-023 U8 200K E05: pred tok2-6K → meas nb6 [9531,22207,48259,51402,52077,16524] b0 tok2698 len30 lit416 dist2649 px16389 avg3.38 nd0.982 enc91090 shacc8b1754 PASS tok. :23. b0 ds9531 matches S5.4e 9503 warm-up. b1 ds22207 matches 22028. Budget: px0 16389 (≈16384+5), px1 32770 (≈32768+2), px2-4 62452-62453 (≈62448+4/5, capped).
- B5-024 U4 200K: → nb4 [16579,39244,76700,67477] b0 tok2712 px16387 avg5.97 enc60063 sha6ffbe1ed PASS. :24.
- B5-025 U3 200K: → nb4 [20159,41663,79580,58598] b0 tok2728 px16390 avg7.23 enc49725 shafc8bf4d0 PASS. :25.
- B5-026 TEXT200K: pred tok3-8K → meas nb1 COMP ds200000 tok2 len7 lit41 dist2 px60 avg99979.5 enc81 sha846d31ba PASS caps (tok2). :26. FAIL nb (single, not multi).
- B5-027 U3 1M E05: pred nb≈19 maxtok<16384 → meas nb14 (not 19; steady ~79.5K raw/block, not 53K) maxtok10426 maxlen5 enc247525 sha0f46ce94 PASS caps. :27. Full 14-block list analysis.txt. Steady px 62448-62454 (cap). T1 20159, T2 cum 61822.
- B5-028 U3 1M E09: pred similar ±10% → meas nb14 T1 20205 (+46 vs 027) enc247673 (+148 vs 027, L9 LARGER) sha d88b1b3b PASS caps. :28. L9 worse here.
Verdict: TOK/LEN 0x4000 caps unreachable naturally (max 10459/30). FAIL side never hit. Budget caps (16384/32768/62448) HIT with +1..+6 overshoot (see W4). B1 crafted blocks still needed for 0x4000. Unresolved: CAPS-FAIL-SIDE (which fires first when forced?).

## W4 T-formula sparse-fit + spend±30 — 10 cells — budget CONFIRMED, spend +1..+6
Pred: T1_RUN=total, T1_TEXT≈9500, T1_U256≈16384RAW, T1_U3≈10K, T1_S256≈12-20K. Spend proxy ≈B0±4000 (loose).
Meas: T1_RUN=total PASS, T1_PER8=total PASS, T1_TEXT=total (single, FAIL splits), T1_U8≈9550 PASS, T1_U256=total RAW (FAIL multi), T1_S256=41233 (FAIL high), T1_U3≈20255-20344 PASS-ish. Spend proxy budget-spent b0: 16385-16390 (mean 16387.2) = B0+1..+6. Second budget-spent: 32768-32774 =2*B0+0..+6. Capped: 62448-62454 =cap+0..+6. Spend±30 TIGHTEN PASS (within +6, far tighter than ±30) for PROXY. True spend needs B2 len-bytes confirm.
Evidence:
- B5-029 RUN100K: pred nb1 T1100000 tok1 → meas nb1 T1=100000 tok1 len5 lit1 dist0 fl0009 px7 enc27 shac13d9d0d PASS. :29.
- B5-030 PER8-100K: pred nb1 → nb1 T1=100000 tok1 len6 lit8 dist1 fl0208 px20 enc36 shacc8ff603 PASS. :30.
- B5-031 TEXT100K: pred nb≥2 T1~9500 → nb1 T1=100000 tok2 len7 lit41 dist2 px60 enc81 sha79b37f16 PASS MOK, FAIL splits. :31.
- B5-032 U8-100K: pred T1 8-12K → T1=9549 nb4 px0 16388 enc45843 sha5d196d2f PASS. :32.
- B5-033 U256-100K: pred multi-RAW T1~16384 → nb1 RAW T1=100000 enc100006 sha6848faf4 PASS MOK, FAIL multi. :33.
- B5-034 S256-100K: pred T1 12-20K → T1=41233 nb2 b0 tok4195 len998 lit3022 dist1634 px16385 avg9.11 nd0.390 enc22462 shad217e7d0 PASS MOK, FAIL range (high). :34. Newdist-frac 0.39 (61% rep! vs U* 0.97 new). Skew → rep-heavy (runs of 'A' distance1?).
- B5-035 TEXT50K: pred T1 same as 031 → both single T1=total (50000 vs 100000, each total) sha d8ade903. Prefix-causal vacuous (single). PASS stable-single. :35.
- B5-036 TEXT100K L9: pred T1≥L5 → both single T1=100000 identical sha79b37f16 (L9=L5 bytes). PASS ≥ (equal). :36.
- B5-037 U3-100K s11: pred T1 9-13K → T1=20255 nb3 px0 16386 enc25031 sha191abfb5 PASS? FAIL low (high). Actually pred 9-13K, meas 20255 (high). FAIL range. :37.
- B5-038 U3-100K s11 L9: pred T1≥037 → T1=20344 (+89 vs 037) enc25137 (+106 vs 037, L9 larger) sha b89c51d6 PASS ≥, FAIL smaller. :38.
T-formula fit (sparse): T1 ≈ B0 / (spend-per-raw-byte). Spend/byte = px/ds. U8:16389/9531≈1.720 →T1 9531. U4:16387/16579≈0.988 →16579. U3:16386/20182≈0.812 →20182. S256:16385/41233≈0.397 →41233. TEXT/RUN: px≪B0 (input-exhausted, not budget-spent) →T1=total. Fit: T1*B0? Actually T1 = B0 / (px/ds) = B0*ds/px ≈ds (tautology for budget-spent). Real predictor: spend/byte from carrier compressibility (entropy + match density). Need B9 finder port for true predict. Record PROXY-FIT.
Spend±30: px0 census (28 budget-spent first blocks): min16385 max16390 mean16387.2. All B0+1..+6. PASS ±30 (tighter). px1 budget-spent (multi-block mid): 32768-32774 (2*B0+0..+6). Capped: 62448-62454. Overshoot = 1 token spend (min1, observed 1-6). True spend confirm needs len-bytes = len_count? If len counts include 4B extras, proxy exact. Unresolved: SPEND-TRUE-1 (B2 tokdump to verify len bytes vs count).

## W5 RUN/PER8 T1-loc — 8 cells — all single, T1=total, PASS
Pred: all single. Meas: PASS all. RUN/PER8 never split to 1M (spend ≤20 ≪16384).
Evidence:
- B5-039 RUN50K: pred nb1 T150000 → nb1 T1=50000 enc27 tok1 px7 shaa4ae06ab PASS. run.log:39.
- B5-040 RUN200K: → nb1 T1=200000 enc27 sha8a0facfc PASS. :40.
- B5-041 RUN1M: → nb1 T1=1000000 enc27 sha94748c35 PASS. :41. (S3.13 16M single consistent.)
- B5-042 PER8-50K: → nb1 T1=50000 enc36 tok1 lit8 dist1 px20 shad8127160 PASS. :42.
- B5-043 PER8-200K: → nb1 T1=200000 enc36 sha3ee2977b PASS. :43.
- B5-044 PER8-1M: → nb1 T1=1000000 enc36 sha4acbe8e9 PASS. :44.
- B5-045 PER3-200K: pred single → nb1 T1=200000 enc30 tok1 lit3 px14 shae7d0ddd1 PASS. :45.
- B5-046 RUN50K+U5K: pred nb≥2 T1~50000 → nb1 T1=55000 COMP tok2 len10 lit5001 dist0 fl0000 px5013 enc5033 shaf235c118 PASS MOK, FAIL nb (single, tail merges; spend 5013 <16384, fits). :46.
T1-loc: RUN/PER8 T1 = input size (input-exhausted, not budget). No split locus to 1M. U-tail 5K adds 5000 lit +1 tok? tok2 (1 for RUN? 1 for tail? + term?). Lit5001 (≈tail 5000 +1 first?). Dist0 (RUN rep0, tail literals, no newdist). Enc 5033 (≈tail 5000 +33 overhead). Linear tail cost like W1.

## W6 U256-bound — 6 cells — single whole-input RAW, NOT budget slices, pred FAIL nb
Pred: multi-RAW with T1≈16384 (budget slices). Meas: all nb1 RAW T1=total. Whole-input fallback S5.3.4 wins over per-block loop. Bound = single RAW to 200K (W3 021/022 same).
Evidence:
- B5-047 U5K: pred 1 RAW T15000 → nb1 RAW ds5000 enc5006 (=5000+6) shaf1726d79 PASS. :47.
- B5-048 U20K: pred 2 RAW T1~16384 → nb1 RAW ds20000 enc20006 sha96063232 PASS MOK, FAIL nb. :48.
- B5-049 U100K: pred 3-7 RAW → nb1 RAW ds100000 enc100006 shaacc3639b PASS MOK, FAIL nb. :49.
- B5-050 U100K E00: pred same as 049 → nb1 RAW identical shaacc3639b (E00=E05). PASS. :50.
- B5-051 U1K: pred 1 RAW → nb1 RAW ds1000 enc1006 sha68f7d3d4 PASS. :51.
- B5-052 U100K s22: pred same nb/T1 as 049 → nb1 RAW ds100000 enc100006 sha0eb3efaa (diff payload, same framing). PASS sizes. :52. Seed-invariance of framing PASS (both single RAW).
Verdict: U256-bound = S5.3.4 whole-input RAW (overhead exactly 6B: 5 hdr +1 FF). Per-block RAW loop (budget slices) never visible — step4 collapses (total per-block > input → single). To see budget slices, need compressible-then-incompressible mix? Or dstladder to block step4? Unresolved: U256-SLICES-1 (force per-block RAWs visible?).

## W7 S256-skew/text-cuts — 8 cells — S256 splits, TEXT never, prefix-causal PASS
Pred: S256 T1 10-18K, TEXT T1 9-13K multi. Meas: S256 T1 40115/41610 (high, FAIL range but splits PASS). TEXT single to 200K (FAIL multi). Prefix-causal PASS (same seed → same T1).
Evidence:
- B5-053 S50K s31: pred T1 10-18K nb≥2 → T1=40115 nb2 b0 tok4223 len975 lit2999 dist1638 px16387 avg9.11 nd0.390 enc11537 sha22c4ca7d PASS splits, FAIL range. :53.
- B5-054 S50K s32: pred T1 same ±3K → T1=41610 (Δ+1495 vs 053, within ±3K) nb2 enc11297 sha2886d99e PASS. :54. Seed variance 3.7%.
- B5-055 TEXT50K: pred multi T1~10K → nb1 T1=50000 enc81 shad8ade903 PASS MOK, FAIL multi. :55.
- B5-056 TEXT100K: pred T1 same as 055 → both single (T1=total each) sha79b37f16. PASS single-stable. :56.
- B5-057 TEXT200K: pred nb≈4 → nb1 T1=200000 enc81 sha846d31ba FAIL nb. :57.
- B5-058 TEXT50K L9: pred T1≥055 → both single identical shad8ade903 (L9=L5). PASS ≥. :58.
- B5-059 S100K s31: pred T1 same as 053 → T1=40115 identical (prefix-causal, same seed prefix) nb2 b1 ds59885 enc22404 sha22704060 PASS. :59.
- B5-060 TEXT50K+U1K: pred T1 same as 055 → nb1 T1=51000 COMP tok3 len12 lit1041 dist2 px1066 enc1084 sha7490652b PASS single-stable. :60. Tail 1K adds 1000 lit +1 tok? (tok3 vs tok2, lit1041 vs 41).
Skew: S256 newdist-frac 0.39-0.43 (rep-heavy) vs U* 0.96-0.99 (new-heavy). Avg-match 9.11-9.21 (>9, only carrier >9 besides TEXT/RUN). Skew → runs of 'A' → rep0 distance1 short? Long? Avg 9.1 suggests many len ~9 rep? Record.
Text-cuts: TEXT never cuts (period 45, 2 tokens cover 200K). Text-cut locus unreachable with pure repeat. Need noisier text (fragments + variation) for cuts. Unresolved: TEXT-CUTS-1.

## W8 C9SBE-U4 dynamic rem>39 AND max>=0x4000 — 8 cells — MASKED on RUN, no flip
Pred: rem 39/40 flip, max 16383/16384 flip (behavior A/B). Meas: all nb1 COMP enc27 tok1 px7 identical counts, sha differs only by ds (size in header). No flip visible. RUN masks (single token covers all, no parse decision at rem/max?).
Evidence (all E09, MOK PASS):
- B5-061 20000+30 (rem30 FALSE): nb1 T120030 enc27 shaea5a86fd. :61.
- B5-062 20000+39 (rem39 FALSE): nb1 T120039 enc27 shabfbe575b. :62. Same counts as 061.
- B5-063 20000+40 (rem40 TRUE): pred flip vs 062 → meas same counts enc27 sha1060c23f. FAIL flip. :63.
- B5-064 20000+100 (TRUE): same enc27 sha9abc7d2c. :64.
- B5-065 16000+100 (max16K FALSE): nb1 T116100 enc27 shaa682d4ef. :65.
- B5-066 16383+100 (max16383 FALSE): nb1 T116483 enc27 sha52ef4883. :66.
- B5-067 16384+100 (max16384 TRUE): pred flip vs 066 → same enc27 shae31a5c75. FAIL flip. :67.
- B5-068 17000+100 (TRUE): same enc27 shaedb9d08a. :68.
Verdict: C9SBE dynamic NOT visible on RUN carrier (as flagged PROBE-LIMITATION in pred deck). Need TEXT/U3 carrier where parse decisions exposed via tok/lit/enc deltas (RUN single-token collapses all). Unresolved: C9SBE-TEXT-1 (redo 39/40 × 16383/16384 grid on TEXT/U3 with budget-spent blocks).

## W9 token-tail-rejoin — 6 cells — NO rejoin shift, T1 stable, PASS
Pred: T1 stable ±0 when tail +1B or flip last byte (prefix-causal, no rejoin). Meas: PASS all.
Evidence:
- B5-069 T30K: baseline T1=30000(single) enc81 shad9886993 tok2 lit41. :69.
- B5-070 T30001: pred T1 same → nb1 T130001 enc81 tok2 lit41 sha2e45d88b (diff sha by size, same counts). PASS. :70.
- B5-071 T30K+X: pred T1 same → nb1 T130001 enc80 (1B SMALLER than 070!) tok3 len7 lit42 dist2 fl0000 (vs 070 fl0002) shabbbea4763c. PASS T1 (single). Note: anomaly tail changes footer (tok+1, lit+1, flags 0000 vs 0002, enc -1B). Tail byte value affects parse (X vs TEXT continuation) but not split (single). :71.
- B5-072 U3-30K s41: baseline T1=20081 nb2 b0 tok2718 px16385 enc7729 sha446215f3. :72.
- B5-073 U3-30001 s41: pred T1 same → T1=20081 identical b0 (px16385) b1 ds9920 (+1 vs 072 ds9919) enc7729 (same len! +1B input same enc? Tail compresses) sha67fb2208. PASS. :73.
- B5-074 U3-30K fliplast: pred T1 same → T1=20081 identical enc7729 shac44a6c13 (diff payload). PASS. :74.
Verdict: NO token-tail-rejoin shift. T1 stable to single-byte tail changes (prefix-causal S2.9b holds). 071 anomaly shows tail content affects counts/enc within single block (tok/lit/flags) but not T1. Unresolved: none (W9 CLOSED).

## W10 T1SRCE caps-FAIL + 39-rationale + L9-dynamic — 10 cells — caps NOT hit, 38/39 flip (off-by-one), L9 non-monotonic
Caps-FAIL side: pred NOT reached. Meas: PASS. Max tok W10: 11318 (078 b2 U2 E05), 10417 (076), 10408 (075). Max len: 69 (078 b2). All <16384. FAIL side never hit.
39-rationale: pred flip at 39/40 (S5.8 >39 take). Meas: flip at 38/39 (079 vs 080), 39/40/41 stable identical counts. Off-by-one vs spec. Evidence below.
L9-dynamic: pred L9≠L5 bytes, L9 smaller. Meas: bytes differ (except TEXT identical), sizes NON-monotonic (L9 sometimes larger). E01 beats E05 on uniform (unexpected).
Evidence:
- B5-075 U3-500K E01: nb9 [17711,35487,67609,67610,67710,67815,67635,67757,40666] b0 tok2695 len32 lit286 dist2675 px16388 avg6.47 nd0.993 enc121580 sha7574ea95 PASS caps. :75. Note b1-b7 lit=0 dist=tok (zero-literal blocks, all newdist, flags 0410). E01 no-lazy → litless? Avg 6.50.
- B5-076 U3-500K E05: nb8 [20143,41742,79449,79581,79601,79671,79443,40370] b0 tok2734 px16386 avg7.20 enc124071 sha0a787d1c PASS caps. :76. E01 vs E05: E01 T1 smaller (17711 vs 20143, -2432), E01 enc smaller (-2491), E01 nb more (9 vs 8). E01 BEATS E05 by 2.5KB (2%). Unexpected (L1 fast beats L5 lazy on U3?). Record.
- B5-077 U2-200K E01: nb4 [19094,38149,72860,69897] b0 tok2731 lit25 px16390 avg6.98 enc35375 sha92f7b465 PASS. :77. b1-b2 lit=0 again.
- B5-078 U2-200K E05: nb4 [23427,46734,88966,40873] b0 tok2974 len21 lit595 dist2559 px16385 avg7.68 nd0.860 enc36763 sha11b0042b PASS. :78. E01 beats E05 by 1388B (3.8%). E05 U2 avg 7.66-7.68 (<9), nd 0.86 (14% rep, vs E01 nd 1.0). Maxtok 11318 (highest in battery, still <16384).
- B5-079 trap38: L38 → nb1 COMP ds15062 tok6 len24 lit14937 dist1 fl0200 px14972 enc14993 shadaa2ba2f PASS MOK. :79. Avg-match 20.83 (125/6).
- B5-080 trap39: L39 → nb1 tok6 len24 lit14936 (-1 vs 079) px14971 (-1) enc14992 (-1) sha362a8b38 PASS. :80. Flip vs 079 (Δenc -1, Δlit -1).
- B5-081 trap40: L40 → nb1 tok6 len24 lit14936 px14971 enc14992 shaee137807 (same counts as 080, diff sha payload). PASS. :81. NO flip vs 080 (pred flip 39/40 FAIL).
- B5-082 trap41: L41 → same counts enc14992 sha81abd880. PASS stable. :82.
39-rationale: flip 38→39 (enc -1B, lit -1), stable 39→40→41. Threshold at 39 (≥39 take?) vs spec >39 (≥40). Off-by-one. Or trap L counts off by 1? Construction verified (p len=L exact, p+1 len60). Rem≈5062 (>39), max=60 (<0x4000). So 39-rule isolated (not C9SBE). Meas suggests take-if-≥39, not >39. OR lazy cost makes 39 win but 38 lose (cost ≈1-2B? 60 vs 38/39: 60 beats both by >20, so why 38 loses? Unless cost high? Dist1=1000 (10b) vs dist2=2000 (11b)? Cost diff 1b? Length weighting 4×? 4*(60-38)=88 vs cost? Should win. Hmm 38 should win too. So threshold not cost-explained? Maybe backext? No. Mark UNRESOLVED: 39-OFFBYONE-1 (needs tokdump to see which token taken (p vs p+1) + finer L=37/38/39/40/41/42 grid + cost-model fit →GAP-13).
- B5-083 U3-100K s61 E05: nb3 T1=20229 enc25087 sha8af95f14. :83.
- B5-084 U3-100K s61 E09: nb3 T1=20286 (+57 vs 083) enc25044 (-43 vs 083, L9 smaller here) sha0d5eff8e. :84. L9 dynamic visible (bytes differ, T1 +57, enc -43).
L9-dynamic census: TEXT (031/036, 055/058): L9=L5 identical bytes (sha same, delta0). U3-100K-s11 (037/038): L9 larger +106. U3-1M (027/028): L9 larger +148. U3-100K-s61 (083/084): L9 smaller -43. Non-monotonic. Pred L9≤L5 FAIL. L9 full-search at +1 + larger hash (2^21) does NOT guarantee smaller (different parse ≠ better on uniform? Hash collisions? Eviction?). Unresolved: L9-NONMONO-1 (fit when L9 wins/loses? →GAP-13 F1).
E01-dynamic: E01 beats E05 on U3/U2 uniform (-2.0%/-3.8%), T1 smaller, litless blocks (lit=0 b1+). E01 single-probe no-lazy finds short matches everywhere (avg 6.5) vs E05 lazy (avg 7.2-7.5, more lits). On uniform, greedy short matches win over lazy? Record. Unresolved: E01-BEATS-1 (mechanism? →GAP-13).

## Global findings
- MOK: 84/84 PASS. No Apple round-trip failures. Determinism: duplicate inputs (018/019 alias, 031/056, 035/055, 036 rerun?) identical sha. PASS.
- Budget S5.4 CONFIRMED with numbers: B0=16384 hit as px 16385-16390 (28 first-blocks, mean 16387.2). 2*B0=32768 hit as 32768-32774. Cap 0xf3f0=62448 hit as 62448-62454. Overshoot +0..+6 (1 token). Warm-up T1≈9531/9549 (U8) matches S5.4e 9503. T2≈22207/22224 matches 22028. Steady raw/block U3 ≈79.5K (not 53K; 53K was random-alphabet? Our U3 79.5K, U8 51-52K? U8 b3/b4 ds 51402/52077 ≈53K! So 53K matches U8, not U3. Carrier-dependent. Record.)
- Prefix-causal S2.9b HOLDS everywhere tested (W1 single-stable, W2 T1 20182×6, W4/W7 same-seed same-T1, W9 +1B/flip stable). No rejoin shift. PASS.
- Caps 0x4000 UNREACHABLE naturally (max tok 11318, max len 998? Actually max len in battery: 1278? B5-034 b1 len1278? Check: 034 b1 len1278. And 075? len32. Max len = 1278 (034 b1). Still <16384. So both caps far. FAIL side never hit. B1 hunt still needed.)
- U256/TEXT/RUN/PER8 single-block to 200K-1M (input-exhausted or whole-RAW). Multi-block only on noisy medium-entropy (U2/U3/U4/U8/S256). T1 ordering by entropy: U8 9.5K < U4 16.6K < U3 20.2K < U2? U2 E05 23.4K (U2 more compressible? Alphabet2 matches longer? Yes T1 larger) < S256 40-41K < TEXT/RUN/PER single (∞). Monotonic in compressibility. T-formula = B0 / spend-per-byte, spend/byte from match density + lit cost. Sparse-fit table above.
- Avg-match puzzle CONFIRMED: U8 3.38-4.97, U4 5.97-7.35, U3 7.19-7.51, U2 6.98-7.68, all <9 with newdist-frac 0.86-1.0. Contradicts S3.9c min9 (fresh≥9). S256 9.11-9.21 (barely >9, rep-heavy 0.39 new). Only S256/TEXT/RUN exceed 9. Puzzle stands. Needs B2 tokdump.
- 39-threshold: trap shows 38/39 flip, not 39/40. Off-by-one vs S5.8.3 (>39). Needs finer grid + tokdump.
- C9SBE rem/max: masked on RUN. Needs TEXT/U3 carrier.
- Trail (61,70]: no flip on TEXT+U256 carrier (single-block). Needs multi-block carrier.
- L9/E01 dynamics non-monotonic (L9 sometimes worse, E01 beats E05 on uniform). Needs GAP-13 F1.
- Flags decode spot-checks PASS S5.5 (len≤10 →RAW, single-value →REPEAT, else HUFFMAN). E01 lit=0 blocks (flags 0410: lit? 0x410=010000010000: bits2:0=000 RAW (count0 →RAW per S5.5.1), tok HUFFMAN, len RAW (count0), dist HUFFMAN. Consistent.)

## Unresolved list (11 items → owner lanes)
- U-TRAIL-1 (W1): trail threshold not in (61,70] on TEXT carrier (single-block). Redo on U3/S256 multi-block carrier (prefix that splits) with trail 50..80. →GAP-07 B5-followup.
- U3-PUZZLE-1 (W2/W4): avg-match 7.25 (U3), 3.38 (U8) <9 with 97-98% newdist contradicts S3.9c min9. Needs B2 tokdump len-hist + lldb finder (hash8? look-ahead?). →GAP-07 B2 + GAP-13 F3.
- CAPS-FAIL-SIDE (W3/W10): TOK/LEN 0x4000 never hit (max 11318/1278). Which fires first when forced? Needs B1 crafted 0x4000 blocks (E00/E01 carriers). →GAP-07 B1.
- SPEND-TRUE-1 (W4): proxy px=B0+1..+6 PASS ±30, but true spend needs len-bytes==len_count? Verify via B2 tokdump per-token spend sum vs px. →GAP-07 B2.
- T-FORMULA-FIT (W4): T1 vs spend/byte table done (sparse). Full predictor needs B9 finder port (predict tok/lit/dist from finder-state). →GAP-07 B9.
- U256-SLICES-1 (W6): per-block RAW slices never visible (whole-input fallback collapses). Force via dstladder? Or mixed COMP+RAW to block step4? →GAP-07 B7.
- TEXT-CUTS-1 (W7): TEXT never cuts (2 tokens cover 200K). Need noisy text (fragments + variation) for cut locus. →GAP-07 B5-followup.
- C9SBE-TEXT-1 (W8): rem/max grid masked on RUN. Redo on TEXT/U3 budget-spent carrier. →GAP-07 B5-followup.
- 39-OFFBYONE-1 (W10): trap flip at 38/39, not 39/40. Take-if-≥39? Or trap off-by-one? Needs L=36..42 grid + tokdump (which taken?) + cost fit. →GAP-13 F1 (39-threshold).
- L9-NONMONO-1 (W10): L9 larger than L5 on 2/3 U3 cases (+106/+148), smaller on 1/3 (-43). When does L9 win? Fit vs seed/content? →GAP-13 F1 (L9-full-search).
- E01-BEATS-1 (W10): E01 beats E05 on uniform (-2%/-4%), litless blocks. Mechanism? Greedy short wins? →GAP-13 F1 (E01-slot).

## Files (all under tmp/gap07b5/)
- PREDICTIONS.md (84 cells, committed BEFORE probes, 22805B).
- harness.py (own dlopen + parser + 84 constructors + trap39).
- analyze.py (own compute → analysis.txt).
- results.jsonl (84 rows, block walks + footers + sha).
- run.log (85 lines, 1/cell + done) + run_stdout.txt (same).
- analysis.txt (602 lines, full blocks + avgs + censuses).
- GAP07B5.md (this file).
NO commits. Wall intact: read ONLY KICKOFF + 03-full + 02-lines-1-1001 + 10-offset133-limit166 + GAPTABLE. No searches on LZMESH docs. No other reads. Tools: dlopen /usr/lib/libcompression.dylib + own parser, no lldb needed (black-box sufficed; TEXT-only lldb not invoked).


