# ANSWER-y-divexp-1 (DIV FREE in takes-frame + bytes-frame; #115 visit-alive/serve-decline; twins priced)

LANE lanes/y-divexp (040e9f6f). BASE lane-4 @ c64ea926. TRIAL tmp/wt-y-divexp/port/port_cli (TC2N straight); STOCK same + LZMESH_WC_TC2N=0. ORACLE tmp/portrepo/oracle_probe. TAKES u_mb/mb_takes. BEDS tmp/hint-m1y/b1_divprice.py + b2_sched.py + b3_hold.py. ZERO port/src.

## ask-1: takes-frame DIV price — FREE (all diffs cascade-shape; +2 collapses to 0 on #115 fix)

- Trial s07-n4095: o2395/s2397/t2399 (gap 2->4), ntakes o686/s683/t684, sdiv573/tdiv511 (d-62), sfd[15,16,115..]/tfd[115..]. Single COMP blk (ds 4095 all sides): +2 lives inside block coding, not framing.
- 3216 serve oracle-EXACT under THIS base: takes M in [3320,3345] 6/6 identical both sides (3320/3324/3328/3333/3336/3343 + lens/dists); S==3216 serve (3336,0,3,120) both sides. 3216-region takes-div count: 0.
- #115: trial take@1263 None, from-S1193 [] (0 anywhere). Oracle from-S1193 sole (1263,0,3,70).
- Beyond-#115 census (trial-vs-oracle): over-serve 10 Ms [1918,2404,3515,3519,3553,3557,3628,3632,3636,4083]; miss 12 Ms [1263,2230,2400,2403,3472,3517,3521,3554,3630,3634,4082,4085]; same-M diff-shape 10, ALL run-only (same len/dist: 1278/1925/2234/2408/3479/3526/3560/3646 +2 more). Miss/over pair as adjacent re-routes (+-2: 3517/3521-vs-3515/3519, 3554-vs-3553/3557, 3630/3634-vs-3628/3632/3636, 4082/4085-vs-4083). Genuine class diffs: 1263-underfire + 1918-overfire only; rest = cascade realignment.
- BYTES-COLLAPSE arm (TR-L5 S-side edit, Q intact, lcp 3->5): trial takes o-shape len5 EXACT; bytes gap 4->0 (o2395/t2395); tdiv 511->337, fd 115->221. TR-L4: oracle takes len4, trial still None, gap 4->2 (partial). The +2 bytes-div is ENTIRELY downstream coding noise of the #115 miss: no load-bearing serve is broken. DIV FREE, bytes-frame proven.
- Verdict: DIV free. Ship-with-DIV costs nothing downstream that stores-more would not also heal (TC4-IDENT stands: b3 re-verified sha-ident s07+s11 on THIS trial binary, c4div 0/0).

## ask-2: schedule-gap check at tail #115 — VISIT ALIVE, serve-decline (schedule-gap class DEAD here)

- Oracle onset o-shape@1263: n*=1272 (framing-gated, 9 past Q). Trial onset: None (never at any prefix).
- At n=1272: oracle emits (1263,0,3,70) + (1272,6,2,70); trial emits (1260,10,3,549) then (1272,9,2,549) — trial's parse reaches THROUGH 1263 (takes both sides of it: 1260 before, 1272-term after) and serves len2 from d549 (its #114 dist, slot-sticky) where oracle serves d70 twice. Trial queries the region; it declines the len3 serve.
- KO value-independence 3/3: KO@1263 (vals 0/81/167) kills o-shape oracle-side, trial never-has 3/3; KO@S1193 same 3/3. Causal both positions.
- S1193-visibility census: oracle takes from S1193: 1 [(1263,0,3,70)]; trial: 0 anywhere.
- Verdict: NOT a schedule problem (port schedules through Q1263 and serves len>=5 from S1193 per lane TR), NOT finder-blind (TR-L5 served = finder CAN propose from S1193). Slot-vs-path CLOSED by memo-0 (ANSWER-y-s07small-1: SLOT-SHADOW (a), 9 lifts 563-5/810-2/1188-90, transplant 3/4, two-path dead). Memo concurs TR4/5 split reproduced independently (TR-L4 trial-None / TR-L5 trial-takes, boundary exact).

## ask-3: holdout twins pricing — both bytes-CONV, 0 takes-div

- s17-n65537 e09: gap 21->4, takes 14292->12637 (takes-conv, same-fd LAT [110..] both).
- s18-n65536 e09: gap 45->27, takes 14204->14655 (+451 same-fd lateral re-route, s04-class; bytes-conv rules).
- 0 takes-div on either (same-fd LAT / lateral, no new-firstdiv class). Ship-with-DIV downstream cost: none observed.

## verdict

DIV FREE (takes-frame 0-undivided + bytes-collapse 4->0 on single-take fix). #115 = visit-alive serve-decline (len3/4-specific), schedule-gap dead. Twins priced clean. Concurs lane verdict 040e9f6f.
