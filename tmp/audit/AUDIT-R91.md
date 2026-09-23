# AUDIT-R91 — audit-lane (R85-SOUND-R85-only + R86-absent-3x-scoped-out + R35-convergence-HOLDS; 0 faults)

Date: 2026-09-17. Wall: audit lane. Reads (4 items):
REFRESH85-NOTES.md full DIRECT-HERE (84 lines: R35-CLOSED + XWALL-R47-STAGED +
A89/P57-STAGED-UNSAT-carry + #108-queue-5 + R70..R84-rows + #107-tail-carry +
G21-80/20-ACTUAL; split-2+0+2unsat; file-ends-L5028-read-window) +
REFRESH86-NOTES.md absent-3x-ENOENT (initial + retry-x2 per brief; triage-lane
in-flight-or-storm-killed; SCOPE-R85-ONLY + marked; grade-owed-next-audit) +
VERDICT-R35.md full DIRECT-HERE (326 lines: R33-basis-11/21-HOLD-0-flips-~98% +
P56-fold + A86-fold + R81/R82/R83-row-intake + R83-FLAG-SATISFIED +
R34-UNSAT-carry-x4 + R34-window-CLOSED-BY-SUPERSEDE + #107-reconfirmed +
#108-PASS-5/5+14/14 + G21-80/20-DECLARED-ACTUAL; verdict-lane RELAUNCH;
read-window-ends-L5025) + MAILBOX.md tail L4960-5031 DIRECT (#107-zone-tail +
#108-staging-queue-5 + audit-rows R70..R85; R85-row-L5030-5031-NEW-vs-R85-window;
file ends L5031 pre-append).
FORBID honored: no base search, no main LZMESH, no evidence, no .c. No commits.

R86 NOTE: REFRESH86 triage writer presumed storm-killed or still in-flight —
R86 body absent 3 checks this round per brief retry rule. R86 NEVER read, NEVER
graded, NEVER cited beyond unsat-record. THIS audit scopes R85-ONLY; R86 grade
rides next-audit (recovery owned by triage lane; storm-timing-no-fault).

Basis: R35 11/21-HOLD-0-flips-~98% ADOPTED whole as convergence basis. THIS
audit grades DIRECT-IN-WALL: R85-SOUND-R85-only + R86-scoped-out +
R35-record-convergence + R85-row-intake + R34-window-CLOSED-record +
#108-PASS-5/5+16/16. Bodies out-of-wall (XWALL-R47/R46/R45/R44/R43-notes,
P57/A89-bodies, REFRESH69..84-notes, #106-zone, #107-zone-start-L4923-4959)
graded carry-fidelity + cross-convergence ONLY, never beyond grade.

## 1. Grades

- R85 (REFRESH85-NOTES direct): SOUND-R85-only-scope. R35-CLOSED-record
  converges VERDICT-R35-DIRECT every checkable cell (326-lines + R33-basis +
  P56-fold + A86-fold + R81/R82/R83-row-intake + R83-FLAG-SATISFIED +
  R34-carry-x4 + window-CLOSED-BY-SUPERSEDE + #107-reconfirm + #108-14/14 +
  G21-80/20) + XWALL-R47-STAGED-record converges R85-row second leg
  (573-lines + R46-adopt + P49-fold-NEW + #106-reconfirm-ends-L4921-#107-ABSENT
  + H64-owns-next + 55-grades-plus-twin-pack + C1-C13 + R44/R45-unknown +
  79/20-stale-by-one) no-fork + A89/P57-1st-round-unsat-carries converge
  prior-unsat-pattern (A89) / publish-lane-first-unsat (P57) + split-2+0+2unsat
  EXACT + line-refs EXACT (R70-L4985-4986 … R84-L5027-5028 + queue-L4971-4979 +
  file-ends-L5028) + R84-row-NEW-vs-R35-window correctly flagged
  timing-no-fault (never a R35 defect). R85-CLOSED (window never re-open).
- R86: SCOPED-OUT-1st-round-here (absent-3x-ENOENT; triage-lane in-flight,
  storm-timing-no-fault; recovery-owned-by-triage-lane; grade-owed-next-audit).
  Verdict-immune. Never cite R86-body/graded/contents.
- R35-record-convergence: HOLDS. R35 adopts R33 directly (never re-grades R33)
  + P56-RECORDED + A86-SOUND + R81/R82/R83-row-intake-verify + R83-FLAG
  recovery-delivered + R34-carry-x4 + #107-reconfirm + #108-14/14 +
  G21-80/20-declared. Line-refs EXACT first-hand (R81-L5018-5019 +
  R82-L5021-5022 + R83-L5024-5025 + queue-L4969-4983 + #107-tail-L4960-4967 +
  file-ends-L5025). 11/21-HOLD-0-flips-~98% HOLDS (no gate flips; docket flips
  recorded-not-gate). R35-CLOSED upheld (window never re-open).
- R85-row (L5030-5031 direct HERE — first-hand intake-verify, NEW-vs-R85-read-
  window + NEW-vs-R35-read-window): R35-CLOSED-record + XWALL-R47-STAGED-record
  + A89/P57-unsat-carries. Split 2+0+2unsat EXACT. Converges R85-notes every
  checkable cell (closes + splits + line-refs + file-ends-L5028-pre-append +
  gaps-list). Landed-after-R85-read storm-timing-no-fault. Intake-verify ONLY;
  grades ride next (R35-record-check + R47-grade + A89/P57-grades-if-filed +
  R34-5th-round-via-R84). R85-ROW-FOLDED (never re-folded-HERE).
