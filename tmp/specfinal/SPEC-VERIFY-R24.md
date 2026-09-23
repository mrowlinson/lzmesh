# SPEC-VERIFY-R24 — v12 carry + drift-reconcile (V172-carry/V173-owed/Q82-PARTIAL-289L-1ST+Q81-carry/ENC-R9-INTERIM-104L+R8-carry/R263-FULL-257L-brief+R262-carry/R264-race/X265/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 6/7 HIT
(+1 race-MISS): SPECFINAL-v12.md anchor-windows (L1-29 +
S3.7 L295-334 + S5.6 L660-677 + S5.7.e L766-783 + App-E
L1196-1205 + tail L1344-1363 EOF) + SPEC-VERIFY-R23.md full
(128L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT-R172 head re-read + R23 FULL-fold carried (V173-
ABSENT-ENOENT per prefer-V173 check, fallback V172; HOLD
11/21 0-flips) + U34-Q82-LOG.md PARTIAL-1ST (289L-as-of-
read, hunter-running race; Q81-FULL-1009L REMAINS latest-
complete via R23 D2) + ENC-BATT-R9.md INTERIM-UNCHANGED
(104L-as-of-read, STATUS INTERIM pre-battery; R8-FULL-161L
REMAINS latest-FULL via R23 D3) + MAILBOX.md tail L5270-
5310 (ends R167). Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R23 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R23 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D7) carried undisturbed.
DEF2-CERT-R9 leg table (§§1-5) STANDS; cert file itself STAYS R9
until a merge round — deltas recorded in §4 only, never applied
here.

## §2 Drift reconcile since R23 (each delta ADOPTED-or-OWED)

D1. V172-carry HOLD 11/21 0-flips ~98% (+0 rounds vs R23 D1;
V173-ABSENT-ENOENT per prefer-V173 check, fallback V172 R23
FULL-fold carried undisturbed; V173-FULL-1st owed next,
never-fault-the-race) — CARRY-record, ZERO spec impact.
Verdict-never-spec; no clause touched.
D2. Q82-PARTIAL-1ST-289L first-hand (hunter-running race,
never-fault-never-pre-grade: inputs + adopted-basis +
candidates + B1 HUNT26-VOTE + B1b TOE-REVOTE + B2/B3
RUN8993-A/B batches landed; verdict-letter absent, run
open) + Q81-FULL-1009L REMAINS latest-complete (R23 D2
carried undisturbed: verdict-letter LANDED 1+46, 0 OPEN
0 NULL clean sweep, HUNT25-CLOSED) — PARTIAL-record;
Q82-FULL-or-2nd owed next, never-pre-graded. Satisfies
R23 D2 Q82-owed in-part (partial-1st, not FULL). Hunter-
never-spec. No 34-valued Huffman content: "34x8" count-
values only — S3.7 C1-RETRACT (no-34-either-side)
unaffected. Q82 rides probe lane, never pre-staged.
D3. ENC-R9-INTERIM 104L UNCHANGED (STATUS-INTERIM pre-battery
direct, byte-shape same as R23 D3: §1 headline + §2
CAND-T1/T2/A4b + §4 ledger + §5 plans + §6/§7 TBD + §8
artifacts; datasets r9ties/r9treemiss on disk) + R8-FULL-
161L REMAINS latest-FULL (R23 D3 carried undisturbed:
R8b-3999-FIXED-37 / REGRESSED-0 / FIX-H-in-tree) —
INTERIM-record; R9-FULL-or-interim-2nd owed next (racing,
never-pre-graded, never-fault-the-race). Execution-never-
DEF-2-leg; 0 flips. CAND-T1 plain-Huffman+clamp stays
oracle hypothesis under test — exec-lane test target only,
S3.7 implementer ban untouched. No clause touched.
D4. R263-FULL-257L brief-asserted-filed (outside READ-ALLOW,
first-hand confirm + fold still owed; supersede-vs-R263-
PARTIAL-~218L asserted-not-graded, never-pre-graded) +
R262-FULL-253L REMAINS latest-complete-first-hand (R23 D4
carried undisturbed) + R264-race brief-asserted (triage-
OPEN-flushing, never-fault-never-pre-grade) — BRIEF-
record; R263-FULL-first-hand-1st + R264-body-or-partial
owed next. Advances R23 D4 R263-FULL-owed in-part (filing
asserted, not yet folded). Triage-substance never graded
here. No spec impact.
D5. X265-filed brief-asserted (outside READ-ALLOW, first-
hand confirm still owed; advances R23 D5 X264/X265;
X-folds owed next, never-pre-graded). Nothing asserted
or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R23 D6. Cite: file ends L5310 = R23 D6 L5310 (+0);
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

## §3 R24 verify ledger

v12 text UNCHANGED since R23 (anchor-windows converge: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R23 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify
PART-SATISFIED by anchor read) + carried: D7-scope question +
D7-amend draft both ride next merge round; Q82 batches ride
probe lane only; R9 battery rides enc lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q81-FULL 1009L COMPLETE CARRIED (R23
CD1 stands; Q82-PARTIAL-1ST 289L recorded racing, FULL-or-
2nd owed next) (D2).
CD2. Verdict posture: V172 HOLD 11/21 0-flips CARRIED (+0
rounds; V173-ABSENT-ENOENT, FULL-1st owed next) (D1;
advances R23 CD2).
CD3. ENC ledger: R8-FULL 161L COMPLETE REMAINS latest-FULL
(R8b 3999: FIXED-37 all-e00 / REGRESSED-0 / 9 same-key
pad-only; FIX-H in tree; 0 source-spec edits); R9-INTERIM
104L pre-battery UNCHANGED-record (T1/T2/A4b planned, §6/§7
TBD); R5-A5 CLOSED carries; R9-FULL-or-2nd owed racing (D3;
R23 CD3 stands).
CD4. Triage-latest-complete-first-hand: R262-FULL 253L REMAINS
(R23 CD4 carried); R263-FULL-257L brief-asserted-filed
(supersede asserted, first-hand owed) + R264-race brief-
asserted + X265-filed brief-asserted, first-hand owed
(D4/D5; advances R23 R263-partial).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-under-test narrows;
A4c-18/ties-37 R9 samples) + FIX-G amend draft (D7).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R24-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
