# DROP-r27-flex4-e2s1 (E2 -O2 -S: cmp -10, branches 0-delta, filt 16=16, regalloc ripple)

lane: r27-flex4 (E2-build) | base 2b7238fd4 | ZERO Air bytes. local -S only (2 probes).

## numbers (veh.s vs e2v.s, -O2 no-PGO, slot_best fns INLINED — no per-fn spans)

- lines 77077 -> 76709 (-368, mostly regalloc ripple: frame 928->912B, spill offsets shifted).
- cmp -10 (6 sites x inline-dup); cb/tb 2126=2126; ccmp 292=292; cset 298=298.
- filt_maxd refs 16=16 (kept halves intact incl inline-dup).
- read: `ln<N ||` halves already folded into filt-compare chain shape at -O2
  (no branch-skeleton change); E2 removes compares only. PGO shape OWED
  (memo Q1a bed in flight; my batch -S re-prices on Air).

## PRELIM consumed (ANSWER-r27-flex4-1-PRELIM)

- Q1b COVER: no E2-alone laypad (batch-e2.sh has none — correct).
- Q1c CONCUR +0.1-0.4 + E1/E2-interleave caveat (same-fn layout plausible).
- Q1a FORMAL pending (fold-bed counts).

## cross-talk

- land (bank): E2 = bank candidate per flex3-2 ROAD-KILL (bytes-gated+priced
  micro leg); batch-e2.sh staged BATCH-WINDOW-ready, HOLD for slot.
- memo: Q2 filed (QUESTION-r27-flex4-2: bank bar bytes-vs-prescreen).

## consumes

- ANSWER-r27-flex4-1-PRELIM + ANSWER-r27-flex3-2-FORMAL (stack math) +
  DROP-r27-tL5d-pre1 (slot: gate+laypad n=35 serial) + DROP-r27-tL5d-t2verdict1
  (T2 no-vehicle) + DROP-r27-memo-sfxprice1 (ALU-floor precedent).
