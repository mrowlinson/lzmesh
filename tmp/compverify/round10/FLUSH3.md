# FLUSH3 — full corpus + cross-checks, zero drift (2026-09-17)

R9 probes cloned logic-verbatim (PORT pin round9->round10 only,
diff-verified 8/8) + rerun vs frozen M26 binary. ALL 16 outputs cmp-IDENTICAL:
- results.jsonl (179: COMP=130 RAW=45 END=4, self 130/130, o_dec_p 175,
  p_dec_o 175, ident 166, nondet 0, crash 0) + SUMMARY.txt + exp.jsonl (34)
- m12proof.json (legs 1-4 + gen + L0 + U15 pins)
- shaper.jsonl + SHAPER.txt (124; 42/42 COMP ident, vetoes agree-RAW)
- shapesuf.jsonl + SHAPESUF.txt (175; 143/144 ident + carried p31/e01 delta)
- e2a.jsonl + E2A.txt (36: COMP 34/34 self+accepts, p_dec_o 36/36,
  ident 34 = ceiling, 2 U10-CNT carried)
- sliver8.jsonl + SLIVER8.txt (8/8 ident, legs 8/8, END-exact, TAIL12 pin)
- e00za.jsonl + E00ZA.txt (37/37 valid ident, 246/246 mutant agree)
- shaper12.jsonl + SHAPER12.txt (40; 21/21 flips, U21-LIT2 6/6, vetoes hold)

Correction to FLUSH1 prediction: R9 V-intr2/V-adj (INTERIOR [r2]/[1,1]
at n26) do NOT flip — both-RAW ident, oracle agrees. TIER-2 gate:
n26 fails where n28 g11 passes by equality (28<=28, GAPLOG-u23).
The m25-shaper12-veto red pin is the LEAD-[1,1] cell [X1,Y1,A12,B12]
(vetoadj in R12B corpus: COMP 27B + oracle-ident x3), a different cell.
u19/u21 bytes frozen (124+40 reruns identical = disjointness proof);
E2a slivers frozen; e00/ZA decode frozen (no dec merge this round).

SPECFINAL-v2 triage reference unused (no spec triage needed — every
number matches a frozen oracle, an R9 pin, a GAPLOG-u23 golden, or a
merge-T5 pin; the g2b reverse delta is merge-T6-classified, S5.9.a).

Next: COMP-VERIFY-R10.md (sibling file).
