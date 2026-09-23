# AUDIT-R149 — R129-SOUND-R129-only (3 closes verify; A148 timing-artifact)

Date: 2026-09-18. Lane: audit. Wall: read-allow ONLY
(REFRESH129-NOTES.md + MAILBOX tail). No base search, no main LZMESH,
no evidence, no .c. No commits.

## READS (1 + tail)
- REFRESH129-NOTES.md: PRESENT, 109 lines, full DIRECT. Split
  3+0+1unsat (A147 + P81 + R95 closes; A148-1st-round carry).
- MAILBOX tail: R129 row L5172-5173 first-hand (split-3+0+1unsat) +
  R127 row L5169-5170 + R128 row L5156-5157 + #109-staging
  L5159-5167 converging; file ends L5173. R109-R126 rows
  second-hand via R127/R128-row-records + A147 converging, no fork.

## §VERIFY-1 — A147-CLOSED (R127-SOUND-R127-only 4/4) HOLDS
R129-notes-DIRECT (L21-30): AUDIT-R147 131 lines, A145-verify
(RESOLVES-R126-A145-UNSAT-1st; LANDED-after-R126-3x-check
TIMING-ARTIFACT A143-precedent, R126-correct-at-R126-no-fault) +
A146-verify (first-close, LANDED-retry-2-after-2x-ENOENT,
never-pre-staged-per-R89) + P79-verify (NO-GO, 0 flips vs P74,
493L-fold, EITHER-WAY-sibling-scope, merger-owns) + R93-verify
(P59-LANDED + A96-CLOSED-RESOLVES-R90-A96-UNSAT,
landing-chain-CONVERGES-no-fork); split-4+0-zero-unsat-HOLDS +
queue-5-intact + R123/R124-intact + 0-faults-3-INFO.
Chain-excerpt: R127 row L5169-5170 split-4+0 (A145+A146+P79+R93)
PRESENT-first-hand; A147's 4 verifies map 1:1 onto R127's 4
closes; R128 row L5156-5157 A147-SCOPE-OWED SUPERSEDED-by-A147-
CLOSED-HERE per R129 row. A147-correct-at-A147. No fault.

## §VERIFY-2 — P81-CLOSED-DIRECT (NO-GO, 0 flips vs P80) HOLDS
R129-notes-DIRECT (L32-40): PUBLISH-R81 57 lines FULL,
Gate1-P80-ADOPTED-wholesale + Gate2a-XWALL-R78-fold-1225L +
Gate2b-R121/R122-NEW-intake (A139/A140-CLOSED + P73/P74-CLOSED +
R87/R88-INTAKE + A141-UNSAT-1st-there) + NO-11/21-zero-flips-vs-P80
+ G21-80/20-HOLD + ~98%-HOLD; ends-L5142 (R122-latest-there;
later-rows-R123-R128 SUPERSEDE-latest-timing-no-fault);
first-close-never-pre-staged-per-R89; sibling-orderings-UNASSERTED-
merger-owns.
Chain-excerpt: R129 row restates same substance (57 lines
DIRECT-FULL, ends-L5142-SUPERSEDED-by-ends-L5170); R128 row's
P81/P79-carry SUPERSEDED-by-P81-CLOSED-HERE + P79-via-R127.
P81-correct-at-P81. Grade-owed-next-verdict. No fault.

## §VERIFY-3 — XWALL-R95-INTAKE-CLOSED HOLDS
R129-notes-DIRECT (L42-51): XWALL-R95 257 lines, R93-delta +
R35-DOCKET-FOLDED-FIRST (326L DIRECT-read-HERE, record-only,
R35-CLOSED-relaunch-delivered, R34-carry-x4-window-CLOSED-BY-
SUPERSEDE) + R92-NEW (A97/A98-CLOSED + P59-CLOSED-DIRECT-494L-
FILED-CONFIRMED-RESOLVES-R90/R91-P59-UNSAT + R54-INTAKE-CLOSED +
A99-UNSAT-1st) + R93/R94-filed-or-flight-UNKNOWN-scope +
#107-UNCHANGED + #108-queue-5-INTACT + R70-R91-chain-REVERIFIED +
G21-80/20-ACTUAL-HOLDS + ~98%-HOLD + 11/21-HOLDS; ends-L5052-there
(later-rows-SUPERSEDE-timing-no-fault); intake-verify-ONLY-never-
re-fold.
Chain-excerpt: R129 row restates same substance (257 lines
DIRECT); P59-494L-resolve converges with R92/R93/R94 rows
(R93-row P59-LANDED; R94-row P59-819L — distinct legs, no fork).
R95-correct-at-R95. Grade-owed-next-verdict/audit/probe. No fault.

## §VERIFY-4 — A148 TIMING-ARTIFACT (R129-correct-at-R129, no fault)
R129-notes-DIRECT (L53-57 + L11-12): A148 absent-3x-ENOENT
(initial + retry-x2 per brief), staged 1st-round-carry-HERE;
writer-possibly-in-flight-storm-timing-no-fault.
Finding: A148 (R128-only SOUND scope: R128 row L5156-5157
split-3+0 = A146+P80+R94 — scope matches row exactly) LANDED
AFTER R129's 3x checks → R129's absent verdict was correct at
check time; TIMING-ARTIFACT per A143-precedent (R124→R125) +
A145-precedent (R126→R127, A146-recorded), no fault to R129 or
writer. Landing detail brief-sourced + mailbox-chain-consistent
(R128-row scope converges); A148 BODY outside this audit's
read-allow → direct body/record check OWED next audit, never
pre-staged. Recovery: audit-lane 2nd-round-carry-or-body next.

## §VERIFY-5 — splits / queue / ordering / staging
- Split 3+0+1unsat: 3 closes + A148-carry; row matches notes
  exactly. Rides NEXT staging, never retro-fold into #108-queue-5.
- Queue-5 INTACT (P35+P36+R33+R31+A72; L4971-4979); #107-zone
  PRESENT L4923-4967, REMAINS-latest-refresh.
- Out-of-order filing UPHELD: R128 row L5156-5157 filed BEFORE
  R127 row L5169-5170; timing-ordered, no fork; both splits
  intact; R128's R127-owed + A147-scope-owed + P81/P79-carry all
  SUPERSEDED-HERE correctly.
- #109-staging L5159-5167 VERIFIED (P82-1028L + R38-374L + v6 +
  Q29 + #108-CARRY): clerk intake, staging-untouched, NOT a
  refresh, no split impact, no fork. P82/R38/v6-grades ride next.

## §SOUNDNESS — R129-SOUND-R129-only
3/3 closes verified against row + chain excerpts; A148 carry
correct-at-R129 with landing-artifact finding; splits/queue/
ordering/staging intact; landing-chain CONVERGES, no fork.
0 faults. INFO: (I1) A148-body-direct-check-owed-next;
(I2) P82-triage-DIRECT-intake-owed-next (1028L, never-graded-HERE);
(I3) R38-record-check-NEW (374L, VERDICT-R38-never-conflate-XWALL).

## §GAPS (ride next, never pre-staged)
A148-body-or-2nd-round-carry + A149-body-or-1st-round-carry-next +
P82-triage-DIRECT-intake + R38-record-check + A147-record-check +
P81-grade + R95-grade + R94-grade + P80-grade + A146-record-check +
P79-grade + R93-grade + A145-record-check + R129-row-record-check +
(long grades chain carries per R129-row-gaps, unchanged).

READS: 1 + tail (A148-body-outside-allow-owed-next). Writes: 1
(this file). Zero emission legs. No commits. AUDIT-R149-CLOSED.
