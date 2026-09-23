# FLUSH3 — R8 task 3: E2a corpus + sliver-8 forensics (2026-09-17)

Script: R7 e2a.py logic-verbatim (docstring + 1-line PORT pin only) vs
frozen M24 binary → `e2a.jsonl`, `E2A.txt`. New `sliver8.py` → 8-window
legs + frame forensics → `sliver8.jsonl`, `SLIVER8.txt`.

- 36 cells: port COMP 34/34 self, ORACLE-ACCEPTS 34/34, p_dec_o 36/36,
  ident 29→34, nondet 0, crash 0.
- R7→R8 diff: EXACTLY 5 rows move, ALL slivers → ident=True at R7-oracle
  sizes (16394-16397: 27B→41/42/43/44B; 49165: 53B→70B). Other 31 rows
  byte-identical (o53/B1/onsets/guards frozen).
- Only non-ident = 2 U10-CNT RAW-carried (65536/100000, port-RAW vs
  oracle-COMP 79B) — u22 out-of-scope by design, frozen. 36/36 NOT
  achievable this round; 34/36 is the correct ceiling (FLUSH2 note).
- Sliver-8 (16394-16397 + 49162-49165, incl 3 windows absent from corpus):
  8/8 ident, 8/8 self, 8/8 o_dec_p, 8/8 p_dec_o, 8/8 END-exact. ds chains
  match oracle exactly ([16385]+RAW9..12 / [16385,32768]+RAW9..12).
  Tail-12 hex = tag00+u32(12)+12 literals+END — exactly R7's oracle shape
  statement. Full 8-window class closed vs Apple bytes.
- u22 lane claims (1787/1787) CONFIRMED on merged binary: sliver sizes,
  oracle-shape match, byte-freeze elsewhere. u22's "36/36" prediction is
  the only miss (conflated the 2 U10-CNT RAW cells as slivers).

Next: task 4 e00/ZA spots + full 179 corpus + shaper/shapesuf/m12 cross-checks.
