# AUDIT-R166 — R151 soundness + INSERT-FLAG-2 adjudication

Date: 2026-09-18. Lane: audit. Wall: read_file ONLY REFRESH151-NOTES.md +
MAILBOX-tail-L5200-5252. No base search. No main LZMESH. No evidence. No .c.
No commits.

Reads: 2/2 hit (R151 full 146L; MAILBOX first-hand L5200-5252
R137tail/R139/R138/R141/R140/R143/R142/R144/R145/R146/R147/R148/R149/R150/
#110-staging-L5241-5249/R151-L5251-5252 + file-end-L5252).
Zero writes except this file.

## VERIFY-1: A165-CLOSED — EXACT (notes↔row)

Notes (R151 L15-21): R150-SOUND-R150-only + VERIFY-1-A164-EXACT +
VERIFY-2-P102-EXACT + VERIFY-3-R115-EXACT + 0-faults-2-INFO-0-forks +
split-3+0-HOLDS + queue-5-UNTOUCHED + posture-HOLDS;
RESOLVES-R150-A165-SCOPE-OWED (R150 row L5238-5239 owed-slot);
121 lines DIRECT; A165-correct-at-A165. INFO-1 P101-label-correction
filing-order-only. INFO-2 R115 P62-row-vs-fold-converge + twin-pack rides next.
Row (L5252): R150-SOUND-R150-only + VERIFY-1-A164-EXACT + VERIFY-2-P102-EXACT
+ VERIFY-3-R115-EXACT + 0-faults-2-INFO-0-forks + split-3+0-HOLDS +
queue-5-UNTOUCHED + posture-HOLDS; RESOLVES-R150-A165-SCOPE-OWED;
first-close-no-prior-unsat-never-pre-staged-per-R89; 121 lines DIRECT;
A165-correct-at-A165.
Chain-excerpt: R150 row L5238-5239 (first-hand-HERE) carries
A165-SCOPE-OWED; R151 row R150-audit-verify (L5238-5239
A165-scope-SUPERSEDED-by-A165-CLOSED-HERE) closes the leg.
Leg-by-leg EXACT; no fork. A165-record-check SATISFIED-HERE.

## VERIFY-2: P103-CLOSED-DIRECT — EXACT (notes↔row)

Notes (R151 L30-36): NO-GO; NO-11/21-zero-flips-vs-P102 +
P102-ADOPTED-wholesale + R99-docket-fold-150L + mailbox-TWO-new-rows
(R143-L5214-5215-landed-first + R142-L5217-5218-latest-STANDS) +
G21-80/20-HOLD + ~98%-HOLD; mutual-cross-resolve R142<->R143
timing-no-fault; filing-order-clean; 56 lines DIRECT-FULL;
P103-correct-at-P103.
Row (L5252): NO-GO; NO-11/21-zero-flips-vs-P102 + P102-ADOPTED-wholesale
+ R99-docket-fold-150L + mailbox-TWO-new-rows-R143-L5214-5215-landed-first
+ R142-L5217-5218-latest-STANDS + G21-80/20-HOLD + ~98%-HOLD;
first-close-never-pre-staged-per-R89; 56 lines DIRECT-FULL;
P103-correct-at-P103.
Chain-excerpt: R143 L5214-5215 + R142 L5217-5218 PRESENT first-hand-HERE,
splits-3+0+3+0 intact; out-of-order R143<R142 UPHELD per R143/R142 rows
converging same-substance-no-fork. Leg-by-leg EXACT; no fork.

## VERIFY-3: XWALL-R116-INTAKE-CLOSED — CONVERGE (notes↔row, row-compressed)

Notes (R151 L47-58): R111-basis-adopt-whole + P62-FILED-fold-DIRECT-~2055L-NEW
+ R114/R115-SCOPE-ONLY-NEVER-FOLD + Q25-absent-carry-4th +
#107-zone-reconfirm-UNCHANGED + #108-audits-R70-R102-PRESENT +
R101-split-4+0-NEW-intake (A109/A110-CLOSED + P62-CLOSED-DIRECT + R65-INTAKE;
A109-unsat-RESOLVED) + R102-split-3+0-NEW-intake (A111-CLOSED + R66/R67-INTAKE;
zero-unsat) + R100-split-label-check (R111-record-2+0+2unsat vs
row-2+0+1unsat-DIRECT-L5075-5076; A109-leg-RESOLVED-via-R101;
P60-leg-RETIRE-CLOSED-since-R95; merger-adjudicates-no-fault) + staleness +
owes + checklist-26 + merge-delta + C1-C13; ends-L5082;
intake-verify-ONLY-never-re-fold; 104 lines DIRECT; R116-correct-at-R116.
Row (L5252): R111-adopt-whole + P62-FILED-fold-DIRECT-~2055L-NEW +
R114/R115-SCOPE-ONLY-NEVER-FOLD + Q25-absent-carry-4th +
#107-zone-reconfirm-UNCHANGED + #108-queue-5-UNTOUCHED +
#108-audits-R70-R102-PRESENT + R101-split-4+0 + R102-split-3+0-NEW-intake +
R100-split-label-check-record-vs-row-merger-adjudicates + staleness + owes +
checklist-26 + merge-delta + C1-C13; ends-L5082;
intake-verify-ONLY-never-re-fold; 104 lines DIRECT; R116-correct-at-R116.
Substance CONVERGES: same basis, same P62 fold size, same scope-only legs,
same R101/R102 splits, same R100 merger-adjudication, same ends, same 104L.
Row compresses R101/R102/R100 sub-legs (detail lives in notes, never re-folded
HERE); row adds #108-queue-5-UNTOUCHED explicit, notes carry it via QUEUES
section (R151 L68-73) — converge, no fork. R116-correct-at-R116 STANDS.

## SPLIT / QUEUE / POSTURE

Split 3+0 HOLDS (zero unsat, all LANDED first-try; A166-scope-owed outside
split per R128/R130/R132/R141/R142/R143/R145/R147/R148/R149/R150 precedent).
Queue-5 UNTOUCHED (block append-only; open legs 0 per R140-RECOUNT-2→0-STANDS;
R151-closes ride NEXT staging, never retro-fold). #109/#110 staging untouched
(clerk intakes NOT refreshes, no split impact, no fork). Posture HOLDS.
0-faults-0-forks HERE.

## ADJUDICATION: INSERT-FLAG-2 — APPEND-ORDER-UPHELD (no fault, no carry)

Flag: R141 row at L5208-5209 sits in "old-R140-slot"; R140 shifted to
L5211-5212 — alleged positional INSERT vs out-of-order append.
Window evidence (all first-hand L5208-5212 + downstream verifiers):
(a) R141 body declares R140-row-owed absent + File-ends-L5206-pre-append +
R141-files-HERE out-of-order-before-R140 UPHELD-per-precedent — true at its
read time. (b) R140 body declares File-ends-L5206-pre-append + R138-latest —
stale-read artifact (did not see R141), same class as R142's ends-L5212 stale
vs R143 and P93/P94/P95 stale-ends claims, all previously ruled
timing-no-fault. (c) Physical layout is clean appends with blank-line
separators (L5207, L5210, L5213); R138 L5205-5206 intact, R141 L5208-5209
intact, R140 L5211-5212 intact — no overwrite, no truncation, no byte-level
splice marker, no line-count anomaly. (d) Downstream verifiers R143/R142/R144/
R145/R146/R147/R148/R149/R150/R151 all confirm PRESENT at same lines, splits
6+0/3+0 intact, converging same-substance-no-fork. (e) Precedent chain
R128/R132/R130b/R139/R143 upholds exactly this shape (higher round filed
before lower round) as out-of-order filing, no fault. (f) INSERT would require
a positional write; append-only mailbox assigns no pre-owned slots —
"old-R140-slot" assumes slot ownership the protocol never grants (latest-BY-
FILING, filing-order-only). Both writers read L5206 and appended; ordering
placed R141 first — a concurrent-append race, not a splice.
Distinguished from INSERT-CONFIRMED-R130a (true insert, 1 fault pre-R140,
STANDS-no-relitigate): that finding had shift/overwrite evidence; none exists
here.
VERDICT: APPEND-ORDER-UPHELD. Out-of-order filing R141<R140, timing-no-fault,
no writer fault named (none owed), no fork. CLOSED-HERE; do not carry.

## SOUNDNESS

R151-SOUND-R151-only. 3 closes verified (2 EXACT + 1 CONVERGE-row-compressed),
split-3+0-HOLDS, queue-5-UNTOUCHED, posture-HOLDS, 0-faults-0-forks,
INSERT-FLAG-2 APPEND-ORDER-UPHELD no-fault. R151-correct-at-R151.

## GAPS (ride next; never rows)

P103-grade + R116-grade + R116-vs-R111/R112/R113/R114/R115-advance + R111-grade
+ P62-grade-R116-fold + R100-split-label-check-merger + R101/R102-grades +
A109/A110/A111-record-checks + A111/P63-carry + Q25-fold-if-landed +
R114/R115-scope-carry + R35-record-check + R34-5th-via-R84 +
A166/P104/R117-carry-next-never-pre-staged-per-R89 + A164-record-check +
P102-grade + R115-grade + R115-advance + P62-fold-grade +
P62-row-vs-fold-converge + R64/R65/R66/R67-checks/grades/ordering/H-gaps +
A108/A109-resolved-tracks + P61-then-P62-chain-confirm +
R34-14th/15th-via-R35 + R34-8th-gap + R52-carry + P55-unsat-there +
P54-fifth/sixth-legs + R101/R102-row-if-filed + prior-carried-gaps-unchanged-
never-retro-fold. INSERT-FLAG-2 NOT carried (adjudicated-closed).
A165-record-check SATISFIED-HERE (never re-check).

Zero emission legs. No commits.
