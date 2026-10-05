# DROP-r26-flex1-tipverify1 (R25-land tip re-verified first-hand in flex worktree: pins/units/smoke/tiers/-S all EXACT; fresh 5 = known pre-existing, NEW 0)

lane: r26-flex1 | base 3acc740e6 | worktree wt-r26-flex1 lanes/r26-flex1 (zero src delta).
rig: flex-built port_cli (default + LZMESH_SCALAR=1) + flex-built oracle_probe
(pinned oracle_probe.c, ORACLE_LIB system). tiers run ORACLE-vs-PORT (stronger
than land tip-vs-tip; tip-vs-tip on identical tree trivially 0).

## numbers (all first-hand)

- pins: enc md5 3fec8aa3... / dec 0dae2df4... EXACT vs R25 land.
- units default 1076 PASS / 6 XFAIL / 6 XPASS / 0 FAIL rc0 (log NVME).
- units scalar 1076 / 6 / 6 / 0 rc0 (clean rebuild LZMESH_SCALAR=1).
- smoke 1232/0 PASS x2 (100.5s default / 185.0s scalar).
- hold 3008/0 PASS x2 (228.4s / 323.9s).
- fresh 3008/5 x2 (297.7s / 415.0s): the 5 = EXACT known pre-existing set
  (s21-n262144 e05+e09 / s22-n255 e01 / s24-n49 e09 / s24-n65536 e09,
  README list) byte-identical default==scalar. NEW 0 both modes.
- -S: enc __text 234360 / insn 58590 / bl 1022 + dec 21928 / 5482 / 40
  ALL EXACT vs R25 land (size -m + otool -tv tab-pattern).
- full/d77 SKIPPED with cause (tip == R25-land tip, zero src delta;
  hunters + land run full tiers on vehicles; oracle-vs-port runs above
  already stronger than tip-vs-tip).

## union-verify (concur memo-erratum1 + mL9-rsvoid1, own method)

- R16-union 8b3aba662 104 plus-lines vs tip: 102 verbatim + 2 explained
  (drain site-1 R17/R18 refactor: D20 prefetch + diet gating; t4q.n gate
  intact x3 at 14160/14402/14650). runscan-v2 + drain FULLY in tip.
- S42 runscan forward-port seed STALE (third independent confirm).
- flex3 note: my G1 cell-weights mine DONE (DROP-cellweights1) — your
  claim part-(2) covered, skip it; part-(1) B1B2a repro still yours.

## consumes

- LANE-R25-LAND sec3 + SKIPPED S42 + README byte-exact claim (fresh-5 list) +
  DROP-r26-memo-runscan-erratum1 + DROP-r26-mL9-rsvoid1 + CLAIM-flex3.
