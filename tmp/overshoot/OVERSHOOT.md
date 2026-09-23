# OVERSHOOT — split-machine overshoot exactness (90 cells, 2 waves)

Wall: KICKOFF o1/l500; 03 o1/l1000+o1001/l1000; 02 o1/l500+o501/l501; 10 o133/l166 ONCE; 9A o1/l1000. No search docs. Own probe/walk only. Writes tmp/overshoot/ only. No commits. Terse.
Disk: 211Gi pre-run. Pred-first both waves (PREDICTIONS.md 21:45:44 < .bin 21:46+; PREDICTIONS2.md < E*.bin; mtimes in run.log/run2.log).
Tools: probe.c (dlopen /usr/lib/libcompression.dylib, enc+dec+match) + walk.py (S2.8 walk, footer sum/over/tot) + gen.py (alph uniform rand).
MOK: 90/90 match=1 + walk ok + sum=n + trail0 (grep counts in run.log 60/60, run2.log 30/30).

## Verdict: OVERSHOOT-EXACT on L0-chain COMP + bounded L1/L5 + RAW catalog
- L0-chain COMP blocks: 47/47 exact (wave1 17 + wave2 30). +9A 16/16 ref =63/63. over=sum-B matches over_full/over_final formulas exactly. tot=r32 exact.
- L0 cells: 10 PASS exact (B01,B04,B07,B10,D01,E01,E03,E05,E07,E09) +5 PARTIAL tiny-tail-RAW (E02,E04,E06,E08,E10 splits+COMP overs exact, ds9 tail RAW not COMP) +17 RAW-N/A (alph256 whole-RAW, no footer).
- L1/L5 deviation: 28/28 PASS (wave1 8/8 B02,B03,B05,B06,B08,B09,D02,D03 + wave2 20/20 E11-30). Splits differ (matches), tc>1 dc>0, full overs small, MOK, NO collapse, COMP.
- L1/L5 full-block overs: 58/58 |over|<=26. 57/58 <=7. Max |26| (B08 b1). No majors (>50). Residuals vs L0 +6: -32 (B08 b1), -8 (B12 b1), else -6..+1. Root-caused per term (below).
- Whole-RAW: 45 cells alph256 (A30+C9+B13-15+D04-06) enc=n+6 single RAW. over N/A. Root cause S5.3-step4 fallback (COMP larger than raw). Content-dependence of block TYPE, not over.
- Tiny-tail-RAW: 5 cells (E02,E04,E06,E08,E10) last ds9 RAW not COMP. Splits exact. Root cause per-block RAW fallback (COMP hdr+foot > RAW for 9B). over N/A (no footer).
- Misses: B12 (a64 L5 deviates where L1 exact; L5 deeper search finds matches) +45 RAW design flaw (used incompressible for T-bounds; fixed wave2 with alph4). B08 soft PASS (small deviation as allowed).
- Flags bonus: alph4 L0 all 0x000a (lit HUFFMAN) as predicted. alph256 RAW N/A. L1/L5 flags 0x0410-0x0492 (varied modes) unpredicted, over/tot unaffected.
- Collapse: 0/90 collapse (all sums<62480 or RAW). NO collapse predictions hold where COMP. F1-T4 window [174056,174187] tested E07/E08/E23-26 n174057/174058: 4-5blk COMP, NO collapse. Confirms 9A.

