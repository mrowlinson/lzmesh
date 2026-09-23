# FLUSH2 — R13 task2: E2b n39-class 3-leg proof (M29 CLOSES E2b)

Script: e2b_r13.py (new, 36 rows → e2b_r13.jsonl + E2B-R13.txt) +
rsw2.py follow-up (7 rows → rsw2.jsonl + RSW2.txt). PRE=R12-frozen
(M27), POST=R13-frozen (M29), ORACLE live. All probes vs frozen binary.

MERGE 21 (7 witnesses × e01/e05/e09): flips EXACTLY 3 = F5-n39 ×3
RAW45→COMP32 (the fix), flipmatch 21/21. Non-F5 prebytes 18/18
(F1 RAW35, F2 RAW38, F3 RAW30, F4 RAW39, F6 COMP27 kept, W-6x6
RAW42). Pins 21/21, self/o_dec_p/p_dec_o 21/21, ident 21/21
(F5 ×3 now oracle-identical), nondet 0.

32B PIN ×3: e05 oracle 11/11 T5b checks (re-corroborated) AND port
11/11 same checks AND port==oracle full-hex identical. e01/e09 also
byte-identical 32B (same hex all 3 selectors). Legs 3/3 each.

SWEEP (r0,3,4) e05: post RAW25/RAW33/COMP32/COMP32/COMP36 = oracle
sizes EXACT, ident 5/5 (n≥39 byte-identical, stronger than size),
legs 5/5 all four.

RSWEEP (32,3,R) R=3..9: COMP+ident 6/7, legs3 7/7. R9 (trailing 12)
post RAW50 vs oracle COMP36 — fail-safe at documented U25-HUF
boundary (litc=13>10 veto), legs exact, not a regression.

R2 (32,R) R=3..9 (u28-shape): COMP 7/7, ident 7/7, legs3 7/7 —
u28 Task-3 claim independently confirmed, R-3 generalizes.

E2b-TERM: CLOSED on M29 (n39-class byte-identical both decoders).
Next: task3 full corpus + cross-checks.
