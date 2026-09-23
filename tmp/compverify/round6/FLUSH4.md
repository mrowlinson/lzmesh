# FLUSH4 — R6 task 4: full COMP corpus + cross-checks (2026-09-17)

Harness `harness.py` + `m12proof.py` R5-verbatim (cmp-clean) ->
`results.jsonl`, `exp.jsonl`, `SUMMARY.txt`, `m12proof.json`.

- Row-level: SUMMARY.txt, results.jsonl, exp.jsonl, m12proof.json ALL
  BYTE-IDENTICAL to R5 (diff-clean). Zero cell drift on valid shapes
  from either u18 (encode) or u6p (decode): 179 cells, port COMP=130
  RAW=45 END=4 fail=0, COMP self 130/130, RAW 45/45, o_dec_p=175,
  p_dec_o=175, ident=162, nondet=0, crashes=0.
- M12 legs hold byte-identical (53B head 01d17a… legs 1+2+3 PASS,
  62880 control, L0 32768/65535/65536/100k, gen-62881 x3).
- U15 pins hold (aaba100 28v29, g4neg 32v33). N35 pins hold
  (p2-n35 e01/e05/e09 tok@11..12 = 7f00, 25B byte-identical).
- EXP capped byte-identical (32/32 legit + giant-ds edge).
- COMP rate note: the 179-corpus holds no p9..32 cells (p2/p7/p3-6/p8
  only), so u18's lift shows in the task-2 corpus (+144 cells at
  144/144 COMP there), not here. Corpus kept verbatim for delta-exact
  comparison; shapesuf.jsonl is the additive P-SUF record.

Next: task 5 COMP-VERIFY-R6.md with R5->R6 delta.
