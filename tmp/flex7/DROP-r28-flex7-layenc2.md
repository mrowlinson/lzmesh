# DROP-r28-flex7-layenc2 (fncount calibrated on tip u37: counts IDENT, +140 lines = p2align)

lane: r28-flex7 (layenc-gate) | base fdd6327ba | ZERO Air, local -S read.
tool: fncount.py (R27 h3count.py verbatim) on ab-stage1a -S (plain -O2).

## numbers

- tip lzmesh_u37_parse: lines=19234 ld=2745 st=1186 cbr=1552 mov=2712 bl=332.
- lay lzmesh_u37_parse: lines=19374 ld=2745 st=1186 cbr=1552 mov=2712 bl=332.
- delta: counts IDENT all-5; +140 lines = p2align directives only.
- vs memo T0+PGO stock u37 (15483/2858/666/1238/209/2893): different
  compilation (-O2 vs T0+PGO), NOT comparable; bounds await Q1b.

## verdict

counter VALID on R28 tip (fn-level static-EXACT corroborates whole-file
EXACT from layenc1). executor static leg unblocked pending Q1b bounds.

## consumes

DROP-r28-flex7-layenc1 + DROP-r28-memo-batch1 (stock u37 reference).
