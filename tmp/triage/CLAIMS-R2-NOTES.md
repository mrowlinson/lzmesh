# CLAIMS-R2-NOTES.md — claims auditor round2 (M19-M21 + R5/R6 + COMP-R5/R6 + R4-battery)

Date: 2026-09-17. Wall: gaplogs FINAL/closed only (no .c) + CLAIMS-AUDIT.md
+ DECISIONS.md + FUZZDEC-R5/R6 + COMP-VERIFY-R5/R6 + DIVERGENCE-R4 +
OPEN-FIXES.md + REFRESH6-NOTES.md. No commits.

## Flush 1 — read inventory (task 1 done)

Read (allowed only):
- Gaplogs NEW: enc u15 u16 u17 u18 u19 u20 (all FINAL/VERDICT-live);
  dec u6l u6m u6n u6p (FINAL) + u6k (re-read for #16/#17 context).
- CLAIMS-AUDIT.md (R1: PROVEN 26 / LANE-ONLY 18 / CONTRA 7 [5 res, 2 open]).
- DECISIONS.md M19 (u17 OptA, 3-leg POSITIVE, 377/0), M20 (CLI-cap,
  R4-repro proof), M21 (u18+u6p, 474/0, T6 71/72). NO M22 (file ends M21).
- FUZZDEC-R5 (PASS-WITH-KNOWN-REMAINDER: TRUNC 2698->0, REV 1976->8,
  ZA 417 set-identical, valid 0), FUZZDEC-R6 (null-delta 425->425,
  wrap EXCLUDED for both remainder classes).
- COMP-VERIFY-R5 (M12 CONFIRMED: legs flip, 130/130 self, o_dec_p 175,
  byte-ident 162, EXP byte-identical), COMP-VERIFY-R6 (SHAPE-P-SUF
  144/144 COMP self+oracle-accepts ident 143/144; lit 2/2 agree-refuse;
  match 0/7 DIVERGE port-accept/oracle-refuse; 179-corpus zero drift).
- DIVERGENCE-R4 (M16 DUT: E1 20372 + E2a 234 + E2b 1, zero DEC/ADV).
- OPEN-FIXES.md refresh6 + REFRESH6-NOTES.md (6 closes, 18 open).
Absent: u6o (no-show all run), u6q (nonexistent); task cited u6l-u6q,
on-disk dec set = u6l u6m u6n u6p only.
NOT in allow (not read): FUZZDEC-R4, COMP-VERIFY-R4, PERFMUST-R3,
all .c. R4-row numbers used here come via FUZZDEC-R5 delta tables
(R4 column) + OPEN-FIXES carried refresh4 entries.

## Re-grade (task 2) — delta vs R1

UPGRADE to PROVEN (5): #16 expansion-5 GONE (R5 DIFF 0 + COMP-R5/R6
EXP byte-ident, holds R6); #17a C21 non-e00 8/16 (R5 both-refused
+1,968 exact, holds R6); #19a valid-ZA 131 GONE (R5 valid 2240/2240
+ R4 numbers via R5 delta, holds R6); #20b u6m later-litc root
(M19 OptA merged + 3-leg POSITIVE + COMP-R5); #49 general-62881 27B
(COMP-R5 self+oracle PASS e01/e05/e09).
SPLIT: #17 -> 17a PROVEN (non-e00 8) + 17b CONTRA[open] (e00 8 need
non-C21 mechanism, P1); #19 -> 19a PROVEN (valid 131) + 19b LANE-ONLY
(mut 1058/1475 flipped, 417 carried P1 non-fetch).
CONTRA[open]->CONTRA[resolved] (1): #48 u16-M12 (M19 u17 rework +
COMP-R5 3/3; E1-37/37-VOID precedent stands).
NEW PROVEN (4): #50 u17 later extra=ds-3 (M19 + COMP-R5); #51 u6n
no-dec-edit disposition (M20 + R5: 8 kept, 1968+2698 fixed cap-side,
added 0); #52 u6p lit-FAIL mechanism (COMP-R6 2/2 agree-refuse);
#54 u18 SHAPE-P-SUF emission (M21 T6 + COMP-R6 144/144 + PERFMUST
extra probe per triage).
NEW CONTRA[open] (1): #53 u6p match-saturate + ZA-flip prediction
(COMP-R6 0/7 agree, fresh REV divergence; pre-fix agreed).
NEW LANE-ONLY (3): #55 u18 byte-identity (143/144, p31/e01 take-point
delta open); #56 u19 SHAPE-R emission (21/21+36/36 E1-only, unmerged);
#57 u20 E2a budget-split (839 E1-only, o53-EXACT lane-computed vs
R4 census, U20-B1/Tail13 open, unmerged).
HOLD (all others unchanged): PROVEN holds incl #38 u10-L0 (merged
binary frozen; u20 pending merge WILL change 62880 bytes = E2a fix,
not regress — expectation recorded); LANE-ONLY holds incl #14 D-B7
boundary (still owed), #25b/#28 Huffman core (emit cell still owed),
#33/#35/#44 latent gates, #46 U15-1B delta (COMP-R4/R5/R6 confirm
28v29 persists); CONTRA holds #39 u10-CNT[open].

