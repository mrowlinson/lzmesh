# FLUSH4 — full corpus + cross-checks: 24/24 row-identical to R11

Rerun method: R11's 12 scripts copied with 1-line PORT/POST pin each
(diff-verified logic-verbatim, 12/12) → run vs R12 frozen binary.
PRE pins kept (e2c/bandext still PRE=R10, so outputs directly comparable).
ALL probes vs frozen binary. No commits. No source reads.

Outputs: results.jsonl, SUMMARY.txt, exp.jsonl, m12proof.json,
shaper.jsonl, SHAPER.txt, shapesuf.jsonl, SHAPESUF.txt, e2a.jsonl,
E2A.txt, sliver8.jsonl, SLIVER8.txt, e00za.jsonl, E00ZA.txt,
shaper12.jsonl, SHAPER12.txt, shaper12b.jsonl, SHAPER12B.txt,
tokrepeat.jsonl, TOKREPEAT.txt, e2c.jsonl, E2C.txt,
e2c-bandext.jsonl, E2C-BANDEXT.txt.

Drift audit: cmp vs R11 → IDENTICAL=24 DIFF=0. Zero rows moved on:
- 179-corpus (COMP=130, ident=166, legs 175/175) + EXP + M12
- TOKREPEAT 40 (merge-7 21/21 ident + e00/vetoes/extras)
- E2c 21 witnesses + 2132 sweep (316→143, flips 173/173 ident+legs,
  VETOEXACT 173/173) + 116 bandext (82 flips: 39 ident + 43 mapped)
- SHAPE-R 124, SHAPE-R12 40, SHAPE-R12B 45, SHAPE-P-SUF 175, E2a 36,
  sliver-8, e00/ZA 283
- crashes/nondet 0 everywhere (same as R11)

Expected: POST binary is cmp-identical to R11 binary (FLUSH2), and
M28 reverted the tree to M27 — so DUT=M27 behavior must reproduce
R11 exactly. It does, on all 24 files / ~3400 cells.

Incident: blanket sed also re-pinned e2b_r12.py PRE (round11→round12);
caught by pin audit, restored to R11, re-ran → outputs cmp-identical
(E2B-RERUN-IDENTICAL). E2B-R12.txt / e2b_r12.jsonl stand as run with
PRE=R11.

Next: COMP-VERIFY-R12.md (DUT=M27 baseline, E2b-TERM open-pending-u28).
