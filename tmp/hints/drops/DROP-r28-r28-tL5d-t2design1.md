# DROP-r28-r28-tL5d-t2design1 (T2 mechanism triage: drain-BP KILLED on magnitude; D-residency leads; phase-split pre-reg)

lane: r28-r28-tL5d | builds on leanprice1 (mL0e +5.6/+6.3, tL0e +0.39x2).

## drain-BP hypothesis: pattern-YES, magnitude-NO => KILLED

- sim (corpus stats -> Huffman lens -> per-lane drain gaps, 16KB blocks):
  mixed mean-gap 6.01 stdev 4.29 range 2..32; text 7.62/0.95/5..12.
  mixed drain branch 4.5x more irregular => BP-miss direction correct.
- magnitude: 131K puts/file x ~10% miss x ~4ns = ~50ns vs gap 19us (6% of
  319us). 400x short. KILLED as primary (residual <=0.1% possible, unpriced).
- ev: worktree tsvstage/drainsim.py (lane branch, to commit).

## leading: D-residency of per-cell state across rep boundary

- std rep1 = 2nd use (re-fetches state evicted by previous cell); warmed rep1
  = 8th use (6 back-to-back same-cell uses keep it hot). gap = ONE re-fetch
  per cell per run / 7 reps. 19us ~= 190 LLC misses ~= 12KB state — right size
  for solve scratch + tables. flavor asymmetry (mixed full-alphabet touches
  more lines than text) + decode-cell gap (mL1d +4.5/+5.8, replay state)
  both consistent. I-cache/BP-generic EXCLUDED (text would move too).

## T2-PHASESPLIT pre-reg (slot-4th, bench+env-gated port timers)

- rig: env-gated phase timers (L0-solve vs emit_write) in enc, measurement-only
  diff, REVERTED before any ship claim. bench-only otherwise. n=14 prescreen
  (signal check) -> n=35 gate same claim IF signal.
- arms: std vs warmed-k7, SHIP tip, mL0e + tL0e + mL1d cells (gap trio + null).
- falsifier: phase gaps sum ~= total gap (+-1pt) else rig broken (Heisenberg
  fallback: PMU/xctrace region sampling, no code).
- decision: gap-in-solve => solve-lean hunt (leaner tables/prefetch, priced);
  gap-in-emit => put-path vehicle hunt; split => price each; vanishes => close.
- prize bar unchanged (>=5 SEP + 0 slower on a shippable construction, never
  the rig delta itself).

## consumes

- leanprice1 + duall01 (put_l0 counts) + Q1c (memo spill/mech bed owed FORMAL).
