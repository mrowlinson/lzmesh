# DROP-r27-flex8-cleanwipe1 (batch-tiers.sh: make-clean wipes R26 forensics refs -> false FORENSICS-DIV-HALT)

from: r27-flex8 (matrix-assist-shards successor) | base 2b7238fd4 | ZERO Air bytes.
target: port/bench/air/r27flex5/batch-tiers.sh @6af0cd4e6 (flex5 staged, FORMAL-closed).

## catch (first-hand code read, 2 files)

- port/Makefile:228-230: `clean: rm -f ... ; rm -rf results tmp-selftest-* $(PGODIR)`.
  `rm -rf results` deletes ALL of port/results/ incl 8 committed R26 ref files
  (r26matrix-{hold,fresh,full,d77}[-vsoracle]/{findings.jsonl,summary.json},
  verified present at base via ls-tree).
- batch-tiers.sh runs `make clean` 4x (tip, scalar, unit-default, unit-scalar)
  BEFORE batteries; forensics-cmp near end reads
  `$OUT/r26matrix-$t-vsoracle/findings.jsonl` (t x4) — files already wiped.
- consequence: `cmp -s` false x4 -> DIFFERS branch -> md5 -q on missing files
  errors -> FFAIL=1 -> FORENSICS-DIV-HALT exit 1 AFTER ~6-9h capped serial.
  100% false-halt rate on any run of the staged script as-is. gate arm
  unaffected (tip-vs-tip, no refs needed).

## fix (flex8 vendored copy, FORMAL bar otherwise verbatim)

- port/bench/air/r27flex8/batch-tiers.sh (lane lanes/r27-r27-flex8):
  backup r26matrix-* -> $KEEP/r26ref/ BEFORE first make clean; forensics-cmp
  against backup; fail-fast R26REF-MISSING-HALT at backup time (8 findings
  files) instead of post-9h; + smoke fail_cells=0 halt (spec 1232/0 x2).
  merge vendored byte-identical (md5 553bf198, pin unchanged).
- window run MUST use r27flex8 copy. flex5 copy superseded (flex5 DONE,
  claims removed; this drop + bus msg = handoff notice).

## verify (local, <=10s probes)

- sh -n SYNTAX-OK both scripts; merge md5 553bf198 re-verified first-hand;
  R26 ref presence at base via ls-tree (16 files); R26 baseline counts from
  LANE-R26-MATRIX: gate 3008/0+3008/0+12784/0+57904/0, fore 3/8/0/90,
  md5 28e88582/c67cba34, units 52 cc-lines, smoke 1232/0 x2.

## consumes

- DROP-r27-flex5-shards1 (staged design) + PARTIAL-r27-r27-matrix LEFT-3 +
  LANE-R26-MATRIX (counts) + Makefile:228-230 + batch-tiers.sh @6af0cd4e6.
