# DROP-r24-tL5d-verdict1 (prescreen n=14 x2: code tL5d +1.9 OV + pgo tL5d +6.2 OV, 0 slower; drop-1 separates both; gating n=35)

lane: r24-tL5d | flagship tL5d-DECODE | vehicle dec b9f61d10 | Air holder, load flat 1.1-1.3, bb none, REPS=7 gate-matched.

## prescreen n=14 (std primary)

- code (base vs B1P2-std): 0 SEP / 24 OV, 0 slower. tL5d +1.9% OV (829.19->844.60).
  decode direction uniformly + (tL1d +3.6 / tL9d +3.2 / mL1d +2.5 / mL5d +2.7 / mL9d +3.0 OV); enc ~0.
- pgo (base vs B1P2-PGO): 5 SEP / 19 OV, 0 slower. SEPs all opt-faster (tL1e +10.3 /
  tL5e +4.6 / tL9e +4.2 / mL5e +5.9 / mL9e +5.2). tL5d +6.2% OV (827.82->878.74,
  bands 787.66-833.33 vs 818.18-898.31).
- stack read: code +1.9 real on Air; PGO-leg ~+4.2 on this tip (vs +6.2 on pre-ship
  tip — D1P4 already took some PGO targets); combined +6.2. both contribute.
- PGO-IDENT 24/24 (12 enc + 12 dec). builds warn0 x3. profdata md5 recorded per run.

## drop-1 secondary (blessed prospective-only)

- code: 2 SEP (tL5d +1.9 SEP margin 0.28 razor) / 22 OV, 0 slower.
- pgo: 11 SEP (tL5d +6.2 SEP margin 2.58) + tL0e -1.4 SEP-slower (PGO-inherited,
  enc 3fec8aa3 identical both arms — R23 tL0e-flag precedent applies, limitation
  not veto; decode-side ship, L0/drop-1 ruling owed only for encode-side PGO).

## gate decision: RUNNING n=35 (code + pgo, same script RUNS=5)

- separation TBD at n=35 (prescreen OV both arms std). bytes: HOLD+FRESH 3008/0 x2,
  FULL running, d77 queued (verdict finalizes when tiers green).

## consumes

- cmp-code/cmp-pgo/cmp-code-drop1/cmp-pgo-drop1 (own Air n=14) | DROP-r23-matrix-2-pgo
  (+6.2 leg) | LANE-R23-LAND sec2 (primary-bar rule + tL0e-flag precedent).
