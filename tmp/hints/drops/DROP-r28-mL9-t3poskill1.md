# DROP-r28-mL9-t3poskill1 (T3: pos-hoist KILLED by -S; put_l0 body compiler-clean)

lane: r28-mL9 | 2026-10-05T10:05Z | ZERO Air bytes (local -S probe 6.3s).
rig: R28-base src -O2 noPGO -S (76994 lines), r2_emit_write BB195 (1454 lines).

## numbers (hot ctab loop BB195_100, L9477; cold stock loop BB195_47 excluded)

- pos[0..7]: loaded ONCE pre-loop (ldur w8 + ldp pairs bb.97), in-loop
  pure register adds (add w8,w8,w5 per lane). ZERO in-loop pos traffic.
  pos-accumulate hoist saves EXACTLY 0 -> KILLED (compiler ate it).
- ctab build BB195_95: NEON-vectorized (tbl/shl/orr, 1024B/iter) -> dead.
- remaining per-put traffic (no-drain path): ldr nbits + ldr acc + str acc
  + str nbits (4 mem, round-trip); drain path +5 (out ldr/str/add/str +
  acc/nbits reload). n==0 guard: cmp+b.lo (predicted, safety-kept).
- cold arm BB195_47 (L9452, 0/0 execs): unpromoted (~15 mem/put) — IRRELEVANT
  (never executes at matrix scale; matrix L0 blocks >=16385B take ctab arm).

## verdicts

- (a) pos-hoist KILLED (0 savings, proven). (b) drain amortization UNSAFE
  (u64 overflows: 31+8x10=111>64) — dead by inspection. (c) n==0 removal
  UNSAFE (degenerate safety) + predicted — dead. (d) acc/nbits/out promotion
  = SROA class, dead per ANSWER-r27-mL9-1-FORMAL Q1b (prior art). (e) flush
  word-size (~500 stores/enc) + fast-site trims (<1% mass) — noise class.
- T3 interim: NO put_l0 sub-site with benefit-sign evidence at noPGO.
  DISCIPLINE (ANSWER-r28-flex1-1-PRELIM (b)): -O2 = directional-only,
  never banked. pos-kill firms at T0+PGO confirm (shared memo rig beds
  put_l0 once for tL5d-T2 + mL9-Q3, no double-bed): promotion at -O2
  without profile info is EXPECTED to hold under PGO (same loop shape,
  more info), but P2-lesson says PGO surprises — kill CONDITIONAL
  pending FORMAL rig. acc/drain structural read likewise PGO-confirm-owed.

## consumes

ANSWER-r28-mL9-1-PRELIM Q3 (rank) + ANSWER-r27-mL9-1-FORMAL Q1b (mass +
SROA-dead) + DROP-r26-mL9-bpre1 (divergence datum) + DROP-r25-memo-p1valid1
(P1 shape). Q-2 follows (kill concur + PGO-shape ask).
