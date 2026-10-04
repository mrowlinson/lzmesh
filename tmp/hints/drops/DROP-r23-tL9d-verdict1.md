# DROP-r23-tL9d-verdict1 (GATE n=35: tL9d +23.8% SEP, 6 SEP/18 OV/0 slower; laypad 0/24; SHIP)

lane: r23-tL9d | vehicle D1P4+T0-PGO (Air-trained, dec 0dae2df4) | gate: Air n=35
RUNS=5 REPS=7, gates PASS load1 1.54-1.59 flat, WARMUP discarded, PGO-IDENT
24/24, base/new warn0, pgo warn1-known, PGO deterministic (profdata md5 ==
prescreen), cmp EXACT-recomputed locally.

## numbers (flagship tL9d + full table)

- tL9d: base 728.86 (712.25-739.64) > opt 902.53 (850.34-924.56) = +23.8% SEPARATED(opt faster), margin 110.7.
- pp: rel-uplift +23.8pts + gap-share +11.3pp (gap -52.8% -> -41.5% vs apple
  1543.21, R23 RANKING anchor). ship evidence, land rules exact math.
- 6 SEP all opt-faster (tL1e +10.8 / tL9e +4.1 / tL1d +15.9 / tL5d +21.6 /
  tL9d +23.8 / mL5e +5.2), 18 OV, 0 slower.
- prescreen n=14 (REPS-matched): tL9d +21.2% SEP, 8 SEP/16 OV/0 slower.
- drop-1 alongside (n=30, matrix-3 tool): 12 SEP/12 OV + tL0e -1.1 SEP-slower
  (PGO-L0 physics, enc untouched by this lane; std primary clean).
- L5-neutrality HELD (tL5d +21.6 SEP; 0 slower anywhere std). L0 std OV only.

## laypad n=35 (standing pre-ship gate, CFLAGS-only perturb, zero logic delta)

- D1P4+PGO vs D1P4+PGO-align64 (replay shift 0x1150->0x16c0 proven on Air):
  0 SEP / 24 OV (tL9d +0.7% OV noise). win is LOGIC. IDENT 24/24, cmp EXACT.

## read (SHIP with cause)

- bar: 0 SEP-slower anywhere + >=5 rel-pts SEP flagship (Air n=35) => +23.8
  >> 5 with 0 slower. all bytes green (units x2, smoke x2, FULL/HOLD/FRESH,
  d77, -S, pins, PGO-IDENT). laypad clean. PGO deterministic. land-gated
  items: Q-1 concurrence (memo wrapped; self-proofs + bytes stand in) +
  tL0e drop-1 flag (PGO-inherited; std ship rig unaffected).
- banked context: PGO-alone tL9d +6.0 SEP (matrix-2); D1P4 code adds ~+17
  on top (super-additive via PGO codegen on the slimmed loop).

## evidence

- branch port/bench/air/r23tL9d/ (pins + r23ab-d1p4.sh + r23ablay.sh + ab1/
  ab-gate/ ab-lay/ pruned) + port/results/r23tL9d-* + LANE-R23-TL9D.
- claims RELEASED + rm'd. 60s+ cooldowns held (continuous hold, 3 CONFIRMs).

## consumes

- DROP-r23-tL9d-stack1 (vehicle+gates) | DROP-r23-matrix-2-pgo (6.0 anchor) |
  DROP-r23-mL9-gate1 (REPS lesson) | DROP-r23-matrix-3-methodology (drop-1
  tool) | R23 RANKING (apple 1543.21) | RULING-PGO-SHIP | BUS-UP/CONFIRMs.
