# SPEC-VERIFY-R28 — v12 carry + drift-reconcile (V176-FOLDED/V177-owed/Q83-PARTIAL-1ST+Q82-FULL-fold/ENC-R9-FULL-NEW/R265-FULL-carry/R266-race/X267+X268/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 7/7 HIT
(+V177 race-MISS): SPECFINAL-v12.md anchor-windows (L1-29 +
S3.7 L295-334 + S5.6 L660-677 + S5.7.e L766-783 + App-E
L1196-1205 + tail L1344-1363 EOF) + SPEC-VERIFY-R27.md full
(128L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT prefer-V177 check → V177-ABSENT-ENOENT, fallback
V176-FULL-1ST-241L (HOLD 11/21 0-flips, R9-INTERIM-2-NEW +
Q82-FULL + R265-PARTIAL folds) + U34-Q83-LOG.md PARTIAL-1ST
376L first-hand (ends B-RHUNT10-P mid-batch, verdict-letter
absent, run open racing) + ENC-BATT-R9.md FULL-216L first-
hand (STATUS COMPLETE, FIXED-36/REGRESSED-0/75-same-key) +
MAILBOX.md tail L5270-5310 (ends R167). Writes 1/1: this
file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R27 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R27 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D7) carried undisturbed.
VERDICT-R176 fold (§§1-4 + judgment + pooled) ADOPTED whole
here (D1); verdict-never-spec. DEF2-CERT-R9 leg table (§§1-5)
STANDS; cert file itself STAYS R9 until a merge round —
deltas recorded in §4 only, never applied here.

## §2 Drift reconcile since R27 (each delta ADOPTED-or-OWED)

D1. V176-FULL-1ST-241L FOLDED wholesale (HOLD 11/21 0-flips
~98%: §§1-4 + judgment + pooled — ENC-R9-INTERIM-2-NEW-161L
§1 + Q82-FULL-1ST-1152L §2 + R265-PARTIAL-1ST-217L §3 +
mailbox-0-row §4; correct-at-V176; SATISFIES R27 D1 V176-
owed) + V177-ABSENT-ENOENT (prefer-V177 check → absent;
FULL-1st owed next, never-fault-the-race) — FOLD-record,
ZERO spec impact. Verdict-never-spec; no clause touched.
D2. Q83-PARTIAL-1ST-376L first-hand (ends B-RHUNT10-P mid-
batch; verdict-letter absent; run open racing; never-fault-
never-pre-grade) + Q82-FULL-1ST-1152L FOLDED via V176 §2
(verdict-letter LANDED 1+52, 0 OPEN 0 NULL clean sweep,
HUNT26-CLOSED; SATISFIES R27 D2 Q82-FULL-owed; Q81-FULL
SUPERSEDED-as-latest via V176 adopt) — RECORD; Q83-FULL-
or-2nd owed next, never-pre-graded. Hunter-never-spec; no
34-valued content — S3.7 C1-RETRACT (no-34-either-side)
unaffected. Q83 batches ride probe lane, never pre-staged.
D3. ENC-R9-FULL-1ST-216L first-hand NEW (STATUS COMPLETE:
FIX-I T1 LANDED PM-(w,idx) 37/37; battery 47740 cells 3963
ENC_DIFF -36 e00 178->142; FIXED-36 exact-offline-predicted
35-tie+K1 / REGRESSED-0 / 75 same-key 73-e00+2-e01 oracle-
stable; T2 NEGATIVE; A4b-residue; K1-resolved; SUB-WONTFIX;
§6-FINAL §7-orders §8-artifacts; SATISFIES R27 D3 R9-FULL-
owed + V176 §1 R9-FULL-owed; R8-FULL SUPERSEDED-as-latest)
+ V176 §1 INTERIM-2-NEW-161L carried correct-at-V176 (never-
re-fold) — FULL-record; R10-scope rides enc lane (never-pre-
staged). Execution-never-DEF-2-leg; 0 flips. FIX-I exec-
lane-only — S3.7 ban untouched. No clause touched.
D4. R265-FULL-263L CARRIED-as-latest via R27 D4 brief-adopt
(first-hand confirm still owed; SUPERSEDES R264-FULL; V176
§3 PARTIAL-1ST-217L carried correct-at-V176, PARTIAL-predates-
FULL-file, no fork) + R266-race brief-asserted (retry racing
per brief, outside READ-ALLOW, never-fault-never-pre-grade)
— CARRY-record; R265-first-hand + R266-body-or-partial owed
next. Triage-substance never graded here. No spec impact.
D5. X268-filed brief-asserted NEW (outside READ-ALLOW, first-
hand confirm still owed) + X267-filed CARRIED via R27 D5
(first-hand still owed) + X265/X266-carry (same-substance;
X-folds owed next, never-pre-graded). Nothing asserted or
graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R27 D6. Cite: file ends L5310 = R27 D6 L5310 (+0);
R167 closes A181/P119/R132 + A182-scope-owed,
triage-verify splits 3+0, no spec-query answers, no
34-content. ZERO spec impact.
D7. Carried OWED (substance unchanged, R9-FULL now first-hand):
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

## §3 R28 verify ledger

v12 text UNCHANGED since R27 (anchor-windows converge: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R27 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify
PART-SATISFIED by anchor read) + carried: D7-scope question +
D7-amend draft both ride next merge round; Q83 batches ride
probe lane only; R9 battery rides enc lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q82-FULL 1152L COMPLETE FOLDED via
V176 §2 (1+52 clean sweep, HUNT26-CLOSED; Q81 SUPERSEDED-
as-latest); Q83-PARTIAL-1ST 376L recorded racing (FULL-or-
2nd owed next) (D2; satisfies R27 CD1 Q82-FULL-owed).
CD2. Verdict posture: V176 HOLD 11/21 0-flips FOLDED (§§1-4 +
judgment + pooled; INTERIM-2-NEW + Q82-FULL + R265-PARTIAL
folds); V177-ABSENT-ENOENT, FULL-1st owed next (D1; satisfies
R27 CD2 V176-owed, carries +1 V177-owed).
CD3. ENC ledger: R9-FULL 216L COMPLETE NEW latest-FULL (FIXED-
36 exact-predicted / REGRESSED-0 / 75 same-key oracle-stable;
FIX-I in tree; T2-negative; A4b-residue; K1-resolved; §6/§7
orders); R8-FULL SUPERSEDED-as-latest; V176 INTERIM-2-NEW
carried correct-at-V176 (D3; satisfies R27 CD3 R9-FULL-owed).
CD4. Triage-latest-complete: R265-FULL 263L brief-asserted
CARRIED as latest (R264 SUPERSEDED; first-hand still owed;
V176 PARTIAL-1ST correct-at-V176 no-fork); R266-race brief-
asserted (body owed) + X265/X266-carry + X267-carry + X268-
filed brief-asserted NEW (first-hand owed) (D4/D5; carries
R27 CD4 +1 X268).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows; R9-
FULL substance rides merge round) + FIX-G amend draft (D7).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R28-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
