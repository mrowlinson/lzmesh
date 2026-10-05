# DROP-r26-flex6-recomp1 (R26 recompute pipeline PRE-VERIFIED on R25 committed data; HOLD/SHIP arithmetic reproduced verbatim)

lane: r26-flex6 for r26-matrix | base 3acc740e6 | local only, ZERO Air bytes.
method: matrix's own R26 scripts (read-only copies) run against committed
tmp/matrix-r25/* in wt-r26-flex6. ev: NVME waves/r26-flex6/.

## lineage (md5, first-hand)

- recompute26.py 1c2551f3 == committed recompute25.py 1c2551f3 (verbatim,
  extends R5/R7/R9-R25 unbroken line).
- r25_cmp_check.py f02f4474 + r25_uplift_exact.py 4ac4d6c9 == committed
  tmp/r25scratch/r24_* pair (R24 copies, as LANE-R25 records).

## dry-run results

- MATRIX arm: recompute26.py on committed ev/ -> byte-identical to committed
  recompute-out.txt (104 lines; only WARN path prefixes normalized) +
  cmp-check EXACT-24/24 + uplift EXACT-24/24.
- PGO arm: shim symlinks (port->bbase, apple->bnew, rm'd after per R25
  precedent) -> byte-identical to committed recompute-pgo-out.txt +
  EXACT-24/24 + UPLIFT EXACT-24/24.
- DIV pin: DIV datalines (bytes/run1..10 numeric order, 30 lines) md5
  5d68b09c == R12-R25 pin. recipe re-proven for R26 pull.

## HOLD/SHIP-CONFIRM arithmetic (holdcheck26.py, NEW, scratch)

reverse-derived + proved definitions: rel% = 100*(p1-p0)/p0;
gap-share pp = 100*(p1-p0)/aM where aM = MATRIX-arm apple median
(for PGO-arm SHIP-CONFIRM aM stays the matrix apple, NOT the arm median;
wrong-denominator gives +0.2pp, matrix-apple gives LANE's +0.1pp).
inside = new median within old band; overlap = bands intersect.
R24->R25 recompute (all match LANE-R25-MATRIX verbatim):

- B1P2 HOLD: tip 825.08 (798.72-833.33) vs R24 823.73 (798.47-833.33):
  +0.2% / +0.1pp / inside / overlap; banked 877.19 > 833.33 -> HOLD.
- mL9e HOLD: tip 112.01 (107.28-113.96) vs R24 111.51 (106.19-113.75):
  +0.4% / +0.2pp / inside / overlap; banked 119.05 > 113.96 -> HOLD.
- tL5d SHIP-CONFIRM: PGO arm 897.67 (844.31-922.85) vs gate 896.06
  (842.89-924.56, LANE-R24-TL5D): +0.2% / +0.1pp / inside -> CONFIRMED.
- tip-stability sweep: inside 24/24, overlap 24/24, rel -0.2/+2.3%.

## for matrix lane (post-pull reuse)

- run recompute26.py + checkers on R26 ev exactly as dry-run (proven).
- run holdcheck26.py <r25-out> <r26-out> <r26-pgo-out> after updating the
  3 constants (gate/banked bands) to R25-anchored values; R26 verdicts
  (HOLD B1B2a-stack/V0-warmed, SHIP-CONFIRM tL9d/tL5d) then come out
  mechanically. NO R26 verdicts filed from flex (lane-owned).
- constants provenance: gate 896.06 LANE-R24-TL5D; stack 877.19 same;
  V0 119.05 LANE-R24-ML9 (via LANE-R25-MATRIX cites).

## consumes

- LANE-R25-MATRIX (gates+bytes+HOLD secs) + tmp/matrix-r24 + tmp/matrix-r25
  (committed) + matrix scratch scripts (read-only) + 6x r26 drops
  (memo tipfrozen1/runscan-erratum1/h3probe1, mL9 rsvoid1/prereg1, tL5d d1).
