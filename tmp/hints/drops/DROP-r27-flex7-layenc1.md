# DROP-r27-flex7-layenc1 (enc-side perturb instrument VALIDATED: layout moves, streams IDENT, static EXACT)

lane: r27-r27-flex7 (layout-perturb) | base 2b7238fd4 | ZERO Air bytes, local only.
rig: port/bench/air/r27flex7-layenc/layenc-stage1.sh (R27FLEX7-LAYENC-STAGE1-DONE).

## builds (warn0 x4, bins differ)

- union vehicle regen from pins: pristine 3fec8aa3 + bed-h3.patch 402d7b59
  => enc-union.c md5 3860c43c == flex1 live value EXACT.
- bins: tip 9d7e2548 / union bf289359 / lay 7ff9c1df (3 distinct).
- bench bins link OK all 3 arms (Air-stage build half proven).

## layout moved (instrument valid)

- nm addrs shifted: _lzmesh_encode 64f8->80c0, pack1_bitmap 13814->16f00, etc.
- -S diff union-vs-lay 2438 lines; lay carries 1031 p2align directives.

## streams IDENT (perturb is control-clean)

- union-vs-lay: enc 12/12 + dec 12/12 (3 corpus x e00/e01/e05/e09).
- tip-vs-union: enc 12/12 + dec 12/12 (union byte-stable vs tip too).

## static EXACT (price preserved by construction)

- whole-file enc -S: union ld=7641 st=4979 cbr=7025 mov=10011;
  lay IDENTICAL all 4 (ALIGN = pure layout, zero instruction delta).

## consumes

- DROP-r27-tL5d-prereg3 (method mirror) + DROP-r27-tL5d-laypad1 (v1 lesson) +
  DROP-r27-flex1-union1 (vehicle) + DROP-r27-memo-unionprice1 (price).
- ev: lanes/r27-r27-flex7 port/bench/air/r27flex7-layenc/ab-stage1/ (pending commit).
- gated: timing PASS rule awaits ANSWER-r27-flex7-1 (Q1a/b/c).
