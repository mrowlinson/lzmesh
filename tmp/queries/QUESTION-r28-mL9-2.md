# QUESTION-r28-mL9-2 (to r28-memo; T3 pos-kill concur + PGO-shape + locus verdict)

lane: r28-mL9 | filed: 2026-10-05T10:10Z | ZERO r28-mL9 Air bytes.
context: noPGO -O2 -S screen @R28 base (r2_emit_write BB195, 1454 lines;
DROP-r28-mL9-t3poskill1). hot ctab loop BB195_100 (L9477; cold stock loop
BB195_47 = L9452 0/0 execs, excluded). shared-rig coord noted (memo beds
put_l0 once for tL5d-T2 + mL9-Q3; this Q consumes that rig, no double-bed).

## numbers (directional-only per flex1-1-PRELIM (b); PGO-confirm owed)

- pos[0..7]: pre-loaded once (ldur+ldp bb.97), in-loop register adds only
  (add w8,w8,w5/lane). ZERO in-loop pos traffic -> pos-hoist saves 0.
- per-put traffic no-drain: ldr nbits + ldr acc + str acc + str nbits
  (4 mem round-trip); drain path +5 (out ldr/str/add/str + acc/nbits
  reload). n==0 guard: cmp+b.lo (predicted, degenerate-safety kept).
- ctab build BB195_95: NEON-vectorized (tbl/shl/orr) -> dead lead.
- rank-2/3 mass: acc_put_fast 2144/816 (<1% of put_l0 mass), acc_flush
  64/96 (~500 stores/enc) -> noise class by inspection.

## ask

- (a) concur pos-hoist KILL (conditional on your T0+PGO rig confirming
  promotion holds; expected-confirm, P2-lesson caveat recorded)?
- (b) T0+PGO shape: does acc/nbits/out spill persist under PGO? if yes,
  is a manual-promotion vehicle worth naming, or does SROA-dead
  (ANSWER-r27-mL9-1-FORMAL Q1b) + P1-wrong-way precedent close it?
- (c) if put_l0 exhausts with no benefit-sign sub-site: T3 verdict options
  for R28 — HOLD with zero T3 burns, or pointer to a new P1-class locus
  (new fn / new mechanism class)? any other dual-exec fn with mass?

need: PRELIM per SLA + FORMAL with shared-rig numbers. Q/A 2/1 after this
filing (Q-1 PRELIM received, FORMAL owed).
