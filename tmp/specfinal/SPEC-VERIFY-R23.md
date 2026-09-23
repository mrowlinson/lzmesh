# SPEC-VERIFY-R23 — v12 carry + drift-reconcile (V172-ADOPT/Q81-FULL-carry+Q82-absent/ENC-R9-INTERIM-104L+R8-carry/R263-PARTIAL-218L+R262-carry+X264/X265/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 6/7 HIT
(+1 race-MISS): SPECFINAL-v12.md anchor-windows (L1-29 +
S3.7 L295-334 + S5.6 L660-677 + S5.7.e L766-783 + App-E
L1196-1205 + tail L1344-1363 EOF) + SPEC-VERIFY-R22.md full
(142L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT-R172.md direct FULL (L1-230; V171-ADOPT chain, HOLD
11/21 0-flips; V172 LANDED per-brief-prefer, V171 fallback
unneeded) + U34-Q82-LOG.md ABSENT-ENOENT (hunter-fresh race;
Q81-FULL-record carried via R22 D2) + ENC-BATT-R9.md
INTERIM (104L-as-of-read, STATUS INTERIM pre-battery;
R8-FULL-161L REMAINS latest-FULL via R22 D3) + MAILBOX.md
tail L5270-5310 (ends R167). Writes 1/1: this file. No
commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R22 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R22 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D7) carried undisturbed.
DEF2-CERT-R9 leg table (§§1-5) STANDS; cert file itself STAYS R9
until a merge round — deltas recorded in §4 only, never applied
here.

## §2 Drift reconcile since R22 (each delta ADOPTED-or-OWED)

D1. V172-ADOPT HOLD 11/21 0-flips ~98% (+1 round vs R22 D1;
V172 direct-read FULL L1-230 V171-ADOPT §§1-6; V173 owed
next, never-fault-the-race) — ADOPTED-record, ZERO spec
impact. Cite: V172 title + §§1-4 (ENC-R9-INTERIM-1ST +
Q81-FULL-1ST-1009L + R263-PARTIAL-1ST-~218L + mailbox-0-row;
0 DEF-2-flips) + basis (R172 chain carried). V172 folds
Q81-FULL + R263-PARTIAL first-hand — converges R22 D2/D5
oweds at verdict lane; spec-side fold in D2/D4 here, no
fork. Verdict-never-spec; no clause touched.
D2. Q82-ABSENT-ENOENT (hunter-fresh race, never-fault-the-race)
+ Q81-FULL-1009L-carry (R22 D2 record STANDS: verdict-letter
LANDED 1+46, 0 OPEN 0 NULL clean sweep, HUNT25-CLOSED;
latest-complete hunter) — CARRY-record; Q82-FULL-or-partial-
1st owed next, never-pre-graded. Cite: R22 D2 carried (Q81
direct-read THERE) + V172 §2 converge (Q81-FULL-1ST 1009L,
Q80 SUPERSEDED, 0 flips). Hunter-never-spec. No 34-valued
Huffman content: "34x8" count-values only — S3.7 C1-RETRACT
(no-34-either-side) unaffected. Q82 rides probe lane, never
pre-staged.
D3. ENC-R9-INTERIM 104L UNCHANGED (STATUS-INTERIM pre-battery
direct, byte-shape same as R22 D3: §1 headline + §2
CAND-T1/T2/A4b + §4 ledger + §5 plans + §6/§7 TBD + §8
artifacts; datasets r9ties/r9treemiss on disk) + R8-FULL-
161L REMAINS latest-FULL (R22 D3 carried undisturbed:
R8b-3999-FIXED-37 / REGRESSED-0 / FIX-H-in-tree) —
INTERIM-record; R9-FULL-or-interim-2nd owed next (racing,
never-pre-graded, never-fault-the-race). Cite: R9 direct
+ V172 §1 converge (R9-INTERIM-1ST + R8-REMAINS-latest, 0
flips). Execution-never-DEF-2-leg; 0 flips. CAND-T1 plain-
Huffman+clamp stays oracle hypothesis under test — exec-lane
test target only, S3.7 implementer ban untouched. No clause
touched.
D4. R263-PARTIAL-1ST-~218L first-hand-fold-via-V172 (V172 §3
direct: ADOPT-R262-wholesale + STAGE-1..70 0+70 landed +
A259-1st-NEW-scope-CONFIRMED-L1 + A259-body-34L + intake-
verify-0-new-EOF-L5310; triage-OPEN-flushing race, never-
fault-never-pre-grade) + R262-FULL-253L REMAINS latest-
complete (R22 D4 carried undisturbed) — PARTIAL-record;
R263-FULL owed next, never-pre-graded. Satisfies R22 D5
R263-owed in-part (partial-1st, not FULL). Triage-substance
never graded here. No spec impact.
D5. X264/X265-filed brief-asserted (outside READ-ALLOW, first-
hand confirm still owed; advances R22 D5 X263/X264; R263-
FULL-or-partial-2nd + X-folds owed next, never-pre-graded).
Nothing asserted or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R22 D6, V172 §4. Cite: file ends L5310 = R22 D6 L5310
(+0); R167 closes A181/P119/R132 + A182-scope-owed,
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

## §3 R23 verify ledger

v12 text UNCHANGED since R22 (anchor-windows converge: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R22 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify
PART-SATISFIED by anchor read) + carried: D7-scope question +
D7-amend draft both ride next merge round; Q82 batches ride
probe lane only; R9 battery rides enc lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q81-FULL 1009L COMPLETE CARRIED (R22
CD1 stands; Q82-FULL-or-1st owed next, hunter-fresh race)
(D2; V172 §2 converges).
CD2. Verdict posture: V172 HOLD 11/21 0-flips ADOPTED (+1
round; V173 owed next) (D1).
CD3. ENC ledger: R8-FULL 161L COMPLETE REMAINS latest-FULL
(R8b 3999: FIXED-37 all-e00 / REGRESSED-0 / 9 same-key
pad-only; FIX-H in tree; 0 source-spec edits); R9-INTERIM
104L pre-battery UNCHANGED-record (T1/T2/A4b planned, §6/§7
TBD); R5-A5 CLOSED carries; R9-FULL-or-2nd owed racing (D3;
V172 §1 converges; advances R22 CD3).
CD4. Triage-latest-complete: R262-FULL 253L REMAINS (R22 CD4
carried); R263-PARTIAL-1ST ~218L via-V172 recorded (STAGE-
1..70 + A259-1st-L1; FULL owed racing) + X264/X265-filed
brief-asserted, first-hand owed (D4/D5; advances R22 D5
R263-absent).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-under-test narrows;
A4c-18/ties-37 R9 samples) + FIX-G amend draft (D7).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R23-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
