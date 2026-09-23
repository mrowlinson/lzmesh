# AUDIT-R163 — R148 soundness audit (A162 + P100 + R113)

Date: 2026-09-18. Lane: audit. Wall: read_file ONLY REFRESH148-NOTES.md +
MAILBOX-tail-L5190-5233. No base search. No main LZMESH. No evidence. No .c.
No commits.

## VERDICT: R148-SOUND-R148-only. 0 faults. 0 forks.

## VERIFY-1: A162-CLOSED notes↔row EXACT
- Notes (R148 L21-31): R147-SOUND-R147-only + R146-SOUND-R146-only +
  A161-timing-artifact-CONFIRMED (R145-scope-owed → R146-absent-3x-ENOENT-unsat-1st
  → R147-PRESENT-166L-close; storm-timing-no-fault-R146-correct-at-R146;
  precedent-convergent A151/A153/A154; R144-vs-R145-A160-delta same class) +
  VERIFY-1 R147 3 closes EXACT (A161-CLOSED + P99-CLOSED-DIRECT +
  R112-INTAKE-CLOSED, split-3+0) + VERIFY-2 R146 2+1unsat EXACT
  (P98-CLOSED-DIRECT + R111-INTAKE-CLOSED + A161-STAGED-UNSAT-1st,
  split-2+0+1unsat) + 0-faults + 0-forks + RESOLVES-R147-A162-SCOPE-OWED +
  71 lines DIRECT + A162-correct-at-A162.
- Row (L5233): same body, same clauses, same 71L, same split pair. EXACT.
- A162-correct-at-A162 UPHELD.

## VERIFY-2: P100-CLOSED-DIRECT notes↔row EXACT
- Notes (R148 L33-41): NO-GO + NO-11/21-zero-flips-vs-P99 +
  P99-ADOPTED-wholesale + R96-docket-fold (R59/R60-INTAKE-CLOSED +
  A104-STAGED-UNSAT-1st, split-2+0+1unsat) + mailbox-ONE-new-row
  (R138-latest-BY-FILING-L5205-5206, R139-SUPERSEDED-as-latest filing-order-only,
  R130-DOUBLE-STANDS, queue-5 + #107-zone + #109-staging reconverged) +
  ~98%-HOLD + G21-80/20-HOLD + first-close-no-prior-unsat-never-pre-staged-per-R89
  + 55 lines DIRECT-FULL + P100-correct-at-P100.
- Row (L5233): same NO-GO, same adopt/fold/latest legs, R96-docket-fold-101L,
  same 55L. EXACT.
- P100-correct-at-P100 UPHELD.

## VERIFY-3: XWALL-R113-INTAKE-CLOSED notes↔row EXACT
- Notes (R148 L43-52): R110-delta R99-NEW (A106-CLOSED-105L-RESOLVES-R98-unsat +
  A107-CLOSED-156L + R63-INTAKE-CLOSED-235L + A108-UNSAT-carry-RESOLVED-in-window)
  + R100-NEW (A108-CLOSED-139L + R64-INTAKE-CLOSED-400L-latest-intake +
  A109-UNSAT-carry) + P62-STAGED-UNSAT-1st-round-carry (absent-3x-ENOENT,
  EXPECTED, timing-no-fault) + R63/R64/R62/R61/R60/R59-intake-chain +
  R34-14th-via-R35 (SUPERSEDES-R110-12th) + R35-CONVERGENCE-HOLDS +
  R35-DOCKET-FOLDED + G21-80/20-ACTUAL + 11/21-HOLD + ~98%-HOLD + open-36 +
  P0-0 + #53/#58-STANDS + L0-zero-contact + intake-verify-ONLY-never-re-fold +
  841 lines DIRECT + R113-correct-at-R113.
- Row (L5233): same delta/chain/converge legs in compressed form, same 841L,
  same P62-EXPECTED-carry. EXACT.
- R113-correct-at-R113 UPHELD.

## SPLIT + POSTURE
- Split 3+0 HOLDS (zero unsat — all LANDED first-try; A163-scope-owed outside
  split per R128/R130/R132/R141/R142/R143/R145/R147 precedent).
- Queue-5 block UNTOUCHED append-only; open legs 0 per R140-RECOUNT-STANDS;
  #109 staging PRESENT L5159-5167; #107 REMAINS-latest-refresh. No fork.

## FAULTS: 0. INFO: R148-latest-BY-FILING-post-append (L5232-5233); R147 now
superseded-as-latest filing-order-only; R138-latest claim inside P100 window
correct-at-P100 (P100 read pre-R141-append per notes chain).

## GAPS (ride next)
A163-body-or-1st-round-carry + A162-record-check-DONE-HERE + P100-grade +
R113-grade + R113-vs-R110/R111/R112-advance + P62-body-or-2nd-round-carry +
R64/R63-vs-prior-advance + A109-track + Q25-fold-if-landed +
A164/P101/R114-carry-next-never-pre-staged-per-R89 + prior-carried-gaps-unchanged.

Zero emission legs. No commits.
