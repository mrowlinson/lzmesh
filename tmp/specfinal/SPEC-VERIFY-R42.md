# SPEC-VERIFY-R42 — v12 carry + drift-reconcile (V193-FULL/V192-via-adopt/Q88-PARTIAL-681L/Q87-FULL-carry/ENC-R11-RE-READ-SAME-3RD-76L/R274-FULL-carry+R275-HEADER-race/X281-filed/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 7/7 HIT
(+1 prefer-V193 LANDED-as-of-read first-hand NEW graded-
as-read; +1 Q88-PARTIAL-681L first-hand NEW graded-as-read):
SPECFINAL-v12.md windowed first-hand (header L1-29 + S3.7
L300-324 + S5.6 L660-677 + S5.7.e L777-783 + App-E R-032
L1200 + tail L1354-1363 EOF-confirmed) + SPEC-VERIFY-R41.md
full (180L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT-R193.md FULL-81L first-hand (HOLD 11/21 0-flips
~98%; V192-ADOPTED-wholesale via-basis; ENC-R11-RE-READ-
SAME-2ND §D1/R10-latest + Q88-PARTIAL-2ND-636L §D2/Q87-
latest + R274-FULL-1ST-301L §D3/R273-SUPERSEDED + R275-
HEADER-1ST-20L §D3/race-open + mailbox-0-row-ends-L5310
§D4) + U34-Q88-LOG.md PARTIAL-681L first-hand (ends L681
RUNNING DEV2ND-NEW3+DEV3RD-NEW2-driver-dispatched; legs-
running race-open-never-fault; graded-as-read) +
ENC-BATT-R11.md RE-READ-SAME-76L-INTERIM first-hand (STATUS
INTERIM + §1-5 + T2-bit-lane-leg + PAD-L1-census-leg +
QM-RIVAL-watch + SUB-WONTFIX; substance UNCHANGED 3rd
consecutive read; legs-running race-open-never-fault;
graded-as-read) + MAILBOX.md tail L5270-5310 (ends
R167). Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R41 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R41 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+
scratch, appendix) + drift ledger (§2: D1-D7) carried
undisturbed. VERDICT-R181..R192 folds CARRIED via R41 §1/D1
+ V193-basis (V192 correct-at-V193: HOLD 11/21 0-flips ~98%
+ ENC-RE-READ-SAME-1ST-76L/R10-latest + Q88-PARTIAL-1ST-
416L/Q87-latest + R274-PARTIAL-1ST-284L/R273-latest +
mailbox-0-row + G21-96/20 + pins-1..216; never-re-folded-
henceforth); V193 folded HERE §2/D1. DEF2-CERT-R9 leg table
(§§1-5) STANDS; cert file itself STAYS R9 until a merge
round — deltas recorded in §4 only, never applied here.

## §2 Drift reconcile since R41 (each delta ADOPTED-or-OWED)

