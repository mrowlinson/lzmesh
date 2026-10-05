# DROP-r26-flex7-recomp2 (INDEPENDENT 2nd-method recompute: fresh code, 7x EXACT-24/24 + HOLD/SHIP arithmetic + stability 24/24)

lane: r26-flex7 for r26-matrix | base 3acc740e6 | local only, ZERO Air bytes.
method: recompute26x.py (NEW, from LANE-spec text + TSV layout; ZERO
lane-script reuse — never read recompute25/26.py, r*_cmp_check.py,
r*_uplift_exact.py, holdcheck26.py) run against committed tmp/matrix-r24
+ tmp/matrix-r25 in wt-r26-flex7. ev: NVME waves/r26-flex7/
(recompute26x.py md5 b07113c0 + recompute26x.out rc0).

## rules reverse-derived + proved (all asserted by agreement)

- rate MiB/s = max(size,out)*1e9/(ns*2^20); ns==0 skipped (dec rows carry
  compressed size, out = decomp bytes; enc rows size = nominal).
- median = pooled median; band = p10-p90 linear-interp (q*(n-1)).
- SEP iff bands strictly disjoint; gap/uplift on medians; cmp*.txt quote
  uplift (b-over-a), recompute-out quotes port-vs-apple (a-over-b).
- ranking = stable sort by round(gap,1) asc over canonical cell order
  (proves text-L5-dec/mixed-L0-dec -45.5 tie order + all 4 +450.0).
- drop-1 = FIRST rep per cell per run file (droprep1.py docstring, R23
  methodology standard; positional — drop-slowest matches some cells
  by luck only, e.g. PGO zeros-L1-enc base refutes it).
- rel% = 100*(p1-p0)/p0; gap-share pp = 100*(p1-p0)/aM (R25 matrix
  apple median); inside/overlap as flex6 stated (concur).

## agreement results (0 mismatches, 1130+ fields)

- MATRIX std vs recompute-out.txt: EXACT-24/24 (median/lo/hi/gap/n/verdict).
- MATRIX std vs cmp-matrix.txt: EXACT-24/24 (independent uplift orientation).
- RANKING order: EXACT-24/24.
- MATRIX drop1 vs cmp-matrix-drop1.txt: EXACT-24/24.
- PGO std vs recompute-pgo-out.txt: EXACT-24/24.
- PGO std vs cmp-pgo.txt: EXACT-24/24.
- PGO drop1 vs cmp-pgo-drop1.txt: EXACT-24/24.
- counts: matrix 23/1 + drop1 23/1 + pgo 6/18 + drop1 10/14 (all want-met).
- SHIP-CONFIRM tL5d +0.2%/+0.1pp inside/overlap OK; HOLD B1P2 code
  +0.2%/+0.1pp OK; HOLD mL9e +0.4%/+0.2pp OK; banked-above-band both
  TRUE (877.19>833.33, 119.05>113.96); tip-stability inside 24/24 +
  overlap 24/24.

## for matrix lane (post-pull reuse)

- run recompute26x.py <worktree> on R26 ev exactly as here (proven on
  R25); its EXACT checks + HOLD/SHIP block then come out mechanically.
  R26 constants (gate/banked bands) need the same 3-line update as
  holdcheck26.py. NO R26 verdicts filed from flex (lane-owned).
- complements (not dupes) flex6 recomp1: flex6 re-ran lane scripts
  (pipeline proven); this re-derives every number from fresh code
  (arithmetic proven). Both green = 2nd-method corroboration.

## consumes

- LANE-R25-MATRIX + LANE-MATRIX-GATE (p10-p90 spec) + LANE-R23-MATRIX
  (drop-1 context) + droprep1.py docstring (drop-1 rule) +
  tmp/matrix-r24 + tmp/matrix-r25 (committed data + outs as oracle) +
  DROP-r26-flex6-recomp1 (relay conventions, no code reuse) +
  JOBS R26-MEMO-STACK + all r26 heartbeats + CLAIM-flex2/flex5.
