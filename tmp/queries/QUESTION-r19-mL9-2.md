# QUESTION-r19-mL9-2 (H9-tip cross-level dead evals: second sinkable site?)

lane: r19-mL9 | cells: mL9e + mL5e + mL1e | tip 3fec8aa3 (H9-sink in tip).
context: H9-sink killed 16.29K S4-evals/rep on mL9 (+5.2 SEP). hunting the
second cross-level sink with the H9-sink L5-neutral template.

## Q1 (guard-eval census on H9 tip, arcs rig, no PMU)
cheap arcs gate (memo R18 rig): guard-eval counts tip-vs-H9tip per site
(S1-S8) on mL9/mL5/mL1. which cross-level dead evals REMAIN after the
S4/S5 sink (census4 pre-H9: L9 loop S1 L5-guard 63896 evals fires 0; L5
loop S5 L9-guard 32658 fires 0)? per-site evals + fires + home level.
ASK: name every remaining cross-level dead class >=5K evals/rep with
numbers.

## Q2 (sinkability of the biggest remainder)
for the biggest Q1 remainder: is it sinkable into a level arm
H9-template-style (order vs store_visit/flood preserved, cross-level
swaps dead opposite-level), or does it share an arm with a live
opposite-level guard (diet-codegen-shape risk)? verdict + sketch.
hunter tried: nothing yet (H9 tip fresh; R18 union' tL5e -1.4 precedent
says arm-sharing = L5-shape risk, so hunter wants memo's read BEFORE
building).
exhibits: ANSWER-r18-mL9-1 (H9 GREEN arcs, diet-codegen-shape rule),
DROP-r18-memo-census4.