D1. V193-FULL-81L first-hand NEW (HOLD 11/21 0-flips ~98%
ADOPTED wholesale; basis R192-adopt-whole + ENC-R11-RE-
READ-SAME-2ND-76L §D1/R10-latest + Q88-PARTIAL-2ND-636L
§D2/Q87-latest + R274-FULL-1ST-301L §D3/R273-SUPERSEDED
+ R275-HEADER-1ST-20L §D3/race-open + mailbox-0-row-ends-
L5310 §D4; R11-FULL/Q88-FULL/R275-FULL-owed) + V192-
record CARRIED via V193 basis (correct-at-V193: HOLD
11/21 0-flips ~98% + ENC-RE-READ-SAME-1ST-76L/R10-
latest + Q88-PARTIAL-1ST-416L/Q87-latest + R274-
PARTIAL-1ST-284L/R273-latest + mailbox-0-row-ends-L5310
+ G21-96/20 + pins-1..216; satisfies R41-D1-V192-owed;
never-re-folded-henceforth) + V191-FULL-309L record
CARRIED via R41 D1 (correct-at-R41, never-re-folded-
henceforth) + V181..V190 records CARRIED via R41 (never-
re-folded-henceforth) — RECORD, ZERO spec impact.
Verdict-never-spec; no clause touched.
D2. Q88-PARTIAL-681L first-hand NEW (ends L681 RUNNING
DEV2ND-NEW3+DEV3RD-NEW2-driver-dispatched; new-vs-V193-
636L: B-RUN9209-C (9209-22 x s70 3rd-batch; 9209-lead-Z
+ 9216-DC133?-SMALL + 9217-DC134? + 9219-DROP9219? +
9214-SAW-38TH-x3 + 9221-endcap + 9222-dead) + B-RUN9209-
D (9209-22 x s71 4th-batch; 9209-lead-AA + SAW-38TH-x4+
+ RUNLEN-38TH-x4) + B-RUN9173-E (9173-86 x s72 5th;
9173-lead-AB + dcM3-97?-start-rung + SAW-37TH-x6+ +
RUNLEN-37TH-x5) + B-DEV2ND-NEW2 (dcM3-95/96 + DCID-132
+ lead-T/U/V/W vs pins CONFIRMED) + 0-ENCFAIL; no-
verdict-letter-as-of-read; race-open-never-fault-never-
pre-grade; Q88-FULL owed next; PARTIAL-never-supersedes-
latest-never-a-flip) + Q88-PARTIAL-636L-2ND record
CARRIED via V193 §D2 (correct-at-V193: RHUNT15-F..O +
WIDE5-QUADMAP + RMAT37/38/39 + RVAL36/37/38 + KILLAGE-
9209/8957 + KVAL24-NEW-SHAPE + RE-x3-CLOSES + RUN9209-
C/D-RUNNING; never-re-folded-henceforth) + Q88-PARTIAL-
465L first-hand record CARRIED via R41 D2 (correct-at-
R41, never-re-folded-henceforth) + Q88-PARTIAL-416L-1ST
record CARRIED via V193-basis/V192 (correct-at-V192,
never-re-folded-henceforth) + Q87-FULL-1341L REMAINS-
latest-FULL (carried via R41 D2 verdict-record: 1+55-
clean-sweep + HUNT31-CLOSED + race-CLOSED; hunter-file
first-hand still owed, never-pre-graded) + Q87-PARTIAL
+ Q86-FULL SUPERSEDED records CARRIED via R41 (never-
re-fold) — RECORD. Hunter-never-spec; S3.7 C1-RETRACT
(no-34-either-side) unaffected.
D3. ENC-R11-INTERIM-RE-READ-SAME-76L first-hand NEW (ends
L76 plan-order; substance UNCHANGED 3rd consecutive
spec-lane read vs R41 D3: STATUS INTERIM L8 + R10-READ-
FULL-verdict-ADOPTED + R9-baseline + 47740-cells-3958-
baseline + R10-T2-bit-lane-replica-leg + R10-PAD-L1-
e01-census-1822-leg + R10-SUB-WONTFIX-record-only +
R10-QM-RIVAL-mf3-vs-mf6-watch + offline-first + unit-
green-required + RESULT-TBD-legs-running race-open-
never-fault-never-pre-grade; INTERIM-never-supersedes-
latest-never-a-flip; R11-FULL owed next) + V193-§D1 +
V192-basis concur (RE-READ-SAME-2ND + RE-READ-SAME-1ST
records, carried-never-re-fold) + R10-FULL-203L REMAINS-
latest-FULL (carried via R41 D3 first-hand: STATUS
COMPLETE + FIX-J/FIX-K-landed + FIXED-5-exact + REG-0
+ T2/PAD-negatives; V193-§D1 concurs via-adopt) — R10
STILL latest-FULL. Execution-never-DEF-2-leg; 0 flips.
No clause touched.
D4. R274-FULL-301L verdict-record NEW (via V193 §D3 first-
hand HERE-adopted: split-0+91 + STAGE-1..91 + adopt-
R273-wholesale-+1 + A270-1st-NEW-scope-CONFIRMED-via-
AUDIT-R270-34L + queue-5-UNTOUCHED + mailbox-L5310-
R167-latest + V191-queue-depth; SUPERSEDES-PARTIAL-1ST-
as-read + R273-as-latest; triage-file first-hand still
owed — outside READ-ALLOW, never-pre-graded-never-
faulted; satisfies R41-D4-R274-owed as verdict-record,
file-confirm still owed) + R275-HEADER-20L race NEW
(via V193 §D3: BUILDING-batch-flush + adopt-R274-plan
+ split-0+92-roll + A271-body-check-pending; race-open-
never-fault-never-pre-grade; HEADER-never-supersedes-
latest-never-a-flip; R275-FULL owed next, never-pre-
staged) + R274-PARTIAL-284L record CARRIED via V193-
basis/V192 (correct-at-V192, never-re-folded) + R273-
FULL-298L SUPERSEDED-as-latest record CARRIED via R41
D4 (correct-at-R41, never-re-folded-henceforth) + R272-
FULL-295L + R271-FULL-291L SUPERSEDED-as-latest records
CARRIED via R41 (never-re-fold) — RECORD. Triage-
substance never graded here. No spec impact.
D5. X281-filed NEW (brief-asserted; outside READ-ALLOW,
first-hand confirm still owed, never-pre-graded-never-
faulted) + X280-filed CARRY (brief-asserted via R41 D5
correct-at-R41; first-hand confirm still owed, never-
pre-graded-never-faulted) + X279-filed carry + X278-
filed carry + X277-filed carry + X276-carry + X275-
carry + X274-carry + X273-carry + X272-carry + X271-
carry + X270/X269-carry + X268-carry + X267-carry +
X265/X266-carry (X-folds owed next, never-pre-graded).
Nothing asserted or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R41 D6. Cite: file ends L5310 = R41 D6 L5310 (+0); R167
closes A181/P119/R132 + A182-scope-owed, triage-verify
splits 3+0, no spec-query answers, no 34-content. ZERO
spec impact.
D7. Carried OWED (substance narrowed, none landed spec-side):
FIX-F v3 A4 limit rule (spec-candidate incl scope question;
T1 RULE-FOUND+LANDED per R9-FULL: FIX-I PM-(w,idx) tie-break
37/37 + preservation-fuzz zero-non-tie + FIXED-36 exact-
predicted; T2 NEGATIVE no-fit-forced incl s-aware-totals-
REFUTED per R10-FULL; R11-T2-bit-lane-leg + R11-PAD-L1-
census-leg running INTERIM re-read-same-76L-3RD, never-pre-
graded; A4b 3-cell residue CLOSED-by-FIX-K: qm-UP5-gap45-
mf3-rule 5-flips; K1 resolved-by-T1 no-gate-edit; s08/s22
±1B residue CLOSED-by-FIX-J: qm-M4-gap1-UP 3-flips + byte-
identical; e00 142->137) + FIX-G phantom-zero degenerate
meta (cleanest single amend candidate; R5-A5 CLOSED). FIX-H
enc-lane-only (emit pads), no spec text implicated. FIX-J/
FIX-K enc-lane LANDED (exec-side, never spec text). All ride
next SPEC-APPLY/merge round; nothing new forces an amend
this round.

