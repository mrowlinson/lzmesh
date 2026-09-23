# SPEC-VERIFY-R45 — v12 carry + drift-reconcile (V195-FULL-301L/V196-absent/Q89-PARTIAL-1ST-580L/Q88-FULL-owed/ENC-R11-RE-READ-SAME-2ND-135L/R10-latest/R276-PARTIAL-257L-confirm/R276-FULL-brief/R277-race/X282-carry/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 6/7 HIT
(+1 prefer-V196 ABSENT-as-of-read → V195-carry; +1 V195-
FULL-301L first-hand NEW graded-as-read; +1 Q89-PARTIAL-
1ST-580L first-hand NEW graded-as-read race-open-never-
fault; +1 ENC-R11-RE-READ-SAME-135L-2ND first-hand graded-
as-read): SPECFINAL-v12.md windowed first-hand (header L1-
29 + S3.7 L300-324 + S5.6 L660-677 + S5.7.e L777-783 +
App-E R-032 L1200 + tail L1354-1363 EOF-confirmed) + SPEC-
VERIFY-R44.md full (213L) + DEF2-CERT-R9.md full (96L;
§§1-5 + §5-gaps) + VERDICT-R195.md FULL-301L first-hand
(HOLD 11/21 0-flips ~98% UNCHANGED-posture; §§1-6 +
pooled; posture ADOPTED wholesale; never-fault; satisfies
R44-V195-owed) + U34-Q89-LOG.md PARTIAL-1ST-580L first-
hand (ends L580 B-SINGLE9-RE3; hunter flushing race-open-
never-fault-never-pre-grade; graded-as-read; satisfies
R44-Q89-1st-carry-owed, FULL owed next) + ENC-BATT-R11.md
RE-READ-SAME-135L-2ND first-hand (ends L135 plan-order;
STATUS INTERIM-2 + FIX-L/FIX-M-landed + battery-pending;
SAME-substance vs R44; legs-running race-open-never-
fault; graded-as-read) + MAILBOX.md tail L5270-5310
(ends R167). Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R44 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R44 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+
scratch, appendix) + drift ledger (§2: D1-D7) carried
undisturbed. VERDICT-R181..R194 folds CARRIED via R44 §1/D1
(correct-at-R44, never-re-folded-henceforth); V195-folded-
HERE (V195 correct-at-R45: HOLD 11/21 0-flips ~98% + §§1-6
+ pooled; never-re-folded-henceforth); V196 ABSENT-as-of-
read, owed next. DEF2-CERT-R9 leg table (§§1-5) STANDS;
cert file itself STAYS R9 until a merge round — deltas
recorded in §4 only, never applied here.

## §2 Drift reconcile since R44 (each delta ADOPTED-or-OWED)

