# FLUSH4 — full corpus + cross-checks, zero drift (2026-09-17 ~09:20)

R8 probes cloned logic-verbatim (PORT pin → round9/bin-freeze only,
diff-verified) + rerun vs frozen M25 binary. ALL 14 outputs cmp-IDENTICAL:
- results.jsonl (179: COMP=130 RAW=45 END=4, self 130/130, o_dec_p 175,
  p_dec_o 175, ident 166, nondet 0, crash 0) + SUMMARY.txt + exp.jsonl (34)
- m12proof.json (legs 1-4 + gen + L0 + U15 pins)
- shaper.jsonl + SHAPER.txt (124; R8 §5 verdict holds: 42/42 COMP ident)
- shapesuf.jsonl + SHAPESUF.txt (175; 143/144 ident + carried p31/e01 delta)
- e2a.jsonl + E2A.txt (36: COMP 34/34 self+accepts, p_dec_o 36/36,
  ident 34 = R8 ceiling, 2 U10-CNT carried)
- sliver8.jsonl + SLIVER8.txt (8/8 ident, legs 8/8, END-exact, TAIL12 pin)
- e00za.jsonl + E00ZA.txt (37/37 valid ident, 246/246 mutant agree)
- unit.log: 691 PASS / 0 FAIL, exit 0 (single log, no abort split).

M25 moves ZERO valid-shape cells outside the new SHAPE-R12 corpus
(which the 179-corpus does not cover — no short-bearing k-run inputs).
u19 SHAPE-R bytes frozen (124-rerun identical = disjointness proof);
E2a slivers frozen (34 = ceiling); e00/ZA decode frozen.

SPECFINAL-v2 triage reference unused (no spec triage needed — every
number matches a frozen oracle, an R8 pin, or a merge-T5 pin; the one
pin miss, singleton3 30→32B both sides ident, is a layout-reconstruction
guess, explained in COMP-VERIFY-R9.md §2).

Next: COMP-VERIFY-R9.md (this flush's sibling file).
