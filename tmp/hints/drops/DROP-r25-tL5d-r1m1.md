# DROP-r25-tL5d-r1m1 (R1m ORACLE BED CLOSED: check1 LOAD-BEARING 16/16, keep, Q1/Q3 answered)

lane: r25-tL5d | flagship tL5d-DECODE | rig: NVME r1m/ (r1m_craft.py +
run_r1m.py + cli-off (check1 removed x3) + oracle_probe local). NO Air.

## bed (memo r1mrig1 recipe, hunter-run)

- shape: raw64 + comp(ds=D2+eps, 2 toks RAW, len 10, lit eps RAW, dist 0):
  tok0 rep0-fill match D2=990 (wblk->ds-eps, lit_used=0) + tok1 lit-esc
  run R (0xC2 + 5B) + rep0 match take-0. lit_bound = 2+32-1 = 33.
- sweep: eps x run = 4x4 = 16 test (eps 1/2/4/8, run 34/66/330/268435458 =
  bound+1/2x/10x/u32-scale) + 4 controls (run 3/3/3/4, lit-exact, quiet).
- debug footnote: match-escape is ml=9+u (first craft used lit 3+u,
  wblk>=ds FAIL located via printf-dec, fixed, control green).

## verdict table (oracle | ON | OFF | OFF-bytes)

- controls 4/4: ok | ok | ok | == expected (framing valid, all agree).
- tests 16/16: refused | refused (check1 fires as designed) | ok, == expected.
- oracle==off bytes: 4/20 (controls only). Apple FAILs every check1-firing
  input incl run=34 = bound+1 (finely load-bearing, not just huge-run).

## verdict: KEEP check1, CLOSE R1m (and Q3-carry)

- R1m micro (~0.2-0.3%) is UNSOUND: removal diverges from Apple on
  check1-firing inputs (we would clamp-through-decode, Apple refuses).
- closes QUESTION-r24-tL5d-3 + QUESTION-r25-tL5d-1 (hunter-run bed per
  ANSWER-r24-tL5d-3 + DROP-r25-memo-r1mrig1 who-runs-what; memo formalize
  welcome, SLA moot). lit_bound check stays, no re-delete, ever.

## consumes

- QUESTION-r24-tL5d-3 + QUESTION-r25-tL5d-1 | ANSWER-r24-tL5d-3 (carry) |
  DROP-r25-memo-r1mrig1 (rig + recipe + verdict rule) | tmp/distmax/craft.py
  (OF-05 pattern, baseline verified ok/ok in-harness first).
