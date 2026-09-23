# FLUSH3 — R14 task3: full COMP corpus + cross-checks

15 scripts repinned (1-line PORT/POST each, diff-verified logic-verbatim
15/15, PRE pins untouched) → all exit 0 vs frozen M30 binary. (Repin sed
also touched the 2 new task-2 scripts' PRE lines; reverted — task-2
outputs were written before, unaffected.)

29/29 files ROW-IDENTICAL to R13: 179-cell corpus (COMP=130 RAW=45 END=4,
self 130/130, o_dec_p/p_dec_o 175/175, ident 166, nondet 0), EXP, M12,
SHAPE-R 124, SHAPE-P-SUF 175, E2a 36, sliver-8, e00/ZA 283, SHAPE-R12 40,
SHAPE-R12B 45 (g2b TAGDELTA carried), TOKREPEAT 40, E2c 21+2132 (F5-e2bmove
COMP32 pins hold), bandext 116 (flips 42, kept ident 64/64), E2b-R13 36
(CLOSED verdict holds on M30), R2 7/7, KEPTLEGS 64/64.

Zero regressions, zero unexpected flips: the ONLY M29→M30 behavioral delta
is the u27 R12CD flip set, which is disjoint from every carried corpus
cell (proven byte-equal across 179+124+175+36+8+283+40+45+40+21+2132+116
+36+7+64+EXP+M12 rows). SHAPE-R12B veto corpus untouched (its cells are
narrow-gap; the interior-G3-12 unit FAIL is a stale pin on a non-corpus
shape — task-2 sweep proves oracle agreement there).

SPECFINAL-v2 triage unused (no spec triage needed — zero corpus drift;
task-2 deltas are port==oracle byte-exact or documented fail-safe with
exact legs).

Next: task4 COMP-VERIFY-R14.md with R13→R14 delta.
