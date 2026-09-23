# XWALL-R56 — cross-wall merge prep round 56 (derivation lane)

Basis: XWALL-R52 (R52 filed; R53/R54/R55 filed-or-flight = SCOPE, never grade).
Reads: XWALL-R52 full + PUBLISH-R53 3x-ENOENT (initial + 2 retries → STAGED-UNSAT)
+ MAILBOX tail (#107 zone L4923-4967 + #108 staging L4969-4989). No .c. No commits.

## (1) R52 DELTA (P53-absent → scope-only)

- #107 FILED (was R52 carry-prediction): R67 FORMAL 3+2+0 (A70+P31+P32
  DIRECT-FIRST + XWALL-R29/#106 intake, open-28 HOLD, P0 0→0, G21-79/20-in-wall)
  + A70 SOUND (R66+A69+R33-convergence, 0 faults, F1..F7) + #106-VERIFIED 79/20
  EXACT + P31/P32-filed + XWALL-R29-STAGED. 11/21 HOLDS (P31/P32 NO-11/21
  zero-flips). G21-80/20 ACTUAL HERE. Net ~98% HOLD.
- #108 STAGING new (beyond R52 carry): REFRESH69 queue-5 (P35/P36/R33-CLOSED +
  XWALL-R31-STAGED + A72-STAGED-UNSAT absent-3x-ENOENT) + REFRESH70 (P37/P38
  CLOSED-DIRECT + XWALL-R32-STAGED + A72-carry, split 3+0+1unsat) + REFRESH71
  (P39/P40 CLOSED-DIRECT + XWALL-R33-STAGED + A72-carry, split 3+0+1unsat).
  Mailbox-grade only (notes files out of read-allow); direct-owed.
- R53-scope advance (mailbox-grade, direct-owed): XWALL-R29 STAGED (#107);
  A70 FILED (AUDIT-R70 SOUND 7 INFO) → R53 A70-owe satisfied mailbox-grade.
  RIDER-SCOUT: no new evidence in tail → carry as scope.
- R54-scope advance (mailbox-grade, direct-owed): P31/P32 triage-folded
  DIRECT-FIRST at R67 (R54 "P31+P32 bodies direct" corroborated, not formally
  folded). A71 still owed (A71-number-TBD per #107-item-9). Merger H-sub still
  owed (H53 packet unfiled, OWNS-ADVANCED; H54-TBD-after-H53).
- R55-scope: residual A72 → ADOPTED HERE. Mail-side 3x-ENOENT UNSAT confirmed
  (R69/R70/R71 converge no-fork) → carry A72 into R57+.
- P53 (PUBLISH-R53): ENOENT ×3 → STAGED-UNSAT. Scope only, never cite content.
- H-queue (mailbox-grade): H53 OWNS-ADVANCED unfiled; H54-TBD. Merger applies.
- R68: NO evidence anywhere in tail → absent/owed. R69/R70/R71: mailbox-grade
  staged (direct-owed). R71 NEW beyond R52 carry (R67-R70).

## (2) STALENESS MARKS

- R52 "#107-carry R67/R68/R69/R70" → PARTIAL: R67 FILED-formal; R68 ABSENT
  (no evidence, still owed); R69/R70 mailbox-grade-staged (direct-owed);
  R71 NEW-beyond-carry (mailbox-grade-staged, direct-owed).
- R52 "R53/R54/R55 filed-or-flight" → HOLDS as scope. No direct filing evidence
  in read-allow; mailbox-grade corroboration only (A70-filed, P31/P32-folded,
  XWALL-R29-staged, A72-unsat-confirmed). Never cite as formally folded.
- R52 "R53 owes A70 (+ #106 fold-check)" → A70-FILED mailbox-grade; #106
  VERIFIED 79/20 at #107. Direct formal fold owed (R56/R57 or audit).
- R52 "R54 owes A71 + merger H-sub" → BOTH STILL OWED (A71-number-TBD;
  H53 unfiled / H54-TBD).
- R52 "R55 residual A72 → R56+" → ADOPTED HERE; 3x-UNSAT confirmed; carry R57+.
- R52 checklist 1-8 → SUPERSEDED by R56 checklist below (no fault).
- R52 R53-regarding-last-round disclaimer → carried as R56 disclaimer (below).
- #107 "#106-79/20" + "R66-predicted-SATISFIED" → current. #107 G21-80/20 is
  latest-declared; value-diff per R53-F3 (carried convention).

## (3) OWES-LISTS + CHECKLIST

OWES (R56):
- Merger H-sub: H53 packet (unfiled, owns-advanced) + H54-TBD + stale-marks
  (R56§-absent-backfill + head-relocation + 13/13-pin STILL-UNPINNED per #107
  carry) + G21-80/20 apply + value-diff per R53-F3.
- Next-verdict: full docket per #107-item-2 (as carried; owns, not filed).
- A71 (R54 owe, A71-number-TBD) + A72 (R55 residual, 3x-UNSAT, carry R57+).
- P53 STAGED-UNSAT (refold on file, never assume).
- R68 absent/owed; R69/R70/R71 mailbox-grade (direct notes owed).
- #86/#87 DIRECT-intake (long carry; rides R68 per #107).
- R53/R54/R55 formal (filed-or-flight; direct-owed, scope-only here).
- #108 formal refresh (R69/R70/R71 queues → triage/audit/grade).
- R56-regarding-last-round disclaimer: R53/R54/R55 remain filed-or-flight; if
  filed/graded differently than scoped here, R56 scope notes go stale (no fault
  either direction; supersede, never delete).

CHECKLIST (R56):
1. Apply residual first: R55→R56 A72 ADOPTED (3x-UNSAT confirmed); stage A72
   into R57+ (carry until filed or formally vacated).
2. Apply full R56 own-scope: this file (delta + staleness + owes + checklist)
   + merger H-sub note + next-verdict carry + #107-carry record (R67-filed /
   R68-absent / R69-R71-mailbox-grade).
3. Consolidate owes-lists (above; net to merger/next-verdict/next-audit).
4. Run staleness pass (§2 above; re-run if R53/R54/R55 land).
5. Re-emit checklist (this; R57 predicts: A72-carry + R56-fresh below).
6. Never grade beyond lane: mailbox-grade ≠ triage/verdict/audit grade;
   scope ≠ filed; staged ≠ applied. No .c. No commits.
7. File under derivation lane: this path ONLY.
8. Net to mailbox/coordinator: parent merges (no writes beyond write-allow).

R56 FRESH residual → R57+: A72-carry (if still unsat) + P53-unsat + R68-absent
+ R69/R70/R71-direct + #108-formal + H53/H54-unfiled + A71-owed + #86/#87-direct.

## (4) CARRIES (standing, abridged from #107)

M38-commit PARENT-OWED; INFO-2 + F6 + A49-F1 one-liners; A44/A47/H44/H46/A50/
A51/A54/PUBLISH-R5 DIRECTs owed (A54 second-hand only); §3-pins follow-ups
(N4+N5-ceremony+N8/F2+second-vendor-narrowed, never re-opening); Q15-probe-half
NOW-SATISFIABLE (exclusions per #107); L0+v2 (e00 LANE-OUT); wrap #53/#58 + M12
(ONLY M23-T6-7/7); pins (+u18-cap); Q7; budget-cap; Q11-F1/F2 + d17; perf/docs/
license; cleanup HELD (0 freed). Publish? NO (B1+B5 + §3-pins + H2/H3).
