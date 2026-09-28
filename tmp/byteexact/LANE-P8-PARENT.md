# P8 parent report (PROGRESS: T2 flip landed, timing UNMEASURED)

Merge: 31edaf75 (lanes/p8-verdict) -> lanes/lane-4. Public: e7f0032.

## Flips
- T2 u37_parse table-init fills -> memset-class (enc.c +15/-17, md5
  6ef649e74c350133c5b2356a0d8195ba verbatim from p8-t2). Attribution repro
  exact: freed ~7.7 stack-sample pts => +8.3% implied enc-e01.
- benchharden: load-gated bench protocol landed (run_gated.sh + cmp.py +
  GATED-PROTOCOL.md, Makefile new-targets-only). Selftest 7/7 green.

## Holds (honest)
- Timing 0/24 separated across P8 windows (load 99-1117); T2 gain is
  implied-by-attribution, NOT a separated A/B claim. README untouched.
- W7 HOLD-UNMEASURED (port/ == base; owned-share 91.45% -> 36.8% on
  1-sample count diff under load; needs quiet-box remeasure).
- Mailbox: 0 p8-Q filed; memo/docs-only, no code from memo lane.

## Correctness (first-hand, truth workflow on merged tree)
- FULL 12784 PASS 0NEW (827s), holdout 3008 PASS 0NEW (225s),
  fresh 3008 FAIL=base-FAIL (5 ENC_DIFF rows+vectors IDENT).
- Unit x3 exit 0 (default/scalar/pgo, 1064 PASS-lines); parent re-ran
  default unit on landed tree: green.
- PGO-binary FULL battery NOT re-run first-hand (time); covered by
  committed-pgofull setdiff IDENT + first-hand PGO unit green.

## Next
- P9 while box quiet: W7 remeasure + T2 separated confirm via gated bench.
