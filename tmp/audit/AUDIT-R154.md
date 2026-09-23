# AUDIT-R154 (relaunch; R136 + A153-artifact scope)

Relaunch: first writer storm-killed. AUDIT-R154 absent pre-write (ENOENT, no
partial) — this file is the first flush. Append-ONLY lane; staging untouched.

Reads (in-wall ONLY): tmp/triage/REFRESH136-NOTES.md full DIRECT +
MAILBOX.md L5161-5200 first-hand (last-40 tail: #109-survey + R127/R129/
R130a/R132/R131/R133/R134/R130b/R135/R136/R137 rows). No main-LZMESH. No
evidence. No .c. No commits. Zero writes except this file.

Out-of-wall (carried, never cited as verified): A152/P88/R101 bodies
(second-hand via R136/R137 records); R93-row L5054-5055 (R101 basis leg);
everything above L5161 except via in-wall row-records.

## §1 R136 UPHELD (3 closes verified vs actual rows)

R136 row PRESENT L5196-5197, split-3+0+1unsat intact (confirmed first-hand
by R137 row L5199-5200: "R136-audit-verify DONE (PRESENT L5196-5197,
split-3+0+1unsat intact; latest-BY-FILING)").

- A152-CLOSED VERIFIED: claims R133-SOUND + R134-SOUND + P85/R99/A150/P86
  4-close-verified + 0-faults-4-INFO (44L DIRECT). Actual R133 row
  (L5184-5185): P85-CLOSED + R99-INTAKE-CLOSED + A150-unsat-1st, split
  2+0+1unsat. Actual R134 row (L5187-5188): A150-CLOSED (RESOLVES-R133-
  A150-UNSAT) + P86-CLOSED + A151-unsat-1st, split 2+0+1unsat. Splits,
  legs, resolve-clauses all converge. A151-unsat + R100-owed slots
  resolved via R135 (actual R135 row L5193-5194 closes A151+P87+R100,
  split 3+0). A152-record-check rides next-audit.
- P88-CLOSED-DIRECT VERIFIED as record (NO-GO, 0 flips vs P87, 54L
  DIRECT-FULL): predecessor P87 filed via R135 (actual) ✓; R131/R132
  out-of-order UPHELD (actual R132 L5178-5179 filed BEFORE R131
  L5181-5182 ✓). Full grade rides next-verdict.
- R101-INTAKE-CLOSED RECORDED (289L DIRECT): split-member + intake-
  discipline converge via R136/R137 rows. R93-row-FILED-L5054-5055 leg
  is OUT-OF-WALL here — carried, content-grade rides next (XWALL/
  probe lanes). R136 honestly flags P60-converge-check-rides-next.
- Posture CORRECT: append-only, staging untouched, closes ride NEXT
  staging (never retro-fold into #108-queue-5 or #109-staging), zero
  emission legs, no commits. Queue-5 + #107-zone verifies converge
  with #109-survey (L5161-5167) and R137 row. No fork.

## §2 A153 TIMING-ARTIFACT CONFIRMED (R136-correct-at-R136)

R136 staged A153-STAGED-UNSAT (absent-3x-ENOENT, 1st round, storm-timing-
no-fault). R137 row (L5199-5200) lands the resolve first-hand:

> A153-CLOSED (R135-SOUND-R135-only + R130-SOUND-R130-only +
> splits-3+0+3+0-HOLD + A151/P87/R100-3-close-verified + A148-first-
> close/P82-triage-DIRECT/R94-dual-record-converge + 0-faults-5-INFO;
> RESOLVES-R136-A153-UNSAT-1st-round-storm-timing-no-fault-
> R136-correct-at-R136; 117 lines DIRECT; A153-correct-at-A153)

Cross-check vs actuals: R135 split-3+0 ✓ (L5193-5194); R130 split-3+0 ✓
(both R130 filings); R135 3 closes A151/P87/R100 ✓; A148/P82/R94 legs
match R130b (L5190-5191) ✓. Precedent chain holds (A143/A145/A148/A150/
A151 same pattern per R136 notes + R137 row). A153-record-check rides
next-audit. Zero fault either direction.

## §3 Findings (INFO, verdict-immune, 0 faults)

- F1 citation-lag (R136 computed lines, uniformly -3 vs ground truth):
  R136 cites R133/R134/R130/R135 at L5181-5182/L5184-5185/L5187-5188/
  L5190-5191 + file-ends-L5191; direct read shows R131/R133/R134/R130b
  at those lines, R135 at L5193-5194, R136 at L5196-5197. Fits R136
  numbering the chain without the R130a row (L5175-5176). Substance
  converges on every checkable cell (splits, slots, resolve-clauses
  match actual row contents); same lag pattern as R131/R132/R133/R134/
  R135 rows themselves. INFO-no-fault-stands; never re-grade.
- F2 R130 dual filing unacknowledged by R136 (merger-reconcile owed):
  TWO rows headed REFRESH130 — R130a (L5175-5176: A148+P82+R96-
  INTAKE-CLOSED-92L) + R130b (L5190-5191: A148+P82+R94-INTAKE-RECORD-
  90L-dual-record). Shared legs IDENTICAL (A148-104L + P82-1028L, both
  split-3+0) → no fork on substance; third legs are distinct artifacts
  (R96 vs R94-record), not contradictions. R136's R130 line ("split-
  3+0, filed-AFTER-R134") describes R130b by content; R130a never
  mentioned. A153-via-R137 converges on R130b legs. R130a-R96-leg
  disposition + formal dual-filing reconcile rides merger/next-audit.
- F3 A153-artifact CONFIRMED resolved (§2). Closed, never re-open.
- F4 R101 R93-row leg out-of-wall (L5054-5055) — carried, not verified
  here; rides next XWALL/probe grade with the P60-converge-check.
- F5 carries: A152-record-check + P88-grade + R101-grade + A153-record-
  check + A154-body-or-2nd-round-carry + A155/P90/R103-never-pre-staged
  + R130-duality-reconcile + standing chain (A72-body, A73-slot, Q28,
  R38-record, N4-bodies, relocation, below-L7460).

## §4 Verdict

R136 SOUND. 3 closes hold (A152 + P88 + R101); A153-unsat was a timing
artifact, resolved by A153 landing sound via R137. Faults: 0. Findings:
F1-F5 INFO only. Grades ride next-verdict/next-audit/next-probe per §3.

Flush: this file ONLY. No commits. No LZMESH/evidence/.c contact.
