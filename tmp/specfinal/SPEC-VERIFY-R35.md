# SPEC-VERIFY-R35 — v12 carry + drift-reconcile (V185-FULL-253L+V186-FULL-257L/Q86-PARTIAL-696L-spec-2nd/Q85-FULL-via-V185+186/ENC-R10-INTERIM-SAME-87L/R271-FULL-291L-brief+R272-race/X275-filed/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 7/7 HIT
(+V186 prefer-HIT): SPECFINAL-v12.md anchor-windows (L1-29 +
S3.7 L295-334 + S5.6 L660-689 + S5.7.e L766-783 + App-E
L1196-1209 + tail L1344-1363 EOF) + SPEC-VERIFY-R34.md full
(153L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT prefer-V186 check → HIT (V186 FULL 257L read
first-hand head-to-EOF; V185 FULL 253L read first-hand
head-to-EOF) + U34-Q86-LOG.md PARTIAL-696L first-hand
(batches flushed through B-DEV3RD-NEW5, verdict-letter
absent, hunter racing) + ENC-BATT-R10.md INTERIM-87L
first-hand (STATUS INTERIM, §1-5 flushed, SAME-bytes-as-
R34, nothing landed, enc-lane RUNNING-remainder-owed-
never-fault, graded-as-of-read) + MAILBOX.md tail L5270-
5310 (ends R167). Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R34 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R34 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D7) carried undisturbed.
VERDICT-R181/R182/R183 folds CARRIED via R34 §1/D1
(correct-at-R34, never-re-folded); V184 record CARRIED via
R34 D1 (correct-at-R34, never-re-folded-henceforth); V185 +
V186 folded HERE (§2 D1); V187 owed next. DEF2-CERT-R9 leg
table (§§1-5) STANDS; cert file itself STAYS R9 until a merge
round — deltas recorded in §4 only, never applied here.

## §2 Drift reconcile since R34 (each delta ADOPTED-or-OWED)

D1. V185-FULL-253L first-hand (HOLD 11/21 0-flips ~98%: ENC-
R10-INTERIM-2ND-87L §1 + Q86-PARTIAL-1ST-411L §2 + R270-
FULL-1ST-287L §3 + R271-HEADER-1ST-18L §3 + mailbox-0-row
§4 + judgment + pooled; SATISFIES R34 D1 V185-owed; V185
correct-at-R35, never-re-folded-henceforth) + V186-FULL-
257L first-hand (HOLD 11/21 0-flips ~98%: ENC-R10-INTERIM-
3RD-87L §1 + Q86-PARTIAL-2ND-538L §2 + R271-PARTIAL-1ST-
198L §3 + mailbox-0-row §4 + judgment + pooled; V186
correct-at-R35, never-re-folded-henceforth) + V187 owed
next (never-pre-graded) — RECORD, ZERO spec impact.
Verdict-never-spec; no clause touched.
D2. Q86-PARTIAL-696L first-hand spec-lane-2nd-read (+255 vs
R34-441L, +158 vs V186-538L; batches flushed: VOTE2/VOTE3/
VOTE4 + GATEVAL-20th + DEV2ND-NEW1/NEW2/NEW3/NEW5/NEW6 +
DEV3RD-OLD/NEW2/NEW3/NEW4/NEW5 + KILLAGE-9137/9029 +
KVAL22/KMAT18/KCONF/KRETOUCH + ANTITRI-REC + RES6-RE2-
CLOSED-x3 + RHUNT13-K/L-17th/18th + RUN9101-E/RUN9065-F/
RUN9137-C/D/RUN9029-G + DROPGATE18 + DCLADDER-GAP6 +
DCM5RE6 + HUNT31-TOE-9173-31st + KILLSCAN + XCHK86 +
toeA-U-RE-TAG-DIVERGE; 0 ENCFAIL throughout; verdict-
letter ABSENT — still PARTIAL, never FULL; FULL-or-3rd
owed next, never-pre-graded) + Q85-FULL-1267L REMAINS-
latest via V185 §2 + V186 §2 (verdict-lane record read
first-hand; hunter-file first-hand still owed, never-
faulted) — RECORD. Hunter-never-spec; no 34-valued
content — S3.7 C1-RETRACT (no-34-either-side) unaffected.
Q86 letter rides probe lane, never pre-staged.
D3. ENC-R10-INTERIM-87L first-hand RE-READ-SAME (STATUS
INTERIM pre-battery: §1-5 flushed + R1-same-tables/T2-s-
aware/A4b-census/PAD-L1-planned + nothing-landed + RESULT-
pending; SAME-bytes-as-R34-INTERIM; enc-lane RUNNING-
remainder-owed-never-fault-never-pre-grade, graded-as-of-
read; INTERIM-never-supersedes-latest-never-a-flip) + R9-
FULL-216L REMAINS-latest (carried-never-re-fold) —
INTERIM-record; R10-FULL owed next (never-pre-staged).
Execution-never-DEF-2-leg; 0 flips. No clause touched.
D4. R271-FULL-291L brief-asserted SUPERSEDE-declared (outside
READ-ALLOW, first-hand fold still owed, never-pre-graded-
never-faulted; SATISFIES R34 D4 R271-owed with FULL-brief)
+ R271-PARTIAL-1ST-198L carried via V186 §3 (verdict-lane
fold: adopt-R270 + 0+88-target + STAGE-1..60 + stages-owed;
triage-file first-hand still owed; PARTIAL-never-
supersedes-latest) + R271-HEADER-1ST-18L carried via V185
§3 (verdict-lane fold; SUPERSEDED-as-read-by-PARTIAL) +
R270-FULL-287L first-hand via V185 §3 (verdict-lane fold:
split-0+87 + STAGE-1..87 + Split/Gaps-landed + A266-scope-
CONFIRMED; SATISFIES R34 D4 R270-brief with verdict-lane
record; triage-file first-hand still owed; SUPERSEDED-as-
latest by R271-FULL-brief) + R269-FULL-284L carried via
V185 §3-basis (SUPERSEDED-as-latest) + R272-race NEW
(racing, never-fault-never-pre-grade; fold owed next) —
RECORD. Triage-substance never graded here. No spec impact.
D5. X275-filed NEW brief-asserted (outside READ-ALLOW, first-
hand confirm still owed, never-pre-graded-never-faulted)
+ X274-carry + X273-carry + X272-carry + X271-carry
+ X270/X269-carry + X268-carry + X267-carry + X265/X266-
carry (first-hand still owed; X-folds owed next, never-
pre-graded). Nothing asserted or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R34 D6. Cite: file ends L5310 = R34 D6 L5310 (+0);
R167 closes A181/P119/R132 + A182-scope-owed,
triage-verify splits 3+0, no spec-query answers, no
34-content. ZERO spec impact.
D7. Carried OWED (substance unchanged, R10-INTERIM legs
planned): FIX-F v3 A4 limit rule (spec-candidate incl scope
question; T1 RULE-FOUND+LANDED per R9-FULL: FIX-I PM-(w,idx)
tie-break 37/37 + preservation-fuzz zero-non-tie + FIXED-36
exact-predicted; T2 NEGATIVE no-fit-forced; A4b 3-cell
residue accepted, R10 needs agree-cell inputs; K1 resolved-
by-T1 no-gate-edit; s08/s22 ±1B same-tables residue R1
frame-parse-planned; e00 178->142) + FIX-G phantom-zero
degenerate meta (cleanest single amend candidate; R5-A5
CLOSED). FIX-H enc-lane-only (emit pads), no spec text
implicated. All ride next SPEC-APPLY/merge round; nothing
new forces an amend this round.