D1. V195-FULL-301L first-hand NEW (HOLD 11/21 0-flips ~98%
ADOPTED wholesale UNCHANGED-posture; satisfies R44-V195-
owed; §§1-6 + pooled: §1 ENC-R11-INTERIM-2-RE-READ-SAME-
1ST-135L/R10-latest + §2 Q89-ABSENT-1ST/Q88-PARTIAL-3RD-
801L/Q87-latest + §3 R276-PARTIAL-1ST-257L/R275-latest +
§4 mailbox-0-row-ends-L5310 + §5 JUDGMENT-stands + §6
POOLED; growth-never-a-flip-never-fault; V195 correct-
HERE-never-re-folded-henceforth) + V196-ABSENT NEW
(prefer-V196 miss; owed next, never-pre-staged) + V194-
FULL-308L record CARRIED via R44 D1 (correct-at-R44,
never-re-folded-henceforth) + V193-FULL-308L record
CARRIED via R44 (never-re-fold) + V192-record CARRIED
via R44 (never-re-fold) + V191-FULL-309L record CARRIED
via R44 (never-re-fold) + V181..V190 records CARRIED via
R44 (never-re-fold) — RECORD, ZERO spec impact. Verdict-
never-spec; no clause touched.
D2. Q89-PARTIAL-1ST-580L first-hand NEW (ends L580 B-
SINGLE9-RE3; hunter flushing race-open never-fault-
never-pre-grade; graded-as-read; satisfies R44-Q89-1st-
carry-owed; Q89-FULL owed next, PARTIAL-never-
supersedes-latest-never-a-flip) + Q89-ABSENT-1ST record
SUPERSEDED-as-read-BY-PARTIAL-1ST (correct-at-R44 +
V195-§2-concur, never-re-folded-henceforth; absent-
never-a-flip) + Q88-FULL-record CARRIED via R44 D2
(Q88-PARTIAL-801L first-hand correct-at-R44: RUNNING
SPLIT4TH-RE/RE2+DCM3-98/99-RE/RE2-micro-driver; V195-
§2 concurs PARTIAL-3RD-801L verdict-side, adopted-info-
only-never-re-folded; Q88-FULL still owed next,
PARTIAL-never-supersedes-latest-never-a-flip) + Q88-
PARTIAL-681L-3RD + 636L-2ND + 465L + 416L-1ST records
CARRIED via R44 (never-re-fold) + Q87-FULL-1341L
REMAINS-latest-FULL (carried via R44 D2 verdict-record:
1+55-clean-sweep + HUNT31-CLOSED + race-CLOSED; V195-
§2 concurs Q87-latest; hunter-file first-hand still
owed, never-pre-graded) + Q87-PARTIAL + Q86-FULL
SUPERSEDED records CARRIED via R44 (never-re-fold) —
RECORD. Hunter-never-spec; S3.7 C1-RETRACT (no-34-
either-side) unaffected.
D3. ENC-R11-RE-READ-SAME-135L-2ND first-hand NEW (ends L135
plan-order; SAME-substance vs R44-RE-READ-SAME: STATUS
INTERIM-2 + FIX-L (B-TAB pads; e01-census 1/1822 s58;
FIXED={s58}) + FIX-M (qm mf6>=9 swap; splitter s112;
rival DECIDED) + T2-NO-LAND final (bit-lane-replica +
new-seed + movers NEGATIVE; residue accepted) + R11-QM-
GAP3 residue (2 cells) + unit-943-green + RESULT-TBD-
legs-running race-open-never-fault; RE-READ-SAME-never-
a-flip; R11-FULL owed next, never-pre-graded) + R11-RE-
READ-SAME-135L-1ST record CARRIED via R44 D3 (correct-
at-R44, never-re-folded-henceforth) + R11-INTERIM-2-
135L-1ST record CARRIED via R44 (never-re-fold) + R11-
INTERIM-76L 3x-RE-READ-SAME records CARRIED via R44
(never-re-fold) + V195-§D1/V195-§1 concur records
adopted-info-only-never-re-fold + R10-FULL-203L
REMAINS-latest-FULL (carried via R44 D3 first-hand:
STATUS COMPLETE + FIX-J/FIX-K-landed + FIXED-5-exact +
REG-0 + T2/PAD-negatives; V195-§1 concurs R10-latest)
— R10 STILL latest-FULL. Execution-never-DEF-2-leg; 0
flips. No clause touched.
D4. R276-PARTIAL-1ST-257L verdict-confirmed NEW (V195-§3
first-hand-HERE: 257L + STAGE-1..80 + A259-14th-tail +
adopt-R275-wholesale-+1 + R275-REMAINS-latest; PARTIAL-
never-supersedes-latest-never-a-flip; triage-file first-
hand still owed — outside READ-ALLOW, never-pre-graded-
never-faulted; satisfies R44-D4-R276-body-owed with
PARTIAL-1st-carry, R276-FULL owed next) + R276-FULL-
310L brief-asserted (per R45 brief; SUPERSEDE-as-latest
unconfirmed spec-side; first-hand confirm still owed
via verdict/triage lanes, never-pre-graded-never-
faulted) + R277-race carry (brief-asserted race-open-
never-fault-never-pre-grade; R277 body owed next,
never-pre-staged) + R275-FULL verdict-record CARRIED
via R44 D4 (correct-at-R44: split-0+92 + STAGE-1..92 +
A271-1st-NEW; REMAINS-latest-FULL verdict-side per
V195-§3) + R274-FULL-301L record CARRIED via R44
(SUPERSEDED-as-latest-BY-R275-FULL) + R275-HEADER-20L
record CARRIED via R44 (SUPERSEDED-as-read-BY-R275-
FULL) + R274-PARTIAL-284L + R273-FULL-298L + R272-FULL-
295L + R271-FULL-291L SUPERSEDED records CARRIED via
R44 (never-re-fold) — RECORD. Triage-substance never
graded here. No spec impact.
D5. X282-filed CARRY (brief-asserted via R44 D5 correct-at-
R44; first-hand confirm still owed, never-pre-graded-
never-faulted) + X281-filed CARRY (brief-asserted via
R44 correct-at-R44; first-hand confirm still owed,
never-pre-graded-never-faulted) + X280-filed carry +
X279-filed carry + X278-filed carry + X277-filed carry
+ X276-carry + X275-carry + X274-carry + X273-carry +
X272-carry + X271-carry + X270/X269-carry + X268-carry
+ X267-carry + X265/X266-carry (X-folds owed next,
never-pre-graded). Nothing asserted or graded spec-
side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R44 D6. Cite: file ends L5310 = R44 D6 L5310 (+0);
R167 closes A181/P119/R132 + A182-scope-owed, triage-
verify splits 3+0, no spec-query answers, no 34-
content; V195-§4 concurs ends-L5310 adopted-info-only-
never-re-fold. ZERO spec impact.
D7. Carried OWED (substance narrowed, none landed spec-side):
FIX-F v3 A4 limit rule (spec-candidate incl scope question;
T1 RULE-FOUND+LANDED per R9-FULL: FIX-I PM-(w,idx) tie-break
37/37 + preservation-fuzz zero-non-tie + FIXED-36 exact-
predicted; T2 NEGATIVE-final per R11-record (bit-lane-
replica + new-seed-corpus + movers exhausted, residue
accepted — exec-record-only-never-graded-HERE); A4b qm rule
CORRECTED-by-FIX-M per R11-record (mf6>=9 splitter-s112;
landed-exec-side; V195-§1 concurs FIX-M-landed-battery-
pending adopted-info-only); R11-QM-GAP3 2-cell residue
noted; A4b 3-cell residue CLOSED-by-FIX-K: qm-UP5-gap45-
mf3-rule 5-flips; K1 resolved-by-T1 no-gate-edit; s08/s22
±1B residue CLOSED-by-FIX-J: qm-M4-gap1-UP 3-flips + byte-
identical; e00 142->137) + FIX-G phantom-zero degenerate
meta (cleanest single amend candidate; R5-A5 CLOSED). FIX-H
enc-lane-only (emit pads), no spec text implicated. FIX-J/
FIX-K/FIX-L/FIX-M enc-lane LANDED (exec-side, never spec
text). All ride next SPEC-APPLY/merge round; nothing new
forces an amend this round.

