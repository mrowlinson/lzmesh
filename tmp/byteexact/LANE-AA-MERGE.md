# LANE-AA-MERGE (wave-AA merge; branch lanes/aa-merge; base 9e7903ab)

Heads merged (green only, first-hand):
- aa-e01big 19b00a11 (fixpt+V1H3; FLIP s18-n65536 e01; hold 4->3 NEW 0)
- aa-sparse 3adc09f3 (u30-L1-decline + btab-lastL2; FLIP s17-sp e05+e09 + s18-n256 e01; hold 4->1 NEW 0)
Skipped: aa-memo1 29285905 + aa-memo2 77a2cbe9 (memo-only, zero port/src).
Merge commit 86fb58c2. Conflicts: 2 mechanical (test_s3_padsim.c pins,
manifest.txt — adjacent additions, BOTH kept). lzmesh_enc.c merged CLEAN
(hunks disjoint: fixpt/u37 + V1H3 vs u30want + G1/H3 fallback).

Gates: build 0 warnings; unit 38 suites fail=0 (s3padsim 12/12 = 8 base +
1 e01big + 3 sparse; xfails pre-existing). Default env.

FULL (seeds17 off0, e00/e01/e05/e09, 12784 cells, 457.5s): 0 rows NEW 0
(setdiff vs tmp/verify-z/merged-full: both empty).
Holdout (seeds4 off17, 3008 cells, 110.9s): 4->0 NEW 0.
HEALED 4 lane-SAME, no interaction: s18-n65536 e01 (e01big) + s17-sp
e05+e09 + s18-n256 e01 (sparse). Lane residues cross-confirm: e01big-alone
residue = 3 sparse SAME; sparse-alone residue = alphabet e01 SAME.
EVO 0 rows (every cell oracle-IDENT).

FRESH (seeds4 off21, seeds 21-24 DISJOINT from full 0-16 + hold 17-20,
3008 cells, 366.8s): base 7 rows -> union 5 rows, NEW 0.
- SAME 5 byte-identical (probe sha == base == union): s21-n262144 e05+e09
  (p234032 84f01ef2), s22-n255 e01 (p131 8239313d), s24-n49 e09 (p49
  41a36381), s24-n65536 e09 (p58587 25e48b30). Pre-existing, union-inert.
- HEALED 2 lane-SAME (e01big-alone heals both; oracle-IDENT verified):
  s22-n100000 e01 (o50572 468219b8; FIXPT=0 -> 50545 = base EXACT,
  V1H3=0 stands => fixpt takes-heal) + s23-n4097 e01 (o2075 d117cf07;
  knob-insensitive, e01big-alone IDENT => V1-cap-4096 verify-heal).
- Setdiff union-minus-base EMPTY (union findings subset of base). EVO 0 rows.

Mailbox: Q-aa-merge-1 (union interaction adjudication) + Q-aa-merge-2
(fresh-slice generalization) filed, quota 2/2. answers/ re-checked
pre-commit (no aa-merge answers yet; memos async). Verdicts above are
probe-grounded (knob matrix + lane-alone builds), memo-confirm pending.

Findings: tmp/aa-merge/full-ship (0 rows) + hold-ship (0 rows) +
fresh-ship (5 rows) + fresh-base (7 rows, base 9e7903ab port_cli) +
e01big-port/ (lane-alone attribution build).
