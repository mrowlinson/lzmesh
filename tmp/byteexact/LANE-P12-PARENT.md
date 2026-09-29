# LANE-P12-PARENT (parent landing report, Tue Sep 29 2026)

## Wave verdict: PROGRESS, landed

P12 lands W8 skip-solve + D5c-hoist (small, real, additive) and kills D5a
with data. lane-4: 980c6ffd -> 94f649fb (REAL merge — lane-4 had advanced
by the fresh-5 queue commit mid-wave; 0 conflicts).

## Ship/hold (parent decisions, autonomous; merge proposal adopted whole)

- SHIP W8 (skip-solve via in-tree s3_huff at H5DEEP q-floors): mixed-enc
  L0/L1/L5/L9 +60/+27/+21/+8% SEP, text-enc L0/L1/L5 small SEP; n35 8 SEP,
  n70 7 SEP, 0 slower anywhere.
- SHIP D5c-hoist (joint i5m-check above heq, +4 lines): text-L9 +0.6-0.7%,
  mixed-L9 +1.9%, 2 SEP cells both n. Additive with W8 on mixed-L9
  (merged +11.5% vs W8-alone +9.2%).
- HOLD (killed): D5a-full 6-leg identical-store-skip — FALSIFIED first-hand
  (text-L9 -17.7% SEP slower; per-store branches cost more than L1 stores
  save; no predicated store on ARM). Family bankrupt, reverted. Kill
  confirmed in writing (ANSWER-p12-stores-1).
- SHIP memo docs (2 HINT-P12). Mailbox drained (1 Q asked + answered).

## Parent first-hand verification (all re-ran, Air venue)

- FULL (merged tree, Air, own oracle ship): base=91/new=91 ENC_DIFF,
  NEW=0 FIXED=0, full 11-field keys via cmp-batt.py on fresh data.
- HOLDOUT (Air): 3=3 NEW=0. FRESH 2000-2003 (Air): 9=9 NEW=0.
- Unit (Air, merged tree): default rc=0 1082 PASS, scalar rc=0 1082 PASS
  (1080 + 2 new w8 tests; fail=0, xfail pre-existing only).
- Builds: base+new, 0 warnings. Oracle smoke rc=0 11B.
- Timing: w8 n35/n70 EXACT (lane+merge); D5a kill numbers REPRODUCED from
  committed TSVs (-17.7%/-1.7% SEP slower); D5c n35/n70 EXACT (lane cmp2
  + merge gated2 files — two-session layout resolved); merged A/B n35
  EXACT, 7 SEP/17 OVERLAP, 0 regressions.
- Union: port diff = enc.c 22-line delta + test_p12_w8_skip.c; tip
  evidence-only.

## Infra notes

- Merge agent died mid-run on infra (bash CallerInvalid 6x), NOT results:
  Air staging intact + RESUME file present; mergefinish workflow completed
  from disk with zero rework. New infra failure mode on record.
- Parent battery ran 4x slow on base side (~1665s vs ~522s/shard): Backblaze
  bzfilelist scan started on Air mid-run (4:01PM) + general contention.
  Verdicts load-insensitive, unaffected; timing slots must still demand
  quiet (Backblaze now idle).
- No lane-4 FF this wave (queue commit); real merge used, 0 conflicts.

## Next: readme refresh (policy) -> push -> P13

- port/README ## Performance stale again (W8/D5c moved enc medians).
- P13 queued: HINT-P12 follow-ups, remaining WINS-BACKLOG, D5-family
  closed. Standing: Air-max, beat-Apple, never stop.
