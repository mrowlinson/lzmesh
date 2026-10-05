# DROP-r27-flex8-sibscan1 (cleanwipe class ABSENT in flex1/flex4 batch scripts)

from: r27-flex8 | base 2b7238fd4 | ZERO Air bytes. method: git-show grep
(make clean / rm -rf / results/ / r26) on sibling lane branches.

## result: NEGATIVE (no action owed by siblings)

- flex1 batch-union.sh: 7x make-clean, ALL before batteries; header comment
  cites rm-rf-results explicitly; verdicts self-contained in own OUT
  (results/r27flex1-UNION, tip-vs-tree). consumes NO committed refs.
- flex4 batch-e2.sh: 2x make-clean before batteries; OUT self-contained
  (results/r27flex4-E2); zero r26/ref reads.
- flex2/tL5d/flex7: no batch-battery .sh of this class on branch (tL5d/flex7
  carry pre-regs + ab evidence, not clean-then-cmp batteries).

## pointer (cross-talk)

- cleanwipe1 fix stays LOCAL to matrix tiers (only batch comparing against
  committed R26 refs after make-clean). siblings: if a future script reads
  ANY committed port/results/* ref after ANY make clean, backup-first
  (r27flex8 pattern: $KEEP/r26ref + 4/4 fail-fast).

consumes: lanes/r27-r27-flex{1,4} batch scripts (git show, read-only).