## §3 R35 verify ledger

v12 text UNCHANGED since R34 (anchor-windows converge: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R34 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify
PART-SATISFIED by anchor read) + carried: D7-scope question +
D7-amend draft both ride next merge round; Q86 letter rides
probe lane only; R10 battery rides enc lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q85-FULL 1267L REMAINS-latest via
V185 §2 + V186 §2 (verdict-lane record read first-hand;
hunter-file first-hand still owed); Q86-PARTIAL-696L
recorded first-hand spec-lane-2nd (letter/FULL-or-3rd owed
next, never-pre-graded; SUPERSEDES-as-read R34-441L +
V186-538L) (D2; satisfies R34 CD1 Q86-2nd-owed, carries
+1 Q86-letter +1 Q85-file-confirm; Q84-file-confirm
carried still owed).
CD2. Verdict posture: V185 HOLD 11/21 0-flips FOLDED first-
hand + V186 HOLD 11/21 0-flips FOLDED first-hand (both
never-re-folded-henceforth); V184 correct-at-R34; V187
owed next, never-faulted (D1; satisfies R34 CD2 V185-
owed, carries +1 V187-owed).
CD3. ENC ledger: R10-INTERIM 87L RE-READ-SAME INFO-ONLY
recorded first-hand (STATUS INTERIM pre-battery; legs
planned; nothing landed; SAME-bytes; R10-FULL owed next,
never-pre-staged); R9-FULL 216L COMPLETE REMAINS-latest-
FULL (carried-never-re-fold; running-lane never-faulted)
(D3; R9 REMAINS latest).
CD4. Triage-latest: R270-FULL 287L first-hand via V185 §3
(verdict-lane record; triage-file first-hand still owed;
SUPERSEDED-as-latest by R271-FULL-brief); R271-HEADER-18L
via V185 §3 (SUPERSEDED-as-read); R271-PARTIAL-1ST 198L
via V186 §3 (PARTIAL-never-supersedes); R271-FULL-291L
brief-asserted supersede-declared (first-hand fold owed)
+ R272-race (fold owed) + X265/X266-carry + X267-carry +
X268-carry + X269/X270-carry + X271-carry + X272-carry +
X273-carry + X274-carry + X275-filed brief-asserted
(first-hand owed) (D4/D5; satisfies R34 CD4 R271-owed
with FULL-brief, carries +1 R272 +1 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows; R10-
INTERIM legs ride enc lane, substance rides merge round) +
FIX-G amend draft (D7). Apply at next SPEC-MERGE/cert round;
no cert write here.
SPEC-VERIFY-R35-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
