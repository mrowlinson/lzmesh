# LANE-P28-LAZY (LAZYPRE slot1x-ever diet: KILLED with proof)

lane: p28-lazy | base: lanes/lane-4 @feb1eaf1 (tip verified, drift 0)
branch: lanes/p28-lazy | box: LOCAL only (counts/bytes, load-robust; no Air)
TARGET: fixed-cost gap via LAZYPRE slot1x-ever (staged lz-gate 706:
prize 6,160 / frag 854, frag>0 cells)
evidence: tmp/p28lazy/ (mklz.py, sweeplz.py, countlz.py, roundtrip.py,
enc_lz.c, lz-gate.tsv, roster706.txt, roster769.txt, prize-main.tsv,
prize-h3/h2/h1.tsv, sweep-main.tsv, sweep-repro.tsv, sweep-769.tsv,
pilot30.*)
status: KILLED (global rule DIVs 4/706; sole byte-safe sub-shape is
unbounded-state + prize-void with text prize 0)

## 0. HEADLINE (kill, first-hand)

Own independent probe (own ever-held knobs from base sources at the
LAZYPRE-direct call site only, own byte compares, port/ untouched):
LAZYPRE slot1x-ever DIVs 4/706 gate cells — all alphabet n52-59, all
inside the SPAN slot1x-12. RECORD prize EXACT 706/706 vs the
independent lzfrag sim; OFF 0/706 + 0/769; repro 2/2 IDENTICAL;
roundtrip 4/4; frag-0 surface 0/769 (full 1475 covered). Per-site:
H3 {s32} / H2 {} / H1 {s73}; local-history == shared-history on all
shapes. H2-only is byte-silent on all 1475 but (a) needs unbounded
ever-held history (unimplementable cheaply; bounded micro form is
dead-listed) and (b) prize-void: 1,972 stores over 706 encodes
(~2.8/encode), text-256k prize 0 — zero gain on the diet target.
No variant built, no FULL gate spent, no Air. Prize EVAPORATED
(third diet pointer this week: 43.8M then 7.89M then 6,160).

## 1. Own LAZYPRE pin-sweep (not memo trust)

Probe: mklz.py patches base lzmesh_enc.c copies ONLY (port/
untouched): per-(array,slot,value) ever-held set (2M-entry
open-address hash, reset at each lzmesh_encode entry) gated by a
context flag set ONLY around the lazy-pre i5_direct call site
(pos, cs-lazypre in memo terms; if-arm braces preserve the else).
3 direct sub-sites: h3-small 3B / h2-big 5B / h1-big 7B, one shared
physical-slot history (+LOCAL per-site-history modifier).
0 warnings (-Wall -Wextra). Knob-off byte-identical to base
(OFF 0/706 gate + 0/769 frag-0 + 0/32 pilot incl. anchors).

Main sweep (sweep-main.tsv), 706 cells, base lz_base_cli vs lz_cli:
- LZ 4 / LZ-H3 1 (s32) / LZ-H2 0 / LZ-H1 1 (s73); OFF 0.
  Local variants IDENTICAL sets (H3l {s32}, H2l {}, H1l {s73}):
  cross-site repeats drive no DIV.
- ALL 4 DIV cells alphabet n52-59 (tiny-input overlap regime, same
  as SPAN-12) AND all 4 ⊆ SPAN slot1x-12 (s20/s21/s32/s73):
  LAZYPRE skips break only cells already fragile under SPAN slot1x.
- Non-monotonic (combined-only DIVs again): s20/s21 DIV under LZ
  but IDENT under every single-site rule. Union 4.
- LWW sound on the sim surface: 4/4 DIV ⊆ frag>0 by roster
  construction; 769/769 frag-0 cells IDENT under LZ (sweep-769.tsv).
  Frag overpredicts 854 reads / 706 cells -> 4 DIV (lossiest yet).
- RECORD prize per-cell EXACT 706/706 vs lz-gate.tsv (tot 6,160;
  attempted 11,832; encodes=1 all cells). Per-site prize:
  H3 1,972 / H2 1,972 / H1 2,216 (attempted 3,944 each).
  H3==H2 per-cell 706/706 (revisit signature); H1 +244 = same-pos
  h1/h2 big-slot collisions (mechanism §3).
- Text anchor prize 0 (cannot gate, as predicted); mixed128k prize
  47, IDENT under LZ. Roundtrip 4/4 (real re-encodes).

## 2. Why no variant (kill, not punt)

1. Byte-identity fails on the sized rule: 4 DIV > 0. FULL gate would
   burn Air to confirm; matrices adjudicate already.
2. Sole byte-safe sub-shape (H2-only, 0/1475) needs unbounded
   per-slot value history — unimplementable cheaply (P27 §2.4
   precedent). The bounded form (current-value micro) is on the
   dead list (respected, not rebuilt).
3. Prize-void: H2 1,972 stores / 706 encodes (~2.8/encode, ~ns
   against ms encodes — 3-4 orders below gated-timing resolution);
   text-256k prize is tot
...[truncated 2060 chars]