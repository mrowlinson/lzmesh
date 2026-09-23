# SPEC-VERIFY-R33 — v12 carry + drift-reconcile (V182-FULL-261L/V183-absent/Q85-PARTIAL-2ND-977L+Q84-FULL-via-V182/ENC-R9-RE-READ-5TH/R269-FULL-brief+R270-race/X273-filed/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 7/7 HIT
(+V183 prefer-MISS-race): SPECFINAL-v12.md anchor-windows (L1-29 +
S3.7 L295-334 + S5.6 L660-679 + S5.7.e L766-783 + App-E
L1196-1207 + tail L1344-1363 EOF) + SPEC-VERIFY-R32.md full
(130L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT prefer-V183 check → ABSENT-as-of-read (file missing,
race-never-fault-never-pre-grade; V182 FULL 261L read
first-hand head-to-EOF) + U34-Q85-LOG.md PARTIAL-2ND-977L
first-hand (batches + findings flushed, verdict-letter absent,
hunter racing) + ENC-BATT-R9.md FULL-216L re-read (STATUS
COMPLETE UNCHANGED, agent-result-pending-race-never-fault,
graded-as-of-read) + MAILBOX.md tail L5270-5310 (ends R167).
Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R32 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R32 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D7) carried undisturbed.
VERDICT-R181 fold CARRIED via R32 D1 (correct-at-R32,
never-re-folded); V182 folded HERE (§2 D1); V183 absent owed
next. DEF2-CERT-R9 leg table (§§1-5) STANDS; cert file itself
STAYS R9 until a merge round — deltas recorded in §4 only,
never applied here.

## §2 Drift reconcile since R32 (each delta ADOPTED-or-OWED)

D1. V182-FULL-261L first-hand (HOLD 11/21 0-flips ~98%: ENC-
R9-RE-READ-5TH §1 + Q84-FULL-1ST-1234L §2 + R268-FULL-1ST-
280L/R269-HEADER-17L §3 + mailbox-0-row §4 + judgment +
pooled; SATISFIES R32 D1 V182-owed; correct-at-R33, never-
re-folded-henceforth) + V183-FULL-1st ABSENT-as-of-read
(file missing; race-never-fault-never-pre-grade; owed next)
— RECORD, ZERO spec impact. Verdict-never-spec; no clause
touched.
D2. Q85-PARTIAL-2ND-977L first-hand (batches flushed: 2282
probes / 4564 encodes / 95 cells / 0 ENCFAIL / quota 11.4x;
findings flushed: HUNT29-CLOSED 9101=9065+36 gap-36-x4,
RUNLEN-35TH, STALL-x4, WIDE-5-headline, MARGGATE-102,
KILL-gradient-SUPPORT, HUNT30-TOE-ungraded-lead; verdict-
letter ABSENT — still PARTIAL, never FULL; FULL-or-3rd owed
next, never-pre-graded) + Q84-FULL-1ST-1234L via V182 §2
(verdict-letter + 1-ADOPTED + 52-CONFIRM + HUNT28-CLOSED;
BECOMES-latest-FULL, Q83-FULL-1165L SUPERSEDED-as-latest;
verdict-lane record read first-hand; hunter-file first-hand
still owed, never-faulted) — RECORD. Hunter-never-spec; no
34-valued content — S3.7 C1-RETRACT (no-34-either-side)
unaffected. Q85 letter rides probe lane, never pre-staged.
D3. ENC-R9-FULL-216L RE-READ-SAME-5TH first-hand (STATUS
COMPLETE UNCHANGED: FIX-I T1 LANDED PM-(w,idx) 37/37;
battery 47740 cells 3963 ENC_DIFF -36 e00 178->142;
FIXED-36 exact-offline-predicted 35-tie+K1 / REGRESSED-0
/ 75 same-key oracle-stable; T2 NEGATIVE; A4b-residue;
K1-resolved; SUB-WONTFIX; §6-FINAL §7-orders §8-artifacts
L216 EOF; agent-result-pending-race-never-fault, graded-
as-of-read) — FULL-record; R9-FULL REMAINS latest; R10-
scope rides enc lane (never-pre-staged). Execution-never-
DEF-2-leg; 0 flips. No clause touched.
D4. R269-FULL-284L brief-asserted SUPERSEDE-declared (outside
READ-ALLOW, first-hand fold still owed, never-pre-graded-
never-faulted; SATISFIES R32 D4 R269-owed with FULL-brief)
+ R268-FULL-280L carried via V182 §3 (verdict-lane fold:
split-0+85 + A264-CONFIRMED; triage-file first-hand still
owed) + R269-HEADER-17L carried via V182 §3 (header-never-
supersedes-latest) + R270-race NEW (racing, never-fault-
never-pre-grade; fold owed next) — RECORD. Triage-
substance never graded here. No spec impact.
D5. X273-filed NEW brief-asserted (outside READ-ALLOW, first-
hand confirm still owed, never-pre-graded-never-faulted)
+ X272-filed CARRIED brief-asserted + X271-carry +
X270/X269-carry + X268-carry + X267-carry + X265/X266-
carry (first-hand still owed; X-folds owed next, never-
pre-graded). Nothing asserted or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R32 D6. Cite: file ends L5310 = R32 D6 L5310 (+0);
R167 closes A181/P119/R132 + A182-scope-owed,
triage-verify splits 3+0, no spec-query answers, no
34-content. ZERO spec impact.
D7. Carried OWED (substance unchanged, R9-FULL re-read same):
FIX-F v3 A4 limit rule (spec-candidate incl scope question;
T1 RULE-FOUND+LANDED per R9-FULL: FIX-I PM-(w,idx) tie-break
37/37 + preservation-fuzz zero-non-tie + FIXED-36 exact-
predicted; T2 NEGATIVE no-fit-forced; A4b 3-cell residue
accepted, R10 needs agree-cell inputs; K1 resolved-by-T1
no-gate-edit; s08/s22 ±1B same-tables residue R9-R1 frame-
parse-owed; e00 178->142) + FIX-G phantom-zero degenerate
meta (cleanest single amend candidate; R5-A5 CLOSED). FIX-H
enc-lane-only (emit pads), no spec text implicated. All ride
next SPEC-APPLY/merge round; nothing new forces an amend
this round.

