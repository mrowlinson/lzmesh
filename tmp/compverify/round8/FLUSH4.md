# FLUSH4 — R8 task 4: e00/ZA spots + full corpus + cross-checks (2026-09-17)

Scripts: R7 `harness.py`/`m12proof.py`/`shaper.py`/`shapesuf.py` with 1-line
PORT pin each (diff-verified) + new `e00za.py` (u6q spots). All vs frozen M24.

- Full 179 corpus: `results.jsonl` ROW-IDENTICAL to R7 (COMP=130 RAW=45
  END=4, self 130/130, o_dec_p=175 p_dec_o=175, ident=166, nondet=0).
  `SUMMARY.txt` identical, `exp.jsonl` row-identical (34 rows), `m12proof.json`
  identical (legs 1-4 + gen + L0 + U15 pins all PASS).
- SHAPE-R 124 rerun: `shaper.jsonl` ROW-IDENTICAL + `SHAPER.txt` identical
  (42/42 COMP ident etc. per R7 §2 — M24 moves no k-run shape).
- SHAPE-P-SUF 175 rerun: `shapesuf.jsonl` ROW-IDENTICAL + `SHAPESUF.txt`
  identical (143/144 ident + p31/e01 carried delta — M24 moves no u18/u12).
- e00 valid sweep (A, 37 cells n=0..30 + textures): ident 37/37, self 36 +
  1 exit-10 (n=0 END, as R7 ZERO rows), o_dec_p 36, p_dec_o 36. u6q decode
  change = valid-shape no-op on e00.
- Mutant differential (B, 246 cells: every-k truncations + hdr flips +
  bo/fo extremes + trailing slack × 4 oracle base frames): port-vs-oracle
  agree 246/246, disagree 0. u6q fetch/slack strictness matches Apple on
  every forged byte tried. Complements merge-T6 5/5 + unit m21-wrap 8/0 +
  m23-match-wrap 12/0 + m16-mtf-za 7/0 (targeted u6q gates, all green).
- Zero crashes, zero nondet across all R8 probes (805 cells + EXP + m12).

Next: task 5 COMP-VERIFY-R8.md with R7→R8 delta.
