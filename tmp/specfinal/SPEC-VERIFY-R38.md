# SPEC-VERIFY-R38 — v12 carry + drift-reconcile (V188-fold/V189-owed/Q87-PARTIAL-422L/Q86-latest/ENC-R10-INTERIM-2-UNCHANGED-137L/R271-carry+R272-PARTIAL-2ND/X278-filed/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 7/7 HIT
(+1 prefer-V189 miss folded-as-owed): SPECFINAL-v12.md FULL-
1363L first-hand windowed head-to-EOF (header L1-29 + S3.7
L300-324 + S5.6 L660-677 + S5.7.e L777-783 + App-E R-032
L1200 + tail L1359-1363 EOF-confirmed) + SPEC-VERIFY-R37.md
full (143L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT prefer-V189 check → ABSENT (V189 owed-next-never-
pre-graded; verdict-lane race-open-never-fault) + VERDICT-
R188.md FULL-263L first-hand (HOLD 11/21 0-flips ~98%;
brief-asserted-262L superseded-by-first-hand-263L) +
U34-Q87-LOG.md PARTIAL-422L-as-of-read first-hand (hunter-
FLUSHING race-open-never-fault; batches B0..B-RHUNT14-N,
verdict-letter absent; graded-as-of-read) + ENC-BATT-R10.md
INTERIM-2-137L-UNCHANGED first-hand (EOF-confirmed +0 vs
R37; STATUS INTERIM-2, §1-5 flushed + FIX-J/FIX-K-landed +
T2/PAD-negatives + battery-running + RESULT-pending, enc-
lane RUNNING-remainder-owed-never-fault, graded-as-of-read)
+ MAILBOX.md tail L5270-5310 (ends R167). Writes 1/1: this
file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R37 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R37 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+
scratch, appendix) + drift ledger (§2: D1-D7) carried
undisturbed. VERDICT-R181/R182/R183/R184/R185/R186/R187
folds CARRIED via R37 §1/D1 (correct-at-R37, never-re-
folded); V188-FULL folded NEW this round (§2 D1, adopted
wholesale); V189 owed next. DEF2-CERT-R9 leg table (§§1-5)
STANDS; cert file itself STAYS R9 until a merge round —
deltas recorded in §4 only, never applied here.

## §2 Drift reconcile since R37 (each delta ADOPTED-or-OWED)

