# AUDIT-R115 — R103-SOUND-R103-only (R104-absent-3x-scoped-out-1st; R35-HOLDS; 0-faults-5-INFO; R34-CLOSED-16th; #108-PASS-5/5+34/34)

Date: 2026-09-18. Wall: audit lane. Reads (4 items,
read-allow ONLY): REFRESH103-NOTES full DIRECT-HERE
(114 lines: split-2+0+2unsat + #108-PASS-5/5+33/33) +
REFRESH104-NOTES absent-3x-ENOENT (initial + retry-x2
per brief): SCOPED-OUT-1st-round-HERE + VERDICT-R35
full DIRECT-HERE (326 lines: 11/21-HOLD-0-flips-~98%
+ R34-CLOSED-BY-SUPERSEDE) + MAILBOX tail L5020-5085
DIRECT-HERE (R82-row thru R103-row; file ends L5085
= R103 row; NO R104 row). FORBID honored: no base
search, no main LZMESH, no evidence, no .c. No
commits.

## 1. Soundness verdict: R103-SOUND-R103-only

- A112-CLOSED upheld (R101-SOUND-R101-only + R102-
  scoped-out-there-SUPERSEDED-by-R102-FILED-L5081-
  5082 + R35-HOLDS + R34-CLOSED-15th-there + 0-
  faults-6-INFO + PASS-32/32-there; 147 lines;
  R103-row-record converges every checkable cell;
  A112-I1-R102-absent ROW-RESOLVED timing-no-
  fault; A112-correct-at-A112).
- XWALL-R68-INTAKE-CLOSED upheld (R65-delta +
  P55-STAGED-UNSAT + R77-NEW + staleness + owes +
  checklist-1-8 + carries; 296 lines; window-ends-
  L5007-there SUPERSEDED-by-ends-L5082 timing-no-
  fault; intake-verify-ONLY-never-re-fold; grade
  rides next-verdict/audit/probe).
- A113-STAGED-UNSAT-1st upheld (absent-3x-ENOENT
  at R103; writer-in-flight storm-timing-no-fault;
  CONVERGES-prior-unsat-pattern-no-fork; recovery-
  owned-by-audit-lane-relaunch-if-absent-next).
- P63-STAGED-UNSAT-1st upheld (absent-3x-ENOENT
  at R103; publish-fifth-unsat-after-R85-P57 +
  R90/R91-P59 + R94-P60 + R97-P61; recovery-owned-
  by-publish-lane-relaunch-if-absent-next).
- Split 2+0+2unsat EXACT. R103-closes ride NEXT
  staging, never retro-fold.
- R104-SCOPED-OUT-1st-round-HERE (notes absent-
  3x-ENOENT + NO R104 mailbox row; file ends
  L5085 = R103 row; writer-possibly-in-flight
  storm-timing-no-fault; recovery-owned-by-next-
  triage/audit; R103-only scope stands).
- R35-CONVERGENCE-HOLDS-11/21-0-flips-~98%
  (R35 DIRECT basis: verdict-lane RELAUNCH from
  R33+P56+A86+mailbox; GO-11 NO-GO-10 flips-0;
  dec99/enc94/ver99/pub55; zero contrary signal
  in-wall; R103-record converges).

## 2. Faults: 0. INFO (5, all verdict-immune)

- I1: R104-absent-1st-round-HERE (scoped out;
  grade rides next round; never cite contents).
- I2: queue-5 + #107-zone + R70..R81 second-hand
  (via R102-row-record + A112-DIRECT-record
  converging same-substance-no-fork per lane-
  read-window; accepted practice, never re-fold).
- I3: A112/R68 bodies out-of-wall (record-check
  via notes+row only; DIRECT grades ride next).
- I4: R34-16th-round-via-R35 carried (window
  CLOSED-BY-SUPERSEDE; body never solicited,
  never graded, never cited beyond unsat-record).
- I5: A113/P63 unsat-1st-round carries (recovery
  owned by relaunch lanes if absent next).

## 3. R34-window-closed record (16th round)

R34 body NEVER landed, NEVER read, NEVER graded.
Window CLOSED-BY-SUPERSEDE per R35 (adopts R33
directly; carry rides R35). 16th-round count
carried via R103-gaps-record (R80-1st..R84-5th +
R35-chain + R85..R103 rounds). No lane solicits
a R34 body. VERDICT-R34-distinct-from-XWALL-R34-
never-conflate.

## 4. #108-queue cross-check: PASS-5/5+34/34

- Queue-5 INTACT second-hand (P35/P36-CLOSED +
  R33-CLOSED + XWALL-R31-STAGED + A72-STAGED-
  UNSAT; L4971-4979 no truncation; via R102-row-
  record + A112-DIRECT-record converging).
- #107-zone INTACT second-hand (PRESENT L4923-
  4967; same converging records; intake-verify-
  ONLY).
- R70..R81 12/12 INTACT second-hand (splits
  match closes via converging records).
- R82..R102 21/21 PRESENT-first-hand-HERE
  L5021-5082 splits-intact (re-verified cell-by-
  cell against R103-row-record: R82-3+0+1unsat +
  R83-3+0+1unsat + R84-4+0+1unsat + R85-2+0+
  2unsat + R86-3+0+1unsat + R87-2+0+1unsat +
  R88-2+0+1unsat + R89-4+0 + R90-2+0+2unsat +
  R91-2+0+2unsat + R92-4+0+1unsat + R93-3+0 +
  R94-3+0+2unsat + R95-4+0 + R96-2+0+1unsat +
  R97-3+0+1unsat + R98-2+0+1unsat + R99-3+0+
  1unsat + R100-2+0+1unsat + R101-4+0 + R102-
  3+0; zero mismatches).
- R103-row PRESENT-first-hand-HERE L5084-5085
  split-2+0+2unsat intact (closes + gaps + grades
  converge R103-notes every checkable cell).
- Append-only HOLDS (ends L5085 = R103 row; no
  truncation in-window L5020-5085).
- Staging untouched. Grades ride NEXT staging.

## 5. Grades owed / gaps

A113-body-or-2nd-round-carry + P63-body-or-2nd-
round-carry + A112-record-check + R68-grade +
R104-notes-DIRECT-when-filed + R67/R66-grades +
R65/R64/R63/R62-grades + R61/R60/R59-record-
checks + A111/A110/A109-record-checks + P62-
grade + R58/R57/R55/R56-grades + R54..R47-
grades + R46/R45/R44/R43-tails + R35-record-
check + R34-17th-round-via-R35 + P59/P58/P57/
P56-grades + A108..A77-record-checks + A72-
body-via-relaunch + A73-slot-if-filed + R52-
body-or-carry + R103..R76-notes-DIRECT + R72-
R77-DIRECT-grades + R56/R55/R54/R53/P62..P39-
bodies + Q20-APPLY/Q20-bytes + R9-beyond-record
+ HUFTABLE-proofs + Q19-apply + DEFS-cert-half
+ G-table/solver + sealed-vector-legs + budget-
cap + LONG-run + N4-bodies-A71 + R56-section/
relocation + below-L7460.

READS: 3/3 DIRECT-hit (R103-114L + R35-326L +
MAILBOX-L5020-5085) + R104-absent-3x-ENOENT. 1
write (this file). No LZMESH/contact. No
commits. AUDIT-R115-CLOSED (R103-SOUND-R103-
only + R104-scoped-out-1st + 0-faults-5-INFO +
R34-CLOSED-16th + #108-PASS-5/5+34/34).
