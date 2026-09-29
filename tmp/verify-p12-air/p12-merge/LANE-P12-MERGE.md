# LANE-P12-MERGE (finish agent, Tue Sep 29 2026 ~17:00 ET)

STYLE caveman. Branch lanes/p12-merge. Merge = W8 skip-solve + D5c-hoist, 0 conflicts.

## Verdicts

- SHIP merged tree (W8 + D5c-hoist union). No negative interaction.
- Wave criterion (>=1 SEP win + FULL 0 NEW, or >=2 closes): PASS — 7 SEP + NEW=0.

## Correctness (Air, oracle gate 24/24 IDENT sha 1e627ce5, re-verified)

- FULL: base 91 = new 91, same shards (0/0/17/13/24/11/17/9). NEW=0 FIXED=0.
- HOLDOUT: 3 = 3. NEW=0 FIXED=0. Fresh: 9 = 9 (counts).
- Units merged tree: default RC=0 + scalar RC=0, 0 real fails (xfail only).

## Timing (Air gated A/B n=35, load 1.42-1.46, all gates PASS)

- Merged: 7 SEP / 17 OVERLAP, 0 regressions.
- vs W8-alone (8 SEP): 7 of 8 reproduce at same uplift (text L0/L1/L5 +4.9/+5.4/+4.1;
  mixed L0/L1/L5/L9 +60.5/+27.1/+21.3/+11.5).
- Mixed-enc L9 merged +11.5% vs W8-alone +9.2%: D5c (+1.9% solo) stacks additive.
- Text-enc L9 OVERLAP (+2.3% median, same as W8 +2.1%): 1 noisy opt run broke
  separation (suspect-opt run3). Noise, not interaction loss.
- Interaction: none negative. Combined = W8 + D5c additive on mixed-L9.

## Evidence (this dir)

- batt-air.log, ev-air/ (20 jobs), cmp-batt-air.log (TOTAL NEW=0 FIXED=0)
- build-base.log, build-new.log, unit-new-default.log, unit-new-scalar.log
- oracle-air.reverify (IDENT pinned), ab-n35/ + ab-n35-driver.log, cmp-n35.txt
- cmp-repro/ (6/6 EXACT, prior agent)

## Mailbox

- 0 p12 answers at finalize. stores-1 open (memo-side).

## Provenance

- Base tree e89f3a11, merged a154e0f4. Air checkout ed9443a8 left clean.
- /tmp/p12merge removed from Air after pull. Prior merge agent died on infra
  (bash CallerInvalid), not results; this run re-ran shell steps fresh.