D1. V188-FULL-263L first-hand NEW (R37-owed now LANDED:
HOLD 11/21 0-flips ~98% ADOPTED wholesale; ENC-R10-
INTERIM-2-RE-READ-SAME-137L §1/R9-latest + Q87-ABSENT-1ST
§2/Q86-latest + R272-PARTIAL-2ND-280L §3/R271-latest +
mailbox-0-row-ends-L5310 §4 + G21-96/20 + pins-1..216) +
V189-ABSENT prefer-check (race-open-never-fault-never-pre-
grade; V189 owed next) + V187-FULL CARRIED via R37 D1
(correct-at-R37, never-re-folded-henceforth) + V184/V185/
V186 records CARRIED via R37 (never-re-folded-henceforth)
— RECORD, ZERO spec impact. Verdict-never-spec; no clause
touched.
D2. Q87-PARTIAL-422L-as-of-read first-hand NEW (hunter-
FLUSHING race-open-never-fault-never-pre-grade; batches
B0..B-RHUNT14-N: HUNT31-VOTE 9173=9137+36 gap-36-x6 31st-
start + RUN9173-A/B RUNLEN-37TH + SAW-37TH + MAJDC-pins +
RHUNT14-A..N revives + DROPGATE19; verdict-letter absent
→ PARTIAL, graded-as-of-read; PARTIAL-never-supersedes-
latest-never-a-flip; remainder-owed-never-fault) + Q86-
FULL-1322L REMAINS-latest-FULL (carried via R37 D2: 1-
ADOPTED + 54-CONFIRM-fresh + HUNT30-CLOSED + 0-OPEN +
0-NULL; Q85-FULL SUPERSEDED-as-latest) — RECORD. Hunter-
never-spec; no 34-valued content — S3.7 C1-RETRACT (no-
34-either-side) unaffected.
D3. ENC-R10-INTERIM-2-137L first-hand UNCHANGED (+0 vs R37;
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
D4. R272-PARTIAL-2ND-280L verdict-lane record ADOPTED via
V188 §3 (adopt-R271-wholesale-+1 + 0+89-target + STAGE-
1..87 + A265-4th/A266-3rd-new + triage-FLUSHING-remainder-
owed; PARTIAL-never-supersedes-latest; triage-file first-
hand still owed) + R272-retry-completing brief-asserted
(outside READ-ALLOW, never-pre-graded-never-faulted;
R272-FULL owed next) + R271-FULL-291L REMAINS-latest-
complete (verdict-lane record via V188 §3: 0+88 + STAGE-
1..88 + A267-1st-NEW + queue-5-UNTOUCHED) + R270-FULL
carried (SUPERSEDED-as-latest) + R269-FULL carried
(SUPERSEDED-as-latest) — RECORD. Triage-substance never
graded here. No spec impact.
D5. X278-filed NEW brief-asserted + X277-filed carry +
X276-carry (all outside READ-ALLOW, first-hand confirm
still owed, never-pre-graded-never-faulted) + X275-carry
+ X274-carry + X273-carry + X272-carry + X271-carry +
X270/X269-carry + X268-carry + X267-carry + X265/X266-
carry (X-folds owed next, never-pre-graded). Nothing
asserted or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R37 D6. Cite: file ends L5310 = R37 D6 L5310 (+0); R167
closes A181/P119/R132 + A182-scope-owed, triage-verify
splits 3+0, no spec-query answers, no 34-content. ZERO
spec impact.
D7. Carried OWED (substance unchanged): FIX-F v3 A4 limit
rule (spec-candidate incl scope question; T1 RULE-FOUND+
LANDED per R9-FULL: FIX-I PM-(w,idx) tie-break 37/37 +
preservation-fuzz zero-non-tie + FIXED-36 exact-predicted;
T2 NEGATIVE no-fit-forced incl s-aware-totals-REFUTED per
INTERIM-2; A4b 3-cell residue CLOSED-by-FIX-K: qm-UP5-
gap45-mf3-rule 5-flips; K1 resolved-by-T1 no-gate-edit;
s08/s22 ±1B residue CLOSED-by-FIX-J: qm-M4-gap1-UP
3-flips + byte-identical; e00 178->142) + FIX-G phantom-
zero degenerate meta (cleanest single amend candidate;
R5-A5 CLOSED). FIX-H enc-lane-only (emit pads), no spec
text implicated. FIX-J/FIX-K enc-lane LANDED (exec-side,
never spec text). All ride next SPEC-APPLY/merge round;
nothing new forces an amend this round.

## §3 R38 verify ledger

v12 text UNCHANGED since R37 (first-hand windowed head-to-
EOF: 1363L EOF, header L1-29 dual-merge identity, S3.7
L300-324 superset + 3+31-notation gloss, S5.6 L660-677
pool, S5.7.e L777-783 scratch, App-E R-032 L1200, C-NEW1/
C-NEW2 tail L1359-1363 — all intact). No clause
contradicted by any drift item (D1-D6 record-only; D7
candidates additive-only, decoder clauses unaffected).
v12 REMAINS canonical. Gaps carried from R37 §3 (Q28 §8
.need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade FULL-SATISFIED R37 by
head-to-EOF read, windowed-reconfirm this round) +
carried: D7-scope question + D7-amend draft both ride next
merge round; V189 rides verdict lane; Q87-FULL remainder
rides probe lane; R10-FULL rides enc lane; R272-FULL rides
triage lane.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q86-FULL 1322L REMAINS-latest
(carried via R37 D2; Q87-PARTIAL-422L-as-of-read recorded
first-hand, hunter-flushing race-open-never-faulted,
remainder + Q87-FULL owed next, never-pre-graded) (D2;
carries +1 Q87-FULL; Q85-file-confirm carried still owed).
CD2. Verdict posture: V188-FULL 263L HOLD 11/21 0-flips
ADOPTED wholesale (D1; V187 correct-at-R37 carried-never-
re-fold); V189-ABSENT race-open-never-faulted, V189 owed
next, never-pre-graded (D1; carries V189-owed).
CD3. ENC ledger: R10-INTERIM-2 137L INFO-ONLY UNCHANGED
recorded first-hand (+0; STATUS INTERIM-2; FIX-J/FIX-K
landed; T2/PAD negatives; battery running; nothing-FULL-
landed; R10-FULL owed next, never-pre-staged); R9-FULL
216L COMPLETE REMAINS-latest-FULL (carried-never-re-fold;
running-lane never-faulted) (D3; R9 REMAINS latest).
CD4. Triage-latest: R271-FULL 291L via V188 §3 REMAINS-
latest-complete (verdict-lane record; triage-file first-
hand still owed); R272-PARTIAL-2ND 280L adopted-via-V188
(PARTIAL-never-supersedes; R272-FULL owed next) + X265/
X266-carry + X267-carry + X268-carry + X269/X270-carry +
X271-carry + X272-carry + X273-carry + X274-carry + X275-
carry + X276-carry + X277-filed carry + X278-filed NEW
brief-asserted (first-hand owed) (D4/D5; satisfies
nothing-new, carries +1 R272-FULL +1 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows;
FIX-J/FIX-K-landed narrow further; INTERIM-2 legs ride enc
lane, substance rides merge round) + FIX-G amend draft
(D7). Apply at next SPEC-MERGE/cert round; no cert write
here.
SPEC-VERIFY-R38-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