## §3 R45 verify ledger

v12 text UNCHANGED since R44 (first-hand windowed: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R44
§3 (Q28 §8 .need gates; V8-internal tension; App-E sequence
gaps; R63-pin-95 re-grade; formal-grade FULL-SATISFIED R37
by head-to-EOF read, windowed-reconfirm this round) +
carried: D7-scope question + D7-amend draft both ride next
merge round; V196 rides verdict lane; Q89-FULL + Q88-FULL
ride probe lane; R276-FULL + R277 ride triage lane; R11-
FULL rides enc lane.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q87-FULL 1341L REMAINS-latest via-
R44-D2-verdict-record (1+55-clean-sweep + HUNT31-CLOSED +
race-CLOSED; V195-§2 concurs Q87-latest; hunter-file
first-hand still owed) + Q89-PARTIAL-1ST-580L NEW (ends
L580 B-SINGLE9-RE3 first-hand-HERE; flushing race-open
never-faulted; graded-as-read; Q89-FULL owed next,
PARTIAL-never-supersedes) + Q89-ABSENT-1ST SUPERSEDED-
as-read-BY-PARTIAL-1ST (correct-at-R44, never-re-fold)
+ Q88-FULL-record CARRIED via R44 (PARTIAL-801L
correct-at-R44 RUNNING; V195-§2 concurs PARTIAL-3RD-
801L; PARTIAL-never-supersedes; Q88-FULL owed next) +
Q88-PARTIAL-681L-3RD + 636L-2ND + 465L + 416L-1ST +
Q87-PARTIAL + Q86-FULL SUPERSEDED records carried (D2;
carries +1 Q87-file-confirm +1 Q88-FULL +1 Q89-FULL;
Q85-file-confirm still owed).
CD2. Verdict posture: V195-FULL 301L HOLD 11/21 0-flips ~98%
ADOPTED wholesale NEW (posture-UNCHANGED; satisfies R44-
V195-owed; §§1-6+pooled; growth-never-a-flip; correct-
HERE, never-re-folded-henceforth) + V196-ABSENT NEW
(owed next, never-pre-staged) + V194-FULL/V193-FULL/
V192/V191/V181..V190-records CARRIED via R44-never-re-
fold (D1; carries V196-owed).
CD3. ENC ledger: R11-RE-READ-SAME 135L-2ND first-hand NEW
(SAME-substance vs R44; STATUS INTERIM-2; FIX-L + FIX-
M-landed-verified-offline + battery-pending + T2-
NEGATIVE-final + QM-RIVAL-DECIDED + GAP3-residue; legs-
running race-open-never-faulted; RE-READ-SAME-never-a-
flip; R11-FULL owed next, never-pre-graded) + R11-RE-
READ-SAME-1ST + INTERIM-2-135L-1ST + INTERIM-76L 3x-
RE-READ-SAME records carried-never-re-fold + R10-FULL
203L COMPLETE REMAINS-latest-FULL (carried via R44 D3
first-hand; V195-§1 concurs) (D3; R10 STILL latest-
FULL).
CD4. Triage-latest: R276-PARTIAL-1ST-257L verdict-confirmed
NEW (V195-§3 first-hand-HERE: STAGE-1..80 + A259-14th-
tail; R275-REMAINS-latest; triage-file first-hand still
owed, never-pre-graded) + R276-FULL-310L brief-asserted
(SUPERSEDE-as-latest unconfirmed; first-hand owed via
verdict/triage lanes) + R277-race carry (race-open;
body owed next, never-pre-staged) + R275-FULL REMAINS-
latest + R274-FULL SUPERSEDED-as-latest + R275-HEADER
SUPERSEDED-as-read + R274-PARTIAL + R273/R272/R271
SUPERSEDED records carried-never-re-fold + X265/X266-
carry + X267-carry + X268-carry + X269/X270-carry +
X271-carry + X272-carry + X273-carry + X274-carry +
X275-carry + X276-carry + X277-filed carry + X278-filed
carry + X279-filed carry + X280-filed carry + X281-
filed carry + X282-filed carry (brief-asserted, first-
hand owed) (D4/D5; satisfies R44-R276-body with
PARTIAL-carry, carries +1 R276-triage-file-first-hand
+1 R276-FULL +1 R277 +1 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows;
FIX-J/FIX-K/FIX-L/FIX-M-landed + e00-137 narrow further;
T2-residue-accepted + GAP3-residue per R11-record never-
graded-HERE, substance rides merge round) + FIX-G amend
draft (D7). Apply at next SPEC-MERGE/cert round; no cert
write here.
SPEC-VERIFY-R45-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
