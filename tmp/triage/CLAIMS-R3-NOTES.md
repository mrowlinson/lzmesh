# CLAIMS-R3-NOTES.md — claims auditor round3 (M22-M25 + R8/COMP-R8/COMP-R9)

Date: 2026-09-17. Wall: gaplogs FINAL/closed only (no .c) + CLAIMS-AUDIT.md
+ CLAIMS-R2-NOTES.md + DECISIONS.md M22-M25 + FUZZDEC-R8 + COMP-VERIFY-R8/R9
+ OPEN-FIXES.md + REFRESH9-NOTES.md. No commits.

## Flush 1 — read inventory (task 1 done)

Read (allowed only):
- Gaplogs NEW: enc u19 u20 u21 u22 VERDICT-live + u23 Task1+2a+2b+2c
  (hunk4 landed, compile/freeze/flips owed, NO VERDICT); dec u6q FINAL
  (2 hunks) + u6r FINAL (match FAIL); u6t ABSENT (ENOENT, no-show).
- CLAIMS-AUDIT.md (R2: PROVEN 35 / LANE-ONLY 17 / CONTRA 9 [6 res,
  3 open: #39 #17b #53]) + CLAIMS-R2-NOTES.md.
- DECISIONS.md M22 (u19+u20, 52/52 + o53/o79, 569/4) M23 (u6r 7/7,
  636/6) M24 (u6q+u22, 5/5+9/9, 649/5) M25 (u21 21/21 + LIT2 6/6,
  691/0 green).
- FUZZDEC-R8 (M24 DUT, 425->423, 2 slack closes, REV-8 carried,
  overlong falsified) + COMP-VERIFY-R8 (M24 DUT, E2a 29->34, sliver-8
  8/8, spots 37/37+246/246, 179 row-ident) + COMP-VERIFY-R9 (M25 DUT,
  SHAPE-R12 21/21 + LIT2 6/6, 179+124+175+36+8+283 row-ident).
- OPEN-FIXES.md refresh9 (7 closes, 17 open) + REFRESH9-NOTES.md
  (M25 + R8 + COMP-R8 folded; COMP-R9 + u23-wiring postdate it).
NOT in allow (not read): FUZZDEC-R7, COMP-VERIFY-R7, all .c. R7 numbers
used here come via R8/COMP-R8/R9 delta/rerun tables + OPEN-FIXES carried
refresh7/8 entries.

## Flush 2 — re-grade (task 2 done)

UPGRADE to PROVEN (2): #56 u19 SHAPE-R (M22 T5 52/52 byte-ident
oracle + COMP-R8/R9 124 reruns row-ident 42/42); #57a u20
schedule+o53+B1 (M22 T6 o53 EXACT + o79 IDENT ds1=32768 + COMP-R8
29->34, 31 frozen).
SPLIT: #57 -> 57a PROVEN (schedule/o53/B1) + 57b CONTRA[resolved]
(TAIL13 absorb falsified, resolved by u22 M24 + COMP-R8 8/8).
NEW PROVEN (3): #59 u6q-slack (R8 2/417 byte-exact both-ok);
#61 u21 SHAPE-R12 + LIT2 (M25 21/21 + 6/6 + COMP-R9 21/21 + 6/6);
#63 u22 slivers (M24 9/9 + COMP-R8 29->34 + sliver-8 8/8,
ceiling 34/36 HIT).
NEW LANE-ONLY (2): #58 u6r match-FAIL (M23 7/7 forged, oracle legs
owed, COMP-R8/R9 no rerun); #62 u21 TOKREPEAT (9/21 ident, 12/21
lead1 style delta G8-class).
NEW CONTRA[open] (1): #60 u6q-overlong carried-REV close (R8 8/8
still REV, 0 flips either direction, hypothesis falsified).
HOLD: #19b LANE-ONLY (417->415, 2 slack closes, 415 non-slack);
#38 PROVEN (EXPECTED 62880 flip OCCURRED M22, not regress); #39
CONTRA[open] (U10-CNT 2 cells carried, ceiling 34/36); #47 PROVEN
(62881-53B superseded by 79B, o53 53B live); #52 PROVEN (lit holds
M23-M25); #53 CONTRA[open] (u6r fix + 7/7 + R7 0-flip + R8 added 0,
oracle legs owed); #17b CONTRA[open] (overlong exclusion added);
all others unchanged (R8/COMP-R8/R9 zero-drift/hold).
NO-CLAIM: u6t absent (ENOENT) + u23 wiring-only (hunks1-4, no
compile/freeze/VERDICT) + R2 5 carried.

## Flush 3 — triage audit + counts + re-verify (task 3 done)

Triage (refresh9 vs M22-M25 + R8/COMP-R8/R9): 7 closes CORRECT
(M25, u21+LIT2, R8 leg, COMP-R8 leg, E2a-except-U10-CNT, u6q SPLIT,
5-pin FIXED) + #53 tension STANDS correct + R7-holds-R8 correct.
STALE (2, post-refresh9): u23 "absent" -> now hunk4 landed (needs
wiring-only row); COMP-R9 "owed" -> now RAN (u21 PROVEN, needs
refresh10 bump). REFINEMENT (1): TOKREPEAT lead1solo modes-only
(COMP-R9 §2), not 1B-shorter.
Counts: PROVEN 40 / LANE-ONLY 17 / CONTRA 11 (7 res, 4 open: #39
#17b #53 #60) / no-claim 7. R2->R3: +5 PROVEN, LANE-ONLY 0 net,
+2 CONTRA, resolved 6->7.
Re-verify (priority): 1. 4th-mech-hunt (REV-8 + ZA-415, u6t no-show,
R9 decides) 2. wrap-probe rerun + oracle legs (#53/#58) 3. fullbattery-R5
post-M25 (E1/E2a re-census) 4. FUZZDEC-R9 5. u23 finish+merge+COMP
6. TOKREPEAT close (#62) 7. D-B7 boundary (#14) 8. Huffman-emit cell
9. M12-62879/80 re-probe (79B frames) 10. latent gates 11. triage
refresh10 (COMP-R9 + u23) 12. spec C-NEW1 docket.
CLOSED from R2: u19/u20 merges+COMP, u6r code+merge-proof+fuzz leg,
R7/R8 ran, u19/u20 triage staleness.
Files: CLAIMS-AUDIT.md updated (R3 deltas inline) + this file. No commits.
Wall kept (read_file only lane files, no .c, no port-source, no evidence).