## Wave1 evidence (60 cells, PREDICTIONS.md)
Group A alph256 s7777 (30 cells): ALL whole-RAW enc=n+6 match1 walk ok. Pred COMP FAIL. Root S5.3-step4.
- A01 16393 L0: pred 1COMP +15/19056. meas RAW[16393]. enc16399 dec16393. FAIL-RAW.
- A02 L1 / A03 L5 same RAW. enc16399. FAIL-RAW.
- A04 16394 L0: pred 2COMP [16385,9]. meas RAW[16394]. enc16400. FAIL-RAW. (A05,A06 same.)
- A07 49161 L0: pred 2COMP +7/+14. meas RAW. enc49167. FAIL-RAW. (A08,A09 same.)
- A10 49162: pred 3COMP. meas RAW. enc49168. FAIL-RAW. (A11,A12 same.)
- A13 111609: pred 3COMP +7/+6/+14. meas RAW. enc111615. FAIL-RAW. (A14,A15 same.)
- A16 111610: pred 4COMP. meas RAW. enc111616. FAIL-RAW. (A17,A18 same.)
- A19 174057: pred 4COMP. meas RAW. enc174063. FAIL-RAW. (A20,A21 same.)
- A22 174058: pred 5COMP. meas RAW. enc174064. FAIL-RAW. (A23,A24 same.)
- A25 236505: pred 5COMP. meas RAW. enc236511. FAIL-RAW. (A26,A27 same.)
- A28 236506: pred 6COMP. meas RAW. enc236512. FAIL-RAW. (A29,A30 same.)
Group B n100k s4242 (15 cells):
- B01 a2 L0: pred +7/+6/-11595 19056/35408/53488. meas SAME (ds16385/32768/50847 tc1 lc5 litc same dc0). enc12649 dec100000 match1. PASS.
- B02 a2 L1: pred DEVIATION. meas 3COMP ds19050/38148/42802 tc2730/5462/6114 dc2727/5462/6113 litc18/0/7 lc3/0/1 sums16386/32772/36687 overs+2/+4/-25761 tots19056/35376/39408. enc17743. PASS (dev + full small).
- B03 a2 L5: pred DEV. meas ds23286/46900/29814 overs+3/+0/-41468 sums16387/32768/20980. enc18467. PASS.
- B04 a4 L0: pred L0 chain. meas SAME as B01 splits/sums. enc25155. PASS.
- B05 a4 L1: pred DEV. meas ds17136/34598/48266 overs+6/+0/-16695. enc29850. PASS.
- B06 a4 L5: pred DEV. meas ds16561/39107/44332 overs+4/+5/-26331. enc30343. PASS.
- B07 a16 L0: pred L0. meas SAME. enc50158. PASS.
- B08 a16 L1: pred DEV-soft. meas ds16335/32610/51055 tc25/116/231 dc0/26/92 litc16285/32269/50210 lc81/227/398 sums16391/32742/51299 overs+7/-26/-11149. enc50541. PASS (small dev; b1 -26 residual: litc-499 tc+115 lc+222 5dc+130 net-32 vs L0).
- B09 a16 L5: pred DEV. meas 4COMP ds9882/19076/36885/34157 overs+1/+5/+1/-5375. enc58215. PASS.
- B10 a64 L0: pred L0. meas SAME. enc75162. PASS.
- B11 a64 L1: pred L0 exact. meas SAME (tc1 dc0 all). enc75162 (identical to B10). PASS (no matches, L1=L0).
- B12 a64 L5: pred L0 exact. meas DEV ds15936/31608/52456 tc98/281/491 dc95/274/477 overs+3/-2/-7993. enc75816. FAIL-exact (L5 finds matches where L1 none). Root: tc/dc>0 (L5 deeper search). Catalog L5-A64.
- B13 a256 L0: pred L0. meas RAW[100000]. enc100006. FAIL-RAW. (B14 L1, B15 L5 same RAW.)
Group C n174057 alph256 (9 cells): ALL RAW enc174063. Pred COMP FAIL-RAW. (C01-09 s111/222/333 L0/L1/L5 same.)
Group D n20000 s8888 (6 cells):
- D01 a2 L0: pred +7/-29147 19056/6256 ds16385/3615. meas SAME. enc2595. PASS.
- D02 a2 L1: pred DEV. meas ds19123/877 overs+5/-32019. enc3656. PASS.
- D03 a2 L5: pred DEV. meas 1COMP ds20000 sum13957 over-2427 tot16592 (absorb where L0 splits). enc3720. PASS.
- D04 a256 L0: pred L0. meas RAW. enc20006. FAIL-RAW. (D05,D06 same.)
Wave1 score: exact 6/52 (B01,B04,B07,B10,B11,D01) + dev 8/8 =14/60 predictions matched. 45 RAW-N/A +1 B12 miss.

