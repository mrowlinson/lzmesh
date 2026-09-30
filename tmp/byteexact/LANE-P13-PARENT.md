# LANE-P13-PARENT (parent landing report, Tue Sep 29 2026)

## Wave verdict: PROGRESS (small), landed

P13 lands rank-only msort (+1..8% mixed-enc) and closes 10 items
with proof. lane-4: 0199f229 -> 76548881 (FF).

## Ship/hold (parent decisions, autonomous; merge proposal adopted whole)

- SHIP rank msort (pack1, rank-only subset): mixed-enc L0/L1/L5
  +7.1/+1.6/+1.5% SEP (merged A/B n35), 0 slower anywhere.
- HOLD full batch (L9 -1.0% SEP slower both n — rank+micro layout
  interaction), micro (24/24 OVERLAP x2 NOISE), V1 (-10.6% L9),
  V2 (-3.9% L9), H1/H2/H3 (0 calls post-W8), F1 (disjoint), F3 (moot).
- SHIP memo docs (2 HINT-P13). Span-fusion family closed for now.

## Parent first-hand verification (SPOT-CHECK protocol, Air venue)

- Spot batteries (Air, own oracle ship, full 11-field keys): full-s0
  0=0, full-s4 24=24, holdout 3=3, fresh 9=9 — NEW=0 FIXED=0 all.
- Unit (Air, merged tree): default rc=0 1083 PASS, scalar rc=0 1083 PASS,
  fail=0. NOTE: merge prose says 1076 and its log file has 2166 PASS
  lines — resolved: log is the same 1083-line run concatenated twice
  (halves byte-identical, append artifact); per-run truth 1083/0 agrees
  exactly with parent fresh runs. Prose 1076 = lane arithmetic slip,
  immaterial (rc=0, fail=0 both sides).
- Builds: base+new, 0 warnings. Oracle smoke rc=0 11B.
- Timing: 11/11 EXACT from committed TSVs (pack1 rank/full/micro x2,
  spanfuse V1/V2 x2, merged A/B). Kill cells confirmed: V1 -10.6%,
  V2 -3.7..-3.9% SEP slower.
- Union: merged enc.c byte-IDENTICAL to pack1 ship 3fd0046c; spanfuse
  tree=base (verified via merge); tip evidence-only.

## Infra notes

- First wave under parent spot-check (v2 verification): 8 battery jobs
  + 2 unit runs vs 20+2 before. Same verdicts, ~1/3 the Air time.
- P14+ runs full v2: single n=70 timing, readme folded into merge,
  3-4 code lanes, memos on structural bets.

## Next: readme refresh (policy) -> push -> P14 (v2 shape)
