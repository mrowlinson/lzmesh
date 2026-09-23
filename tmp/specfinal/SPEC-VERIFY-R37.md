# SPEC-VERIFY-R37 — v12 carry + drift-reconcile (V187-carried/V188-owed/Q86-carry/Q87-owed/ENC-R10-INTERIM-2-UNCHANGED-137L/R271-carry+R272-retry/X277-filed/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 5/7 HIT
(+2 RACE-ABSENT never-faulted): SPECFINAL-v12.md FULL-1363L
first-hand head-to-EOF (L1-1363; header + S3.7 + S5.6 + S5.7.e
+ App-E + tail EOF-confirmed) + SPEC-VERIFY-R36.md full
(154L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT prefer-V188 check → ABSENT (V188 owed-next-never-
pre-graded; V187 carried via R36, never-re-folded) +
U34-Q87-LOG.md ABSENT (hunter-fresh race-open-never-fault;
Q86-FULL carried via R36) + ENC-BATT-R10.md INTERIM-2-137L-
UNCHANGED first-hand (EOF-confirmed +0 vs R36; STATUS
INTERIM-2, §1-5 flushed + FIX-J/FIX-K-landed + T2/PAD-
negatives + battery-running + RESULT-pending, enc-lane
RUNNING-remainder-owed-never-fault, graded-as-of-read) +
MAILBOX.md tail L5270-5310 (ends R167). Writes 1/1: this
file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R36 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R36 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+
scratch, appendix) + drift ledger (§2: D1-D7) carried
undisturbed. VERDICT-R181/R182/R183/R184/R185/R186/R187
folds CARRIED via R36 §1/D1 (correct-at-R36, never-re-
folded); V188 owed next. DEF2-CERT-R9 leg table (§§1-5)
STANDS; cert file itself STAYS R9 until a merge round —
deltas recorded in §4 only, never applied here.

## §2 Drift reconcile since R36 (each delta ADOPTED-or-OWED)

D1. V188-ABSENT first-hand check (prefer-V188 miss; verdict-
lane race-open-never-fault-never-pre-grade; V188 owed next)
+ V187-FULL-262L CARRIED via R36 D1 (correct-at-R36, never-
re-folded-henceforth; HOLD 11/21 0-flips ~98%) + V184/V185/
V186 records CARRIED via R36 (correct-at-R36, never-re-
folded-henceforth) — RECORD, ZERO spec impact.
Verdict-never-spec; no clause touched.
D2. Q87-ABSENT first-hand check (hunter-fresh race-open-never-
fault-never-pre-grade; Q87 owed next, rides probe lane never
pre-staged) + Q86-FULL-1322L CARRIED via R36 D2 (letter
PRESENT: 1-ADOPTED + 54-CONFIRM-fresh + 3-records + 0-OPEN
+ 0-NULL + HUNT30-CLOSED + clean-sweep; REMAINS-latest-
FULL; Q85-FULL-1267L SUPERSEDED-as-latest) — RECORD.
Hunter-never-spec; no 34-valued content — S3.7 C1-RETRACT
(no-34-either-side) unaffected.
D3. ENC-R10-INTERIM-2-137L first-hand UNCHANGED (+0 vs R36;
EOF-confirmed: STATUS INTERIM-2: §1-5 flushed + FIX-J-qm-
M4-gap1-UP-landed-3-flips + FIX-K-qm-gap45-mf3-rule-landed-
5-flips-A4b-closed + T2-min-total-REFUTED-no-land + PAD-L1-
single-sample-no-land + SUB-WONTFIX + unit-943-green-m30-
XFAIL + preservation-2751-blocks-8-flips-fail-only + direct-
repro-5/5 + RESULT-pending-battery-running; enc-lane
RUNNING-remainder-owed-never-fault-never-pre-grade, graded-
as-of-read; INTERIM-never-supersedes-latest-never-a-flip)
+ R9-FULL-216L REMAINS-latest (carried-never-re-fold) —
INTERIM-record; R10-FULL owed next (never-pre-staged).
Execution-never-DEF-2-leg; 0 flips. No clause touched.
D4. R272-retry-completing brief-asserted (outside READ-ALLOW,
first-hand confirm still owed, never-pre-graded-never-
faulted; PARTIAL-never-supersedes-latest; R272-FULL owed
next) + R271-FULL-291L carried via V187 §3 (verdict-lane
record: adopt-R270-wholesale-+1 + 0+88 + STAGE-1..88 +
A267-1st-NEW-scope-CONFIRMED + split-arith-exact + queue-5-
UNTOUCHED; triage-file first-hand still owed; R271-REMAINS-
latest-complete) + R270-FULL-287L carried via V185 §3
(SUPERSEDED-as-latest) + R269-FULL-284L carried
(SUPERSEDED-as-latest) — RECORD. Triage-substance never
graded here. No spec impact.
D5. X277-filed NEW brief-asserted + X276-carry (both outside
READ-ALLOW, first-hand confirm still owed, never-pre-
graded-never-faulted) + X275-carry + X274-carry + X273-
carry + X272-carry + X271-carry + X270/X269-carry + X268-
carry + X267-carry + X265/X266-carry (X-folds owed next,
never-pre-graded). Nothing asserted or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R36 D6. Cite: file ends L5310 = R36 D6 L5310 (+0); R167
closes A181/P119/R132 + A182-scope-owed, triage-verify
splits 3+0, no spec-query answers, no 34-content. ZERO
spec impact.
D7. Carried OWED (substance unchanged, INTERIM-2 legs landed):
FIX-F v3 A4 limit rule (spec-candidate incl scope question;
T1 RULE-FOUND+LANDED per R9-FULL: FIX-I PM-(w,idx) tie-break
37/37 + preservation-fuzz zero-non-tie + FIXED-36 exact-
predicted; T2 NEGATIVE no-fit-forced incl s-aware-totals-
REFUTED per INTERIM-2; A4b 3-cell residue CLOSED-by-FIX-K:
qm-UP5-gap45-mf3-rule 5-flips; K1 resolved-by-T1 no-gate-
edit; s08/s22 ±1B residue CLOSED-by-FIX-J: qm-M4-gap1-UP
3-flips + byte-identical; e00 178->142) + FIX-G phantom-zero
degenerate meta (cleanest single amend candidate; R5-A5
CLOSED). FIX-H enc-lane-only (emit pads), no spec text
implicated. FIX-J/FIX-K enc-lane LANDED (exec-side, never
spec text). All ride next SPEC-APPLY/merge round; nothing
new forces an amend this round.

