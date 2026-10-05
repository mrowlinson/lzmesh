# PRE-REG-R26-ML9 v1 (binding for ALL r26-mL9 Air burns; filed BEFORE any data)

lane: r26-mL9 | base lanes/lane-4 @3acc740e6 (R25 land, all-HOLD, tree==tip).
filed: 2026-10-04T20:10EDT. mailbox: DROP-r26-mL9-prereg1.md (same rules).
status: ZERO r26-mL9 Air bytes (no push/submit).
bank: V0 (07700a11 = tip + B1/P2/M3): std +4.4/+4.3 SEP 0-slower-std (R23
n=35) / warmed +4.7/+4.6 SEP double-red (R25 n=35). no re-gate (tip unchanged).
memo: Q-1 filed parallel (runscan-void + re-rank + V0-locus re-bed). B-pre NOT
memo-gated (ADD1-spec'd). A-pre vehicle gated on ANSWER-1 or land-gate
fallback if memo dark >2h past need (R23/R24 precedent). C gated on ANSWER-1.

## 1. RIG (uniform, both arms, all cells, all burns)

- track A (flagship): std rig (no knob; V0-std primary clean).
- track B (P3 shape): k=7 warmed rig (R24-WARM diff re-applied verbatim,
  recipe tmp/r24mL9/patch/bench-warmup.diff; default-identical gated
  first-hand x4 before B-pre submit: orig/unset/=1/=7 row-structure
  IDENTICAL, rc0, stderr empty).
- gated A/B interleaved (run_gated.sh --ab), WARMUP pair discarded (standing),
  load gate (2x ncpu), taskpolicy pin default.
- shapes: prescreens RUNS=2 REPS=7 (n=14); gates/laypad RUNS=5 REPS=7 (n=35).
  REPS=7 everywhere (prescreen-REPS-match-gate).
- scripts: r24ab-gate.sh / r24ab-prescreen.sh / r24ab-laypad.sh staged
  (port/bench/air/r24mL9/) + r26 vehicles under port/bench/air/r26mL9/;
  vehicle/script md5s pinned AT BURN + disclosed in RUN-START (R25 sec1
  precedent: staged-script rotation compliant).

## 2. VEHICLES + PINS

- base arm (all burns): tip-noPGO = enc 3fec8aa3 + dec 0dae2df4 (tree).
- V0: enc-07700a11.c 07700a11... (banked B1+P2+M3) + T0-PGO Air-trained
  (recipe: bench-gen -n 3 all + -n 200 -l 0, verbatim).
- A-vehicle: V0 + ONE bedded garnish (h3 / rs-remainder / memo re-rank pick);
  exact src + pins filed in v2 amendment pre-data (before A-pre submit).
- P3: V0 + __attribute__((minsize)) on u35_acc_flush ONLY (ADD1 rank 3);
  exact spelling + pins filed in pre-burn DROP; any deviation -> v2 amendment.
- laypad twin per gate vehicle (R23 laypad7 method: emitted-never-called pad,
  IDENT 12/12, shift proven); staged before its gate.
- droprep1.py 255ef543 (script-enforced).
- L0-inertness: A-vehicle static dispatch proof required pre-burn (DROP-huf1
  method: touched fns execute zero L0 lines). proof-FAIL -> prescreen still
  flies (primary 0-slower binds) but secondary-flag eligibility needs land
  ruling (disclosed at filing). P3 = locus vehicle (R25 v4 carve-out): gated
  by measurement, never proof.
- diet / M2 / P1-noinline classes FORBIDDEN in PGO stacks (standing, x4).

## 3. BURN ORDER + DECISION RULES (no re-runs, p-hack clause honored)

- order: B-pre -> A-pre -> GATE? -> LAYPAD? -> C-pre? Cap 5 total.
- B-pre (P3 shape, warmed k=7, V0+PGO-vs-V0+P3+PGO, n=14, ONE run): GREEN iff
  ALL: (a) mL9e DELTA >= +0.3 (closes +4.7 gap); (b) mL0e DELTA >= +2.0 toward
  OV; (c) tL0e DELTA >= +1.0 toward OV; (d) 0 other SEP-slower primary;
  (e) falsifier clean (sec 4). RED -> P3 KILLED, no B-gate.
- A-pre (flagship, std, base-noPGO-vs-A+PGO, n=14, ONE run): GREEN iff ALL:
  (a) mL9e >= +5.2 SEP (banked V0-std +4.4 + 0.8 implied stack-delta, 0.2
  shrinkage allowance); (b) 0 SEP-slower primary; (c) L5 HELD (no L5
  SEP-slower either analysis); (d) falsifier clean. RED -> vehicle HELD.
- GATE (ONE run n=35, best GREEN prescreen; A-preferred on tie): base-vs-new,
  same rig as its prescreen. ship claim iff ALL: (a) mL9e >=5 SEP primary;
  (b) 0 SEP-slower primary (L0 PRIMARY-veto ABSOLUTE, rule 2); (c) L5 HELD;
  (d) falsifier clean; (e) bytes PASS (sec 5); (f) LAYPAD PASS after.
- GATE GREEN -> LAYPAD (veh-vs-twin n=35, ONE run): PASS iff 0 SEP either way
  flagship both analyses. PASS -> SHIP. FAIL -> HOLD (layout).
- no GREEN prescreen -> no gate. C-pre (memo-locus candidate, v2 amendment,
  n=14): flies ONLY if A+B RED (no ship path) + burns left + bytes per sec 5.
- C-pre GREEN rule in v2 (same bar family). no second gate.

## 4. ANALYSES (pre-registered; NOTHING else computed)

- primary: standard cmp.py (no drop). secondary: drop-1 (verbatim droprep1.py
  --drop 1 + cmp.py). ship math on PRIMARY only.
- secondary SEP-slower in L0-enc with PRIMARY clean + vehicle L0-inert-proven
  + lean == PGO-alone lean within noise = flagged limitation, NOT veto
  (rule 1). PRIMARY SEP-slower anywhere = NO SHIP (rule 2, absolute).
- falsifier (armed): secondary~=primary expected. secondary-flip-with-
  primary-OV -> HOLD + report. wild primary deviation vs banked shapes
  (flag +/-2, mL0e sign flip) -> HOLD + report.
- FORBIDDEN: drop-k (k!=1), re-runs till green, analysis swaps, vehicle swaps
  after gate (laypad vehicle == gate vehicle, enforced by record).
- suspect-run rule: stay in data (logged reason + re-run only, never cut).
- pp: rel-uplift pts + gap-share pp. anchor = R26 matrix msg (R25 296.91 cited
  until then, disclosed).

## 5. BYTES GATES (ship config = PGO binary, RULING-PGO-SHIP)

- V0 tiers banked (R23/R25 re-verified). A/P3/C vehicles: prescreen may fly on
  IDENT 12/12 + units x2 (default + TRUE-scalar forced rebuild, 0-cc check) +
  smoke x2 1232/0 vs oracle + -S gate (tiers in flight, disclosed).
- gate requires FULL tiers PASS before ship claim: HOLD/FRESH 3008/0 + FULL
  12784/0 + d77 57904/0 (0 NEW, base-vs-tree, default + scalar) + PGO-IDENT
  12/12 + units/smoke x2. laypad: IDENT in-gate + tiers after GREEN.
- knob (track B): default-identical gate (sec 1) before B-pre submit.

## 6. HYGIENE

- dispatcher claim-poll -> CONFIRM -> submit; idle-check + 60s cool-downs
  between runs; RUN-START/STOP; pulls complete; remote-clean; RELEASEs.
- serial: 1 holder; yield to older claims; queue, never contend.

## AMENDMENTS (all pre-data, witnessed)

- v2 (expected): A-vehicle src+pins + C-pre GREEN rule (iff ANSWER-1 yields).
  No v2 = A-pre/C-pre do not fly (B-pre + HOLD still valid).
