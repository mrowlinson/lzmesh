# SPEC-VERIFY-R26 — v12 carry + drift-reconcile (V175-FULL-1st/V176-owed/Q82-PARTIAL-573L-3RD+Q81-carry/ENC-R9-INTERIM-2ND-161L+R8-carry/R264-FULL-via-V175/R265-owed/X266/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 6/7 HIT
(+1 race-MISS): SPECFINAL-v12.md anchor-windows (L1-29 +
S3.7 L295-334 + S5.6 L660-677 + S5.7.e L766-783 + App-E
L1196-1205 + tail L1344-1363 EOF) + SPEC-VERIFY-R25.md full
(128L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT-R175 FULL-fold (V176-ABSENT-ENOENT per prefer-V176
check, fallback V175; HOLD 11/21 0-flips) + U34-Q82-LOG.md
PARTIAL-3RD (573L-as-of-read, hunter-running race; Q81-FULL-
1009L REMAINS latest-complete via V175 §2) + ENC-BATT-R9.md
INTERIM-2ND (161L-as-of-read, STATUS INTERIM-2 T1-landed/
T2-negative/A4b-residue/K1-resolved, battery-running race;
R8-FULL-161L REMAINS latest-FULL via V175 §1) +
MAILBOX.md tail L5270-5310 (ends R167). Writes 1/1: this
file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R25 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R25 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D7) carried undisturbed.
VERDICT-R175 fold (§§1-4 + judgment + pooled) ADOPTED whole;
verdict-never-spec. DEF2-CERT-R9 leg table (§§1-5) STANDS;
cert file itself STAYS R9 until a merge round — deltas recorded
in §4 only, never applied here.

## §2 Drift reconcile since R25 (each delta ADOPTED-or-OWED)

D1. V175-FULL-1st FOLDED (prefer-V176 check →
V176-ABSENT-ENOENT, fallback V175; HOLD 11/21 0-flips ~98%;
V174-ADOPTED-inside-V175-wholesale + ENC-R9-RE-READ-SAME-3RD
§1 + Q82-PARTIAL-2ND-NEW-518L §2 + R264-FULL-1ST §3 +
mailbox-0-row §4) — SATISFIES R25 D1 V174-owed via wholesale
(+1 round V175); V176-FULL-1st owed next,
never-fault-the-race. FOLD-record, ZERO spec impact.
Verdict-never-spec; no clause touched.
D2. Q82-PARTIAL-3RD-573L first-hand (hunter-running race,
never-fault-never-pre-grade: L1-518 carried + L519-573 NEW
DEV2ND-NEW2/RUN8993-D/RHUNT9-G/H/DROPGATE10/ANTITRI-RE2/
RMAT25/RVAL24/DEV2ND-NEW3/DEV3RD-NEW2 landed; verdict-letter
absent, run open) + Q81-FULL-1009L REMAINS latest-complete
(V175 §2 carried undisturbed: verdict-letter LANDED 1+46,
0 OPEN 0 NULL clean sweep, HUNT25-CLOSED) — PARTIAL-record;
Q82-FULL-or-4th owed next, never-pre-graded. Satisfies R25
D2 Q82-owed in-part (partial-3rd, not FULL).
Hunter-never-spec; no 34-valued content ("34x8" counts) —
S3.7 C1-RETRACT (no-34-either-side) unaffected. Q82 rides
probe lane, never pre-staged.
D3. ENC-R9-INTERIM-2ND 161L first-hand (STATUS-INTERIM-2
direct: FIX-I T1-rule-found+LANDED PM-(w,idx) 37/37 + T2
NEGATIVE no-freq-separator + A4b-3-cell-residue + K1-resolved-
by-T1 + §3-verified + §4-ledger + §5-notes + §6/§7-TBD +
§8-artifacts; battery-running race, never-fault-never-pre-
grade) + R8-FULL-161L REMAINS latest-FULL (V175 §1 carried:
R8b-3999-FIXED-37 / REGRESSED-0 / FIX-H-in-tree) —
INTERIM-record; R9-FULL-or-interim-3rd owed next (racing,
never-pre-graded, never-fault-the-race). Execution-never-
DEF-2-leg; 0 flips. FIX-I exec-lane-only under battery —
S3.7 ban untouched (PM-tie-rule ungraded here, rides merge
round). No clause touched.
D4. R264-FULL-1ST adopted-via-V175-wholesale (V175 §3
first-hand FULL-1ST: STAGE-1..81 + split-0+81 + A260-1st-
NEW-scope; R263-SUPERSEDED-as-latest via adopt, never
re-graded here; SATISFIES R25 D4 R264-owed via wholesale-
adopt) + COUNT-GLOSS INFO-ONLY (V175 §3 cites 268L-as-of-
read, triage filed 260L — mid-flush count delta, recorded
via adopt, never re-charged, never a flip) + R265-race
(unspawned-or-racing, never-fault-never-pre-grade) —
ADOPT-record; R265-body-or-partial owed next. Triage-
substance never graded here. No spec impact.
D5. X265-carried + X266-filed brief-asserted (outside READ-
ALLOW, first-hand confirm still owed; same-substance as R25
D5, no advance; X-folds owed next, never-pre-graded).
Nothing asserted or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R25 D6. Cite: file ends L5310 = R25 D6 L5310 (+0);
R167 closes A181/P119/R132 + A182-scope-owed,
triage-verify splits 3+0, no spec-query answers, no
34-content. ZERO spec impact.
D7. Carried OWED (advanced): FIX-F v3 A4 limit rule
(spec-candidate incl scope question; T1 RULE-FOUND+LANDED
per R9-interim-2nd: FIX-I PM-(w,idx) tie-break 37/37 +
preservation-fuzz zero-non-tie; T2 NEGATIVE no-fit-forced;
A4b 3-cell residue accepted, R10 needs agree-cell inputs;
K1 resolved-by-T1 no-gate-edit; s08/s22 ±1B same-tables
residue R9-R1 frame-parse-owed) + FIX-G phantom-zero
degenerate meta (cleanest single amend candidate; R5-A5
CLOSED). FIX-H enc-lane-only (emit pads), no spec text
implicated. All ride next SPEC-APPLY/merge round; nothing
new forces an amend this round (interim never pre-graded).

