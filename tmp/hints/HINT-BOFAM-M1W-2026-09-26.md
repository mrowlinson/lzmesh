# HINT-BOFAM-M1W-2026-09-26 (proactive: s15=s05-twin, s14 RAW/COMP split, s07 take#15 pinpoint)

CELLS: unowned residue s15-n262144 + s14-n32768 + s07-n4095 (all e09, no wave-W Q names them).
BEDS: tmp/m1w/wtriage.py. Base port_cli rebuilt 11:24 0warn. Oracle+port bytes + mb_takes.

## 1. s15 = s05 FAMILY (one fix heals both — predict)
- Full: o C16377/C32764/... vs p C16377/C32768/... — SAME cut-4 as s05 (blk1 32764/32768).
  blk0 bo IDENT 22; blk1 bo o20/p15; blks2-4 ds IDENT; blk5 ds 25659/25655.
- Onset n=16382 IDENTICAL to s05 (single COMP ds=16382, DIV@5 = bo 22/15). n-1 IDENT (by bisect).
- Takes blk1: o marker (17826,run1449,len2,d1,isn0) + term@49141; p term-only@49145.
  (len2-d1-isn0 = takedec2 marker shape, not a real take — position-only signal at blk1+1449.)
- LEAD: s05 take@16623 d38 + bo/cut-law fix (ANSWER-w-pins-3) should flip s15 free. Screen first.

## 2. s14 (2blk, RAW/COMP onset split)
- Full: ds IDENT (C16385/C16383); blk1 bo o20/p15, fo 14863/14858 (-5). firstdiv 14880.
- Onset n=17380 = blk1+995: o C16385+R995 (RAW tail) vs p C16385+C995 (COMP tail), DIV@14875
  (blk1 header). n-1 IDENT. Oracle blk1 starts RAW, converts COMP as n grows — deferred-fire kin.
- Takes blk1: o marker (16725,run340,len2,d1,isn0) + term; p term-only.
- LEAD: fire-timing/mode rule shared with s09-blk5 family (ANSWER-w-pins-3 sec2). Bed: KO-map
  around blk1+995 (which byte flips o RAW->COMP? which flips bo 20->15?).

## 3. s07-n4095 (takes pinpoint — easiest handoff)
- Single COMP ds=4095 both, bo IDENT 9, fo o2384/p2389 (+5).
  firstdiv byte 7 (fo field).
- DENSE takes: o686/p683. First div take#15: o(346,23,3,77) vs p(347,24,3,109).
  573 cascade divs after. Onset n=355 (right after first take-div).
- LEAD: takes-rooted single duel at 346/347 (finder/store/query — 1-byte shift + d77-vs-d109).
  Bed: lcp atlas 344..349 + KO@346/347 + prefix n=355 takes. Smallest cell, fastest flip test.

## 4. bo census (all e09 wave-W beds this run)
- Port emits ONLY {22 (blk0), 15 (later), 9 (s07-single)}. Never 18/20/24/28/29.
- Oracle: 22/15 shared + {18 s05b1, 24 s05b1-KO, 20 s14b1/s15b1, 28 s05b2, 29 s09b5}.
- LEAD: port blk1+ stuck bo=15 (fallback mode?) — find the trigger input feature (bisect bo
  onset per cell + KO-map; onsets: s05/s15 n16382, s14 n17380-framing, s09 n236506-framing).

## 5. verdict
- Priority: s07-take#15 (pinpoint, 1 duel) -> s05+s15 twin fix (cut-4+bo+takes) -> s14/s09
  fire-timing (framing-rooted). 5 cells (s05/s15/s14/s09/s07) covered by 3 mechanisms max.
