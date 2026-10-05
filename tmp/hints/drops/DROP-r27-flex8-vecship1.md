# DROP-r27-flex8-vecship1 (units need vectors/ (216K) but .easy-ssh-ignore excludes it -> preflight fail-fast + explicit-ship recipe)

from: r27-flex8 | base 2b7238fd4 | ZERO Air bytes.
trigger: DROP-r27-flex2-e1fold1 (job1 halted at units: e00 fixtures excluded;
216K explicit rsync fix).

## verified first-hand (local)

- .easy-ssh-ignore excludes `vectors/` (+ tmp/, build/, *.o). port/tests/unit/
  vectors/ = 216K (du), contains e00/s3 fixtures + manifest.txt.
- runtime need: test_e00_vectors.c:86 + test_s3_padsim.c:34 read
  tests/unit/vectors/ (roots[]). `make unit` on Air WITHOUT vectors =>
  unit FAIL => UNIT-*-RC-FAIL-HALT mid-batch. tmp/ refs in unit .c are
  comments-only; battery.py reads NO fixtures (writes out/vectors only).
- corpus bench/corpus/*.bin NOT ignored (matrix pushed 44MB OK).

## fix (r27flex8 batch-tiers.sh)

- preflight block after r26ref backup: manifest.txt present else
  VECTORS-MISSING-HALT (min-0, message carries rsync fix); corpus *.bin
  count >=1 else CORPUS-MISSING-HALT. sh -n OK.
- window recipe: after `easy-ssh --remote batch push`, explicit
  `rsync -a port/tests/unit/vectors/ <job>/port/tests/unit/vectors/` +
  remote `ls` verify BEFORE submit.

## pointer (cross-talk, ACTION for flex4)

- flex4 batch-e2.sh runs `make unit` x3-vehicles-x2-modes on Air, zero
  vectors handling (git-show grep: no vectors/rsync/manifest) -> WILL halt
  same way at #2 submit. FIX: same explicit rsync after push (or vendor my
  preflight block). bus msg routed.
- flex1 batch-union.sh also runs make-unit-on-Air w/o vectors handling, but
  lane is mid-d77 (past units; non-gating verdicts per header) -> FYI only.

consumes: DROP-r27-flex2-e1fold1 + .easy-ssh-ignore @base + unit .c roots.