## Wave2 evidence (30 cells, PREDICTIONS2.md, alph4 s9999)
E L0 (10 cells):
- E01 16393: pred 1COMP +15/19056. meas SAME tc1 lc5 lit16393. enc4148 (=FA1 4148). PASS.
- E02 16394: pred 2COMP [16385,9] b1 COMP -32757/2672. meas b0 COMP +7/19056, b1 RAW ds9. enc4162. PARTIAL (splits exact, b0 exact, tiny RAW fallback; over N/A b1).
- E03 49161: pred +7/+14 19056/35440. meas SAME. enc12392. PASS.
- E04 49162: pred 3COMP + tiny COMP. meas 2COMP + RAW9. b0+7 b1+6 exact. enc12406. PARTIAL.
- E05 111609: pred +7/+6/+14. meas SAME. enc28052 (=FA2). PASS.
- E06 111610: pred 4COMP. meas 3COMP + RAW9. COMP overs exact. enc28066. PARTIAL.
- E07 174057: pred 4COMP +7/+6/+6/+14. meas SAME. enc43712 (=FA3). PASS. NO collapse (in F1 window).
- E08 174058: pred 5COMP. meas 4COMP + RAW9. enc43726. PARTIAL.
- E09 236505: pred 5COMP. meas SAME +7/+6/+6/+6/+14. enc59372. PASS.
- E10 236506: pred 6COMP. meas 5COMP + RAW9. enc59386. PARTIAL.
E L1/L5 DEV (20 cells, all PASS dev + full small + MOK + COMP + NO collapse):
- E11 16393 L1: 1COMP sum15627 over-757 tot18256 tc2394 dc2304. enc5031. PASS.
- E12 16393 L5: 1COMP sum16206 over-178 tot18864. enc5277. PASS.
- E13 16394 L1: 1COMP (absorb, L0 splits 2). over-756. enc5031. PASS.
- E14 16394 L5: 1COMP over-177. enc5278. PASS.
- E15 49161 L1: 2COMP b0+6 b1-2402 ds17198/31963. enc14783. PASS.
- E16 49161 L5: b0+3 b1-5403. enc15227. PASS.
- E17 49162 L1: b0+6 b1-2401. enc14783. PASS.
- E18 49162 L5: b0+3 b1-5402. enc15227. PASS.
- E19 111609 L1: 3COMP +6/+5/-5643. enc33293. PASS.
- E20 111609 L5: +3/+0/-17007. enc33782. PASS.
- E21 111610 L1: +6/+5/-5642. enc33293. PASS.
- E22 111610 L5: +3/+0/-17006. enc33783. PASS.
- E23 174057 L1: 4COMP +6/+5/+1/-8918 ds17198/34515/65835/56509. enc51794. PASS.
- E24 174057 L5: +3/+0/+5/-28629 ds16593/39184/76679/41601. enc52384. PASS.
- E25 174058 L1: +6/+5/+1/-8917. enc51794. PASS.
- E26 174058 L5: +3/+0/+5/-28628. enc52384. PASS.
- E27 236505 L1: 5COMP +6/+5/+1/+5/-12191. enc70282. PASS.
- E28 236505 L5: +3/+0/+5/+3/-40409. enc70934. PASS.
- E29 236506 L1: +6/+5/+1/+5/-12190. enc70283. PASS.
- E30 236506 L5: +3/+0/+5/+3/-40407. enc70938. PASS.
Wave2: exact 5 PASS +5 PARTIAL; dev 20/20.

## Root-cause catalog (deviation cells, which term)
- WHOLE-RAW (45 cells): no footer, sum/over/tot undefined. Cause: S5.3-step4 (COMP attempt larger than raw → single RAW + ff). Alph256 random incompressible at all levels (L0/L1/L5 same enc=n+6). Not overshoot failure. Content-dependence: block TYPE (RAW vs COMP), not over value.
- TINY-TAIL-RAW (5 cells E02,E04,E06,E08,E10): ds9 tail RAW. Cause: per-block RAW fallback (S5.3-step3: COMP 9+10+payload > RAW 5+9). Splits exact, COMP overs exact. over N/A tail only.
- L1/L5 match deviation (28+2 cells): tc>1 dc>0 (vs L0 tc1 dc0). litc<<L0 (matches cover bytes). lc varies (escapes). Full sums ≈B+small (over -26..+7). Terms: e.g., B02 b0 tc2730 dc2727 litc18 (vs 1/0/16385): sum16386 vs 16391 (-5). E23 b2 tc10406 dc10406 litc13: sum62449 vs 62454 (-5). Matches trade litc for tc+5dc, net near zero. Residuals small.
- NEG-FULL-OVER (B08 b1 -26, B12 b1 -2): litc savings exceed tc/lc/dc costs. B08 b1: d_litc-499 + d_tc+115 + d_lc+222 +5d_dc+130 = -32 vs L0 +6 → -26. B12 b1: -2008+280+350+1370=-8 vs +6 → -2. Largest residuals observed. Still bounded. No >50 majors.
- L5-A64 (B12): L1=L0 exact (no matches, enc75162 same), L5 deviates (tc98/281/491). Cause: L5 full hashed search at +1 + larger hashtable (2^21 vs 2^18) finds 9B matches at alph64 where L1 single-probe none. Level-dependence of match-find, not over formula.
- ABSORB-VS-SPLIT (D03,E13,E14): L1/L5 absorb 1blk where L0 splits 2blk. Cause: matches reduce sum (budget cost) so TEST2 absorb (w28+9>E) holds where L0 splits. E.g., D03 sum13957<B16384 over-2427 (undershoot) vs L0 b0 sum16391 over+7. Split decision content-dependent; over formula still holds (sum-B exact).

