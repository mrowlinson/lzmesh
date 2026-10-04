# PRE-REG-R25-TL5D (BINDING pre-registration for all r25-tL5d Air burns; filed BEFORE data)

lane: r25-tL5d | flagship tL5d-DECODE | base lanes/lane-4 @7b4e78291 (R24 land,
tL5d pure-PGO SHIP +8.2 in tip). ZERO R25 Air bytes collected at filing.

## rig (uniform, all arms, all cells, all burns)

- std primary (k unset; default bench.c). REPS=7 everywhere (gate-matched).
  prescreen n=14 (RUNS=2); gate n=35 (RUNS=5) iff GREEN below.
- gated A/B (run_gated.sh --ab), WARMUP discarded, load gate, pin default.
- script pinned: r25ab-pre.sh (this prereg; gate script r25ab-gate.sh iff GREEN).

## vehicles (pins, staged port/bench/air/r25tL5d/)

- tip: 0dae2df4 (R24 ship dec) std + T0-PGO (= ship artifact reference).
- B1: 98420507 (build-fuse only) PGO (collision probe).
- P2: d49f4128 (single-alloc only) PGO (collision probe).
- NEW: f0d1c016 (B1P2+B2a tab-zero-delete) std + T0-PGO.
- enc: 3fec8aa3 (all arms). PGO recipe T0 (R24, in script).
- bytes pre-gated local: NEW 9/9 + smoke 1232/0 + units 1076/0; B1/P2 9/9;
  tip staged-pin EXACT; bench roundtrip-checks every rep; PGO-IDENT 12/12
  tip + new in-script (probes covered by roundtrip checks).

## burns (one prescreen run; no re-runs)

- P1 prescreen: 4 A/Bs + 60s cool-downs between runs: code (tip vs new),
  stack (tippgo vs newpgo = ship math), b1 (tippgo vs b1pgo), p2 (tippgo
  vs p2pgo). n=14 each. drop-1 secondary verbatim each.
- P1 GREEN->P2(gate n=35, same 4 A/Bs... reduced to code+stack only) iff
  flagship primary median >=4.5 SEP-promise + 0 SEP-slower anywhere.
- warmed trigger: median >=4.5 but OV (band-bound, memo sep1 lever) ->
  warmed k=7 n=14 follow-up (mL9 R24-WARM rig) BEFORE gate decision; warmed
  verdicts bind incl L0 veto. median <4.5 -> HOLD, no warmed (median-bound).
- P2 gate claims ship iff: bar-as-written on PRIMARY (>=5 rel-pts SEP
  flagship + 0 SEP-slower) + L5 HELD + falsifier clean + bytes PASS +
  laypad PASS after (layout-perturb gate standing).
- any PRIMARY SEP-slower = NO SHIP (RULING-L0-DROP1-ENCODE: secondary-flag
  extends encode-side; primary-veto absolute).

## analyses (nothing else computed)

- primary std cmp.py; secondary drop-1 (verbatim). ship math PRIMARY only.
- falsifier armed: secondary~=primary expected; flip-with-OV or wild
  deviation -> HOLD + report. drop-k!=1 / re-runs / swaps FORBIDDEN.
- suspect-run stays in data. pp: rel pts + gap-share pp (both conventions).

## gates on submit

- dispatcher CONFIRM + serial hygiene (claim-poll/idle/60s cooldowns/RELEASEs).
- queue post-matrix-RELEASE (matrix first slot; this lane NEXT).

## expectation (disclosed, not binding)

- code median ~+2-3% (B1P2 +2.4 R24 + B2a ~0.5%), stack-vs-ship ~+1%:
  median-bound HOLD expected. prescreen prices B2a-add + B1/P2 collision
  for the bank. R1m CLOSED (bed), S4 KILLED (bed), scout done (no pivot).
