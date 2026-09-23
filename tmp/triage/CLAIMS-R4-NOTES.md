# CLAIMS-R4-NOTES.md — claims auditor round4 (M28-refusal + M29 + COMP-R12/R13)

Date: 2026-09-17. Wall: gaplogs u25/u27/u28/u6v (claims only, no .c)
+ CLAIMS-AUDIT.md + CLAIMS-R3-NOTES.md + DECISIONS.md M28/M29 +
COMP-VERIFY-R12/R13 + OPEN-FIXES.md + REFRESH12-NOTES.md. No commits.

## Flush 1 — read inventory (task 1 done)

Read (allowed only):
- Gaplogs NEW: enc u25 VERDICT (35B term, E2b-TERM LIVE lane-side,
  byte-ident NOT claimed) + u28 VERDICT (32B rework, 78/78 REAL
  lane-decoder, pin-hex match, R-sweep 7, E2c preserved, freeze
  holds) + u27 VERDICT (SHAPE-R12CD, 5/5 goldens + 185/185 sweep,
  7946/0, black-box lane-decode, byte-ident NOT claimed); dec u6v
  FLUSH1 intake only (P1-ANSWERS Q1+Q2 rules read, zero code, no
  VERDICT).
- CLAIMS-AUDIT.md (R3: PROVEN 40 / LANE-ONLY 17 / CONTRA 11 [7 res,
  4 open: #39 #17b #53 #60]) + CLAIMS-R3-NOTES.md.
- DECISIONS.md M28 (u25 REFUSED: T5 111/9, COMP35 SELF+ORACLE
  refused x3, T5b oracle-32B pin, revert 3407/127544, 810/0) +
  M29 (u28 merged: T5 145/145 x3 runs, pin byte-ident hex, u27
  racer EXCLUDED non-final, unit 807/3 stale F5 pins).
- COMP-VERIFY-R12 (M28-refused DUT=M27: POST cmp-identical to R11
  binary, 24/24 row-ident, revert 21 0-flip, OPIN 11/11 32B
  generalizes, sweep 5/5 = merge record, 810/0) + COMP-VERIFY-R13
  (M29 DUT: E2b CLOSED, 21-cell proof exactly 3 flips F5->COMP32
  ident 21/21, pin 11/11 port==oracle x3, sweep ident 5/5, RSWEEP
  6/7 + R2 7/7, bandext 82->42 kept 64/64 ident+legs, 20/24
  row-ident + 4 improved, ZERO regressions, 807/3 stale pins).
- OPEN-FIXES.md refresh12 (M28-refusal + u25-refuted + R12-leg +
  m22-fixed closes; u28 LANDED merge-pending; u27 hunks1-3;
  u6v ABSENT at refresh time) + REFRESH12-NOTES.md.
NOT in allow (not read): u19-u24/u26 gaplogs, M26/M27, COMP-R10/
R11, FUZZDEC rounds, all .c. M26/M27/COMP-R11 facts below come
via OPEN-FIXES/REFRESH12 carried entries + R12/R13 rerun tables.

## Flush 2 — re-grade (task 2 done)

UPGRADE to PROVEN (1): #62 u21 TOKREPEAT (R12/R13 TOKREPEAT 40
reruns 21/21 ident + pins + modes row-ident; closed by u24 fix
per triage M27, not u21 bytes as landed — #48/#57b precedent).
SPLIT u25 -> #64 CONTRA[resolved] (35B design: lit R+2 zeros +
len [R-1,C0] + derived accepts; M28 T5 SELF+ORACLE refused x3,
R12 OPIN 32B generalizes; resolved by u28) + #65 PROVEN
(9B-gating survives verbatim + tok-0xC0 T5b MATCHES + veto-
removal safe: M28 T5 E2c/freeze HELD, M29 D, R13 VETOEXACT).
NEW PROVEN (2): #66 u28 32B emission+accepts (M29 T5 145/145 +
R13 21-cell 3-flip proof ident 21/21); #67 u28 byte-identity
(M29 pin x3 full-hex + R13 sweep 5/5 + R2 7/7 + bandext kept
64/64 — stronger than lane self-decode-only probe).
NEW LANE-ONLY (2): #68 u28 U25-HUF closure (fail-safe PROVEN:
R13 RSWEEP-R9 + 3 ODDFLIP RAW legs exact; HUF emission open);
#69 u27 SHAPE-R12CD (lane-Final 7946/0 black-box exact, M29-
excluded non-final, no COMP rerun — merge/COMP owes proof).
NO-CLAIM: u6v FLUSH1 reads-only (zero code, no VERDICT);
u23/u24/u26 stay triage-graded (merged per triage M26/M27 +
COMP-R11, refrozen R12/R13; R4 audit owed, out of R4 allow).
HOLD: all other verdicts (R12 24/24 row-ident + R13 20/24 +
4 improved, zero regressions: #38/#47 E2a+m12proof, #56 SHAPE-R
124, #61 SHAPE-R12 40, #63 sliver-8, #59 slack, #19b ZA-415
283 row-ident, #39 U10-CNT 34+2, #17b/#60 no dec merge,
#53/#58 R12+R13 both no wrap rerun — tension STANDS).

## Flush 3 — triage audit + counts + re-verify (task 3 done)

Triage (refresh12 vs M28/M29 + R12/R13): 4 closes + 3 landings
CORRECT (M28-refusal, u25-refuted, R12-leg, m22-fixed, u28-
LANDED-pending, u27-hunks1-3, u6v-absent-at-refresh) + #53/#58
STANDS correct + 35B-ban correct. STALE (5, post-refresh12):
u28 merged M29 + R13 E2b-CLOSED; u27 now Final; u6v now FLUSH1;
F5 3 pins newly stale (807/3); COMP-R10 fold still owed.
Counts: PROVEN 44 / LANE-ONLY 18 / CONTRA 12 (8 res, 4 open: #39
#17b #53 #60) / no-claim 8. R3->R4: +4 PROVEN, LANE-ONLY +1 net,
+1 CONTRA, resolved 7->8.
Re-verify (priority): 1. 4th-mech-hunt (u6v FLUSH1, code owed,
R9 decides) 2. wrap-probe rerun + oracle legs (#53/#58) 3.
fullbattery-R6 post-M29 (E1/E2b-459/E2c-120/Adv/E2a) 4. u27
merge + COMP-R14 (#69) 5. U25-HUF close (#68) 6. FUZZDEC-R9
7. D-B7 boundary (#14) 8. Huffman-emit cell 9. M12-62879/80
re-probe 10. latent gates + TOKREPEAT-watch + rem<9 analogs
11. test-lane F5 repin + n39 pins 12. triage refresh13 13. spec
C-NEW1 docket.
CLOSED from R3: TOKREPEAT (#62->PROVEN); u23 item (triage-
graded, audit with expanded allow owed); R5 ran (superseded
by R6); refresh10 staleness (new staleness item 12).
Files: CLAIMS-AUDIT.md updated (R4 deltas inline) + this file.
No commits. Wall kept (read_file only allowed files, no .c,
no port-source, no evidence).
