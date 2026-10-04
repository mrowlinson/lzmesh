# DROP-r25-mL9-pert1 (P1/P2u2/P2u4 built IDENT 12/12 + PGO rc0 + -S decision-moving 166 fns)

lane: r25-mL9 | local box, no Air. memo ADD1 battery implemented verbatim
(P1 cold-split drain -> noinline helper; P2 _Pragma unroll_count 2 + 4 on the
ctab/put_l0 i+=8 loop). patchers tmp/r25mL9/patch/mk_pert{1,2}.py.

## vehicles (pins)

- pert1 490c650412a0a10951b1a451739e1496 (V0 + drain helper + call).
- pert2u2 725cecbf46c85bb21c1b2ac74641f31b / pert2u4 6d7edb81e82bdb17153f03f8cd41bc9e.
- twins (mk_pertlay.py): pert1-lay 76a21978... / pert2u2-lay 4eecbfb6... /
  pert2u4-lay 399af930... (pad appended verbatim).
- scripts: r25ab-pertpre.sh ef128afe... / r25ab-pertgate.sh fcf1bfb1... /
  r25ab-pertlay.sh 808e1d67... (sh -n clean, VEH 3-way pinned).

## gates (prescreen reqs: IDENT + units + smoke + -S)

- builds: warn0 x3. PGO builds rc0 x3 (2 known warnings each).
- IDENT 12/12 x3 vs tip (cli enc, 3 corpora x 4 levels).
- profdatas: pert1 8e3743cd / pert2u2 == pert2u4 82ef726b (pragma invisible
  to profile counters; codegen differs by pragma as designed).
- -S (normalized, vs veh-PGO): ALL move 166 fns (profile-summary-global).
  P1: r2_emit_write -434 (3544->3110, anti-bloat as designed), u37_parse
  inline flips (bzero 8->6, i4_windows 3->5 — REAL decision flips).
  P2u2: r2 +986 (4530). P2u4: r2 +1942 (5486). diet-class+ confirmed.
- units x2 + smoke x2 + tiers per variant: RUNNING (prescreen needs
  units+smoke; gate needs tiers PASS).

## P2 count pick (DROP-pert2 will file)

- memo asked (msg): pick u2 (conservative, +986) or u4 (aggressive, +1942)?
  default u2 if dark. unpicked file never burns. mechanism note: u2/u4 share
  a profile; the r2 delta is pure pragma codegen.

## consumes

- ANSWER-1 ADD1 (P1/P2 spec + battery) | DROP-layS1/dietS1 (decision-moving
  bar) | local T0 PGO builds x3 + -S census | PRE-REG v3 (pert track).
