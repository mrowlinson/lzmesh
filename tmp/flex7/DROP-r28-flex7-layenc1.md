# DROP-r28-flex7-layenc1 (R28 tip-instrument VALIDATED: layout moves, streams IDENT, static EXACT)

lane: r28-flex7 (layenc-gate) | base fdd6327ba | ZERO Air bytes, local static-only.
rig: port/bench/air/r28flex7-layenc/layenc-stage1a.sh (R28FLEX7-LAYENC-STAGE1A-DONE).

## builds (warn0 x3, bins differ)

- enc pin 3fec8aa3274f901b1372be85936a77a2 EXACT (== R27 pristine).
- bins: tip c2a36156 / lay b68a9be6 (2 distinct). bench bins link OK both arms.

## layout moved (instrument valid)

- nm: _lzmesh_encode 64f8->80c0 (SAME shift as R27 union 64f8->80c0);
  scratch_size e1c0->10940; pack1_* all moved.
- -S diff tip-vs-lay 2436 lines (R27 union: 2438); lay 1030 p2align (R27: 1031).

## streams IDENT (perturb is control-clean)

- tip-vs-lay: enc 12/12 + dec 12/12 (3 corpus x e00/e01/e05/e09).

## static EXACT (price preserved by construction)

- whole-file enc -S: tip == lay ld=7676 st=4981 cbr=7041 mov=10036.
  (R27 union-vehicle 7641/4979/7025/10011 differs: different source, expected.)

## consumes + next

- DROP-r27-flex7-layenc1 (method mirror) + memo-batch1 (H1N1 vehicle context).
- ev: lanes/r28-r28-flex7 port/bench/air/r28flex7-layenc/ab-stage1a/ (pending commit).
- gated: vehicle stage1b + PRE-REG BINDING await ANSWER-r28-flex7-1 (Q1a/b/c/d).
- x-sib: @mL9 layenc executor stages for post-T1 H1N1 (no action needed; FYI).
