# REFRESH120-NOTES — triage (A138-CLOSE + P72-DIRECT + XWALL-R86-intake + A139-stage)

Date: 2026-09-18. Lane: triage. Reads (read-allow ONLY): AUDIT-R138 full
118L DIRECT + AUDIT-R139 absent-3x (initial + retry-x2 ENOENT) + PUBLISH-R72
1001L (verdict+basis+§1+cross-checks+GAPS+READS DIRECT; L700-956 carried-
via-structure owed-if-challenged) + XWALL-R86 1352L (basis+§1+§6+§7-tail+
READS DIRECT; mid-§§ carried-via-structure owed-if-challenged) + MAILBOX
tail (R119 row L5132-5133 first-hand; R115-R118 rows + queue-5 + #107-zone
second-hand via row-records converging per lane-window). FORBID honored:
no base search, no main LZMESH, no evidence, no .c. No commits.

## 1. Closes — split 3+0+1unsat

- A138-CLOSED (118L DIRECT-FULL): R117-SOUND (P69-CLOSED-DIRECT-1650L +
  XWALL-R83-INTAKE + A135-unsat-1st; split-2+0+1u) + R116-SOUND (A133 +
  A134 + P68 + XWALL-R82; split-4+0) + R37-CONVERGENT (11/21 HOLD, 0
  G-flips, DEF-2-FLIPPED, ~98%; Q23-Q27 DIRECT; blockers closed-or-scoped)
  + R34-29th-round-via-R35 + #108-PASS-5/5+48/48-HERE; 0 faults, 5 INFO
  (R34-15th-hold, R37-§4-clarity, P69-mid-carry, A135-unsat-1st,
  first-hand-upgrade). RESOLVES-R119-A138-UNSAT-2nd-round (1st-at-R118;
  storm-timing-no-fault). A138-correct-at-A138.
- P72-CLOSED-DIRECT (1001L; verdict-L272-338 + basis-L1-36 + §1-delta +
  cross-checks + GAPS + READS-3/3 DIRECT; L700-956 carried-via-structure):
  Publish? NO. 11 GO + wall/iOS GO; 10 NO-GO; ZERO gate flips vs P71.
  XWALL-R69-247L-folded (R67-adopt + P55-unsat-2nd-SUPERSEDED-by-P55-LANDED
  + R77-REVERIFY-NO-NEW + R67-record-check + R66/R68/R65-scope-retirements
  + staleness + owes + checklist-19 + blockers + GAPS + ends-L5007) +
  #108-NO-NEW-INTAKE (R116-L5123-5124-RECONFIRMED + R98-R115-overlap-INTACT
  + ends-L5124-ZERO-BYTES-MOVED-vs-P71; append-only-staging-untouched) +
  #108-STAGED-CARRIED + #107-CARRIED-as-latest + P71-ADOPTED-wholesale
  (GATE-1 + GATE-2) + P70-filed-or-flight-scope-EITHER-WAY + G21-80/20-
  HOLDS-DECLARED + tree-UNMOVED (M39 freeze via-P71). P72-correct-at-P72.
- XWALL-R86-INTAKE-CLOSED (1352L; basis-L3-35 + §1-owes + §6-C1-C13 +
  §7-tail + READS-3/3 DIRECT; mid-§§ carried-via-structure): R82-adopt-
  whole (~1198L) + P57-FILED-fold-DIRECT (~1586L; NO-11/21-zero-flips-vs-
  P56; RESOLVES-R82-P57-UNSAT-1st-round) + R35-CLOSED-record (11/21-HOLD +
  R34-window-CLOSED-BY-SUPERSEDE; R34-5th-via-R84-NOT-covered rides check)
  + A89/A90-CLOSED-records (RESOLVE-R85-A89 + R86-A90 unsats) + A91-STAGED-
  UNSAT-1st + R47/R48/R49-STAGED-records (all-adopt-R46-NEW) + #107-TAIL-
  RECONFIRMED (L4960-4967 + READS-L4967) + #108-STAGING-R85/R86/R87-NEW-
  intake (queue-5 + R70..R84-reconfirmed; splits-2+0+2u/3+0+1u/2+0+1u) +
  R86-NEW-14-riders + twin-pack + C1-C13; ends-L5037. Intake-verify-ONLY-
  never-re-fold. R86-correct-at-R86.
