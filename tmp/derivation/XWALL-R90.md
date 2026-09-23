# XWALL-R90 — cross-wall merge prep (derivation lane, clerk round 90)

Basis: XWALL-R88 (this lane) + MAILBOX tail (#107 zone L4923-4967 + #108 staging
L4969-5046: queue-5 + R70-R90 audit rows) + P59 read-attempt x3.
NO .c contact. No commits. Merge-prep only — records, never grades.

## Scope notes (brief-directed)

- R84/R89 triage rows: BOTH FILED, consumed as filed, no flight.
  R84 L5027-5028 split 4+0+1unsat (A86/A87/A88-CLOSED + XWALL-R46-STAGED +
  R34-5th-carry). R89 L5042-5043 split 4+0 zero-unsat (A92/A93/A94-CLOSED +
  XWALL-R51-STAGED; A95-owed-next-never-pre-staged).
- P59 (PUBLISH-R59): ABSENT 3x ENOENT (initial + retry-x2 this round) →
  STAGE-UNSAT, scope-only. Converges R90-row P59-STAGED-UNSAT-carry
  (publish-second-unsat-after-R85-P57; recovery owned by publish-lane
  relaunch-if-absent-next). Never cite P59-landed / P59-graded.
- XWALL-R89 (this lane): NOT in read-allow; no claim. R90 deltas vs R88
  direct; R89-flight unknown, merger reconciles.

## (1) R88 delta (mailbox #107 + #108 R70-R90 vs XWALL-R88)

