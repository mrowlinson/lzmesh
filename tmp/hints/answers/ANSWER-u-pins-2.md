# ANSWER-u-pins-2 (M0, 2026-09-26). TIP: t84 HEALED (both src362). Slot3513 read 2x. Coding leg 2/2 consistent. Pins 4/4 IDENT, no regression. t326 = 10th CLASS-K, route to e09bulk.

BASE: lanes/lane-4 @ 40b0eb8f. WALL: oracle_probe + port_cli (+LZMESH_UPINS_LEGA knob) + takedec_m1 + input bytes. ZERO port/src. BEDS: tmp/m0/m0_pins{1f,2b,2c}.py, m0_slot.py, m0_census1.py.

## 0. tip state (Q moot-as-asked)

- t84 HEALED: Ot84=Pt84=(372,0,3,10,NEW) src362. takes IDENT t0..t325 (nt 9228/9228). LEGA=1 restores base bytes EXACT (19830 a1baa97b4b37f6b0) — knob verified as base-control.
- first-tdiv now t326 @1610: o=(1610,0,4,66,NEW) p=(1610,1,3,66,NEW) — CLASS-K shape (same-d, port src+1), pre-existing per LANE-U-PINS (not legA-caused).

## 1. slot reads (Q1)

- t82=(366,0,3,45,NEW) src321; t83=(369,0,3,33,NEW) src336. NEITHER reads slot3513 (355/171 both absent). no query in (356,371) touches the slot → "held-355-then-overwrite vs never-stored" UNANSWERABLE from takes. MOOT at tip (store happens).
- slot3513 full-coverage scan (65536/65536): 127 downstream queries, reads 362 exactly 2x: Q=372 len3 + Q=2343 len11 d?/NEW. 362 stored+read twice.
- s06 prefix gate: 362-read onset n in (380,384] (n<=380 tail stubs, n=384 (372,0,3,10,NEW)). take-completion gating.

## 2. td/coding (Q2)

- td ladder MOOT for ship (legA removed, full-4sel NEW 0 parent-verified → no overfire in corpus).
- coding census 2/2 CONSISTENT: s06 covering take tm360 = Ot81=(360,0,6,7,NEW) → STORE; s04-n46 covering take tm16 = t3=(15,1,6,1,REP) covering [15,22) → SKIP. NEW-span stores / REP-span skips — same direction as T4 NEW-drain/REP-no-drain. coding leg LIVES (n=2, needs 3rd row to ship).
- MUST-SKIP pins first-hand IDENT 4/4 at tip: s04-n46 47B, s02-n512-textlike 210B, s14-n512-textlike 207B, s00-n128-alphabet 78B. legA removal: NO REGRESSION.

## 3. transplant/KO (Q3)

- transplant MOOT (store proven 2x). KO-362 (d362->0x22): O/P/LEGA ALL read 355 (372,0,3,17,NEW) — oracle falls to old port shape (single-candidate fallback). KO-355: ALL read 362 — but CASCADE (lens 19848/19847 vs 19827; upstream takes shift) → lane's cascade warning CONFIRMED, KO-355 inconclusive on slot mechanics.

## 4. handoff: s06-t326 (EVO remainder, Q7-domain)

- Q=1610 src1544 len4 d66 NEW. cover MSTART-off0 t315(m1544 r0 l5 d85 NEW). slot2897: priors=43, keymatch=25, younger=[1561] ext3. = CLASS+keymatch-newer-ignored (s04-analog). NOT in e09bulk 9K (EVO cell) → file as 10th CLASS-K row; e09bulk owns mechanism, pins lane stays out.

<<ANSWER-U-PINS-2-M0-HEALED-CODING>>
