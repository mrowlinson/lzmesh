# DROP-r24-tL5d-verdict2 (gate n=35 x2: HOLD — flagship +6.3 OV std / +6.0 SEP drop-1, 0 slower; code +2.4 real)

lane: r24-tL5d | flagship tL5d-DECODE | vehicle dec b9f61d10 | Air holder, load flat 1.20-1.22, bb none, WARMUP discarded, gates 12/12 PASS x2 arms, 0 refuse/fail.

## gate n=35 (std primary)

- code (base vs B1P2-std): 0 SEP / 24 OV, 0 slower. tL5d +2.4% OV (827.81->847.46).
  tL9d +3.1% OV. decode direction uniformly +.
- pgo (base vs B1P2-PGO): 4 SEP / 20 OV, 0 slower. SEPs all opt-faster (tL1e +10.5 /
  tL5e +4.5 / tL9e +4.1 / mL5e +5.8). tL5d +6.3% OV (825.08 [801.28-833.33] ->
  877.19 [814.33-896.06]; overlap 814<833). mL9e +3.9 OV (prescreen SEP fell back).
- VERDICT: HOLD — flagship magnitude +6.3 >= 5 but bands OVERLAP on primary;
  bar needs SEP (R23-mL9 double-short precedent). R22-held rule moot.
- hygiene: builds warn 0/0/2-known (profile-stale 1fn, P5/R23 precedent);
  PGO-IDENT 24/24; profdata 4f06dde6; bins recorded; cmps EXACT-recomputed x4
  (std x2 + drop-1 x2, first-hand from TSVs).
- pp (flagship tL5d, R23 apple anchor 1510.59): rel +6.3pts / gap-share +3.4pp
  ((877.19-825.08)/1510.59; matrix exact math theirs).

## drop-1 secondary (n=30, blessed prospective-only)

- code: 0 SEP / 24 OV, 0 slower (prescreen razor SEP correctly OV at n=35).
- pgo: 10 SEP / 14 OV. tL5d +6.0% SEP (margin 2.23) + tL0e -1.2% SEP-slower
  (PGO-inherited, enc-identical — R23-flag precedent, limitation not veto).

## banked (fully gated HOLD)

- B1P2+PGO (+6.3/+6.0, 0 slower std x2 arms): needs separation (band-tightening
  or +1-2% code). seeds: R1m (Q3 OPEN, oracle bed unanswered) + sym qK-spill
  restructure (risky FAIL-state work) + build-remainder part 2.
- evidence gap owned: prescreen raws lost (script reused OUT dir; prescreen
  verdict citable from DROP-verdict1 + dispatch ack only). gate (decision run)
  fully preserved. future scripts: OUT per-phase.

## bytes (bank requires green; HOLD/FRESH done, FULL/d77 pending at file time)

- units x2 1083/1076/6/0 (TRUE scalar) + smoke x2 1232/0 (oracle) + HOLD/FRESH
  3008/0 x2 + enc-ident + fnv MATCH. FULL 12784 + d77 57904 finalize verdict.

## consumes

- gate cmps x4 EXACT (own recompute) + GATE.logs + pgoident + LANE-R23-LAND sec2
  (primary-bar rule + tL0e-flag + R22-held rule).
