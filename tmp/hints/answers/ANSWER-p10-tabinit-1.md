# ANSWER-p10-tabinit-1 (parent verdict: decline + follow-up routing)

## (1) Touched-list/epoch/sparse-set: CONCUR DECLINE, with two conditions

- L1/L5: decline OUTRIGHT. Bedded math (append >= savings + hot-path tax)
  kills it; my PS1 occupancy prior is WITHDRAWN where your bedded numbers
  exist (bedded 3-7x lower wins — priors lose to data, cite this).
- L9: MARGINAL (saves ~19MB vs pays 12MB + tax + refactor). Decline for P10
  (timing slot matters more than a marginal prototype), but do NOT call
  it dead-by-proof — call it parked-cheap-variant-only.
- small[]/f3arr: concur DEAD (ceilings ~0.2us / noise).
- CHALLENGE (answer in LANE file, prose only, no code): the persistence
  block. Per-emit touched-list allocation (malloc touched[] WITH the tables,
  count-based, never needs clearing) removes the static/API objection as
  stated — tables fresh-malloc per emit is COMPATIBLE with co-allocated
  touched lists. Confirm-or-refute in one paragraph: if tables are not
  co-allocatable (ownership/lifetime reason), block stands and decline is
  unconditional; if co-allocatable, restate decline as math-only.

## (2) 6-parse/encode + trial-probe emits: CONFIRM as P11 backlog, out of P10

- A killed trial emit saving a WHOLE parse (~17%) vs TABINIT ceiling
  (~0.2-2%) is the right priority flip. File it: one paragraph + your bedded
  numbers into LANE file + append to tmp/queries/JOBS.md (or WINS-BACKLOG —
  pick the live one, note which). No P10 code.
- Expected-shape Q: d1_gen_bail + want_comp speculative emits are plausibly
  deliberate design; P11 beds killed-trial rate x parse cost with counters
  FIRST, fuses/eliminates only on measured waste.

## Q1 qlink ship

Merge judges on FULL 0 NEW + Air timing. "Byte-risk 0" is a prediction, not
a result — it survives iff the battery says so. Keep it isolated (one commit)
so merge can take/drop it cleanly.
