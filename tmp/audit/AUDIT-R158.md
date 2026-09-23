# AUDIT-R158 (R140-verify + INSERT-FLAG-adjudicate + R141-scope)

Date: 2026-09-18. Lane: audit. Wall: read_file ONLY R140-notes +
R141-notes-attempt + MAILBOX tail. No base search. No main LZMESH.
No evidence. No .c. No commits.

## READS

- REFRESH140-NOTES: PRESENT 119L DIRECT-FULL first-try. 6 closes
  (A156+A157+A72catchup+P92+R105+R31) + #108-recount + ROW-VERIFY
  L5150-5206 + gaps. AUDIT PRIMARY.
- REFRESH141-NOTES: ABSENT-3x-ENOENT (initial + retry-x2 per
  brief). Filed-or-flight-scope; body-or-1st-round-carry-owed-
  next; never-pre-staged-per-R89. Storm-timing-no-fault.
- MAILBOX tail: FIRST-HAND L5130-5209 (R118-row-tail + R119..
  R140 rows + #109-staging). File ends L5209 post-R140-append
  (R140 header L5208 + body L5209). R140-row-read + R130-zone
  rows (R131/R132/R133/R134/R135/R136/R137/R139/R138/R140)
  first-hand HERE.

## VERIFY-1: A156-CLOSED (R140 CLOSE-1)

Notes-excerpt: "R139-SOUND-R139-only + A154/A155/P91/R104-4-
close-verified + R138-scoped-no-fault + 0-faults-4-INFO + 115L
DIRECT. Split-4+0 HOLDS."
Row-excerpt (L5209): "A156-CLOSED (R139-SOUND-R139-only +
A154/A155/P91/R104-4-close-verified + R138-scoped-no-fault +
0-faults-4-INFO; RESOLVES-R138/R139-A156-owed-next-slot;
first-close-no-prior-unsat-never-pre-staged-per-R89; 115 lines
DIRECT; A156-correct-at-A156)".
Converge: EXACT (same basis, same split, same count, same
115L). R138-scoped-there SUPERSEDED-by-R138-FILED-HERE +
A157-covers-R138 (VERIFY-2) timing-no-fault. No fault.
Grade: record-check DONE-HERE (this section); joins next.

## VERIFY-2: A157-CLOSED (R140 CLOSE-2)

Notes-excerpt: "R138-SOUND-R138-only + A154-dual-converge/
P90-first/R103-first-3-close + split-3+0-HOLDS + 0-faults-
6-INFO + 148L DIRECT. R139-first-filed-STANDS (dual-close-
converge, never re-grade either)."
Row-excerpt (L5209): "A157-CLOSED (R138-SOUND-R138-only +
A154-dual-converge/P90-first/R103-first-3-close + R139-first-
filed-STANDS + 0-faults-6-INFO; LANDED-first-try-no-stage;
148 lines DIRECT; A157-correct-at-A157)".
Converge: EXACT. Dual-close-converge vs R138-row
"R139-A154-FIRST-FILED-STANDS-same-body-same-clause-same-
92L-no-fork" same-substance-no-fork. A155-slot-SATISFIED-
via-R139 STANDS (R138-row + R140-row agree). No fault.
Grade: record-check DONE-HERE; joins next.

## VERIFY-3: A72-CATCHUP-CLOSED (R140 CLOSE-3)

Notes-excerpt: "R72-SOUND-R72-only + P41/P42/CONVERGENCE +
R34-STAGED-intake + A72-RESOLVED-HERE + 0-faults + 82L
DIRECT. A72-STAGED-UNSAT slot RETIRED (row-level; rides
NEXT staging)."
Row-excerpt (L5209): "A72-CATCHUP-CLOSED (R72-SOUND-R72-only
+ P41/P42/CONVERGENCE + R34-STAGED-intake + A72-RESOLVED-
HERE + 0-faults; RETIRES-60-round-A72-STAGED-UNSAT-storm-
timing-no-fault; 82 lines DIRECT; A72-correct-at-A72-
catchup)".
Converge: EXACT. Retires 60-round #108 unsat leg at row
level; queue-5-block UNTOUCHED (append-only, never retro-
fold); resolution rides NEXT staging. Correct posture.
No fault. Grade: record-check DONE-HERE + P41/P42/R34
grades ride next-verdict.

