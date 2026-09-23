# SPEC-VERIFY-R27 — v12 carry + drift-reconcile (V175-CARRIED/V176-owed/Q83-ABSENT+Q82-carry/ENC-R9-RE-READ-SAME-3RD-161L+R8-carry/R265-FULL-via-brief/R266-race/X267/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 6/7 HIT
(+1 race-MISS): SPECFINAL-v12.md anchor-windows (L1-29 +
S3.7 L295-334 + S5.6 L660-677 + S5.7.e L766-783 + App-E
L1196-1205 + tail L1344-1363 EOF) + SPEC-VERIFY-R26.md full
(136L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT prefer-V176 check → V176-ABSENT-ENOENT, fallback
V175-CARRIED (HOLD 11/21 0-flips, folded R26 D1) +
U34-Q83-LOG.md ABSENT-ENOENT (hunter-fresh race; Q82-record
carried via R26 D2) + ENC-BATT-R9.md RE-READ-SAME-3RD
(161L-as-of-read, STATUS INTERIM-2 SAME-substance, battery-
running race; R8-FULL-161L REMAINS latest-FULL via R26 D3)
+ MAILBOX.md tail L5270-5310 (ends R167). Writes 1/1: this
file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R26 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R26 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D7) carried undisturbed.
VERDICT-R175 fold (§§1-4 + judgment + pooled) ADOPTED whole
via R26 D1; verdict-never-spec. DEF2-CERT-R9 leg table (§§1-5)
STANDS; cert file itself STAYS R9 until a merge round —
deltas recorded in §4 only, never applied here.

## §2 Drift reconcile since R26 (each delta ADOPTED-or-OWED)

D1. V176-ABSENT-ENOENT (prefer-V176 check → absent, fallback
V175-CARRIED undisturbed via R26 D1 wholesale: HOLD 11/21
0-flips ~98%; no re-fold, already FOLDED R26) — V176-FULL-1st
still owed next, never-fault-the-race. CARRY-record, ZERO
spec impact. Verdict-never-spec; no clause touched.
D2. Q83-ABSENT-ENOENT (hunter-fresh race, never-fault-never-
pre-grade; first-hand body owed) + Q82-PARTIAL-3RD-573L
CARRIED via R26 D2 (L1-518 + L519-573 NEW batches;
verdict-letter absent, run open as-of-R26) + Q81-FULL-1009L
REMAINS latest-complete (V175 §2 via R26 D2: verdict-letter
LANDED 1+46, 0 OPEN 0 NULL clean sweep, HUNT25-CLOSED) —
ABSENT-record; Q83-body-or-1st-partial + Q82-FULL-or-4th
owed next, never-pre-graded. Hunter-never-spec; no 34-valued
content — S3.7 C1-RETRACT (no-34-either-side) unaffected.
Q83/Q82 ride probe lane, never pre-staged.
D3. ENC-R9-INTERIM-RE-READ-SAME-3RD 161L first-hand (STATUS-
INTERIM-2 direct SAME-substance-as-R26-D3: FIX-I T1 37/37
+ T2 NEGATIVE + A4b-residue + K1-resolved + §3-verified +
§4-ledger + §5-notes + §6/§7-TBD + §8-artifacts; battery-
running race, never-fault-never-pre-grade; no advance) +
R8-FULL-161L REMAINS latest-FULL (V175 §1 via R26 D3:
R8b-3999-FIXED-37 / REGRESSED-0 / FIX-H-in-tree) —
RE-READ-SAME-record; R9-FULL-or-interim-4th owed next
(racing, never-pre-graded, never-fault-the-race).
Execution-never-DEF-2-leg; 0 flips. FIX-I exec-lane-only —
S3.7 ban untouched. No clause touched.
D4. R265-FULL-263L brief-asserted ADOPTED-as-supersede-record
(outside READ-ALLOW, first-hand confirm still owed; R265
263L FILED supersedes R264-FULL as latest-complete via
adopt, never re-graded here; SATISFIES R26 D4 R265-owed
via brief-adopt) + R266-race (unspawned-or-racing, never-
fault-never-pre-grade) — ADOPT-record; R265-first-hand +
R266-body-or-partial owed next. Triage-substance never
graded here. No spec impact.
D5. X267-filed brief-asserted (R133-87th; outside READ-ALLOW,
first-hand confirm still owed) + X265-carry + X266-carry
(same-substance as R26 D5 brief-asserted; X-folds owed
next, never-pre-graded). Nothing asserted or graded
spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R26 D6. Cite: file ends L5310 = R26 D6 L5310 (+0);
R167 closes A181/P119/R132 + A182-scope-owed,
triage-verify splits 3+0, no spec-query answers, no
34-content. ZERO spec impact.
D7. Carried OWED (unchanged): FIX-F v3 A4 limit rule
(spec-candidate incl scope question; T1 RULE-FOUND+LANDED
per R9-interim: FIX-I PM-(w,idx) tie-break 37/37 +
preservation-fuzz zero-non-tie; T2 NEGATIVE no-fit-forced;
A4b 3-cell residue accepted, R10 needs agree-cell inputs;
K1 resolved-by-T1 no-gate-edit; s08/s22 ±1B same-tables
residue R9-R1 frame-parse-owed) + FIX-G phantom-zero
degenerate meta (cleanest single amend candidate; R5-A5
CLOSED). FIX-H enc-lane-only (emit pads), no spec text
implicated. All ride next SPEC-APPLY/merge round; nothing
new forces an amend this round (re-read-same never
pre-graded).

## §3 R27 verify ledger

v12 text UNCHANGED since R26 (anchor-windows converge: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R26 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify
PART-SATISFIED by anchor read) + carried: D7-scope question +
D7-amend draft both ride next merge round; Q83/Q82 batches
ride probe lane only; R9 battery rides enc lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q81-FULL 1009L COMPLETE CARRIED (V175
§2 via R26 stands; Q82-PARTIAL-3RD 573L carried racing via
R26 D2; Q83-ABSENT-ENOENT, body-or-partial owed next) (D2).
CD2. Verdict posture: V175 HOLD 11/21 0-flips CARRIED (folded
R26 D1; V176-ABSENT-ENOENT, FULL-1st still owed next) (D1;
carries R26 CD2 V176-owed).
CD3. ENC ledger: R8-FULL 161L COMPLETE REMAINS latest-FULL
(R8b 3999: FIXED-37 all-e00 / REGRESSED-0 / 9 same-key
pad-only; FIX-H in tree; 0 source-spec edits); R9-INTERIM-
RE-READ-SAME-3RD 161L recorded (FIX-I 37/37, T2-negative,
A4b-residue, K1-resolved; §6/§7 TBD, battery running, no
advance); R5-A5 CLOSED carries; R9-FULL-or-4th owed racing
(D3; advances R26 CD3 interim-2nd to re-read-same-3rd).
CD4. Triage-latest-complete: R265-FULL 263L brief-asserted
ADOPTED as latest (R264 SUPERSEDED via brief-adopt;
first-hand owed); R266-race (body owed) + X265/X266-carry
+ X267-filed brief-asserted (R133-87th), first-hand owed
(D4/D5; satisfies R26 CD4 R265-owed via brief-adopt).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows;
FIX-I/K1/T2/A4b interim substance rides merge round) +
FIX-G amend draft (D7).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R27-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
