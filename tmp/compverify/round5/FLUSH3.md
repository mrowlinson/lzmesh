# ROUND5-FLUSH3 — full corpus + cross-checks + EXP (task 3 done)

harness.py (R4-verbatim, 179 cells + EXP sweep) -> results.jsonl, exp.jsonl, SUMMARY.txt.

- cells=179 port_COMP=130 RAW=45 END=4 fail=0 (tags unchanged vs R4)
- self_COMP 130/130 (R4 128/130), self_RAW 45/45, self_all 175, nondet=0
- oracle_dec_port 175 (R4 173), port_dec_oracle 175 (same), byte_ident 162 (same)
- R3SUBSET: 118/118 self_COMP, o_dec_p 161, p_dec_o 161, ident 159
- Zero COMP-FAIL / ODD rows. 4x n=0 exit-10 symmetric (unchanged artifact).
- N35 pin HOLDS: e01/e05/e09 tok@11..12=7f00, 25B ident.
- EXP: exp.jsonl byte-IDENTICAL to R4 (32/32 legit ident + giant-ds edge same).
- Row diff R4->R5: exactly 2 cells x 2 fields (run62881-e00 + run65535-e00,
  self + o_dec_p exit-10->PASS). All plen/olen/tags/idents unchanged.

Next: task 4 COMP-VERIFY-R5.md.
