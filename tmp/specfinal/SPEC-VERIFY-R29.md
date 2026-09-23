# SPEC-VERIFY-R29 — v12 carry + drift-reconcile (V178-FOLDED/V179-owed/Q84-PARTIAL-1ST+Q83-FULL-fold/ENC-R9-RE-READ/R266-FULL-fold/R267-race/X269+X268/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 7/7 HIT
(+V179 race-MISS): SPECFINAL-v12.md anchor-windows (L1-29 +
S3.7 L295-334 + S5.6 L660-679 + S5.7.e L766-783 + App-E
L1196-1207 + tail L1344-1363 EOF) + SPEC-VERIFY-R28.md full
(128L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT prefer-V179 check → V179-ABSENT-ENOENT, fallback
V178-FULL-1ST-231L (HOLD 11/21 0-flips, R9-RE-READ-SAME +
Q83-FULL-1ST + R266-FULL-1ST + R267-ABSENT + mailbox-0-row)
+ U34-Q84-LOG.md PARTIAL-1ST 276L first-hand (ends B1-
HUNT28-VOTE 9070-RESET, verdict-letter absent, run open
racing) + ENC-BATT-R9.md FULL-216L re-read (STATUS COMPLETE
UNCHANGED, agent-result-pending-race-never-fault, graded-
as-of-read) + MAILBOX.md tail L5270-5310 (ends R167).
Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R28 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R28 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D7) carried undisturbed.
VERDICT-R178 fold (§§1-4 + judgment + pooled) ADOPTED whole
here (D1); verdict-never-spec. DEF2-CERT-R9 leg table (§§1-5)
STANDS; cert file itself STAYS R9 until a merge round —
deltas recorded in §4 only, never applied here.

## §2 Drift reconcile since R28 (each delta ADOPTED-or-OWED)

D1. V178-FULL-1ST-231L FOLDED wholesale (HOLD 11/21 0-flips
~98%: §§1-4 + judgment + pooled — ENC-R9-RE-READ-SAME-216L
§1 + Q83-FULL-1ST-1165L §2 + R266-FULL-1ST-281L §3 + R267-
ABSENT + mailbox-0-row §4; correct-at-V178; V177 covered
second-hand via V178 basis-adopt, never-first-hand-never-
re-graded) + V179-ABSENT-ENOENT (prefer-V179 check → absent;
FULL-1st owed next, never-fault-the-race) — FOLD-record,
ZERO spec impact. Verdict-never-spec; no clause touched.
D2. Q84-PARTIAL-1ST-276L first-hand (ends B1 HUNT28-VOTE
9070-RESET; verdict-letter absent; run open racing; never-
fault-never-pre-grade) + Q83-FULL-1ST-1165L FOLDED via V178
§2 (verdict-letter LANDED L1121, 1+52, 0 OPEN 0 NULL clean
sweep, HUNT27-CLOSED; SATISFIES R28 D2 Q83-FULL-owed; Q82-
FULL SUPERSEDED-as-latest via V178 adopt) — RECORD; Q84-
FULL-or-2nd owed next, never-pre-graded. Hunter-never-spec;
no 34-valued content — S3.7 C1-RETRACT (no-34-either-side)
unaffected. Q84 batches ride probe lane, never pre-staged.
D3. ENC-R9-FULL-216L RE-READ-SAME first-hand (STATUS COMPLETE
UNCHANGED: FIX-I T1 LANDED PM-(w,idx) 37/37; battery 47740
cells 3963 ENC_DIFF -36 e00 178->142; FIXED-36 exact-offline-
predicted 35-tie+K1 / REGRESSED-0 / 75 same-key oracle-stable;
T2 NEGATIVE; A4b-residue; K1-resolved; SUB-WONTFIX; §6-FINAL
§7-orders §8-artifacts; agent-result-pending-race-never-fault,
graded-as-of-read) + V178 §1 RE-READ-SAME carried correct-at-
V178 (never-re-fold) — FULL-record; R9-FULL REMAINS latest;
R10-scope rides enc lane (never-pre-staged). Execution-never-
DEF-2-leg; 0 flips. No clause touched.
D4. R266-FULL-1ST-281L FOLDED via V178 §3 (STAGE-1..83 A182..
A262, split-0+83, A262-1st-NEW; R265-FULL SUPERSEDED-as-
latest via V178 adopt; R265-first-hand still owed, never-
fault) + R267-ABSENT racing (V178 §3; body owed next, never-
fault-never-pre-grade) — FOLD-record; R266-first-hand + R267-
body-or-partial owed next. Triage-substance never graded
here. No spec impact.
D5. X269-filed brief-asserted NEW (outside READ-ALLOW, first-
hand confirm still owed) + X268-filed CARRIED via R28 D5
(first-hand still owed) + X267-carry + X265/X266-carry (same-
substance; X-folds owed next, never-pre-graded). Nothing
asserted or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R28 D6. Cite: file ends L5310 = R28 D6 L5310 (+0);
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

## §3 R29 verify ledger

v12 text UNCHANGED since R28 (anchor-windows converge: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R28 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify
PART-SATISFIED by anchor read) + carried: D7-scope question +
D7-amend draft both ride next merge round; Q84 batches ride
probe lane only; R9 battery rides enc lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q83-FULL 1165L COMPLETE FOLDED via
V178 §2 (1+52 clean sweep, HUNT27-CLOSED; Q82 SUPERSEDED-
as-latest); Q84-PARTIAL-1ST 276L recorded racing (FULL-or-
2nd owed next) (D2; satisfies R28 CD1 Q83-FULL-owed).
CD2. Verdict posture: V178 HOLD 11/21 0-flips FOLDED (§§1-4 +
judgment + pooled; R9-RE-READ + Q83-FULL + R266-FULL + R267-
absent folds; V177 covered via basis-adopt); V179-ABSENT-
ENOENT, FULL-1st owed next (D1; satisfies R28 CD2 V177-owed
via-adopt, carries +1 V179-owed).
CD3. ENC ledger: R9-FULL 216L COMPLETE RE-READ-SAME latest-FULL
(FIXED-36 exact-predicted / REGRESSED-0 / 75 same-key oracle-
stable; FIX-I in tree; T2-negative; A4b-residue; K1-resolved;
§6/§7 orders; pending-agent-race never-faulted); V178 RE-READ-
SAME carried correct-at-V178 (D3; R9 REMAINS latest).
CD4. Triage-latest-complete: R266-FULL 281L FOLDED via V178 §3
as latest (R265 SUPERSEDED; first-hand still owed); R267-race
(body owed) + X265/X266-carry + X267-carry + X268-carry +
X269-filed brief-asserted NEW (first-hand owed) (D4/D5;
carries R28 CD4 +1 X269, +1 R266-via-adopt).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows; R9-
FULL substance rides merge round) + FIX-G amend draft (D7).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R29-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
