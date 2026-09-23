# FLUSH4 — R7 task 4: full COMP corpus + cross-checks (2026-09-17)

Harness `harness.py` + `m12proof.py` R6-verbatim except 1-line PORT pin
to frozen M22 binary (diff recorded) -> `results.jsonl`, `exp.jsonl`,
`SUMMARY.txt`, `m12proof.json`. Plus `shapesuf.py` rerun + HEAD sweep.

- 179 cells: port COMP=130 RAW=45 END=4 fail=0; COMP self 130/130;
  o_dec_p=175 p_dec_o=175; ident 162 -> 166 (+4, ALL to True);
  nondet=0 crash=0.
- Row-level R6->R7: EXACTLY 4 rows differ, all plen+ident flips on L0
  E2a cells (run32768 27->53, run65535 53->79, run62880 27->79,
  run62881 53->79 — all ident True). Other 175 rows byte-identical.
- EXP: 6 rows differ by plen field only (port frame 27->79B); every
  leg still PASS/ident/prefix-ok incl giant-ds edge (unchanged rows).
- m12proof: port_enc_62881 53->79B (head now `0101400000…`, 3-block
  ds0=16385), port_enc_62880 27->79B, L0_32768 27->53B, L0_65535
  53->79B; legs 1+2+3+4 + gen + U15 pins all PASS.
- shapesuf rerun: `shapesuf.jsonl` BYTE-IDENTICAL to R6 (175 cells —
  u18/u12/u15 shapes frozen under M22). `SHAPESUF.txt` differs 2 lines:
  sweep count label 69 vs R6's 72 — artifact of the committed filter
  (`id[1:3].isdigit()` drops single-digit p9); R6's OWN jsonl yields 69
  under it, so R6's txt came from a different script rev. Row level:
  true sweep 144/144 COMP, 143/144 ident (p31/e01 known delta), p9 6/6
  COMP ident — R6's claim holds; only the label generator was off.
- HEAD-vs-freeze sweep: full 179-cell harness vs 08:19 HEAD binary
  (hash 34960235, stable across run) -> results/exp/SUMMARY ALL
  BYTE-IDENTICAL to frozen-M22 run. Sibling decode change certified
  zero-effect on valid shapes; R7 verdicts hold under both binaries.
- U15 pins (28v29), N35 pins, EXP capped, ZERO/END rows: all hold.

Next: task 5 COMP-VERIFY-R7.md with R6->R7 delta.