## §3 R26 verify ledger

v12 text UNCHANGED since R25 (anchor-windows converge: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R25 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify
PART-SATISFIED by anchor read) + carried: D7-scope question +
D7-amend draft both ride next merge round; Q82 batches ride
probe lane only; R9 battery rides enc lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q81-FULL 1009L COMPLETE CARRIED (V175
§2 stands; Q82-PARTIAL-3RD 573L recorded racing, FULL-or-
4th owed next) (D2).
CD2. Verdict posture: V175 HOLD 11/21 0-flips FOLDED (+1
round incl V174-via-adopt; V176-ABSENT-ENOENT, FULL-1st owed
next) (D1; satisfies R25 CD2 V174-owed via adopt).
CD3. ENC ledger: R8-FULL 161L COMPLETE REMAINS latest-FULL
(R8b 3999: FIXED-37 all-e00 / REGRESSED-0 / 9 same-key
pad-only; FIX-H in tree; 0 source-spec edits); R9-INTERIM-2ND
161L INTERIM-2 recorded (FIX-I 37/37, T2-negative,
A4b-residue, K1-resolved; §6/§7 TBD, battery running);
R5-A5 CLOSED carries; R9-FULL-or-3rd owed racing
(D3; advances R25 CD3 interim-1st).
CD4. Triage-latest-complete: R264-FULL 1ST ADOPTED via V175
§3 (260L-filed; 268L-cited count-gloss INFO-ONLY via adopt,
never re-charged, never a flip; R263 SUPERSEDED via adopt);
R265-race (body owed) + X265-carry + X266-filed brief-
asserted, first-hand owed (D4/D5; satisfies R25 CD4 R264-
owed via adopt).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows;
FIX-I/K1/T2/A4b interim substance rides merge round) +
FIX-G amend draft (D7).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R26-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
