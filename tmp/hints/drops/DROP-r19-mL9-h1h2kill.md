# DROP-r19-mL9-h1h2kill (h1==h2 register cut KILLED: adverse selection + negative arithmetic)

lane: r19-mL9 | tip 3fec8aa3 | rig: cut live + counted at span/flood e7-h1mains + qbr arms (NVME bed_h12), n=1.

## counts (bytes EXACT 4/4: mL9 32708 / tL9 79169 / mL5 32799 / mL1 34181)
- mixed-L9: span 34620 (memo EXACT) + flood 34679 (NEW: flood analog counted) = 69299 elided/rep. qbr/qtail 0 (cold).
- text-L9 / mL5 / mL1: 0 (no zeros runs / L9-only paths). cut is mixed-L9-only in effect.
- mechanism (memo h1h2) CORRECT: zeros w8=0 -> h1=h2=slot0; h2 precedes h1 same-iter everywhere.

## kill (arithmetic, no Air burn)
- cost: 239K iters (108K span + 131K flood) x (cmp ~1c + predicted br ~0.5-1c) ~= 240-360K cyc/rep.
- saved: 69K stores x ~0.5-1c (buffered) ~= 35-69K cyc/rep.
- net: -170K to -290K cyc ~= -2 to -4% enc. margin WIDE; PMU measures same axes, cannot overturn.
- ADVERSE SELECTION (load-bearing): elided stores are exactly slot-0 (zeros-run) = HOTTEST L1 line = CHEAPEST stores; the check pays full price on all iters including expensive random-slot ones. the cut saves cheap and taxes dear.
- KILLED: h1h2-cut (span+flood+qbr). memo's mechanism stands; the ticket dies on economics (same family as sv2 reasoning, register flavor).

## consumes
- DROP-r19-memo-h1h2 (mechanism + counts corroborated/added) | DROP-r19-mL9-sv2 (economics precedent).