## §3 R42 verify ledger

v12 text UNCHANGED since R41 (first-hand windowed: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R41
§3 (Q28 §8 .need gates; V8-internal tension; App-E sequence
gaps; R63-pin-95 re-grade; formal-grade FULL-SATISFIED R37
by head-to-EOF read, windowed-reconfirm this round) +
carried: D7-scope question + D7-amend draft both ride next
merge round; V194 rides verdict lane; Q88-FULL rides probe
lane; R274-triage-file-first-hand + R275-FULL ride triage
lane; R11-FULL rides enc lane.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q87-FULL 1341L REMAINS-latest via-
R41-D2-verdict-record (1+55-clean-sweep + HUNT31-CLOSED +
race-CLOSED; hunter-file first-hand still owed) +
Q88-PARTIAL-681L recorded first-hand NEW (ends L681
RUNNING; RUN9209-C/D + RUN9173-E + DEV2ND-NEW2 +
DEV2ND-NEW3/DEV3RD-NEW2-dispatched; race-open-never-
faulted; PARTIAL-never-supersedes; Q88-FULL owed next) +
Q88-PARTIAL-636L-2ND via-V193 + Q88-PARTIAL-465L via-R41
+ Q88-PARTIAL-416L-1ST via-V192-basis + Q87-PARTIAL +
Q86-FULL SUPERSEDED records carried (D2; carries +1 Q87-
file-confirm +1 Q88-FULL; Q85-file-confirm still owed).
CD2. Verdict posture: V193-FULL 81L HOLD 11/21 0-flips ~98%
ADOPTED wholesale NEW (ENC-RE-READ-SAME-2ND + Q88-
PARTIAL-2ND-636L + R274-FULL-1ST-301L + R275-HEADER-1ST
+ mailbox-0-row; correct-HERE, never-re-folded-
henceforth) + V192-record via-V193-basis CARRIED NEW
(correct-at-V193, never-re-folded-henceforth; satisfies
R41-V192-owed) + V191-correct-at-R41 carried-never-re-
fold (D1; carries V194-owed).
CD3. ENC ledger: R11-INTERIM RE-READ-SAME 76L first-hand
3rd-consecutive-same (STATUS INTERIM; T2-bit-lane-leg +
PAD-L1-census-leg + QM-RIVAL-watch + SUB-WONTFIX; legs-
running race-open-never-faulted; INTERIM-never-
supersedes; R11-FULL owed next, never-pre-graded) +
R10-FULL 203L COMPLETE REMAINS-latest-FULL (carried via
R41 D3 first-hand; V193-§D1 concurs via-adopt, carried-
never-re-fold) (D3; R10 STILL latest-FULL).
CD4. Triage-latest: R274-FULL 301L via-V193-record NEW-
latest (adopt-R273-+1 + 0+91 + STAGE-1..91 + A270-1st-
NEW; triage-file first-hand still owed, never-pre-
graded) + R275-HEADER 20L race-open NEW (HEADER-never-
supersedes; R275-FULL owed next, never-pre-staged) +
R273-FULL SUPERSEDED-as-latest + R272/R271 SUPERSEDED
records carried-never-re-fold + X265/X266-carry +
X267-carry + X268-carry + X269/X270-carry + X271-carry
+ X272-carry + X273-carry + X274-carry + X275-carry +
X276-carry + X277-filed carry + X278-filed carry +
X279-filed carry + X280-filed carry + X281-filed NEW
(brief-asserted, first-hand owed) (D4/D5; satisfies
nothing-new, carries +1 R274-triage-file-first-hand
+1 R275 +1 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows;
FIX-J/FIX-K-landed + e00-137 narrow further; R11-T2/PAD
legs running INTERIM re-read-same-3rd never-pre-graded,
substance rides merge round) + FIX-G amend draft (D7).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R42-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
