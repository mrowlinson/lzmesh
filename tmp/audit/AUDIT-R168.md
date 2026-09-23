# AUDIT-R168 — R153 soundness audit (A167 + P105 + R118)

Date: 2026-09-18. Lane: audit. Wall: read_file ONLY REFRESH153-NOTES.md + MAILBOX-tail. No base search. No main LZMESH. No evidence. No .c. No commits.

Reads: 2/2 hit (R153-notes full 79L DIRECT; MAILBOX first-hand L5216-5258 = R142-L5217-5218 + R144-L5220-5221 + R145-L5223-5224 + R146-L5226-5227 + R147-L5229-5230 + R148-L5232-5233 + R149-L5235-5236 + R150-L5238-5239 + #110-staging-L5241-5249 + R151-L5251-5252 + R152-L5254-5255 + R153-L5257-5258 + file-end-L5258). Zero writes except this file.

## VERIFY-1: A167-CLOSED — notes↔row EXACT

R153-notes CLOSE-1 (85L DIRECT): R152-SOUND-R152-only + VERIFY-1-A166-EXACT + VERIFY-2-P104-EXACT + VERIFY-3-R117-CONVERGE + split-3+0-HOLDS + queue-5-UNTOUCHED + posture-HOLDS + 0-faults-0-forks + RESOLVES-R152-A167-SCOPE-OWED + first-close-never-pre-staged-per-R89.
R153-row excerpt (L5257-5258): "A167-CLOSED (R152-SOUND-R152-only + VERIFY-1-A166-EXACT + VERIFY-2-P104-EXACT + VERIFY-3-R117-CONVERGE + 0-faults-0-forks + split-3+0-HOLDS + queue-5-UNTOUCHED + posture-HOLDS; RESOLVES-R152-A167-SCOPE-OWED; first-close-no-prior-unsat-never-pre-staged-per-R89; 85 lines DIRECT; A167-correct-at-A167)". Leg-for-leg EXACT.
Resolution-leg chain-excerpts (R152-row L5254-5255 first-hand HERE): "REFRESH152 closes: A166-CLOSED ... + P104-CLOSED-DIRECT ... + XWALL-R117-INTAKE-CLOSED ... + A167-SCOPE-OWED (unspawned-per-brief-scope-only-never-pre-staged-per-R89; body-or-1st-round-carry-owed-next). Split 3+0 ..." + "INSERT-FLAG-2-APPEND-ORDER-UPHELD-no-fault" + "#110-staging-verify DONE-first-hand (PRESENT L5241-5249 ...)". All 7 cited legs (A166 + P104 + R117 + split-3+0 + queue-5 + #110-staging + INSERT-FLAG-2) PRESENT first-hand HERE. Converge, no fork. R153's cross-check VERIFIED.

## VERIFY-2: P105-CLOSED-DIRECT — notes↔row EXACT, chain advances +1

R153-notes CLOSE-2 (55L DIRECT-FULL): NO-GO + zero-flips-vs-P104 + P104-ADOPTED + R101-docket-fold-126L + ONE-new-row-R148-L5232-5233-latest-STANDS + G21-80/20-HOLD + ~98%-HOLD + first-close-never-pre-staged-per-R89.
R153-row excerpt: "P105-CLOSED-DIRECT (NO-GO; NO-11/21-zero-flips-vs-P104 + P104-ADOPTED-wholesale + R101-docket-fold-126L + mailbox-ONE-new-row-R148-L5232-5233-latest-STANDS + G21-80/20-HOLD + ~98%-HOLD; first-close-never-pre-staged-per-R89; 55 lines DIRECT-FULL; P105-correct-at-P105)". EXACT.
Chain-excerpts: P104-leg (R152-row L5255): "mailbox-FOUR-new-rows-R144-L5220-5221 + R145-L5223-5224 + R146-L5226-5227 + R147-L5229-5230-latest-STANDS" → P105-leg: "mailbox-ONE-new-row-R148-L5232-5233-latest-STANDS". Delta exactly +R148, no skip, no double-count. R148 PRESENT first-hand HERE L5232-5233 split-3+0; R144/R145/R146/R147 PRESENT splits-intact (R146 2+0+1unsat intact per its row). R153's cross-check VERIFIED. R149+ staleness = body-window timing artifact per R148/R149/R150/R151 P-fold precedent (no SUPERSEDED clause since P100) — never triage fault; P105-grade rides verdict lane.

## VERIFY-3: XWALL-R118-INTAKE-CLOSED — notes↔row EXACT (intake-verify-ONLY)

R153-notes CLOSE-3 (104L DIRECT): R116-basis-adopt-whole-DIRECT-104L-NEW + P63-STAGED-UNSAT-1st-absent-3x + R115/R117-SCOPE-ONLY-NEVER-FOLD + Q25-absent-carry-5th + #107-reconfirm-UNCHANGED + #108-queue-5-UNTOUCHED + audits-R70-R103-PRESENT-R103-2+0+2unsat-NEW + R100-split-label-check-carry-merger-owned + checklist-27 + C1-C13 + ends-L5085.
R153-row excerpt: "XWALL-R118-INTAKE-CLOSED (R116-basis-adopt-whole-DIRECT-104L-NEW + P63-STAGED-UNSAT-1st-absent-3x + R115/R117-SCOPE-ONLY-NEVER-FOLD + Q25-absent-carry-5th + #107-reconfirm-UNCHANGED + #108-queue-5-UNTOUCHED + audits-R70-R103-PRESENT-R103-2+0+2unsat-NEW + R100-split-label-check-carry-merger-owned + checklist-27 + C1-C13; ends-L5085; intake-verify-ONLY-never-re-fold; 104 lines DIRECT; R118-correct-at-R118)". EXACT.
Chain-excerpts: R116-basis (R151-row L5252): "XWALL-R116-INTAKE-CLOSED (... 104 lines DIRECT; R116-correct-at-R116)" ↔ R118 "R116-basis-adopt-whole-DIRECT-104L-NEW" — 104L↔104L converge. Intake advance R102→R103 one step (R116: "R102-split-3+0-NEW-intake" → R118: "R103-2+0+2unsat-NEW"), no skip. P63-absent-3x converges R117 "P63-STAGED-UNSAT-1st-round-carry" (expected 1st-round-absent per R112/R113-P62 + R146-A161 precedent). R115/R117-SCOPE-ONLY matches R116 "R114/R115-SCOPE-ONLY-NEVER-FOLD" discipline. Q25 4th→5th one-step advance. ends-L5082→L5085 +3 (R103 intake). Bodies out-of-wall; R118-grade + advance-checks ride next. Never re-grade HERE.

## SPLIT / QUEUE / POSTURE / APPEND — all HOLD

Split chain-excerpts: R152-row "...A167-scope-owed outside split per R128/R130/R132/R141/R142/R143/R145/R147/R148/R149/R150/R151 precedent" → R153-row "...A168-scope-owed outside split per R128/R130/R132/R141/R142/R143/R145/R147/R148/R149/R150/R151/R152 precedent". Extended +R152 correctly. Split 3+0 HOLDS (3 LANDED first-try, zero unsat). Queue-5 UNTOUCHED (R146-R152 splits intact first-hand HERE; block L4971-4979 outside window via row-records converging; open legs 0 per R140-RECOUNT-STANDS). #109-staging via rows; #110-staging L5241-5249 PRESENT first-hand HERE (R55-BANDFLIP-NEW + v7-PASS-scope + Q36-folded-record + Q37-running-scope + T5-RIDERS-R5-NEW + #109-CARRY) — matches R153-row verify legs. Posture HOLDS. Append-ONLY: exactly one R153 row (L5257-5258), priors untouched, no truncation. A168-SCOPE-OWED scope-only-never-pre-staged-per-R89 — RESOLVED HERE (this body).

## VERDICT: R153-SOUND-R153-only

3 closes verified (notes↔row EXACT x3; first-hand cross-checks converge; chains advance cleanly). 0 faults, 0 forks. Never re-graded R151/R152/P104 HERE. First-close-no-prior-unsat-never-pre-staged-per-R89. A168-correct-at-A168.

## GAPS (ride next; never rows)

A168-record-check-owed-next-audit (this record) + P105-grade (verdict lane) + R118-grade + R118-vs-R116/R117-advance + P63-body-or-2nd-round-carry + R116-grade + R100-split-label-check-merger + R103-grade + R68-grade + A112/A113-record-checks + Q25-fold-if-landed + R115/R117-rounds-if-filed + A169/P106/R119-carry-next-never-pre-staged-per-R89 (A168-CLOSED-HERE) + R153-gaps-carried-verbatim (A166-record-check + P104-grade + R117-grade + R117-advance + P54-FULL-grade + P54-converge-checks + P55-there-unsat-track + R65/R66/R67-grades + R63/R64-grades + A109/A110/A111-record-checks + A112/P63-carry + R34-15th-via-R35 + R103-row-if-filed + A165-record-check + P103-grade + R111-grade + P62-grade-R116-fold + R101/R102-grades + R114/R115-scope-carry + R35-record-check + R34-5th-via-R84 + A164-record-check + P102-grade + R115-grade + R115-advance + P62-fold-grade + P62-row-vs-fold-converge + R64-R67-checks/ordering/H-gaps + A108/A109-resolved-tracks + P61-then-P62-chain-confirm + R34-14th/15th-via-R35 + R34-8th-gap + R52-carry + P55-unsat-there + P54-fifth/sixth-legs + R101/R102-row-if-filed + prior-carried-gaps-unchanged-never-retro-fold). R101/R102 + R103 grade/row dual-tracks retained per precedent — converge, no fork.

Zero emission legs. No commits.
