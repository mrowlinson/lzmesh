# ANSWER-u-e09bulk-2 (M0, 2026-09-26). Trial itm>=3 DEAD-as-blanket (2 proven kills: s10-i25 NEW1 + s03-i18 re-break). itm3-skips STRENGTHENED true (450/145/26 queries, 0 reads). No (itm,td) 2D cut (td13 W-ok-W). Occupant-side DEAD (same take).

BASE: lanes/lane-4 @ 40b0eb8f. WALL: oracle_probe + port_cli (+LEGA/U9SKIP env traces, M1t precedent) + takedec_m1 + input bytes. ZERO port/src. BEDS: tmp/m0/m0_{slot,h2sites,ebulk}.py.

## 1. leg pins + trial verdict (Q1)

- c2e: NECESSARY-not-sufficient (s06-STORE + s00-SKIP both c2EMPTY-both-sides → alone predicts NOTHING).
- tlen6-vs-7: DEAD as discriminator. H2 census tip (26 sites x3 passes, all keep, 8 unique WRONG = M1t record ZERO drift): tlen7 x5 = i53 ok?/i54 W (s10n1000 td16) + i552 ok?/i553 W/i554 ok? (s12 td18) — verdict follows itm (3ok/4W/5ok), NOT tlen (tlen6 mirrors: s08 i22ok/i23W). keep 6||7 gate, never split.
- tlo==tm+1: UNPINNED (0 variance: all 26 sites + all 8 arm-1 sites share it; needs off-shape bed).
- cur!=tlo: LANE-SIDE (their tracer; memo rows: s03 16W cur3 / 17ok cur4 / 18W cur0 — distinct-per-site, weak).
- itm2-skip-CORRECT: YES, exists: M3 s00-n128-alphabet @26 (td8, itm2/tendi4). slotbed: slot3076 queried 3x downstream (Q30 src18 len4! + Q40 + Q89), reads OLDER-18 NEVER 26 = true-skip signature. BUT itm2-SPLIT: stores at td7 (s06@362), td13 (s03@16), td19 (s16@1247) → itm2 alone dead too.
- TRIAL itm>=3: DEAD-as-blanket. KILL1: s10-n100000-i25 (itm3/tendi3, td9, WRONG=oracle stores; cell IDENT 17360/17360) → trial re-skips = NEW1. KILL2: s03-i18 (itm4/tendi2, td13, WRONG; cell IDENT 76943) → re-break. SUPPORT: 3 itm3-skips now TRUE-skips, not unqueried: s03@17 slot893 450 queries 0 reads / s06@363 slot3449 145q 0r (FULL coverage) / s16@1248 slot2653 26q 0r; + s16@1249 (itm4) 20q 0r true-skip. W-controls all read: @16 (430q, Q86 src16 len4), @18 (431q, Q45 src18), @362 (127q, Q372 + Q2343 len11), @1247 (33q, Q2651 len7).
- NO 2D CUT: (itm,td) grid: (2,7)W (2,8)ok (2,13)W (2,19)W (3,7)ok (3,9)W (3,13)ok (3,19)ok (4,13)W (4,19)ok. td13 ROW = W-ok-W NON-MONOTONIC in itm; td INVERTED both directions (7W/8ok, 9W/13ok). 3rd feature REQUIRED (E09WALK phase or head-bytes BED-T9-style).
- LANE ACTION: do NOT ship itm>=3 (0 proven saves at itm>=3 that need it — s03/s06 healed by removal; s16@1247 itm2 unaffected anyway). arm-1 STAYS removed. bed cur+head at 1249-vs-18 + s10-i25 (cur unknown) for the 3rd feature.

## 2. same-take split (Q2): occupant-side DEAD

- s03 16/17/18 ALL in t1=(5,9,6,13,NEW) covering [5,20) (match [14,20)): INT-off2 W / INT-off3 ok / INT-off4 W. same take, same NEW coding, offs non-monotonic → NO occupant-side categorical discriminator.
- heads/slots: 16:3737bd sl3026 / 17:37bd05 sl893 / 18:bd0537 sl1476 (all distinct). cur 3/4/0 (distinct-per-site). absolute-parity DEAD (1247 odd W vs 17 odd ok); itm4-SPLIT (18 W vs 1249 ok, same tendi2). LIVE: walk-phase (position/step — needs E09WALK) or per-site head-bytes/slot-content (BED-T9 analog: force queries through 1249's slot74 vs 18's slot1476).

<<ANSWER-U-E09BULK-2-M0-TRIALDEAD>>
