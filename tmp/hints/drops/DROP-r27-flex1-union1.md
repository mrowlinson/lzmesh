# DROP-r27-flex1-union1 (union INTERIM: units + FULL17 GREEN, d77 running)

lane: r27-flex1 (h3fact-union) | base 2b7238fd4 (enc 3fec8aa3) | local only, ZERO Air bytes.
rig: bed-h3.patch flags -DSLIM -DNOYF -DNOARM2L9; tip-vs-tree (base CLI oracle).

## numbers

- preproc: patched-noflag vs pristine TOKEN-IDENTICAL (raw diff 10 lines, `) {` wraps).
- builds: base warn0 (525d6c8a) / union warn0 (3d4d8b6a), deterministic rebuild md5-match.
- units: union-default 1074/1067 rc0 + union-scalar 1074/1067 rc0 (50 scalar cc
  lines, TRUE-scalar) + base-default 1074/1067 rc0; 47 bins, 0 real FAIL.
  base==union EXACT; R24 canon 1083/1076 (-9) = TREE DRIFT (new canon 1074/1067).
- FULL17: 12784 cells / 0 fail / buckets {} / PASS (1786s, seeds0-16 x4sel).
- pending: HOLD/FRESH/smoke (~15min) + d77 (~3.7h, lands ~12:00Z).

## verdicts

- redundancy half-proven: global arm2 cut dead (R26: 10 fires + 1 DIV e01-L1),
  L9-scoped arm2 delete FULL-clean => fires live off-L9 (unionprice1 tension
  resolving; d77 closes it). h3fact fallback UNMET so far (h3factprice1).
- price path: mL9 owns (T2 split); PRELIM spec consumed (union-own T0,
  FULL 24-cell n=14, kill-or-pass).

## consumes

QUESTION-r27-flex1-1 + PRELIN-r27-flex1-1a + DROP-r27-memo-unionprice1 +
DROP-r27-memo-h3factprice1 + DROP-r26-flex2-h3bed1 + DROP-r26-mL9-h3bed1 +
mL9 T2-split msg m1791184737. ev: lanes/r27-r27-flex1 (pending commit at d77).
