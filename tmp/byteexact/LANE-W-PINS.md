# LANE-W-PINS (wave-W F1 convergence pins, 2026-09-26). SHIP: L9-J4-back1 + L1-J4-long (3 flips, NEW 0).

BASE: lanes/lane-4 @ ea59f563. WT tmp/wt-w-pins. STYLE: caveman.
SCOPE: s06-n65536 e09 + s01-n100000sp e01 + s16-n9999 e09 + s11-n4097 e09 + s05-n65537 e09 + s09-n262144 e09.
DECONFLICTION: w-store owns query-pick/D3-continue + 6 e01 cells (Q-w-store-1/2). J4 = different layer (lazy-phase backext). s01 overlap disclosed: w-store D3-continue finds (33294,180) directly; this lane J4-long backextends to same take. Both knobbed; takes identical if both land (same bytes) — parent re-verifies merged.

## 0. SCORE

- full-4sel 12784 (seeds 0-16): 22 -> 19, NEW 0, all ENC_DIFF. HEALED exactly 3: s01-n100000sp e01 (6227 c8098ebe3e8862a7), s06-n65536al e09 (19827 8a94612823cc960f), s16-n9999al e09 (3292 17fd8ddb80b051a6). EVO 8 e09, ALL converging (len toward oracle; spot takes-verified, sec 4).
- holdout 3008 (seeds 17-20): 8 = 8, NEW 0. EVO 2 (s17/s18 e09, converging +49->+21, +73->+45).
- build 0 warnings; unit fail=0 (roundtrip 131/0, s3padsim 5/5, comp-roundtrip 90/0 + suites, xfails pre-existing).
- knobs: LZMESH_WPINS_L9J4=0 + LZMESH_WPINS_L1J4LONG=0 restore base byte-exact (6/6 pins p_sha == base findings).
- S4-GUARD: R748/R760 x e09/e05/e01 base-vs-patch IDENTICAL 6/6 (knobs-off control; e09 bank gap intact by design).

## 1. FIX (port/src/lzmesh_enc.c, +52/-2, 2 knobs default-ON)

- L9-J4 raw-back1 (LZMESH_WPINS_L9J4): J4 backext L9 leg, fires iff RAW backext==1. All other J4 gates unchanged (hash-only cur, !rep, litrun>=1, short len<40, dist+8<=pos, cap-7 + litrun cap). S4 withheld full L9 (R748-e09 847->844 back-3 early-fire); back1 gate blocks back3-class, S4-guard holds 6/6.
- L1-J4-long (LZMESH_WPINS_L1J4LONG): allow J4 for long takes on L1 (same other gates). Compensation for D3-shadow miss (w-store owns principled D3-continue); ship iff NEW 0 (battery: 0 NEWs).
- Drill aids kept env-gated (F1DBG precedent): LZMESH_WPINS_S2DBG=<pos> (S2 chain walk), LZMESH_WPINS_J4TRACE (J4 fires).

## 2. MECHANISM (beds tmp/wpins-beds/*.py; takes takedec_m1; mapping m0=base+cpos+run 0-based validated 713/713 s11 + 2778/2778 s01-blk0)

- TRIPLE late-start (Q-w-pins-1): o(lit L,len M+1,D) vs p(lit L+1,len M,D), same dist, same end, all exact-lcp: s01 t1146 (33294,180,17028), s11 t105 (1088,4,924), s06 t326 (1610,4,66). Port prefix sweep: port NEVER takes @C at any prefix 5/5 (pure finder miss, prefix-stable, not duel/framing).
- s01 root: D3-shadow (WPS2: head=16999 heq=0 hid=0 blocks 16266; keys C=0044000000000000 vs 16999=0000000000f20000, lcp=1). Q7-class (A-lane-4-7 NO-SHIP). J4-long: backext(33295,17028)=12/litrun1 -> (33294,180) FIX-EXACT.
- s11/s06: J4-shape; S4 comment cites s11-e05 twin fixed by J4 (o@1088L4d924). L9 leg was the only blocker. backext=1 both -> FIX-EXACT. s06-t326 was Q7/CLASS-K + DP-domain per memos (A-u-pins-2, A-v-e09bulk-2 route to e09bulk) — healed here via lazy layer instead.
- s16: J4 pre-empts lazy duel (WPJ4: fire@302 (3,111)->(301,4,111)=oracle; base lost duel to (303,4,7)). Bonus flip, same leg.
- s11 fires 7x ALL oracle-agreeing (1089 + 1887/2589/2641/2712/3250/4078, takes-verified). s06 fires 1x. s07 (EVO): 5/5 fires oracle-exact by pos.
- FALSIFIED: duel-loss (prefix-stable all 4), framing-kill (same take-idx from minimal n), content-collision (exact-lcp), s11-overfire-as-J4 (t157 separate class, below).

