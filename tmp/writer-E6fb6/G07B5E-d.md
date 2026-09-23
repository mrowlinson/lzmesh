CR-1174 gap07b5 W3 cap-reachability caps-UNREACHABLE budget-HIT. [MEASURED]
- pred all-tok<16384 NOT-reached. meas PASS. maxtok-W3 10459(023)/10426(027). maxlen-W3 30(023-b0). all <16384.
- 021-U256-200K-E05 pred-nb≥3 FAIL-nb: nb1-RAW ds200000 enc200006 sha505d7cbd (single-RAW-fallback).
- 022-U256-200K-E00 nb1-RAW identical-sha505d7cbd. E00=E05-bytes-identical incompressible.
- 023-U8-200K-E05 nb6 [9531,22207,48259,51402,52077,16524] b0-tok2698-len30-lit416-dist2649-px16389-avg3.38-nd0.982 enc91090 shacc8b1754. b0-9531≈S5.4e-9503-warmup b1-22207≈22028. px0-16389 px1-32770 px2-4-62452/62453.
- 024-U4-200K nb4 [16579,39244,76700,67477] b0-tok2712-px16387-avg5.97 enc60063 sha6ffbe1ed.
- 025-U3-200K nb4 [20159,41663,79580,58598] b0-tok2728-px16390-avg7.23 enc49725 shafc8bf4d0.
- 026-TEXT200K pred-tok3-8K: nb1-COMP ds200000-tok2-len7-lit41-dist2-px60-avg99979.5 enc81 sha846d31ba. PASS-caps FAIL-nb-single.
- 027-U3-1M-E05 pred-nb≈19: nb14 (steady-~79.5K-raw/block not-53K) maxtok10426 maxlen5 enc247525 sha0f46ce94. steady-px 62448-62454 cap. T1-20159 T2cum-61822.
- 028-U3-1M-E09 nb14 T1-20205(+46) enc247673(+148 L9-LARGER) shad88b1b3b.
- verdict TOK/LEN-0x4000 unreachable-naturally. budget-caps-HIT +0..+6. B1-crafted-blocks-needed. unresolved CAPS-FAIL-SIDE.
CR-1175 gap07b5 W4 T-formula-sparse-fit + spend±30 budget-CONFIRMED. [MEASURED]
- T1-census: RUN=total-PASS PER8=total-PASS TEXT=total-single-FAIL-splits U8≈9550-PASS U256=total-RAW-FAIL-multi S256=41233-FAIL-high U3≈20255-20344-PASS-ish.
- 029-RUN100K nb1 T1=100000-tok1-len5-lit1-dist0-fl0009-px7 enc27 shac13d9d0d. 030-PER8-100K nb1 T1=100000-tok1-len6-lit8-dist1-fl0208-px20 enc36 shacc8ff603.
- 031-TEXT100K pred-nb≥2-FAIL: nb1 T1=100000-tok2-len7-lit41-dist2-px60 enc81 sha79b37f16.
- 032-U8-100K T1=9549 nb4 px0-16388 enc45843 sha5d196d2f. 033-U256-100K pred-multi-RAW-FAIL: nb1-RAW T1=100000 enc100006 sha6848faf4.
- 034-S256-100K T1=41233 nb2 b0-tok4195-len998-lit3022-dist1634-px16385-avg9.11-nd0.390 enc22462 shad217e7d0. nd0.39 = 61%-rep (skew→rep-heavy vs U*-0.97-new).
- 035-TEXT50K vs-031 both-single T1=total (50000/100000) sha-d8ade903. prefix-causal-vacuous-single PASS-stable-single.
- 036-TEXT100K-L9 both-single identical-sha79b37f16 (L9=L5-bytes). PASS-≥.
- 037-U3-100K-s11 pred-9-13K-FAIL-high: T1=20255 nb3 px0-16386 enc25031 sha191abfb5.
- 038-U3-100K-s11-L9 T1=20344(+89) enc25137(+106 L9-larger) shab89c51d6. PASS-≥ FAIL-smaller.
- spend px0-census 28-budget-spent-first-blocks min16385 max16390 mean16387.2 = B0+1..+6. px1 32768-32774 (2B0+0..+6). capped 62448-62454. overshoot = 1-token-spend (min1 obs1-6). spend±30-TIGHTEN-PASS (+6 far-tighter) for-PROXY.
- T-formula T1≈B0/spend-per-byte: U8-1.720→9531 U4-0.988→16579 U3-0.812→20182 S256-0.397→41233 TEXT/RUN-input-exhausted→T1=total. PROXY-FIT-record. true-predictor-needs-B9-finder-port T-FORMULA-FIT.
- unresolved SPEND-TRUE-1 (B2-tokdump len-bytes-vs-count per-token-spend-sum vs px).
CR-1176 gap07b5 W5 RUN/PER8-T1loc all-single PASS. [MEASURED]
- pred all-single. PASS-all. RUN/PER8-never-split-to-1M (spend≤20 <<16384).
- 039-RUN50K T1=50000 enc27-tok1-px7 shaa4ae06ab. 040-RUN200K T1=200000 enc27 sha8a0facfc. 041-RUN1M T1=1000000 enc27 sha94748c35 (S3.13-16M-single-consistent).
- 042-PER8-50K T1=50000 enc36-tok1-lit8-dist1-px20 shad8127160. 043-PER8-200K enc36 sha3ee2977b. 044-PER8-1M enc36 sha4acbe8e9. 045-PER3-200K T1=200000 enc30-tok1-lit3-px14 shae7d0ddd1.
- 046-RUN50K+U5K pred-nb≥2-FAIL: nb1 T1=55000-COMP-tok2-len10-lit5001-dist0-fl0000-px5013 enc5033 shaf235c118 (tail-merges spend5013<16384-fits). lit5001 dist0 enc≈tail+33. linear-tail-cost like-W1.
- T1loc RUN/PER8 T1=input-size input-exhausted. no-split-locus-to-1M.
CR-1177 gap07b5 W6 U256-bound single-whole-RAW NOT-slices pred-FAIL-nb. [MEASURED]
- pred multi-RAW T1≈16384-budget-slices. meas ALL nb1-RAW T1=total. FAIL-nb. whole-input-fallback-S5.3.4-wins over per-block-loop. bound=single-RAW-to-200K (W3-021/022-same).
- 047-U5K nb1-RAW ds5000 enc5006(=n+6) shaf1726d79. 048-U20K pred-2-RAW-FAIL nb1-RAW ds20000 enc20006 sha96063232.
- 049-U100K pred-3-7-RAW-FAIL nb1-RAW ds100000 enc100006 shaacc3639b. 050-U100K-E00 identical-shaacc3639b (E00=E05).
- 051-U1K nb1-RAW ds1000 enc1006 sha68f7d3d4. 052-U100K-s22 nb1-RAW ds100000 enc100006 sha0eb3efaa (diff-payload same-framing). seed-invariance-framing-PASS.
- overhead exactly-6B (5-hdr +1-FF). per-block-RAW-slices never-visible step4-collapses. unresolved U256-SLICES-1 (dstladder? mixed-COMP+RAW-to-block-step4?).
CR-1178 gap07b5 W7 S256-skew-splits TEXT-never-cuts prefix-causal-PASS. [MEASURED]
- pred S256-T1-10-18K TEXT-T1-9-13K-multi. meas S256-T1-40115/41610 (splits-PASS range-FAIL-high). TEXT-single-to-200K (multi-FAIL). prefix-causal-PASS.
- 053-S50K-s31 T1=40115 nb2 b0-tok4223-len975-lit2999-dist1638-px16387-avg9.11-nd0.390 enc11537 sha22c4ca7d.
- 054-S50K-s32 pred-±3K T1=41610(Δ+1495 3.7%) nb2 enc11297 sha2886d99e PASS.
- 055-TEXT50K pred-multi-FAIL nb1 T1=50000 enc81 shad8ade903. 056-TEXT100K both-single T1=total sha79b37f16 PASS-single-stable.
- 057-TEXT200K pred-nb≈4-FAIL nb1 T1=200000 enc81 sha846d31ba. 058-TEXT50K-L9 both-single identical-shad8ade903 (L9=L5) PASS-≥.
- 059-S100K-s31 pred-T1-same-053 T1=40115-identical (prefix-causal same-seed) nb2 b1-ds59885 enc22404 sha22704060 PASS.
- 060-TEXT50K+U1K nb1 T1=51000-COMP-tok3-len12-lit1041-dist2-px1066 enc1084 sha7490652b. tail-1K +1000-lit +1-tok.
- skew S256-newdist-0.39-0.43 rep-heavy vs U*-0.96-0.99 new-heavy. avg9.11-9.21 (>9 only-carrier-besides-TEXT/RUN). skew→runs-of-A→rep0-distance1 record.
- TEXT-never-cuts (period-45 2-tokens-cover-200K). unresolved TEXT-CUTS-1 (noisy-text fragments+variation).
CR-1179 gap07b5 W8 C9SBE-U4 MASKED-on-RUN no-flip. [MEASURED]
- grid rem>39 AND max>=0x4000 on-RUN-carrier E09 8-cells B5-061..068. pred rem-39/40-flip max-16383/16384-flip (behavior-A/B).
- meas ALL nb1-COMP enc27-tok1-px7 identical-counts. sha-differs-only-by-ds (size-in-header). NO-flip-visible. RUN-masks (single-token-covers-all no-parse-decision-at-rem/max).
- 061-20000+30-remFALSE T120030 shaea5a86fd. 062-20000+39-remFALSE T120039 shabfbe575b same-counts.
- 063-20000+40-remTRUE pred-flip-FAIL same-counts enc27 sha1060c23f. 064-20000+100-TRUE same enc27 sha9abc7d2c.
- 065-16000+100-maxFALSE T116100 shaa682d4ef. 066-16383+100-maxFALSE T116483 sha52ef4883.
- 067-16384+100-maxTRUE pred-flip-FAIL same enc27 shae31a5c75. 068-17000+100-TRUE same enc27 shaedb9d08a.
- verdict C9SBE-dynamic-NOT-visible-on-RUN (PROBE-LIMITATION as-flagged-in-pred-deck). unresolved C9SBE-TEXT-1 (redo-39/40×16383/16384-grid on-TEXT/U3-budget-spent-carrier).
CR-1180 gap07b5 W9 token-tail-rejoin NO-shift T1-stable PASS CLOSED. [MEASURED]
- pred T1-stable-±0 on-tail-+1B / last-byte-flip (prefix-causal no-rejoin). meas PASS-all. NO-rejoin-shift. W9-CLOSED unresolved-none.
- 069-T30K-baseline T1=30000-single enc81 shad9886993-tok2-lit41. 070-T30001 T130001 enc81-tok2-lit41 sha2e45d88b (diff-sha-by-size same-counts) PASS.
- 071-T30K+X T130001 enc80 (1B-SMALLER-than-070!) tok3-len7-lit42-dist2-fl0000 (vs-070-fl0002) shabbbea4763c. anomaly tail-byte-value-affects-counts/enc/flags not-T1. PASS-T1.
- 072-U3-30K-s41-baseline T1=20081 nb2 b0-tok2718-px16385 enc7729 sha446215f3.
- 073-U3-30001-s41 T1=20081-identical-b0 (px16385) b1-ds9920(+1-vs-072-9919) enc7729-same-len (+1B-input same-enc tail-compresses) sha67fb2208 PASS.
- 074-U3-30K-fliplast T1=20081-identical enc7729 shac44a6c13 (diff-payload) PASS.
- verdict prefix-causal-S2.9b-holds no-token-tail-rejoin-shift.
CR-1181 gap07b5 W10 T1SRCE caps-NOT-hit 38/39-flip L9-nonmonotonic. [MEASURED]
- caps FAIL-side pred-NOT-reached PASS. max-tok-W10 11318(078-b2) 10417(076) 10408(075). max-len-W10 69(078-b2). all <16384 FAIL-side-never-hit. (battery-global-maxlen 1278 034-b1.)
- 075-U3-500K-E01 nb9 [17711,35487,67609,67610,67710,67815,67635,67757,40666] b0-tok2695-len32-lit286-dist2675-px16388-avg6.47-nd0.993 enc121580 sha7574ea95. b1-b7-lit=0-dist=tok zero-literal-blocks all-newdist flags0410. E01-no-lazy→litless avg6.50.
- 076-U3-500K-E05 nb8 [20143,41742,79449,79581,79601,79671,79443,40370] b0-tok2734-px16386-avg7.20 enc124071 sha0a787d1c. E01-vs-E05 T1-smaller(-2432) enc-smaller(-2491) nb-more(9v8). E01-BEATS-E05-2.5KB-2pct unexpected.
- 077-U2-200K-E01 nb4 [19094,38149,72860,69897] b0-tok2731-lit25-px16390-avg6.98 enc35375 sha92f7b465. b1-b2-lit=0-again.
- 078-U2-200K-E05 nb4 [23427,46734,88966,40873] b0-tok2974-len21-lit595-dist2559-px16385-avg7.68-nd0.860 enc36763 sha11b0042b. E01-beats-E05-by-1388B-3.8pct. E05-U2-avg7.66-7.68(<9) nd0.86 (14%-rep vs E01-nd1.0). maxtok-11318-battery-highest still-<16384.
- trap 079-L38 nb1-COMP ds15062-tok6-len24-lit14937-dist1-fl0200-px14972 enc14993 shadaa2ba2f avg20.83(125/6).
- 080-L39 nb1-tok6-len24-lit14936(-1)-px14971(-1) enc14992(-1) sha362a8b38. FLIP-vs-079.
- 081-L40 same-counts-as-080 enc14992 shaee137807. NO-flip-vs-080 (pred-39/40-flip-FAIL). 082-L41 same-counts enc14992 sha81abd880 stable.
- 39-rationale flip-38→39 (enc/lit-−1) stable-39→40→41. threshold-at-39 (≥39-take?) vs spec-S5.8->39 (≥40). OFF-BY-ONE. trap-construction-verified (p-len=L-exact p+1-len60 rem≈5062->39 max=60-<0x4000 → 39-rule-isolated not-C9SBE). cost-model-can't-explain (60-beats-38/39-by->20 38-should-win-too). unresolved 39-OFFBYONE-1 (L=36..42-grid + tokdump-which-taken + cost-fit →GAP-13).
- 083-U3-100K-s61-E05 nb3 T1=20229 enc25087 sha8af95f14. 084-U3-100K-s61-E09 nb3 T1=20286(+57) enc25044(-43 L9-smaller-here) sha0d5eff8e. L9-dynamic-visible.
- L9-census: TEXT(031/036 055/058) L9=L5-identical-delta0. U3-s11(037/038) L9-larger-+106. U3-1M(027/028) L9-larger-+148. U3-s61(083/084) L9-smaller-−43. NON-monotonic. pred-L9≤L5-FAIL. unresolved L9-NONMONO-1 (→GAP-13-F1 L9-full-search).
- E01-census beats-E05-on-uniform (−2.0%/−3.8%) T1-smaller litless-blocks (lit=0-b1+). greedy-short-wins-over-lazy-on-uniform? unresolved E01-BEATS-1 (→GAP-13-F1 E01-slot).