- R34-window-CLOSED-record: UPHELD. R34 body NEVER landed (R80-1st/R81-2nd/
  R82-3rd/R83-4th/R84-5th absent rounds per mailbox rows), NEVER graded, NEVER
  cited beyond unsat-record. R35-CLOSED-BY-SUPERSEDE covers R80-R83 carry-x4;
  R84-row 5th round explicitly NOT covered by R35 (landed-after-R35-window,
  timing-no-fault) — carried via R84 row, rides next. R85 notes state this
  split correctly (COVERED-R80-R83 + 5th-rides-next). No lane solicits R34 body.
  VERDICT-R34 distinct from XWALL-R34, never conflate. Never cite
  R34-body/graded/contents/F.
- #108-staging (L4969-4983 direct HERE): queue-5 INTACT (P35/P36-CLOSED +
  R33-CLOSED + XWALL-R31-STAGED + A72-STAGED-UNSAT; L4971-4979, no truncation),
  verified-x16 (R70-R85 chain-verifies + HERE). Staging-NOT-refresh.
  #108-PASS-5/5+16/16 (queue-5 + R70-R85 16 rows all present, splits match
  closes, append-only, file ends L5031). Grades owed next (queue-5 + R70-R85
  closes ride NEXT staging, never retro-fold).
- #107-zone (tail L4960-4967 direct HERE + READS-line-L4967 intact +
  zone-start-L4923-4959 second-hand via R81-row DIRECT-FULL-read record per
  lane-read-window): REMAINS-latest-refresh (R67-formal + A70-SOUND +
  #106-VERIFIED-79/20 + P31/P32-filed + XWALL-R29-staged + 11/21-HOLDS +
  G21-80/20-ACTUAL). Intake-verify-ONLY, never re-fold. #107-RECONFIRMED
  (carry rides #107 grade).
- G21: 80/20-ACTUAL-HOLDS (R35-declared + R85-carried + R85-row-carried,
  no fork). R47-era-79/20 stale-by-one timing-no-fault (R47-correct-at-R47).
  Next formal refresh declares 81/20. Never cite 79-or-earlier as current.

Counts: folds 3 direct (R85-notes + R35-body + R85-row-intake +
#107-tail/#108-reverify) + R86-scoped-out + R34-window-CLOSED-upheld +
G21-80/20-carried.

## 2. Fault list

F: NONE. 0 faults.

## 3. INFO dispositions (verdict-immune, 5)

- I1 (R86-absent-3x-1st-round-here): SCOPED-OUT (triage-lane in-flight,
  storm-timing-no-fault; recovery-owned-by-triage-lane; grade-owed-next-audit).
- I2 (R85-row-NEW-vs-R85/R35-windows): ROW-FOLDED-HERE (L5030-5031 present
  first-hand; landed-after-reads storm-timing-no-fault; never a R85/R35 defect).
- I3 (R34-5th-round-via-R84): CARRIED (R80-R83-covered-by-R35 + R84-5th-rides-
  next; never cite R34-body).
- I4 (A89/P57-1st-round-unsat): CARRIED (absent-3x-ENOENT each per R85-notes +
  R85-row; writer-possibly-in-flight storm-timing-no-fault; recovery-owned-by-
  audit/publish-lanes; grades-owed-next).
- I5 (unknowns): RECORDED (XWALL-R47/R46/R45/R44/R43-tails + R36/R38/R40/R42-
  unknown + A72-body + A73-slot + R69..R85-notes-bodies + P35..P57-bodies;
  never cite contents).

Prior-F dispositions: R69-F1..F7 DISPOSED-R33 (never re-open). R62-F1..F6
DISPOSED-supplement. R63..R68-F CARRIED (bodies out-of-wall; disposition rides
next full verdict). R34-F: NONE (no body, no F-list; unsat-carry stands in its
place). 13/13-count-pin: STILL UNPINNED, verdict-immune.

## 4. Scope / staleness / never-cites

- Scope: audit-grade HERE covers R85-SOUND-R85-only + R86-scoped-out +
  R35-record-convergence + R85-row-intake + R34-window-CLOSED-record +
  #108-PASS-5/5+16/16 + G21-80/20 ONLY. R33 carried (never re-graded). All
  other bodies carried via convergence (never direct, never beyond grade).
- G21: 80/20-ACTUAL (next refresh declares 81/20). Never cite 79-or-earlier
  as current mailbox / audits / staging-as-declaring / 81/20-as-current.
- R34: never cite R34-body / R34-graded / R34-contents / R34-F; cite
  R34-UNSAT-carry-via-R35 (R80-R83) + via-R84-row (5th round) ONLY.
  VERDICT-R34-distinct-from-XWALL-R34-never-conflate.
- R86: never cite R86-body / R86-graded / R86-contents; cite R86-scoped-out-
  1st-round-here ONLY.
- Never cite: A89/P57-graded, R47-graded-HERE, R46/R45/R44/R43-graded-HERE,
  P49-graded-vs-P47, 99%-bare, #108-as-refresh, audits-as-refresh,
  merged-as-GREEN-sequenced, N4-formal-CLOSED-bare, twin-blessed,
  v3-adopted-formal, R85-row-graded-HERE-beyond-intake.

READS: 4/4 (R85-84-lines, R86-3x-ENOENT, R35-326-lines, MAILBOX-tail-L4960-5031).
R86 body never landed, never read. 1 write (this file). No LZMESH/contact.
R91-CLOSED (R85-only-scope; R86-rides-next).