## §3 R33 verify ledger

v12 text UNCHANGED since R32 (anchor-windows converge: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R32 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify
PART-SATISFIED by anchor read) + carried: D7-scope question +
D7-amend draft both ride next merge round; Q85 letter rides
probe lane only; R9 battery rides enc lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q84-FULL 1234L COMPLETE via V182 §2
(BECOMES-latest-FULL, Q83 SUPERSEDED-as-latest; hunter-file
first-hand still owed); Q85-PARTIAL-2ND 977L recorded
first-hand (letter/FULL-or-3rd owed next, never-pre-graded)
(D2; satisfies R32 CD1 Q85-batches-owed, carries +1 Q85-
letter +1 Q84-file-confirm).
CD2. Verdict posture: V182 HOLD 11/21 0-flips FOLDED first-hand
(never-re-folded-henceforth); V181 carried correct-at-R32;
V183-FULL-1st ABSENT-race owed next, never-faulted (D1;
satisfies R32 CD2 V182-owed, carries +1 V183-owed).
CD3. ENC ledger: R9-FULL 216L COMPLETE RE-READ-SAME-5TH latest-
FULL (FIXED-36 exact-predicted / REGRESSED-0 / 75 same-key
oracle-stable; FIX-I in tree; T2-negative; A4b-residue;
K1-resolved; §6/§7 orders; pending-agent-race never-
faulted) (D3; R9 REMAINS latest).
CD4. Triage-latest: R268-FULL 280L carried via V182 §3 (triage-
file first-hand still owed); R269-FULL-284L brief-asserted
supersede-declared (first-hand fold owed) + R269-HEADER-17L
carried + R270-race (fold owed) + X265/X266-carry + X267-
carry + X268-carry + X269/X270-carry + X271-carry + X272-
carry + X273-filed brief-asserted (first-hand owed) (D4/D5;
satisfies R32 CD4 R269-owed with FULL-brief, carries +1
R270 +1 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows; R9-
FULL substance rides merge round) + FIX-G amend draft (D7).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R33-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