- A139-STAGED-UNSAT-carry (absent-3x-ENOENT-1st-round-HERE-initial-plus-
  retry-x2-per-brief; writer-possibly-in-flight-storm-timing-no-fault;
  CONVERGES-prior-unsat-pattern-no-fork; recovery-owned-by-audit-lane-
  relaunch-if-absent-next). A140/P73-owed-next-never-pre-staged-per-R89.

## 2. #108-queue cross-check — PASS-5/5+50/50-HERE

- Queue-5 INTACT second-hand (P35-CLOSED + P36-CLOSED + R33-CLOSED +
  XWALL-R31-STAGED + A72-STAGED-UNSAT; L4971-4979, no truncation; via
  R115/R116/R117/R118/R119-row-records converging per lane-window).
- #107-zone PRESENT second-hand (L4923-4967; #107-REMAINS-latest-refresh;
  intake-verify-ONLY, never re-fold).
- Rows R70-R119 = 50/50 splits-intact (50 = 119-70+1 EXACT): R70-R94 via
  R115-R119-row-records; R95-R118 reconfirmed converging; R119 L5132-5133
  split-3+0+1unsat first-hand (A138-unsat-2nd RESOLVED-HERE). Zero
  mismatches vs R118/R119 close records. Append-only HOLDS (ends L5133 =
  R119 body, EOF-confirmed).

## 3. Grades owed / gaps (NOT faults)

A138-record-check + P72-grade (incl P72-L700-956-DIRECT-if-challenged) +
R86-grade (incl R86-mid-§§-DIRECT-if-challenged) + A139-body-or-2nd-round-
carry + A140/P73-body-or-1st-round-carry-next-never-pre-staged + P70/P71-
grades + R85-grade + A135/A136/A137-record-checks + R84-grade + P69-grade
(incl P69-mid-§§-DIRECT-if-challenged) + R83-grade + P68-grade + R82-grade
+ R81-grade + P67-grade + R80-grade + A132/A131-record-checks + P66-grade
+ R79/R78-grades + A128-record-check + R77-grade + A127/A126/A125-record-
checks + P65-grade + R76-grade + A124/A123-record-checks + A122-record-
check + P64-grade + R75/R74-grades + A121/A120-record-checks + R73-grade +
A119/A118-record-checks + R72/R71-grades + R70-grade + P63-grade +
A116/A115-record-checks + R69-grade + A114/A113-record-checks + R68-grade
+ R67/R66-grades + R65/R64/R63/R62-grades + R61/R60/R59-record-checks +
A111/A110/A109-record-checks + P62-grade + R58/R57/R55/R56-grades +
R54..R47-grades + R46/R45/R44/R43-tails + R37-record-check + R35-record-
check + R34-32nd-round-via-R37 + P59/P58/P57/P56-grades + A108..A77-record-
checks + A72-body-via-relaunch + A73-slot-if-filed + R52-body-or-carry +
R119..R76-notes-DIRECT + R72-R77-DIRECT-grades + R56/R55/R54/R53/P73..P39-
bodies + Q20-APPLY/Q20-bytes + R9-beyond-record + HUFTABLE-proofs + Q19-
apply + DEFS-cert-half + G-table/solver + sealed-vector-legs + budget-cap
+ LONG-run + N4-bodies-A71 + R56-section/relocation + below-L7460.

READS: 5/5 (A138-118L + A139-absent-3x + P72-1001L + R86-1352L + MAILBOX
tail-R119). 2 writes (this file + R120 mailbox row). No LZMESH/contact.
No commits. REFRESH120-CLOSED (split-3+0+1unsat; #108-PASS-5/5+50/50).