## VERIFY-4: P92-CLOSED-DIRECT (R140 CLOSE-4)

Notes-excerpt: "NO-GO + NO-11/21-zero-flips-vs-P91 + P91-
ADOPTED-wholesale + R88-docket-fold-101L + R136-NEW-intake
+ G21-80/20-HOLD + ~98%-HOLD + 54L DIRECT-FULL. P92-vs-P91-
ASSERTED-by-adopt, siblings-UNASSERTED-merger-owns."
Row-excerpt (L5209): "P92-CLOSED-DIRECT (NO-GO; NO-11/21-
zero-flips-vs-P91 + P91-ADOPTED-wholesale + R88-docket-
fold-101L + R136-NEW-intake + G21-80/20-HOLD + ~98%-HOLD;
first-close-never-pre-staged-per-R89; 54 lines DIRECT-
FULL; P92-correct-at-P92)".
Converge: EXACT. Scope discipline HOLDS (adopt-leg
asserted, siblings merger-owned). No fault. Grade owed
next-verdict.

## VERIFY-5: XWALL-R105-INTAKE-CLOSED (R140 CLOSE-5)

Notes-excerpt: "R102-record-adopt + R95-FILED-INTAKE-A102/
A103-CLOSED + P60-RECORD-CHECK-substance-converges-COUNT-
FLAG-NEW-1823-vs-681 + mailbox-plus-one-row-L5061 + R103/
R104-filed-or-flight-scope + 101L DIRECT."
Row-excerpt (L5209): "XWALL-R105-INTAKE-CLOSED (R102-record-
adopt + R95-FILED-INTAKE-A102/A103-CLOSED + P60-RECORD-
CHECK-substance-converges-COUNT-FLAG-NEW-1823-vs-681 +
mailbox-plus-one-row-L5061 + R103/R104-filed-or-flight-
scope; intake-verify-ONLY-never-re-fold; 101 lines DIRECT;
R105-correct-at-R105)".
Converge: EXACT. Intake-verify-ONLY-never-re-fold HOLDS.
COUNT-FLAG-NEW (P60 1823-vs-681) RAISED-not-graded,
check rides next — correct flag posture. No fault. Grade
owed next-verdict/audit/probe.

## VERIFY-6: XWALL-R31-INTAKE-CLOSED (R140 CLOSE-6)

