# AUDIT-R134 — audit-lane SOUND check (R114-formal + R115-landed + R35-convergence; 0 faults)

Date: 2026-09-18. Wall: audit lane. Reads (4 items, read-allow ONLY):
REFRESH114-NOTES full DIRECT (103 lines: P67-CLOSED-DIRECT-1548L +
XWALL-R80-INTAKE-CLOSED-490L + A131-STAGED-UNSAT-1st; split 2+0+1unsat)
+ REFRESH115-NOTES full DIRECT (205 lines, LANDED-retry-2-after-2x-
ENOENT: A131-CLOSED-221L + A132-CLOSED-154L + XWALL-R81-INTAKE-CLOSED-
722L + A133-STAGED-UNSAT-1st; split 3+0+1unsat) + VERDICT-R35 full
DIRECT (326 lines: 11/21 HOLD 0-flips ~98% convergence basis) +
MAILBOX tail DIRECT (L5050-5121: R92..R115 rows first-hand; R114-row
L5117-5118 + R115-row L5120-5121 NEW-vs-first-read storm-timing-
landed-during-audit-verified-first-hand-HERE; file ends L5121).
FORBID honored: no base search, no main LZMESH, no evidence, no .c.
No commits.

Scope: R114-close-record + R115-close-record + R114/R115-row-intake +
R35-recheck + R34-recheck + #108-PASS-cross-check ONLY. Bodies
carried via close/record (never beyond grade/close/intake).

## 1. Soundness verdict: SOUND-R114+R115-only

- R114 (formal): SOUND. P67-CLOSED-DIRECT record (NO-11/21-zero-flips-
  vs-P65 + R64-fold + R109/R110/R111-scope + staged-carried + #107-
  carried + P65-adopted + G21-80/20; 1548L DIRECT; ends-L5109-there-
  SUPERSEDED-by-ends-L5115 timing-no-fault; P67-correct-at-P67) +
  XWALL-R80-INTAKE-CLOSED record (R77-adopt + R83-NEW-intake + R34-
  scope-4th + R78/R79-filed-or-flight + R80-record-check; 490L DIRECT;
  ends-L5025-there-SUPERSEDED-by-ends-L5115 timing-no-fault; R80-
  correct-at-R80) + A131-STAGED-UNSAT-1st (absent-3x-ENOENT). Split
  2+0+1unsat EXACT. Record-ONLY (no grade claimed) — proper.
- R115 (landed retry-2): SOUND. A131-CLOSED record (R111/R112-SOUND +
  R35-HOLDS + R34-24th-there + 0-faults-6-INFO + PASS-42/42-there;
  RESOLVES-R114-A131-UNSAT timing-no-fault; 221L DIRECT; ends-L5112-
  SUPERSEDED-by-L5118; R113-absent-there-SUPERSEDED-by-R113-FILED) +
  A132-CLOSED record (R113-SOUND + R114-absent-3x-2nd-there-
  SUPERSEDED-by-R114-FILED-HERE + R35-HOLDS + R34-24th + PASS-43/43;
  154L DIRECT; ends-L5115-SUPERSEDED-by-L5118) + XWALL-R81-INTAKE-
  CLOSED record (R79-delta + P57-unsat-1st-CONVERGES-R85-row-record
  timing-ordered-no-fork + R83/R84-NEW + carries; 722L DIRECT; ends-
  L5028-SUPERSEDED-by-L5118; R34-5th-there-SUPERSEDED-by-R34-26th-
  via-R35) + A133-STAGED-UNSAT-1st (absent-3x-ENOENT). Split 3+0+
  1unsat EXACT. Record-ONLY — proper.
- R114-row (L5117-5118) + R115-row (L5120-5121) first-hand-HERE:
  mirror their notes every checkable cell (closes, splits, line
  anchors, gaps incl R34-26th-in-R114-row + R34-27th-in-R115-row).
  Rows FILED-CONFIRMED. Intake-verify ONLY; grades ride next.
- R35-convergence: HOLDS on R35 basis (11/21 HOLD, 0 flips, ~98%).
  Zero gate flips claimed anywhere in-window. P67-NO-vs-P65 +
  P66-NO-vs-P64 sequential-sibling-UNASSERTED-merger-owns (no fork
  asserted — proper). Headline ~98% (NOT 99%) — proper. R36/R37
  filed-or-flight per brief; basis-advance rides next round; NO
  basis advance claimed HERE — proper. Never re-derived HERE.
