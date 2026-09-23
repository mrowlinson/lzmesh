# FLUSH3 — full corpus + cross-checks, drift confined to TOKREPEAT rows

R10 probes cloned logic-verbatim (PORT pin round10->round11 only,
diff-verified 9/9; shaper12b docstring kept verbatim) + rerun vs frozen
M27 binary. 16/18 outputs cmp-IDENTICAL:
- results.jsonl (179: COMP=130 RAW=45 END=4, self 130/130, o_dec_p 175,
  p_dec_o 175, ident 166, nondet 0, crash 0) + SUMMARY.txt + exp.jsonl (34)
- m12proof.json (legs 1-4 + gen + L0 + U15 pins)
- shaper.jsonl + SHAPER.txt (124; E2c veto moves ZERO cells here — corpus
  holds no rlast<10 u19-COMP shape; u19-kept + siblings frozen)
- shapesuf.jsonl + SHAPESUF.txt (175; 143/144 ident + carried p31/e01 delta)
- e2a.jsonl + E2A.txt (36: COMP 34/34 self+accepts, p_dec_o 36/36,
  ident 34 = ceiling, 2 U10-CNT carried)
- sliver8.jsonl + SLIVER8.txt (8/8 ident, legs 8/8, END-exact, TAIL12 pin)
- e00za.jsonl + E00ZA.txt (37/37 valid ident, 246/246 mutant agree —
  decode frozen, no dec merge)
- shaper12b.jsonl + SHAPER12B.txt (45; LIT3 12/15 + g2b x3 TAGDELTA carried,
  LEAD11 6/6, vetoes/extras/freeze identical — u23 disjoint from u19/u21
  fixes, g2b reverse delta untouched as predicted)
2 files differ BY DESIGN (shaper12.jsonl + SHAPER12.txt): exactly the 12
LEAD1 cells flip non-ident->ident (lead1 26->25, solo modes-only 24,
len 27->26, esc 31->30, olanex identical) + E-long extra flips ident
25B (generalization) + summary lines (MERGE7 ident 9->21, LEAD1 0/12->
12/12 sizedelta [0] fdiff [-1], EXTRA ident 5->6) + all 24 R10 HEX lines
deleted (zero non-ident COMP/COMP cells remain). pinok 9/21 on the rerun
is the stale-R10-pin artifact; new pins verify 21/21 in tokrepeat.py.
lead2/litsingle/singleton3 rows byte-identical (frozen 9/9); e00/veto rows
identical (vetoes hold, L0/Huffman gaps carried unchanged).

SPECFINAL-v2 triage reference unused (no spec triage needed — every number
matches a frozen oracle, an R10 pin, a GAPLOG-u24/u26 golden, or a merge-T5
pin; the F5/bandext E2b->E1 moves are lane-predicted + merge-T6-classified
S5.9.a both-valid).

Next: COMP-VERIFY-R11.md (sibling file).