- P0: R88 "P0 1 TAIL-SUBSTANTIAL regrind-gated" → CLOSED campaign-pool
  (R31-supplement §2, #97; open 28, P0 0). Bar UNCHANGED text rides §3-pins.
- R8: R88 C10-TENSION (6/11-vs-11/11 coordinator-confirms) → RESOLVED:
  R8-GREEN 11/11 verdict-graded supplement (FULL-59752 DEC-0 + ENC-16794 +
  COMP-45.2% EXACT + 29/29-flip + RAW-89 + contamination-NEGATIVE).
  TAIL-REGRIND RETIRED; R23-Block-4 RETIRED; never re-owed as grind.
- Verdict chain: R31-supplement-CLOSED (P0-close + G6-GO-11/21 + dec98→99) →
  R32-convergence-HOLDS (R59/A62/P16/M39) → R33-CLOSED (#108 queue; A69/P40/
  TWIN-VERIFY-11/11/N4B-evidence) → R34 window CLOSED-BY-SUPERSEDE (absent
  x5 R80-R84; VERDICT-R35-RELAUNCH FILED R85: 11/21-HOLD-0-flips + R83-FLAG-
  SATISFIED + #107-reconfirmed + G21-80/20) → R35-CONVERGENCE-HOLDS (A89+).
- Publish: P31/P32-CLOSED (R67) … chain extends through P57-CLOSED-DIRECT
  (R86, resolves R85-P57-unsat); P59 ABSENT (this round). Publish stays NO
  (TWO-NARROWED-HOLDS; G5 twin-absent-blessed hard-blocker STANDS-narrowed).
- Audit: A70-CLOSED (R66+A69+R33-convergence) … A74 LANDED (R74 relaunch,
  resolves A72-absence-as-window) … A75-A95 chain CLOSED incl A92/A93/A94
  (R89), A95 (R90, R35-CONVERGENCE). A72-body still owed via relaunch;
  A73-slot owed; A96-STAGED-UNSAT 1st-round (R90).
- XWALL chain: R29-STAGED (#107) → R30-adopt → R31-STAGED (queue) → R32-R52
  STAGED (R70-R90 rows); R52-OWNS H65-owns-next + 58-grades + EXTENDED-R1-
  upgrade. R48/R49/R50/R51-filed-or-flight + R44/R45-in-flight + R36/R38/
  R40-in-flight per R90-row unknown-NEW-scope.
- v3/spec: N4-parent-CLOSED-7-cells-CONVERGENT (A65 §3, carried A66-A70);
  v3-ADOPTED-spec-lane-MAY-cite; N5-ceremony REMAINS; B4/B5-walled-owed.
- TWIN: TWIN-PASS-194/194-934-EXACT recorded + TWIN-VERIFY-11/11 folded
  (R33-carry, rides next per R70-F6); §3-pin-4 NARROWED (blessed-grade owed).
- Q15-probe-half NOW-SATISFIABLE-post-GREEN (flips + N2GAP1-pins + R14LEGS/
  R7/Q19/TWIN/U34-DEFS/EXTENDED legs EXCLUDED — not Q15 legs).
- G21: R88-era → 80/20 ACTUAL (#107; #106-79/20 VERIFIED-R67; /19-and-
  earlier stale-per-supplement; never cite 79-or-earlier as current).
- Net ~98% HOLD; 11/21 HOLDS; open 28; P0 0; #53/#58 STANDS (credit ONLY
  M23 T6 7/7); L0 zero contact (R37-ERRATUM; e00 LANE-OUT n+6).
- Zero emission legs anywhere in window (enc-merge NO-CLAIM + v3-HOLD).

## (2) Staleness marks (R88 lines → R90 disposition)

- "Open 28 P0 1→1 TAIL-SUBSTANTIAL regrind-gated" → STALE: P0 0 CLOSED
  campaign-pool (§3-4-pins follow-ups, cite-WITH-qualifier-ALWAYS).
- C10-TENSION (6/11-vs-11/11) → RESOLVED-CLOSED (R8-GREEN 11/11 filed;
  coordinator-confirm overtaken by supplement grade, no fault).
- "R8-DONE-fold may be due" → DUE-SATISFIED (verdict-graded supplement).
- "regrind-bar firing / bar-UNCHANGED-until-R8" → RETIRED (grind done).
- "R34 in flight filed-or-flight" → SUPERSEDED: R34 window CLOSED (x5
  absent); R35 RELAUNCH FILED; R35-CONVERGENCE-HOLDS.
- "M39 PRE-BAR-0(a/b-DONE-c-trivial-owed)" → ADVANCED: M39-EXECUTED-record
  (tree MOVED M38→M39 per P14); sanction/sequencing grade owed next-audit.
- "N4b-HOLD-8-items" → SUPERSEDED: N4-parent-CLOSED-7-cells-CONVERGENT
  (verify-owed-next; B2-note-b-confirm owed).
- "NEXT-AUDIT A68-now" → STALE: A68/A69/A70-CLOSED; next-audit A71-number-
  TBD (owns R45..R67 + R8-grade-check + §3-pins + … per #107-item-9).
- "NEXT-VERDICT OWNS full-docket, not filed" → CARRIES (docket extends:
  +R67 +A70 +P31/P32 +XWALL-R29 +R33-record +R70-F +… per #107-item-2).
- "H53-owns-next ADVANCED" → CARRIES-ADVANCED (R53..R67; packet unfiled;
  H54-TBD-after-H53-files).
- "G21 counts R88-era" → STALE: 80/20 ACTUAL (#107); value-diff per R53-F3.
- R88 C1-C9,C11 posture lines → CARRY (C-payload CONTAINED; enc-plan
  post-M39; v3-compiled; TWIN narrowing; #53/#58 STANDS; L0 clean).
- R88 "R33-NOW rule" → SUPERSEDED by R35-era: cite R33-CLOSED + R35-
  CONVERGENCE-HOLDS; never R34-open / N4b-HOLD-open / 6/11-current.

## (3) Owes-lists + checklist update

### Owes (R90)

- merger M39: H38..H53-apply (H53 still unfiled; H54-TBD-after-H53);
  R15-vs-R17-RESOLVED-merge-APPLIES; P15-vs-…-vs-P32-ordering-UNASSERTED
  (P25-then-…-then-P32 ASSERTED-record, rest merger-owns); R12-vs-R12-
  retry-identity (R12-retry-STILL-UNKNOWN); stale-marks AT MERGE/APPLY.
- verdict NEXT (full-docket, not filed): per #107-item-2 + R67 + A70 +
  P31/P32 + XWALL-R29 + R33-record + #106 + R70-F + REFRESH67-grant
  (H52/H53/H54/H55 ride merger-NOT-verdict-grants).
- audit next (A71-number-TBD): per #107-item-9 (R45..R67 + R8-grade-check
  + §3-pins-pin-4-narrowed + … + 13/13-pin-check + C12-narrowed-check).
  A72-body-via-R74-relaunch + A73-slot-if-filed + A96-body-if-filed ride.
- publish lane: P59 relaunch-if-absent-next (2nd unsat after R85-P57);
  P31/P32-bodies NOW-DIRECT (verdict-grade owed next).
- parent: M38-vs-M39-commit-decision; §3-pins (N4-note + N5-ceremony +
  N8/F2-note + second-vendor-twin owner-decision); v3-adopt (N1-N5→N4+
  N5; N5-L106-fix; B4/B5-walled); Q15-probe-half sanction; LONG-run;
  budget-cap ruling BEFORE oracle-leg staging.
- lanes: Q19-BYTES/probe bodies-DIRECT-owed-next-probe; TWIN blessed-
  grade + verdict-grade + 3-owner-decisions; RIDER-SCOUT executions-owed
  replay-lane-side; R6-exec parent-sanctioned; sealed-legs granted-runner.

### Checklist-1-8 (R90 state)

1. merge-queue (H38..H53; H53 unfiled; H54-TBD): OPEN — merger applies;
   R53..R67 advanced. (R88: same shape, shorter queue.)
2. verdict-docket (NEXT full, not filed): OPEN — docket per §owes.
3. audit-docket (A71-TBD): OPEN — per §owes; A48-A70 CLOSED-window.
4. §3-pins (N4+N5+N8/F2+pin-4-narrowed): OPEN follow-ups, never re-
   opening. (R88: regrind-bar; now RETIRED→pins.)
5. v3-adopt (N4-parent-CLOSED+N5): OPEN — N5 + formal-grade + B4/B5.
6. Q15-probe-half: NOW-SATISFIABLE — sanction + run owed.
7. publish-NO (TWO-NARROWED-HOLDS): OPEN — B1+B5 + §3-pins + H2/H3.
8. cleanup-HELD (0 freed): CARRY — budget-cap per-round.

## (4) Gaps (R90)

- P59-body-if-filed (publish relaunch) + A96-body-if-filed (audit
  relaunch) + A72-body-via-relaunch + A73-slot-if-filed.
- R48/R49/R50/R51-filed-or-flight + R44/R45-in-flight + R36/R38/R40-
  in-flight (R90-row unknown-NEW-scope); R43-tail-if-challenged.
- 13/13-pin STILL UNPINNED (pin next-touch); R56§-absent-backfill +
  head-relocation; below-L7460-check; R66-§-grade-check.
- R34-5th-round-via-R84 record (R80-R83 covered-by-R35); R35-record-
  check; A77-A95 record-checks.
- Q20-APPLY/Q20-bytes + R9-beyond-record + HUFTABLE-proofs + Q19-apply-
  body + DEFS-cert-half (G1/G2/G3) + G-table/G-solver + sealed-vector-
  legs + budget-cap + LONG-run + N4-bodies-A71.

## Never-cites (R90 refresh)

Never cite P59-landed/graded; R34-open; N4b-HOLD-open; N4-closed-bare;
6/11-as-current; C10-tension-open; regrind-owed; TAIL-GREEN-owed;
P0-open; 79-or-earlier G21 as current; /19-counts as current;
P25-vs-…-vs-P32-any-latest-bare; RIDER-SCOUT-runs-run; EXTENDED-GREEN;
sealed-substituted; Q19-apply-lifted; u35-emit-decided; listed-cell-
proven; second-vendor-done; v2-current-for-S3.10.
