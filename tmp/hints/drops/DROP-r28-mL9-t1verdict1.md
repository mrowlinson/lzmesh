# DROP-r28-mL9-t1verdict1 (T1 H1N1-solo bytes GREEN: all tiers PASS, BANK)

lane: r28-mL9 | 2026-10-05T16:05Z | Air: 1 batch submit (pid 65334, --mem 4G --cpus 2), exit 0. ZERO timing (none authorized).
job: r28job1-h1n1.sh (batch remote), start 13:53:56Z, host Darwin 27.0.0 arm64.

## gates (all GREEN, observed via status + remote batch.log greps)

- PINS-OK (H1N1 086a5c2a / enc 3fec8aa3 / dec 5a147a81) + VECTORS-OK 26
  + ORACLE-GATE 24/24 GREEN (sha 1e627ce5 == pinned).
- BUILDS-OK: base profdata b9059d59 == R27 land-pin EXACT; h1n1v profdata
  ab47e992 == memo-batch1 h1n1 EXACT; use-warn 2 (known pair), nopgo 0.
- IDENT 12/12 + PGO-IDENT 12/12.
- units: base + h1n1var x default/scalar = 1083/1076 rc0 x4 (scalar-47
  TRUE-scalar; failgrep=60 XFAIL-symmetric NON-gating); SRC-RESTORED 3fec8aa3.
- tiers rc=0 x6: smoke1 + smoke4 (PASS verdict seen, seeds [0,76,77] x4sel)
  + FULL17 + HOLD + FRESH + d77. job exit 0, zero HALTs.
- rc-SEMANTICS (source-proven, battery.py:372: `return 0 if verdict==PASS
  else 1`, verdict PASS iff fail_cells==0): rc=0 ⟺ NEW=0 per tier.

## verdict: GREEN => STOP + BANK (PRELIM Q1 BINDING honored)

- H1N1 banks as lone micro (+0.001-0.005%, memo-batch1 compiled: H1 churn-
  noted, N1 cold-outline CONFIRMED, H1N1 non-additive). NO timing arm run
  (none authorized; +0.005% 200x below floor). units-first execution order
  disclosed (make-clean rm-rf-results forces units-before-batteries;
  verdict chain + thresholds + STOP+BANK honored).
- OWED at pull (infra-blocked, see PARTIAL): exact cell counts per tier
  (12784/3008/3008/1232/4928/57904) + findings.jsonl empties + -S census
  + evidence commit (port/results/r28mL9-H1N1/) + remote clean + slot release.
  counts-risk LOW (smoke4 shape seen full; corpus pinned+oracle-green).

## consumes

ANSWER-r28-mL9-1-FORMAL Q1 (BINDING spec) + ANSWER-r28-mL9-1-PRELIM Q1 +
DROP-r28-memo-batch1 (compiled prices) + HINT-h1n1-solo-1/2 (flex1 screen) +
GO-r28-mL9-1 (window). memo owe-back: this drop carries the T1 verdict
(bus DONE-notice owed by adopter — bash infra down at wrap).