## §3 R37 verify ledger

v12 text UNCHANGED since R36 (FULL first-hand head-to-EOF:
1363L EOF, header L1-29 dual-merge identity, S3.7 L300-324
superset + 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e
L777-783 scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail
L1359-1363 — all intact). No clause contradicted by any
drift item (D1-D6 record-only; D7 candidates additive-only,
decoder clauses unaffected). v12 REMAINS canonical. Gaps
carried from R36 §3 (Q28 §8 .need gates; V8-internal
tension; App-E sequence gaps; R63-pin-95 re-grade; formal-
grade + full-body-verify FULL-SATISFIED this round by head-
to-EOF read) + carried: D7-scope question + D7-amend draft
both ride next merge round; Q87 rides probe lane only; R10
battery rides enc lane only; R272-FULL rides triage lane.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q86-FULL 1322L REMAINS-latest
(carried via R36 D2; Q87-ABSENT race-open-never-faulted,
Q87 owed next, never-pre-graded) (D2; carries +1 Q87-owed;
Q85/Q84-file-confirm carried still owed).
CD2. Verdict posture: V187 HOLD 11/21 0-flips correct-at-R36
(carried-never-re-fold); V188-ABSENT race-open-never-
faulted, V188 owed next, never-pre-graded (D1; carries
V188-owed).
CD3. ENC ledger: R10-INTERIM-2 137L INFO-ONLY UNCHANGED
recorded first-hand (+0; STATUS INTERIM-2; FIX-J/FIX-K
landed; T2/PAD negatives; battery running; nothing-FULL-
landed; R10-FULL owed next, never-pre-staged); R9-FULL
216L COMPLETE REMAINS-latest-FULL (carried-never-re-fold;
running-lane never-faulted) (D3; R9 REMAINS latest).
CD4. Triage-latest: R271-FULL 291L via V187 §3 REMAINS-latest-
complete (verdict-lane record; triage-file first-hand still
owed); R272-retry-completing brief-asserted (PARTIAL-never-
supersedes; R272-FULL owed next) + X265/X266-carry + X267-
carry + X268-carry + X269/X270-carry + X271-carry + X272-
carry + X273-carry + X274-carry + X275-carry + X276-carry +
X277-filed brief-asserted (first-hand owed) (D4/D5;
satisfies nothing-new, carries +1 R272-FULL +1 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows; FIX-J/
FIX-K-landed narrow further; INTERIM-2 legs ride enc lane,
substance rides merge round) + FIX-G amend draft (D7). Apply
at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R37-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