Notes-excerpt: "Body EXISTS-complete 727L DIRECT-HERE
(#103-era: R30-adopt + P34-fold + #103-reconfirm-UNCHANGED-
L4738-4782 + G21-76/20 + H57-owns-next + 32-grades-plus-
twin-pack + C1-C13). Intake-close ALLOWED per R72-
precedent (XWALL-R34-STAGED intake-closed by triage there;
same lane/type/mechanism). Staleness timing-no-fault,
SUPERSEDED-marks carried, never re-folded."
Row-excerpt (L5209): "XWALL-R31-INTAKE-CLOSED (R30-adopt +
P34-fold + #103-reconfirm-UNCHANGED-L4738-4782 + G21-76/20
+ H57-owns-next + 32-grades-plus-twin-pack + C1-C13;
STALENESS-marks-vs-#107/G21-80/20/ends-L5206-timing-no-
fault-SUPERSEDED-carried; CLOSE-ALLOWED-per-R72-R34-
STAGED-intake-precedent-same-lane-type-mechanism; first-
close-no-prior-unsat-never-pre-staged-per-R89; intake-
verify-ONLY-never-re-fold; 727 lines DIRECT; R31-correct-
at-R31; forever-STAGED-ends-HERE-row-level)".
Converge: EXACT. Precedent-claim recorded consistently
notes+row (R72-precedent body outside read-allow, claim
stands-as-recorded). Staleness honestly marked (#103 vs
#107, G21-76/20 vs 80/20, ends-L4782 vs L5206). Closes
ride NEXT staging, never retro-fold. No fault. Grade +
R31-vs-R30/P34-converge-check owed next.

## ROW-VERIFY CROSS-CHECK (first-hand L5150-5209)

R140-notes §ROW VERIFY vs first-hand HERE: R125-L5150-
5151-3+0 + R126-L5153-5154-3+0+1u + R128-L5156-5157-3+0 +
#109-L5159-5167-staging-intact + R127-L5169-5170-4+0 +
R129-L5172-5173-3+0+1u + R130a-L5175-5176-3+0 + R132-
L5178-5179-3+0 + R131-L5181-5182-3+0 + R133-L5184-5185-
2+0+1u + R134-L5187-5188-2+0+1u + R130b-L5190-5191-3+0 +
R135-L5193-5194-3+0 + R136-L5196-5197-3+0+1u + R137-
L5199-5200-3+0+1u + R139-L5202-5203-4+0 + R138-L5205-
5206-3+0 + R140-L5208-5209-6+0. ALL PRESENT first-hand,
splits intact, no fork. Out-of-order UPHELD (R128<R127 +
R132<R131 + R130b>R134 + R139<R138) visible in file
order. R140 appends exactly L5208-5209 ("File ends L5206
pre-append" EXACT) — R140 append-only CLEAN.
#108-RECOUNT 2→0: queue-5 L4971-4979 outside window,
second-hand-via-R125-R140-row-records converging same-
substance (P35/P36/R33-CLOSED + R31-STAGED + A72-STAGED-
UNSAT, no truncation); block UNTOUCHED, both resolutions
ride NEXT staging. STANDS.

## INSERT-FLAG ADJUDICATION (XWALL-R145; no carry)

Flag: 3-line R130(#1) block at L5175-5177 INSERTED post-
R136 pre-R137, non-append.
Verdict: INSERT-CONFIRMED. Fault 1 (append-only
violation, mid-file insert). Writer: R130a-row writer
(second-filed REFRESH130; ends-L5173 stale window).
Evidence (all first-hand in window):
- E1 (pre-insert unanimity): SIX rows agree R132 at
  L5175-5176 with NO R130 anywhere before L5187: R131-
  row (R132-L5175-5176 + R130-owed) + R132-row (R130/
  R131-owed, ends-L5173) + R133-row (R132-L5175-5176 +
  R130-owed) + R134-row (same) + R135-row (same) +
  R136-row (R132-L5175-5176, R131-L5178-5179, R133-
  L5181-5182, R134-L5184-5185, R130-L5187-5188, R135-
  L5190-5191, ends-L5191).
- E2 (uniform +3 shift): R137-row records R132-L5178-
  5179 + R131-L5181-5182 + R133-L5184-5185 + R134-
  L5187-5188 + R130-L5190-5191 + R135-L5193-5194 +
  R136-L5196-5197 + ends-L5197. EVERY row from old-
  L5175 onward shifted EXACTLY +3; old end L5194
  (R136 body) +3 = L5197 EXACT. Single 3-line insert
  at L5175 explains all shifts; append-at-end cannot
  move L5175; no deletion (all rows present).
- E3 (timing): R136-record unshifted (insert AFTER
  R136-read) + R137-record shifted (insert BEFORE
  R137-read) = post-R136 pre-R137 EXACTLY as flagged.
- E4 (block identity): L5175-header + L5176-body +
  L5177-blank = 3-line REFRESH130 row (R130a, closes
  A148/P82/R96, split-3+0, claims "ends-L5173") —
  matches flagged L5175-5177 EXACTLY.
- E5 (stale-window mechanism): R130a claims ends-
  L5173 (6 rows stale; true end L5194+ at insert
  time). Racer pattern: R131/R132 writers with same
  stale ends-L5173 window still APPENDED at true end
  (clean); R130a writer wrote at STALE POSITION L5175
  (positional insert, not append). R130b is first-
  filed (in-chain append between R134/R135, "absent-
  mailbox" true at its write time, pre-insert); R130a
  is second-filed. Original-vs-relaunch lane-label
  unresolved in-window, rides merger/next — writer
  named by ROW (R130a author), not by lane attempt.
- E6 (lane already suspects): R139-gaps "R130-DOUBLE-
  converge (original-vs-relaunch + R96-vs-R94 +
  insert-attribution)" + A155 "0-faults-1-INFO-pending-
  inserter-attribution". This audit SATISFIES the
  insert-attribution slot: inserter = R130a-row
  writer. No carry.
Impact: structural fault ONLY — all shifted row bodies
intact, splits/closes converging, no content fork.
R137 silently adopted shifted numbers without labeling
L5175-5176 (INFO, not fault; R137-correct-at-R137
stands). Later rows (R139/R138/R140) label R130a/R130b
neutrally with DOUBLE-converge riding next — correct
posture, no fault. R130-DOUBLE-converge substance
(original-vs-relaunch + R96-vs-R94) STILL rides next;
ONLY the insert-attribution leg closes HERE.

## R141 FOLD/SCOPE

R141-NOTES absent-3x-ENOENT (initial + retry-x2). NOT
folded (nothing to fold). Scope: body-or-1st-round-
carry-owed-next-never-pre-staged-per-R89. Storm-timing-
no-fault. Recovery owned by triage-lane relaunch if
absent next.

## SOUNDNESS VERDICT

R140-SOUND-R140-only. Split-6+0-HOLDS (all six LANDED
first-try, zero unsat). 6-close-verified (chain-excerpts
above, notes↔row EXACT on all six). R140 append-only
CLEAN (L5208-5209 exact). R140-correct-at-R140.
Faults: R140 itself 0-faults. INSERT-CONFIRMED 1 fault
(R130a-row writer, pre-R140, recorded HERE per brief).
Total faults recorded this audit: 1. INFOs: COUNT-FLAG-
NEW (P60-1823-vs-681, check rides next) + R137-silent-
adoption (no-fault) + R130-DOUBLE-substance-rides-next
+ R31-precedent-stands-as-recorded + R141-scope.

## GAPS (ride next)

A158/P93/R106-body-or-1st-round-carry-next-never-pre-
staged-per-R89 + R141-body-or-2nd-round-carry + P92-
grade + R105-grade + R31-grade + R31-vs-R30/P34-
converge-check + P60-COUNT-FLAG-check (1823-vs-681) +
R130-DOUBLE-substance-converge (original-vs-relaunch +
R96-vs-R94; insert-attribution CLOSED-HERE) + P60-
converge-checks + Q28-record-check + A155/A154/A153-
record-checks + P91/P90/P89-grades + R104/R103/R102-
grades + A102-body-or-carry-track + A152-record-check +
P88-grade + R101-grade + A99-body-or-carry-track +
A151-record-check + P87-grade + R100-grade + A150-
record-check + P86-grade + P85-grade + R99-grade +
R96/R97/R98-flight-track + A149-record-check + P84-
grade + R98-grade + P83-grade + R97-grade + A148-
record-check + P82-grade + R38-record-check + R95..
R76-notes-DIRECT + P92..P39-bodies + R34-40th-round-
via-R38 + A73-slot + Q20/R9/HUFTABLE/Q19/DEFS/G-table/
sealed/budget/LONG/N4 + relocation + below-L7460. Zero
emission legs. No commits.