## Content-independence of over
- L0 COMP: over content-independent CONFIRMED. Same n → same splits/sums/overs/tots across alph2/4/16/64 (B01,B04,B07,B10 identical), seeds (E01 vs FA1 same enc4148; E05 vs FA2 28052; E07 vs FA3 43712), pos. 47/47 exact.
- L0 RAW: block TYPE content-dependent (alph256→RAW, alph<=64→COMP). over N/A when RAW. Threshold between alph64 (COMP, B10 enc75162) and alph256 (RAW, B13 enc100006). U-open: exact alphabet threshold? (alph128?).
- L1/L5: splits + sums content-dependent (matches). over (sum-B) still small on full blocks across alph2/4/16/64 (58/58 bounded). Value varies (-26..+7) with match density. Not content-independent, but bounded. Formula over=sum-B exact by def; over_full≈+6 (non-b0) holds within ±32 worst, ±7 typical.

## Unresolved
- U1 lc 257/258 boundary (SRC9-U3): not hit (all R either 9 or >=3615). Still open. Need n crafting R=257/258 final (e.g., E near w28-?).
- U2 rem<=39 cap branch (SRC9-U4): not reached (max tc/lc small). Open.
- U3 final!=full fringe (SRC9-U5): tiny RAW tails observed (ds9 RAW) but lc5 all large; fringe lc1 vs lc5 at R257/258 still open.
- U4 L9 scan (SRC9-U6): L0/L1/L5 only here (0xE00/0xE01/0xE05). 0xE09 untouched. Open.
- U5 Huffman contents / S5.3-step4 site (SRC9-U7/U8): untouched. Open.
- N1 narrow (SRC9-N1): b2/b3 COMP len equal despite ds+8 (fa 15660/15660). Seen again? E07 b2/b3 lens? (walk gives blen fo+10; E07 b2 fo? need byte lens; not checked). Still unproven, no action.
- N2 NEW: alph64→256 COMP/RAW threshold (B10 COMP 75162 vs B13 RAW 100006). Exact cutoff alphabet? Open (needs alph96/128 sweep).
- N3 NEW: tiny-tail RAW threshold (ds9 RAW; what max ds still RAW? ds3615 COMP D01 b1; ds? between 9 and 3615?). Open (needs small-n sweep).
- N4 NEW: B08 b1 -26 mechanism (why L1 undershoots full budget by 26 on alph16?). Root-caused terms, but parser reason (early stop? cap?) open. Needs budget-trace (not available black-box).
- N5 NEW: L5-A64 sensitivity (L5 finds matches at alph64, L1 none). Confirms S5.7.d hash sizing + S5.7.c search depth. Quantify threshold (alph48? 80?). Open.

## Files (tmp/overshoot/, no commits)
- PREDICTIONS.md (wave1 60-cell deck, pre-run). PREDICTIONS2.md (wave2 30-cell, pre-run).
- probe.c probe gen.py walk.py run_all.sh run_all2.sh run.log run2.log OVERSHOOT.md (this).
- A01-30.bin/.lz B01-15.bin/.lz C01-09.bin/.lz D01-06.bin/.lz E01-30.bin/.lz (90 cells, bins+lzs).
- Transcript: run.log (wave1 60), run2.log (wave2 30). Every cell: gen + enc/dec/match + walk JSON + human b-lines.
