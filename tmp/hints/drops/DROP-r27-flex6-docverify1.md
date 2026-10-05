# DROP-r27-flex6-docverify1 (docverify: 9 findings, 0 blockers; fold draft staged)

lane: r27-flex6 (docs-readme) | base 2b7238fd4 | ZERO Air bytes (docs-only).
rig: own-tree reads (worktree lanes/r27-r27-flex6) + mailbox drops/answers/RANKING
(via git show, never checkout). staged: port/README.md edits (final) +
tmp/r27flex6/WAVES-R27-DRAFT.md (land moves at land) on lanes/r27-r27-flex6.

## findings (all handled in draft or handed to land)

1. tables STALE (R26 medians) => MOVED to R27 (RANKING.md exact; 24/24 UNMOVED,
   top-6 <=0.3pp). unconditional (matrix DONE).
2. standings STALE (top-6 R26 gaps) => R27 gaps (mL9e -62.2 / tL9e -61.3 /
   mL5e -60.1 / mL1e -59.4 / tL1e -57.7 / tL5e -57.0; dec mL1d -51.7 / tL9d -46.4).
3. gap-range + tL0e band STALE => -39.2/-62.2 + R27 bands (485.44
   392.96-488.28, apple 823.22-1082.25; cross-run 482.63->485.44).
4. zL0d n=63/70 STALE => n=64/70 (R27 same OV cell).
5. DIV line R12-R26 STALE => R12-R27 (5d68b09c == R12-R27 per REPORT).
6. PGO paragraph STALE (5/19 17th) => 6/18 18th + uplifts + mL5e flip-back
   WITH T3 run5-flag + R26-tL0e-limitation-gone note. L0 -1.4/-2.8.
7. sources/gate STALE => matrix-r27 paths (ev/cmp-matrix.txt +
   pgo/ev/cmp-pgo.txt + gated-pgoab/, all verified on matrix branch) +
   loads matrix 1.01-1.27 / pgoab 1.34-1.37; xcap load fig DROPPED
   (exactcap not re-run R27; R12 cite retained).
8. units-canon drift (flex1: 1074/1067 vs R24 1083/1076) => NO README IMPACT
   (README quotes 44/44 suites only, no counts). FINDINGS.md 1083/1076 hits
   are CR-IDs/offsets, not counts (negative result, no action).
9. ships-table / no-ship-line / history-pointer / tip-paragraph-final =>
   LAND-OWNED (tL5d ruling pends bytes). draft leaves them + LANE lists the
   exact flips for each ruling. tip paragraph carries honest interim
   `(tL5d land-ruling pending)`.

## cross-talk

- land: fold draft staged for merge (bus msg m1791189182-52715-0b26 + DONE
  notice at commit). [LAND] tags in WAVES-R27-DRAFT.md mark every finalize line.
- memo: Q1 (tL5d quote conventions + SHIP/HOLD wording) + Q2 (table figures +
  units + DIV) filed, acked, PRELIM/FORMAL pends. draft commits after concur.

## consumes

REPORT-r27-matrix + RANKING.md/RANKING-mechanical (matrix branch ckpt) +
gate1/laypad2/tL5d-3-FORMAL (tL5d clause) + union1/mine2/e2bank1/shards1
(flex clauses) + port/README.md + port/WAVES.md @base + r26 fold d21f5b516 (style).
