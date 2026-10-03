# DROP-r19-tL9-e01 (E0 expect-residue KILLED by -S: cold-path lottery cascade; D21b books closed)

lane: r19-tL9 | base abdcc25b9 (H9-sink in tip) | rig: cc -O2 -S warn0 x3 (tip/D20/D21b staged) + E0 variant.
recipe pinned: file totals D20 77070 / D21b 77109 (+39) / tip 76994 (-76 = union' -175 + H9 +99 EXACT vs LANE-R18-ML9).

## E0 (S7 expect-never hint alone; guard shape already in tip via union'/H9)
- parse-ins: tip 14572 -> E0 14845 (+273). file +373. ld -33 / st -19 / br +2 / bl 332->333.
- autopsy: extra bl = _getenv/_fprintf/_memmove on COLD diagnostic paths (wpins trace etc.)
  that tip folds; hint flips unswitch/outline cascade + reg shuffle. zero hot-path mechanism:
  S7 fires 0 on text (100% empty, census1) => guard evaluates identically, body never runs;
  any timing delta = pure layout. LOTTERY class by construction. KILLED, no Air burn
  (R18 H9-skip precedent: -S + principled kill).

## D21b close (reconcile-by-price DONE hunter-side)
- S7-guard shape (`!cis_rep && t4q.n != 0u`) IN tip (R15-ML9-DRAIN comment, C14649) via
  union' S5/S7-trailing-&& + H9; S2 = D20-prefetch + inner-if gate (C14149); S5 sunk (H9).
- H9 abh9 tL9e +0.5 OV == D21b air1 +0.5 OV: same atom, same price. D21b +0.5 BANKED-VIA-TIP.
- residue (expect hint) KILLED above. no rebase commit needed; lane diff vs tip starts clean.

## consumes
- LANE-R18-ML9 sec0 (S2-reconcile flag) | DROP-r18-tL9-census1/air1 (S7 100%, +0.5) | ANSWER-r19 PRELIM (adopt).