- Arithmetic rechecked HERE: R70..R91 = 22/22 ✓; R92..R114 = 23/23
  ✓; #108-PASS-5/5+44/44 (R70..R113 = 44, R114 closer-excluded per
  convention; +1-vs-A132-43/43 via R113-closer-to-queued advance) ✓.
- Split cross-check first-hand-HERE (R92..R115 rows L5051-5121 vs
  R114-notes-§2 + R115-notes-§2 claims): 24/24 match, zero
  mismatches (R92-4+0+1 / R93-3+0 / R94-3+0+2 / R95-4+0 / R96-2+0+1
  / R97-3+0+1 / R98-2+0+1 / R99-3+0+1 / R100-2+0+1 / R101-4+0 /
  R102-3+0 / R103-2+0+2 / R104-3+0+1 / R105-4+0 / R106-3+0+1 /
  R107-3+0+1 / R108-3+0+1 / R109-3+0+2 / R110-4+0 / R111-4+0 /
  R112-2+0+2 / R113-4+0 / R114-2+0+1 / R115-3+0+1).

## 2. Fault list: NONE (0 faults)

F-list: (empty). All supersede chains timing-ordered, no forks, no
grade-overreach, no retro-fold into #108-queue-5, no count cited
bare, no R34-body citation, no 99%-bare, no #108-as-refresh.

## 3. R34-window-closed record

- CLOSED-BY-SUPERSEDE upheld (R35 adopts R33 directly; no lane
  solicits R34 body). Body NEVER landed, NEVER graded, NEVER cited
  beyond unsat-record — honored in both notes + both rows.
- Count: 26th-round-CARRIED-HERE (R113-row-gaps-25th + R114-row-
  gaps-26th-LANDED first-hand sequential advance, no skip, no fork);
  27th-owed-next-via-R35 (R115-row-gaps). Expect standing carry, no
  body. Verdict-immune.

## 4. #108-queue cross-check: PASS-5/5+44/44-CONFIRMED

- Queue-5 INTACT (P35-CLOSED + P36-CLOSED + R33-CLOSED + XWALL-R31-
  STAGED + A72-STAGED-UNSAT; L4971-4979; no truncation): substance
  identical across R114-notes + R115-notes + R114-row + R115-row +
  R35-record — 5-way converge, no fork. Second-hand via row-records
  + DIRECT-records per lane-read-window (queue zone outside window
  HERE too) — properly labeled, converging.
- #107-zone PRESENT L4923-4967, REMAINS-latest-refresh, intake-
  verify-ONLY-never-re-fold — 5-way converge, no fork.
- R114/R115 closes ride NEXT staging (never retro-fold) — honored.
- Append-only HOLDS in-window (ends L5121 = R115 body; no
  truncation L5050-5121). #108-staging-not-refresh upheld.

## 5. INFO (not faults)

- I1 (R115-row storm-timing): R115-row absent at first tail read
  (ends-L5118), PRESENT L5120-5121 at re-read — landed-during-
  audit, verified-first-hand-HERE. R115-notes "file ends L5118"
  correct-at-R115. No fault either side.
- I2 (COUNT-TENSION carried): P65 700-vs-2520 stated-vs-observed;
  never-cite-any-count-bare; check rides next-merger-owns.
- I3 (sibling UNASSERTED): P67-vs-P66 sequential order merger-owns.
- I4 (second-hand converging): queue + #107 + R70..R91 via row-
  records + DIRECT-records, zero forks — lane-window-no-fault.
- I5 (basis): R36/R37 filed-or-flight; basis-advance rides next.
- I6 (grades owed next): P67 + R80 + A131/A132-record-checks + R81
  + A133-body-or-2nd-carry + A134/P68-body-or-1st-carry (never pre-
  staged) + full R115-§5 gap chain carried.

## 6. Scope / never-cites

Never cite: R114/R115-graded-beyond-record / P67/R80/R81-graded /
A131/A132-graded-beyond-record / A133-contents / R34-body/graded/
contents/F / R35-reverted / gate-flip / 99%-bare / P0-closed-bare /
audits-as-refresh / #108-as-refresh / 81/20-as-current / 79-or-
earlier-current / R116-contents / counts-bare (I2).

READS: 4/4 hit (R114-103L + R115-205L-retry-2 + R35-326L + MAILBOX-
L5050-5121). 1 write (this file). No LZMESH/contact. No commits.
AUDIT-R134-CLOSED (R114-SOUND + R115-SOUND + R35-HOLDS + R34-26th +
#108-PASS-5/5+44/44 + 0-faults-6-INFO).
