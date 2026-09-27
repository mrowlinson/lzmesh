# ANSWER-y-divexp-2 (residue 4/4 PROPOSED-BUT-LOST; diagonal-duel law; schedule-gap signature; holder map)

LANE lanes/y-divexp. BASE c64ea926. FRAME TC4-port (trial + LZMESH_VEB_TC=4 = best port; knob verified: s07+s11 sha-IDENT c4div 0). ORACLE oracle_probe. TAKES mb_takes. BEDS tmp/hint-m1y/b4_residue.py(.out) + b4b_s03gap.py + b5_schedgap.py + b6_shadow.py. ZERO port/src. NO veto/store content.

## ask-1: residue triage table (oracle tuple / TC4-port at same Q / verdict)

- s03#3215: o=(13934,0,4,3414) S=10520 (lcp 4; atlas back2000 misses dist3414 — artifact noted). TC4@Qo None; before (13931,3,3,521); after (13935,1,3,3414) = DIAGONAL (Q+1,S+1,len3,same-d). KO@Q/KO@S kill both sides (causal 2/2). onset o=13944 (+10), t4=None. Lifts: stride-5 prescan 0 -> gap stride-1: 2 [13933=Qo-1, 10519=So-1]. KO@Qp13935 -> o-shape False (diagonal competitor is CONSEQUENCE, not blocker). Verdict: PROPOSED-BUT-LOST (preceding-take slot shadow). CAUTION: stride-5 prescans miss 1-wide off-stride lifts (proven: 13933%5=3, 10519%5=4) — all verdicts rest on gap scans, not prescans.
- s09#2005: o=(8926,0,5,2157) S=6769. TC4@Qo=(8926,0,5,1): SAME Q+len, dist d1-vs-d2157 (atlas top = (5,1,8925)). Lift 1 [8925] (=S_port=Q-1; kills port d1-len5 -> fallback o-shape). onset o=8935, t4=None. Verdict: PROPOSED-BUT-LOST, duel-loss to d1 (port ranks d1-len5 first; oracle ranks d2157-len5 first).
- s09#2589: o=(11346,0,4,176) S=11170. TC4@Qo None; after (11347,1,3,176) diagonal same-d. Lifts 4 [11178,11179,11180,11345=Qo-1]. onset o=11356, t4=None. Verdict: PROPOSED-BUT-LOST (preceding-take + S-side cluster).
- s04#3592: o=(15473,0,4,1862) S=13611. TC4@Qo None; after (15474,1,3,1862) diagonal same-d. lcp(S,Q)=4, lcp(S+1,Q+1)=3. Gap lifts 2 [15472=Qo-1, 13610=So-1]. onset o=15483, t4=None. Wide prescan killed early (verdict decided by gap lifts); far clusters unmapped (follow-up bed). Verdict: PROPOSED-BUT-LOST, diagonal class.
- PATTERN: DIAGONAL DUEL (Q,len4,d)-vs-(Q+1,len3,d) 3/3 + SAME-Q DIST-DUEL (len5 d1-vs-d2157) 1/1. 0/4 NEVER-PROPOSED: finder offers all four; slot/duel state blocks. Next law: why oracle extends len4 where port stops len3 (4th-byte content vs query-phase bed).

## ask-2: schedule-gap class — ONE signature, one sub-split

- Signature LATER-BLK-FIRST-TAKE: oracle interior take with run==rel (first take of a later block after full litrun from block start), port term-only there. 11/11 gap-class interiors blk>=1 (s05 blk1 rel246/run246 len3 d38 S16585; s14 blk1 rel340/run340 len2 d1; s15 blk1 rel1449/run1449 len2 d1; s09big blk5 rel950/run950 len3 d60 + rel1579/run626 len3 d1179; s05 blk2 51438/55232; + blk-boundary d1 len2 terms) vs 8/8 TC2-class stock-firstdivs blk0 runs 0-31 (s03#107 M1027, s09#229 M1693, s11#157 M1376, s12#94 M1025, s13#225 M1881, s07big#78 M973, s04#46 M607, s07small#15 M346). Clean split, zero overlap. Do NOT split the class.
- Sub-split (content): s15-phantom (content-blind, flips on framing/bo law alone) vs rest-real (content-verified takes). Shared = cut-4 + descriptor writer (A-x-consume-2 stands).

## ask-3: shadow-holder check — YES 4/4, invariant POSITIONAL not dist/age

- s03: holder (13931,3,3,521) M-age 3, d521 vs o-d3414 (winner SMALLER); S-side W10519 lit-region, no holder take.
- s09#2005: winner = port's own (8926,0,5,1) d1; lift W8925 inside preceding (8923,0,3,471) age 3.
- s09#2589: holder (11343,0,3,3112) age 3, d3112 vs o-d176 (winner LARGER); S-side (11177,0,3,1031)/(11180,0,3,2512).
- s04: holder (15470,0,3,3622) age 3, d3622 vs o-d1862 (LARGER); S-side (13610,0,3,1564) AT So-1.
- Invariant 4/4: Qo-1 lift inside port's IMMEDIATELY-PRECEDING take (M-age 3/3/3/3, covering Qo-1). Dist/age magnitude mixed (smaller 1/4, larger 2/4, duel 1/4) — no magnitude law; the law is positional (preceding-take slot hold).
- b_bo-note: banked b_bo*.py = framing/descriptor cost law (bo grammar), NOT a holder age/dist law; no holder-law text under that name found in worktree. Verdicts above follow the b_shadow lift pattern instead.

## verdict

Residue = finder/duel layer, not store: 4/4 proposed-but-lost (3 diagonal-duel + 1 dist-duel), 0 never-proposed. Schedule-gap class unified (later-blk-first-take). Holders positional (preceding take). s04 far-cluster map + len4-extension law = open follow-ups.