## Triage-close audit (refresh6 vs M19-M21 + R5/R6/COMP)

Correct: M21-merge, u18 PROVEN, u6p-lit PROVEN + match SPLIT, R6/COMP-R6
legs, R5-holds-R6, M12 PROVEN, TRUNC/REV-1968 PROVEN, ZA-valid PROVEN,
E1/E2a/E2b OPEN-as-stale-ceiling, D-B7/E-B4/E-B7 MERGED-not-proven.
STALE (2, post-refresh6 landings): u19 "hunks 1-4, rate owed" -> now
VERDICT-live (21/21 + 36/36, needs merge-pending bump); u20 "gaplog
absent" -> now LANDED lane-side (needs new row, LANE-ONLY).
R1 process fixes 1-4 ADOPTED (refresh4: split labels, proof pointers,
E1-scope rule, boundary-pair gates). Fix 5 (M-log diff first) needs
re-run (2 stalenesses above).
New precedent (#3 lane-coherent-but-battery-negative): u6p-match —
forged-vector self-proof (same-reading, C7-class) predicted
clamp-accept, Apple refuses. Extends C7: forged mechanism demos need
oracle cross-legs, not just lane discriminators.

## Counts (final)

PROVEN 35 / LANE-ONLY 17 / CONTRA 9 (6 resolved, 3 open: #39 u10-CNT,
#17b C21-e00-8, #53 u6p-match) / no-claim 5 (u6c/u6d/u6g checkpoint-only,
enc-u6/u6b BLOCKED, u6o absent).
R1->R2: +9 PROVEN (5 upgrades + 4 new), -1 LANE-ONLY (4 upgraded out,
3 new in), +2 CONTRA (1 split + 1 new, both open), resolved 5->6.

## Re-verify list (priority order, R2)

1. u6p-match-FAIL correction (FAIL on wrapped||mc+2-overflow) + unit/smoke
   re-green, BEFORE next fuzzdec. (Closes #53; expect 0 wrap-class flips.)
2. Fullbattery-R5 post-M21: E1/E2a re-census (decides u15/u17/u18 narrowing
   + E2a-current; u20 unmerged so E2a stays open). (Decides #19b volume,
   #55/#56/#57 follow-ups.)
3. FUZZDEC-R7 post-match-FAIL (0 wrap flips? 0 new rows? same pools +
   frozen pair + pinned oracle). (Closes #53 row-level; re-tests #17b.)
4. P1-mech-hunt: REV-e00-8 (#17b) + ZA-417 (#19b), non-wrap non-cap.
   (Dec + fuzzdec lanes.)
5. u19 merge + COMP-VERIFY (SHAPE-R k-run byte-identity). (Decides #56.)
6. u20 merge + COMP-VERIFY + fullbattery (E2a o53-ident, o79 U20-B1 middle
   pin, TAIL13 slivers). (Decides #57; EXPECTED: 62880 flips single->3blk.)
7. D-B7 positive boundary probe T62912/62913 + R62880/62881 on merged
   binary. (Closes #14; owed since R1.)
8. Huffman-emit end-to-end cell + oracle cross-decode. (Decides #25b-part,
   #28, #34.)
9. M12-62879/80 re-probe (CLI rc vs byte-exactness, <=80-input window).
   (Tension note on #50/M12; enc/fuzz lanes.)
10. Latent gates E-B7 +C3 (#35), E-B4 short-rule (#33/#44), finder
    reconcile u2-vs-u12-vs-u18 consts (#23). (Battery-gated.)
11. Triage refresh: bump u19 to merge-pending, add u20 row, diff M-log
    first (process fix 5 hygiene).
12. Spec: S4.4 wrap carve-out (term-clamp MUST NOT cover u32 overflow;
    M5/M6/M7 controls). (Spec-side, on #53 evidence.)
CLOSED from R1 list: R4-bundle (via R5 deltas + carried R4 entries +
R5/R6/COMP-R5/R6 direct), general-62881 legs (#49), u17/u6m converge
(#20b/#50), triage M17/M18 staleness (refresh4/5/6 folded; new
staleness in item 11).
