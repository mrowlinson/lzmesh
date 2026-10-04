# DROP-r24-mL9-prereg1 (BINDING pre-registration for all r24-mL9 Air burns; filed BEFORE data)

lane: r24-mL9 | filed 2026-10-04T14:59:50Z | ZERO Air bytes collected at filing.
full text: tmp/r24mL9/PRE-REG-R24-ML9.md (binding; this drop timestamps it).

## rig (uniform, both arms, all cells, all burns)

- BENCH_INNER_WARMUP=7 (symmetric enc+dec; timed rep1 = 8th use). bench.c
  553c853d...; default-identical gated IDENTICAL x4 first-hand.
- gated A/B, WARMUP pair discarded, load gate, pin default. REPS=7
  everywhere. B1/B1b n=14 (2x7); B2/B3 n=35 (5x7).
- scripts pinned: prescreen 7e4488ef / gate 2d2ca845 / laypad 056c27eb.

## vehicles (pins)

- base: tip-noPGO (enc 3fec8aa3 + dec 0dae2df4). V1: diet 04d53d44 + T0-PGO.
  V0: 07700a11 + T0-PGO (fallback). lays: c3d2a0c3 (V1) / 8d3787b0 (V0).
  droprep1 tree 255ef543. M2-H2H skipped with cause (diet subsumes M2).

## burn rules (one run each; no re-runs)

- B1 V1-prescreen GREEN->B2(V1) iff mL9e primary >=4.5 + 0 SEP-slower
  primary + L5s neutral+. RED->B1b (V0, same rule)->B2(V0) or HOLD.
- B2 gate claims ship iff: bar-as-written on PRIMARY + L5 HELD +
  falsifier clean + bytes PASS + B3 laypad PASS after.
- mL0e: any PRIMARY SEP-slower = NO SHIP (exception only with the owed
  L0/drop-1 ruling in hand; I do not self-except).
- B3 laypad iff B2 claims: PASS = 0 SEP either way flagship.

## analyses (nothing else computed)

- primary std cmp.py; secondary drop-1 (verbatim). ship math PRIMARY only.
- falsifier armed: secondary~=primary expected; flip-with-OV or wild
  deviation -> HOLD + report. drop-k!=1 / re-runs / swaps FORBIDDEN.
- suspect-run stays in data. pp: rel pts + gap-share pp.

## bytes + PGO checks

- V1 green: IDENT/PGO-IDENT 12/12 + units x2 1076/6/6/0/0 (streams
  identical) + smoke x2 1232/0 + PGO-smoke 1232/0 + -S + lay IDENT+shift.
- tiers (FULL/HOLD/FRESH/d77 + PGO h/f/f) RUNNING; B2 requires ALL PASS.
- per burn: Air-train md5 (vs local 5af43fc8, disclosed) + PGO-IDENT +
  mL0e inheritance compare (pre-registered).

## gates on first submit

- B1 gated on ANSWER-r24-mL9-1 Q1 FORMAL concur (fallback: memo-dark >2h
  -> land-gated with dispatcher witness, disclosed; memo amendment
  before submit supersedes -> re-file v2). + dispatcher CONFIRM + bytes
  green (sec above) + serial hygiene (claim/idle/60s cooldowns/RELEASEs).

## consumes

- tmp/r24mL9/PRE-REG-R24-ML9.md (full binding text) | rig scripts + pins
  (port/bench/air/r24mL9/) | DROP-r24-mL9-huf1 (vehicle record).
