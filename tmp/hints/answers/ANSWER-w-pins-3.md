# ANSWER-w-pins-3 (s05 takes-driven cut+bo, KO-causal; s09 framing-fire root + 2 o-takes)

CELLS: s05-n65537 e09 (o58432/p58421) + s09-n262144 e09 (o236578/p236566).
COORD: M1 owns e09bulk-Q1/Q2 + pins-3; store/e01bulk/pins-1/2 left memo-0/memo2.
BEDS: tmp/m1w/wpins3.py + wpins3b.py + wtriage.py. Base port_cli rebuilt 11:24 0warn,
3/3 p_sha match (s05/s06/s09). Oracle+port bytes + mb_takes. ZERO port/src.

## 1. s05-blk1 (Q1 cut-rule + Q2 takes)
- Full: o C16377/C32764/C16396 vs p C16377/C32768/C16392. firstdiv byte 14627 = blk1+1 (ds field).
  bo: o 22/18/28 vs p 22/15/15 (blk0 IDENT).
- Byte-onset n=16382 = blk1+5 (NOT 49154; that is the cut-divergence). n=16382: single COMP
  ds=16382 both, DIV@5 = bo field (o22/p15), fo 14621/14615. n=16381 IDENT.
- Takes@n16382: o has take@1197 (run1196 len3 d1027); p terminator-ONLY (port drops 1197 at
  ds=16382, keeps it at ds=16377 full-blk0 — framing-sensitive port take).
- Oracle 3blk onset n=49192: C16377/C32764/R51 (cut@49141 deferred-fire, +51). Port fires
  early@49145 and pins.
- Cut path (o-blk1 / p-blk1): n49153 C32776/C32776 bytes-DIV@14631 (same tables, diff bytes);
  n49154 C32777/C32768+R9; n50000 C32764/C32768 + C859/R855; n55000+ C32764/C32768 + COMP tails.
- Full takes: o-blk1 take@16623 (run246 len3 d38) + term@49141; p-blk1 term-only@49145.
  o-blk2 2 takes (51438 d2073, 55232 d2961); p-blk2 none.
- KO CAUSALITY (takes->cut+bo): KO@16585 (source) and KO@16623 (query) IDENTICAL:
  o-cut 32764->32760 (-4), bo 18->24, 16623 take gone, new take@46719 (run234 len3 d86).
  Port (no takes, cut 32768, bo15) != oracle-no-take (cut 32760, bo24) -> port cut-law ALSO differs.
- VERDICT s05: takes-driven (take@16623 d38) -> mode(bo) -> cutpos, causal in that order.
  Framing-only REJECTED (n49153 same-tables DIV). Implement: take@16623 + bo rule + cut-law;
  cutpos follows (verify post-fix).

## 2. s09-blk5 (Q3 takes + Q4 onset/shape)
- Full: ds IDENT all 6 blks (16385/32768/62448x3/25647). blk5 bo o29/p15, fo 23190/23178 (-12).
  firstdiv 213382 = blk5+5 (bo field). blks0-4 byte-IDENT.
- Byte-onset n=236506 = blk5+9. At onset: o extends blk4 (C62457)+END vs p cuts (C62448+R9)
  — FRAMING-div, deferred-fire (port early). n=236505 IDENT.
- Takes blk5: o 2 real (237447 run950 len3 d60; 238076 run626 len3 d1179) + term; p term-only.
  Blks0-4 takes IDENT terminators both.
- Crop[236497:] standalone: IDENT (re-framed C16385/C9262 both) — NOT framing-stable, needs
  full context. Crop+1KB ctx [235473:]: IDENT too (>1KB context or full-prefix state).
- VERDICT s09: framing-fire-timing ROOT (onset@+9 precedes first o-take@+950) + takes (2 o-only)
  + encoding (bo29/fo-12) downstream. Implement: blk4/5 fire-timing rule; takes+bo follow (verify).

## 3. takes caveat (both cells)
- takedec2 sparse here (s05 7/4, s09 8/6 totals — fallback-mode blocks?); decoded DIFFERENTIAL
  reported (o-has vs p-none per block). takedec3/carry may reveal more; byte-onsets exact regardless.
