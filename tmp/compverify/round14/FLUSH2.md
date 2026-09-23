# FLUSH2 — R14 task2: R12CD 5-pin proof + sweep (M30 VERIFIED)

Script: r12cd_r14.py (new, 1210 rows → r12cd_r14.jsonl + R12CD-R14.txt) +
prebytes_r14.py (frozen-bytes proof). PRE=R13-frozen (M29), POST=R14-frozen
(M30), ORACLE live. All probes vs frozen binary.

PINS 15 (5 GAPLOG goldens × e01/e05/e09): flips 15/15 (all PRE RAW n+6 →
POST COMP), pinok 15/15 (27/30/31/30/34 EXACT), frameok 15/15 (tag/ds/bo/
fo/modes/single/end; modes A1 0x08 / B 0x00 / LR 0x40 as claimed, C/E
recorded 0x00/0x00), self/o_dec_p/p_dec_o 15/15, ident 15/15 (every pin
oracle-byte-identical incl full-hex PHEX lines), nondet 0. PINSEL 5/5:
port bytes identical across e01/e05/e09 per shape (selector-independent
layout as claimed).

VETOES 18 (6 shapes × 3 sels): flips 0, rawok 18/18 (POST RAW n+6), legs
18/18. Oracle agrees RAW on TIER/REM9a/REM9b/TRAIL1 (12 cells ident —
oracle independently confirms the 9/10 knife-edge: RAW at rlast 8/9,
COMP at 10). Oracle COMP on LITHUF ×3 (27B litc-13 Huffman gap, legs
exact) and TRAIL2 ×3 (trailing-r2 = u28 lane, legs exact, fail-safe).

E00 5: POST RAW n+6 5/5, legs 5/5. E-e00 oracle COMP87 (Huffman-lane gap,
pre-existing direction, legs exact).

SWEEP e05 1172 (2-long 672 + 3-long 500, u27-spec grid): flips EXACTLY
185 (u27 claimed 185 — independent count match), ALL RAW→COMP,
wide&&rlast>=10 on 185/185, BADFLIP 0 (U27-REM9 native holds; zero
rlast<10 takes). flip legs self/o_dec_p/p_dec_o 185/185 (oracle-accepts
100%: real Apple decoder takes every u27 emission). flip_ident 129/185;
56 non-ident = both-valid style deltas with exact legs (19 oracle-RAW
vs port-COMP = port tighter; 37 oracle-COMP split 11 port-tighter / 6
same-size / 20 oracle-tighter). NONFLIP 987: nonident 121 all pretaglen
equal; PREBYTES byte-proof 987/987 (zero drift off-flip). FAILSAFE
postRAW_oraCOMP 48/987, legs 48/48 (known-gate vetoes: TIER/lit-HUF at
big-L/G; PRE also RAW there). all_self/o_dec_p/p_dec_o/o_self 1172/1172,
nondet 0, crash 0.

R12CD verdict: PROVEN — 5/5 pins oracle-byte-identical, 185/185 sweep
flips oracle-accepted with exact legs, 987/987 non-flips byte-frozen.
Next: task3 full corpus + cross-checks.
