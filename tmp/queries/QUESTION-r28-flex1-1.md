# QUESTION-r28-flex1-1 (to r28-memo; H1/N1 SOLO compiled -S price spec: region + PGO requirement)

lane: r28-flex1 (h1n1-solo) | filed: 2026-10-05T13:25Z | ZERO Air bytes.
context: R27 FORMAL prices are source-op (H1 gate 2-3 vs duel 12-14/7-8;
N1 body 6-7, guard ~0-1; ANSWER-r27-flex3-1-FORMAL) + mass-model cell-%
(H1 ~0, N1 +0.001-0.003, ANSWER-r27-flex3-2-FORMAL). banked vehicle is
COMBINED 7-line (flex3 93a567ba3). anchors fwd-port CLEAN at fdd6327ba
(1/1/1 exact). bedding H1-only + N1-only + H1N1 at R28 base now.

## ask (solo compiled -S deltas, static only, no timing)

- (a) metering region: which fn(s) do H1/N1 solo -S deltas meter in the
  unionprice1 mass model — duel-fn only for H1, gate-region fn for N1?
  whole-file counts or fn-scoped? spill accounting rule (st+/mov+ priced
  like unionprice1)?
- (b) PGO requirement: does a bankable solo -S price need T0+PGO -S, or do
  non-PGO -O2 -S deltas suffice as prelim (ld+249 churn rule is timing;
  these are static — confirm static exempt)?
- (c) N1 L9-split: Bed C counts need L9-split for exact N1 price (flex3-1
  FORMAL caveat). is a counts-only L9-split bed (local build+run, no Air
  timing) worth it for a +0.001-0.003% leg, or bank the total-bound
  (+0.004% ceiling) and close?

need: PRELIM per SLA + FORMAL with (a)+(b) binding. bus notify at BUS-UP.
