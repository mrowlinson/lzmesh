# FLUSH3 — R13 task3: full COMP corpus + cross-checks

12 scripts repinned (1-line PORT/POST each, diff-verified logic-verbatim
12/12, PRE pins untouched) → all exit 0 vs frozen M29 binary.

20/24 files ROW-IDENTICAL to R12: 179-cell corpus (COMP=130 RAW=45 END=4,
self 130/130, o_dec_p/p_dec_o 175/175, ident 166, nondet 0), EXP, M12,
SHAPE-R 124, SHAPE-P-SUF 175, E2a 36, sliver-8, e00/ZA 283, SHAPE-R12 40,
SHAPE-R12B 45 (g2b TAGDELTA carried), TOKREPEAT 40.

4 files differ — ALL E2b-fix improvements, zero regressions:
- e2c.jsonl/E2C.txt: exactly 3 rows (F5-e2bmove ×3 → COMP32 oracle-ident,
  legs PASS). Sweep 2132 untouched (VETOEXACT 173/173, keptident 143/143).
  WIT pinok/identmatch counts shift on stale R12 pins (expect RAW45).
- bandext: 40 rows flip→kept-COMP oracle-ident (2-run (24..28,3..9) + 5
  3-run E2b-term shapes). flips 82→42 (ident 39/42, legs 42/42), kept
  ident 64/64. keptlegs.py closure: 64/64 ident + 4 legs. 3 remaining
  ODDFLIP = HUF-veto boundary (trailing sums 15/19/19 >10), fail-safe
  RAW, legs PASS — documented U25-HUF gap, unchanged rows from R12.
- E2c veto fully live; "badkept=40" is a stale E2c-model label (rlast<10
  must-flip rule predates E2b-term COMP; oracle agrees byte-exact).
- SPECFINAL-v2 triage unused (every delta = port==oracle byte-exact or
  documented fail-safe; no both-valid judgment needed).

Next: task4 COMP-VERIFY-R13.md with R12→R13 delta.
