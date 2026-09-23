# SPEC-VERIFY-R41 — v12 carry + drift-reconcile (V191-carry/V192-absent/Q88-PARTIAL-465L/Q87-FULL-carry/ENC-R11-INTERIM-RE-READ-SAME-76L/R273-carry+R274-flush-brief/X280-carry/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 7/7 HIT
(+1 prefer-V192 ATTEMPTED absent-as-of-read owed-never-
fault; +1 Q88-PARTIAL-465L first-hand NEW graded-as-read):
SPECFINAL-v12.md windowed first-hand (header L1-29 + S3.7
L300-324 + S5.6 L660-677 + S5.7.e L777-783 + App-E R-032
L1200 + tail L1354-1363 EOF-confirmed) + SPEC-VERIFY-R40.md
full (184L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT-R191.md FULL-309L fallback-read (HOLD 11/21 0-flips
~98% carried-via-R40; prefer-V192 ABSENT-as-of-read, owed
next-never-pre-graded) + U34-Q88-LOG.md PARTIAL-465L
first-hand (ends L465 RUNNING gate-driver-dispatched; legs-
running race-open-never-fault; graded-as-read) +
ENC-BATT-R11.md RE-READ-SAME-76L-INTERIM first-hand (STATUS
INTERIM + §1-5 + T2-bit-lane-leg + PAD-L1-census-leg +
QM-RIVAL-watch + SUB-WONTFIX; legs-running race-open-never-
fault; graded-as-read) + MAILBOX.md tail L5270-5310 (ends
R167). Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R40 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R40 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+
scratch, appendix) + drift ledger (§2: D1-D7) carried
undisturbed. VERDICT-R181..R191 folds CARRIED via R40 §1/D1
(correct-at-R40, never-re-folded); V192 owed next.
DEF2-CERT-R9 leg table (§§1-5) STANDS; cert file itself
STAYS R9 until a merge round — deltas recorded in §4 only,
never applied here.

## §2 Drift reconcile since R40 (each delta ADOPTED-or-OWED)

D1. V192-ABSENT-as-of-read NEW (prefer-V192 attempt: no-such-
file-as-of-read; verdict-FRESH race-open-never-fault-never-
pre-grade; V192 owed next) + V191-FULL-309L fallback-read
concurs + record CARRIED via R40 D1 (correct-at-R40: HOLD
11/21 0-flips ~98% ADOPTED wholesale; ENC-R11-INTERIM-1ST
§1/R10-latest + Q87-FULL-1ST §2/Q86-SUPERSEDED + R273-FULL-
1ST §3/R272-SUPERSEDED + R274-ABSENT-1ST §3/race-open +
mailbox-0-row-ends-L5310 §4 + G21-96/20 + pins-1..216;
never-re-folded-henceforth) + V190-FULL CARRIED via R40 D1
(correct-at-R40, never-re-folded-henceforth) + V181..V189
records CARRIED via R40 (never-re-folded-henceforth) —
RECORD, ZERO spec impact. Verdict-never-spec; no clause
touched.
D2. Q88-PARTIAL-465L first-hand NEW (ends L465 RUNNING gate-
driver-dispatched; B0-forge-BYTE-EXACT + RATIO-CAL-EXACT +
B1-HUNT32-VOTE 9209 = 32nd-START = 9173+36 gap36-x7 +
B1b-toe-dead + B2/B3-RUN9209-map 9209-21 = 13 RUNLEN-38TH-
1st + B5/B5b-freshseed + B4-deadpool + B6a-MAJDC-2nd +
RHUNT15-A..O revives (SINGLES2-x19/20/21 + AT-x15..19 +
SINGLETON-9TH/10TH + RES9-cand + DROPGATE-20TH/21st) +
WIDE5-QUADMAP-RUNNING; no-verdict-letter-as-of-read; race-
open-never-fault-never-pre-grade; Q88-FULL owed next;
PARTIAL-never-supersedes-latest-never-a-flip) + Q87-FULL-
1341L REMAINS-latest-FULL (carried via R40 D2 verdict-
record: 1+55-clean-sweep + HUNT31-CLOSED + race-CLOSED;
hunter-file first-hand still owed, never-pre-graded) +
Q87-PARTIAL + Q86-FULL SUPERSEDED records CARRIED via R40
(never-re-fold) — RECORD. Hunter-never-spec; S3.7
C1-RETRACT (no-34-either-side) unaffected.
D3. ENC-R11-INTERIM-RE-READ-SAME-76L first-hand NEW (ends
L76 plan-order; substance UNCHANGED vs R40 D3: STATUS
INTERIM L8 + R10-READ-FULL-verdict-ADOPTED + R9-baseline
+ 47740-cells-3958-baseline + R10-T2-bit-lane-replica-leg
+ R10-PAD-L1-e01-census-1822-leg + R10-SUB-WONTFIX-record-
only + R10-QM-RIVAL-mf3-vs-mf6-watch + offline-first +
unit-green-required + RESULT-TBD-legs-running race-open-
never-fault-never-pre-grade; INTERIM-never-supersedes-
latest-never-a-flip; R11-FULL owed next) + R10-FULL-203L
REMAINS-latest-FULL (carried via R40 D3 first-hand:
STATUS COMPLETE + FIX-J/FIX-K-landed + FIXED-5-exact +
REG-0 + T2/PAD-negatives; V191-§1 concurs via-adopt) —
R10 STILL latest-FULL. Execution-never-DEF-2-leg; 0
flips. No clause touched.
D4. R274-FLUSHING-~284L brief-asserted NEW (near-FULL per
brief; outside READ-ALLOW, first-hand confirm still owed,
never-pre-graded-never-faulted; R274-FULL owed next,
never-pre-staged) + R273-FULL-298L REMAINS-latest
(carried via R40 D4 verdict-record: adopt-R272-wholesale-
+1 + 0+90-exact + STAGE-1..90 + A269-1st-NEW-scope-
CONFIRMED-34L + queue-5-UNTOUCHED + R167-latest-pre-
append + race-CLOSED-landed; triage-file first-hand still
owed, never-pre-graded-never-faulted) + R272-FULL-295L +
R271-FULL-291L SUPERSEDED-as-latest records CARRIED via
R40 (never-re-fold) — RECORD. Triage-substance never
graded here. No spec impact.
D5. X280-filed CARRY (brief-asserted via R40 D5 correct-at-
R40; outside READ-ALLOW, first-hand confirm still owed,
never-pre-graded-never-faulted; no new X-num asserted
this round) + X279-filed carry + X278-filed carry + X277-
filed carry + X276-carry + X275-carry + X274-carry +
X273-carry + X272-carry + X271-carry + X270/X269-carry +
X268-carry + X267-carry + X265/X266-carry (X-folds owed
next, never-pre-graded). Nothing asserted or graded
spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R40 D6. Cite: file ends L5310 = R40 D6 L5310 (+0); R167
closes A181/P119/R132 + A182-scope-owed, triage-verify
splits 3+0, no spec-query answers, no 34-content. ZERO
spec impact.
D7. Carried OWED (substance narrowed, none landed spec-side):
FIX-F v3 A4 limit rule (spec-candidate incl scope question;
T1 RULE-FOUND+LANDED per R9-FULL: FIX-I PM-(w,idx) tie-break
37/37 + preservation-fuzz zero-non-tie + FIXED-36 exact-
predicted; T2 NEGATIVE no-fit-forced incl s-aware-totals-
REFUTED per R10-FULL; R11-T2-bit-lane-leg + R11-PAD-L1-
census-leg running INTERIM re-read-same-76L, never-pre-
graded; A4b 3-cell residue CLOSED-by-FIX-K: qm-UP5-gap45-
mf3-rule 5-flips; K1 resolved-by-T1 no-gate-edit; s08/s22
±1B residue CLOSED-by-FIX-J: qm-M4-gap1-UP 3-flips + byte-
identical; e00 142->137) + FIX-G phantom-zero degenerate
meta (cleanest single amend candidate; R5-A5 CLOSED). FIX-H
enc-lane-only (emit pads), no spec text implicated. FIX-J/
FIX-K enc-lane LANDED (exec-side, never spec text). All ride
next SPEC-APPLY/merge round; nothing new forces an amend
this round.

