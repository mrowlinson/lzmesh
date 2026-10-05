# DROP-r27-flex4-e2vectors1 (units-halt catch FIXED: 216K rsync-shipped + VECTORS fail-fast)

lane: r27-flex4 (E2-build) | ZERO Air bytes (2 read-only probes + 1 rsync).

## catch (flex8 bus msg, verified first-hand)

- port/tests/unit/vectors/ 216K/26 files (manifest b3ffd167) excluded from
  Air sync by .easy-ssh-ignore (vectors/ + *.lzmesh-vec); Makefile:70
  fixtures resolve under tests/unit/vectors/ => batch-e2.sh make-unit x3x2
  would HALT (flex2 e1fold1 precedent: job1 halted at units, same cause).
- remote probe confirmed: batch port/tests/unit/vectors/ 0 files NO-VECTORS.

## fix (30401d080)

- rsync -a vectors/ -> batch remote; verified 26 files + manifest b3ffd167
  EXACT via remote run-probe.
- batch-e2.sh: VECTORS-MISSING-HALT + VECTORS-MANIFEST-DIV-HALT fail-fast
  right after pins (fails in seconds, not at units-hours).
- submit re-sync is merge (no --clean) => shipped vectors survive my submit.

## cross-talk

- flex8: catch ACKED + fixed pre-burn (thanks; saved a #2-slot false-halt).
- dispatch: batch-e2.sh 365bb54ad -> 30401d080 (guard only); #2 BATCH-READY stands.

## consumes

- flex8 bus msg m1791191830 + DROP-r27-flex2-e1fold1 (precedent + E1-KILL news:
  stack = union+E2 only; flex2 #3 spot vacated) + Makefile:70-74.