## 3. OPEN (handed to memo; untouched by this lane, SAME bytes as base)

- s11-t157 overfire (Q-w-pins-2): port EXTRA (1370,3,808), oracle 11 lits. Oracle NEVER takes@1370 (5/5 prefixes); port always (4/4). Atlas: 1370 = only pos with len>=3 in 1368..1372 ((3,828)+(3,808)); oracle takes len-3-d982 @1376 (len-3-far not price-rejected). Query-side decline class (A-lane-4-8).
- s05-blk1 early-cut (Q-w-pins-3): onset n*=49154 EXACT (o extends C32777 vs p cuts@49145+R9; oracle final cut@49141 deferred). Cutpos differs 4.
- s09-blk5 (Q-w-pins-3): blk0-4 byte-SAME 213377B; div blk5 only (off 213377, firstdiv +5, gap -12). Takes UNDEC both (takedec_m1 cpos=ds+3 all big blocks; tooling wall, memo takedec3).

## 4. EVO ADJUDICATION (all lane-SAME: single change, pre-merge, no interaction possible)

- full EVO 8 (all e09 len-converging): s03 (+23->+7, t823 healed J4-shape), s04 (+79->+29), s07-n4095 (+5->+2, 5 fires oracle-exact), s07-n65535 (+54->+17), s09-n16384 (-17->-14), s11 (+4->+4 bytes-moved, t105 healed), s12 (+58->+21), s13 (+82->+49).
- hold EVO 2: s17 (+49->+21), s18 (+73->+45). e09.
- w-store interaction surface: s03/s04/s07/s09/s12/s13 e09 = their paired cells. RE-VERIFY merged (their query-pick shifts takes under my J4 sites).

## 5. MAILBOX

- Filed: Q-w-pins-1 (triple) + Q-w-pins-2 (s11-t157) + Q-w-pins-3 (s05/s09). Quota 3/2.
- Consumed (framed + killed leads): A-lane-4-7 (Q7 NO-SHIP: s01#1146 rare-corner), A-u-pins-2 (s06-t326 CLASS-K handoff), A-v-e09bulk-2 (KEY discriminant; DP-domain s06), A-v-pins-1/2/3 (s11 duel bounds, staircase esc, L9-mid-sea), A-lane-4-8 (overfire query-side), A-S4-1 (L9-leg-withheld rationale + bank). No ANSWER-w-pins-* at commit (memo pending; cells flipped lane-side meanwhile).
- answers/ re-checked <=15min + after dead ends + pre-commit. PARTIAL touched hourly.

## 6. REPRO

make -C tmp/wt-w-pins/port -j4  # 0 warnings
python3 tmp/w-pins/wpins_probe.py  # 3 IDENT (main-checkout beds; branch copies tmp/wpins-beds/)
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe --port tmp/wt-w-pins/port/port_cli --out <dir> --seeds 17 --seed-offset 0 --selectors e00,e01,e05,e09 --tier full  # 22->19 NEW 0
holdout: same --seeds 4 --seed-offset 17  # 8=8 NEW 0
knob-restore: LZMESH_WPINS_L9J4=0 LZMESH_WPINS_L1J4LONG=0  # 6/6 base bytes
S4-guard: R748/R760 recipe (sec, seed 11, gap 80) x e09/e05/e01 base-vs-patch IDENTICAL
