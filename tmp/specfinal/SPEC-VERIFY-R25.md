# SPEC-VERIFY-R25 — v12 carry + drift-reconcile (V173-FULL-1st/V174-owed/Q82-PARTIAL-472L-2ND+Q81-carry/ENC-R9-INTERIM-104L+R8-carry/R263-FULL-via-V173/R264-owed/X265+X266/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 6/7 HIT
(+1 race-MISS): SPECFINAL-v12.md anchor-windows (L1-29 +
S3.7 L295-334 + S5.6 L660-677 + S5.7.e L766-783 + App-E
L1196-1205 + tail L1344-1363 EOF) + SPEC-VERIFY-R24.md full
(126L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT-R173 FULL-fold (V174-ABSENT-ENOENT per prefer-V174
check, fallback V173; HOLD 11/21 0-flips) + U34-Q82-LOG.md
PARTIAL-2ND (472L-as-of-read, hunter-running race; Q81-FULL-
1009L REMAINS latest-complete via V173 §2) + ENC-BATT-R9.md
INTERIM-UNCHANGED (104L-as-of-read, STATUS INTERIM pre-
battery; R8-FULL-161L REMAINS latest-FULL via V173 §1) +
MAILBOX.md tail L5270-5310 (ends R167). Writes 1/1: this
file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R24 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R24 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D7) carried undisturbed.
VERDICT-R173 fold (§§1-4 + judgment + pooled) ADOPTED whole;
verdict-never-spec. DEF2-CERT-R9 leg table (§§1-5) STANDS;
cert file itself STAYS R9 until a merge round — deltas recorded
in §4 only, never applied here.

## §2 Drift reconcile since R24 (each delta ADOPTED-or-OWED)

D1. V173-FULL-1st FOLDED (prefer-V174 check →
V174-ABSENT-ENOENT, fallback V173; HOLD 11/21 0-flips ~98%;
ENC-R9-RE-READ-SAME §1 + Q82-PARTIAL-1ST §2 + R263-FULL-1ST
§3 + mailbox-0-row §4) — SATISFIES R24 D1 V173-owed;
V174-FULL-1st owed next, never-fault-the-race. FOLD-record,
ZERO spec impact. Verdict-never-spec; no clause touched.
D2. Q82-PARTIAL-2ND-472L first-hand (hunter-running race,
never-fault-never-pre-grade: B0..B3 carried + B4/B5/B5b/B6a/
B6b/DEV2ND/RHUNT9-A..F/ANTITRI/P2GEN10/RMAT/RVAL/KILLAGE/
KVAL18/KMAT14/KCONF/KRETOUCH/RES5/GATEVAL/RES4MULTI/XCHK
landed; verdict-letter absent, run open) + Q81-FULL-1009L
REMAINS latest-complete (V173 §2 carried undisturbed:
verdict-letter LANDED 1+46, 0 OPEN 0 NULL clean sweep,
HUNT25-CLOSED) — PARTIAL-record; Q82-FULL-or-3rd owed next,
never-pre-graded. Satisfies R24 D2 Q82-owed in-part
(partial-2nd, not FULL). GATEVAL Q81-triple-row note is
batch-note-only adoption-undisturbed (never graded).
Hunter-never-spec. No 34-valued Huffman content: "34x8"
count-values only — S3.7 C1-RETRACT (no-34-either-side)
unaffected. Q82 rides probe lane, never pre-staged.
D3. ENC-R9-INTERIM 104L UNCHANGED (STATUS-INTERIM pre-battery
direct, byte-shape same as R24 D3 / V173 §1: §1 headline +
§2 CAND-T1/T2/A4b + §4 ledger + §5 plans + §6/§7 TBD + §8
artifacts; datasets r9ties/r9treemiss on disk) + R8-FULL-
161L REMAINS latest-FULL (V173 §1 carried undisturbed:
R8b-3999-FIXED-37 / REGRESSED-0 / FIX-H-in-tree) —
INTERIM-record; R9-FULL-or-interim-2nd owed next (racing,
never-pre-graded, never-fault-the-race). Execution-never-
DEF-2-leg; 0 flips. CAND-T1 plain-Huffman+clamp stays
oracle hypothesis under test — exec-lane test target only,
S3.7 implementer ban untouched. No clause touched.
D4. R263-FULL-257L adopted-via-V173-wholesale (V173 §3
first-hand FULL-1ST: STAGE-1..80 + split-0+80 + A259-1st-
NEW-scope; R262-SUPERSEDED-as-latest via adopt, never
re-graded here; SATISFIES R24 D4 R263-first-hand owed via
wholesale-adopt) + R264-race (V173 §3: ABSENT-ENOENT-OWED,
triage-racing-or-unspawned, never-fault-never-pre-grade) —
ADOPT-record; R264-body-or-partial owed next. Triage-
substance never graded here. No spec impact.
D5. X265-carried + X266-filed brief-asserted (outside READ-
ALLOW, first-hand confirm still owed; advances R24 D5 X265;
X-folds owed next, never-pre-graded). Nothing asserted
or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R24 D6. Cite: file ends L5310 = R24 D6 L5310 (+0);
R167 closes A181/P119/R132 + A182-scope-owed,
triage-verify splits 3+0, no spec-query answers, no
34-content. ZERO spec impact.
D7. Carried OWED (unchanged): FIX-F v3 A4 limit rule
(spec-candidate incl scope question; residues NARROWED per
ENC-R8-FULL + R9-interim orders: T1 hypothesis #1 under
test, T2 refit + A4b separator hunt planned; A4e simple-key
NEGATIVE 0/128, A4b singleton VALIDATED, A4c 18 crisp
tree-miss samples, ties-37 samples, sparse-subopt WONTFIX-
class) + FIX-G phantom-zero degenerate meta (cleanest single
amend candidate; R5-A5 CLOSED). FIX-H enc-lane-only (emit
pads), no spec text implicated. All ride next SPEC-APPLY/
merge round; nothing new forces an amend this round.

## §3 R25 verify ledger

v12 text UNCHANGED since R24 (anchor-windows converge: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R24 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify
PART-SATISFIED by anchor read) + carried: D7-scope question +
D7-amend draft both ride next merge round; Q82 batches ride
probe lane only; R9 battery rides enc lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q81-FULL 1009L COMPLETE CARRIED (V173
§2 stands; Q82-PARTIAL-2ND 472L recorded racing, FULL-or-
3rd owed next) (D2).
CD2. Verdict posture: V173 HOLD 11/21 0-flips FOLDED (+1
round; V174-ABSENT-ENOENT, FULL-1st owed next) (D1;
satisfies R24 CD2 V173-owed).
CD3. ENC ledger: R8-FULL 161L COMPLETE REMAINS latest-FULL
(R8b 3999: FIXED-37 all-e00 / REGRESSED-0 / 9 same-key
pad-only; FIX-H in tree; 0 source-spec edits); R9-INTERIM
104L pre-battery UNCHANGED-record (T1/T2/A4b planned, §6/§7
TBD); R5-A5 CLOSED carries; R9-FULL-or-2nd owed racing (D3;
R24 CD3 stands).
CD4. Triage-latest-complete: R263-FULL 257L ADOPTED via V173
§3 (R262 SUPERSEDED via adopt); R264-race (ABSENT-ENOENT
per V173, body owed) + X265-carry + X266-filed brief-
asserted, first-hand owed (D4/D5; satisfies R24 CD4 R263-
first-hand via adopt).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-under-test narrows;
A4c-18/ties-37 R9 samples) + FIX-G amend draft (D7).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R25-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
