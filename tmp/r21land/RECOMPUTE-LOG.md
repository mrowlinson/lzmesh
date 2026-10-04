# RECOMPUTE-LOG (r21-land: every number re-derived first-hand)

## matrix arm (lanes/r21-matrix @9e8fa90c3)
- `python3 tmp/matrix-r21/recompute21.py tmp/matrix-r21/ev` (script md5
  1c2551f3, R5/R7/R9-R20 verbatim): stdout BYTE-IDENTICAL to filed
  recompute-out.txt (`cmp` clean). saved as recompute-land.txt.
- PGO: shim rebuilt (bbase->port, bnew->apple symlinks, NVME r21-land/pgo-shim,
  rm'd at hygiene); re-run body IDENTICAL to filed recompute-pgo-out.txt
  (WARN 8=8, paths differ by shim location only). saved recompute-pgo-land.txt.
- MATRIX EXACT-24/24: land parser recompute-vs-cmp-matrix.txt (medians, bands,
  verdicts): 0 mismatches. gaps 24/24 re-derived from medians: 0 mismatches.
  PGO uplifts+verdicts 24/24: 0 mismatches, 5 SEP all opt-faster.
- DIV: `grep -h DIV ev/matrix/bytes/run*.tsv | md5` = 5d68b09c == R12-R20 EXACT.
  30 lines (3 cells x 10 runs, all runs identical).
- RECONFIRM: raw-TSV medians tL9e port 87.919820 / apple 227.169515, R20 ref
  87.97 (confirmed in base tmp/matrix-r20/RANKING.md: 87.97 (85.16-88.34)):
  rel -0.0570% + gap-share -0.0221pp (== hunter hand-verify x2 to the digit).
  UNMOVED refs spot-checked: mL5d 1396.69 / tL9d 721.50 / tL5e 106.16 all match
  base R20 RANKING.
- pins: ev/oracle-now.bin md5 cc1e7e4b (== pinned); pgo/build-pgo.log md5
  2227c2df (== R20 byte-identical claim).

## tL9 prescreen (lanes/r21-tL9 @550938e4f, V3+PGO n=6)
- cmp.txt 24/24 internally consistent (uplift + SEP/OV re-derived from bands):
  0 mismatches; 5 SEP all faster, 0 slower. tL9e 87.92->88.34 +0.5% OV.
- pp: rel (88.34-87.92)/87.92 = +0.478pts; gap-share /227.17 = +0.185pp.
- PGO-IDENT 12/12 (filed pgoident.txt read). raw TSVs NOT committed (cmp-only
  arm; noted, no verdict impact: prescreen decisive OV + 0 slower).
- bytes JSONs read: FULL 12784/0, HOLD 3008/0, FRESH 3008/0, d77 57904/0,
  smoke default 1232/0 (branch) + smoke scalar 1232/0 (NVME; rescued to
  tmp/r21land/tL9-smoke-scalar.json). units NVME logs: 1076 ^PASS / 0 ^FAIL x2.
- -S: diff clean-v1.s clean-tree.s = 171 del / 12 add (re-diffed, to the digit);
  cleans 69566/69993/69834 + V3 69647 (== memo septu1 V3 EXACT); fn census
  275==275 (land grep); staged md5s enc 8ad7aabe + t2alloc 7470a305 (re-hashed);
  tip enc 3fec8aa3 (re-hashed).

## mL9 prescreen (lanes/r21-mL9 @aaf0c6e66, M1-solo n=6)
- cmp.txt 24/24 internally consistent: 0 mismatches; 0 SEP-faster, 1 SEP-slower
  (mL5e: bands 134.26-136.02 vs 124.66-134.20 disjoint, opt slower).
- raw-TSV re-derive: mL9e base 102.34 / opt 96.41 = -5.80% n=6/6; mL5e base
  135.14 / opt 130.40 = -3.51% n=6/6 (== cmp to the digit).
- pp: mL9e rel -5.794pts + gap -1.997pp (vs 296.91); mL5e rel -3.507pts + gap
  -1.350pp (vs 351.12). NEW-IDENT 12/12 (filed newident.txt read).
- bytes JSONs read (branch): FULL2 12784/0, HOLD2 3008/0, FRESH2 3008/0, d77
  57904/0, smoke x2 1232/0 (default + scalar). units NVME logs: 1076/0 x2.
- -S: census-tip/m1 re-read to the digit: file 76994>76675 (-319), parse
  19230>18911, ld 2745>2783 (+38), st 1186>1205 (+19), b. 1020>996 (-24),
  bl 332==332, frame 928>912. M1 md5 e028f916 (filed md5.txt read).
- tip port/src == base: `git diff base..mL9 -- port/src/` EMPTY (revert verified).

## branch-scope audits
- matrix port/ diff = air_matrix.sh EXPECT_SHA pin line ONLY (re-read).
- tL9 port/src confined: enc.c +8/-1 (rename), t2alloc.c new 86 lines, Makefile
  wiring (NOT merged per hunter instruction; stays 550938e4f).
- mL9 mailbox copies == branch copies: Q + 3 drops + heartbeat all IDENT (cmp).

## merged-tree units x2 (land re-run, port_cli built first, rc0 warn0)
- default: 1076 ^PASS / 0 ^FAIL; scalar (LZMESH_SCALAR=1): 1076/0.
- PASS/FAIL streams BYTE-IDENTICAL to hunter tip-baseline logs (cmp both modes).
- logs: land-unit-default.log + land-unit-scalar.log (this dir).

## ack audit (dispatch branch ack-log.jsonl 680 = 557 + 123)
- prefix 557 md5 == lane-4 ack-log md5 (append-only verified).
- R21 window (last 123): 106/106 msg triples; epoch-scored 105/105 sub-15s
  (104 sub-1s, 1 in 1-2s, 0 neg, 0 over-15s). dispatch 112/112 consistent
  (+7 mtime-scored Q/drops, method owned).
- 0 CLAIM files remain in main tmp/ (land ls verified).