## §3 R41 verify ledger

v12 text UNCHANGED since R40 (first-hand windowed: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R40
§3 (Q28 §8 .need gates; V8-internal tension; App-E sequence
gaps; R63-pin-95 re-grade; formal-grade FULL-SATISFIED R37
by head-to-EOF read, windowed-reconfirm this round) +
carried: D7-scope question + D7-amend draft both ride next
merge round; V192 rides verdict lane; Q88-FULL rides probe
lane; R273-triage-file-first-hand + R274-FULL ride triage
lane; R11-FULL rides enc lane.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q87-FULL 1341L REMAINS-latest via-
R40-D2-verdict-record (1+55-clean-sweep + HUNT31-CLOSED +
race-CLOSED; hunter-file first-hand still owed) +
Q88-PARTIAL-465L recorded first-hand NEW (ends L465
RUNNING; HUNT32-9209-gap36-x7 + RUN9209-38TH-1st +
RHUNT15-revives; race-open-never-faulted; PARTIAL-never-
supersedes; Q88-FULL owed next) + Q87-PARTIAL + Q86-FULL
SUPERSEDED records carried via R40 (D2; carries +1 Q87-
file-confirm +1 Q88-FULL; Q85-file-confirm still owed).
CD2. Verdict posture: V192-ABSENT race-open-never-faulted
NEW (owed next, never-pre-graded) + V191-FULL 309L HOLD
11/21 0-flips ADOPTED wholesale CARRIED via R40 D1
(correct-at-R40, never-re-folded-henceforth; V190 correct-
at-R40 carried-never-re-fold) (D1; carries V192-owed).
CD3. ENC ledger: R11-INTERIM RE-READ-SAME 76L first-hand
(STATUS INTERIM; T2-bit-lane-leg + PAD-L1-census-leg +
QM-RIVAL-watch + SUB-WONTFIX; legs-running race-open-
never-faulted; INTERIM-never-supersedes; R11-FULL owed
next, never-pre-graded) + R10-FULL 203L COMPLETE REMAINS-
latest-FULL (carried via R40 D3 first-hand; V191-§1
concurs via-adopt, carried-never-re-fold) (D3; R10 STILL
latest-FULL).
CD4. Triage-latest: R273-FULL 298L via-R40-record REMAINS-
latest (adopt-R272-+1 + 0+90 + STAGE-1..90 + A269-1st-
NEW; triage-file first-hand still owed, never-pre-graded)
+ R274-FLUSHING-~284L brief-asserted NEW (near-FULL;
first-hand owed, never-pre-graded-never-faulted) +
X265/X266-carry + X267-carry + X268-carry + X269/X270-
carry + X271-carry + X272-carry + X273-carry + X274-carry
+ X275-carry + X276-carry + X277-filed carry + X278-filed
carry + X279-filed carry + X280-filed carry (brief-
asserted, first-hand owed) (D4/D5; satisfies nothing-new,
carries +1 R273-triage-file-first-hand +1 R274 +1 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows;
FIX-J/FIX-K-landed + e00-137 narrow further; R11-T2/PAD
legs running INTERIM re-read-same never-pre-graded,
substance rides merge round) + FIX-G amend draft (D7).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R41-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
