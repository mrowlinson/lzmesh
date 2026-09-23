# SPEC-VERIFY-R17 — v12 carry + drift-reconcile (V166-carry/Q80-PARTIAL/ENC-R8-STANDS/R260-asserted/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs read 7/7:
SPECFINAL-v12.md FULL (L1-1363, 1 window) + SPEC-VERIFY-R16.md
full (111L) + DEF2-CERT-R9.md full (96L) + VERDICT-R166.md full
(225L; V167 ABSENT via failed read) + U34-Q80-LOG.md
PARTIAL-1ST (312L-as-of-read, hunter FLUSHING, Q79-FULL-carry)
+ ENC-BATT-R8.md INTERIM (97L UNCHANGED, STATUS-INTERIM §§1-5)
+ MAILBOX.md tail L5270-5310 (ends R167). Writes 1/1: this file.
No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R16 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R16 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D7) carried undisturbed.
DEF2-CERT-R9 leg table (§§1-5) STANDS; cert file itself STAYS R9
until a merge round — deltas recorded in §4 only, never applied
here.

## §2 Drift reconcile since R16 (each delta ADOPTED-or-OWED)

D1. V166-carry HOLD 11/21 0-flips (V167 ABSENT via failed read;
R16 saw V166 same, +0 rounds) — ADOPTED-record, ZERO spec
impact. Cite: V166 §5 (11/21 UNCHANGED, publish NO-GO stands,
DEF-2-leg flips 0, band-SELECT-CONFIRMED carries) + basis
(R165 adopted whole, R164 chain carried). Verdict-never-spec;
no clause touched.
D2. Q80-PARTIAL-1ST 312L-as-of-read (hunter FLUSHING, B0..B6
landed, 0-ENCFAIL, no verdict letter; Q79-FULL 935L REMAINS
latest-FULL) — PARTIAL-record; Q80-FULL-or-partial-2nd owed
next; never-fault-the-race. Cite: log direct PARTIAL (L1-312;
B0 FORGE-CHECK byte-exact + RATIO-CAL exact + B1 HUNT24-VOTE
24th-START 8922=8887+35 gap-35-x6 M66-REVERT + B1b TOE-REVOTE
+ B2/B3 RUN8922-A/B RUNLEN-30TH-1st + B5/B5b FRESHSEED-vote +
RESET-FRESH + B4 DEADPOOL + B6 MAJDC+DEV2ND EXACT-2nd;
DCID77-80/DCDC22-26/dcM3-51-52/DCONLY24 cands; flush-open).
Probe-lane oracle-behavior laws, not S1-S7 implementer clauses
— hunter-never-spec, same ruling as R16 D2. Batch substance
never graded here. No 34-valued Huffman content: pitch "34x8"
carried distance-pitch only — S3.7 C1-RETRACT (no-34-either-
side) unaffected. Q80 remainder rides probe lane, never
pre-staged.
D3. ENC-R8-INTERIM-4TH-STANDS (97L UNCHANGED, §§1-5 flushed
pre-battery; §6/§7/§8 TBD) — INTERIM-record; R7-FULL REMAINS
latest-FULL; R8-FULL owed next; never-fault-the-race. Cite:
R8 §1 (A4e tie-key NEGATIVE: 128 PM-key variants x 6
data-ties, best 2/6 + 894 rows broken; residual split
ident-141/sym-ident-128/tie-6/cost-diff-4) + §2 (A4e
REJECTED, A4b check owed, A4c open, ZERO source edits) + §4
ledger (R4-A4 A4e-negative/A4b-owed/A4c-d-open; R5-A5 CLOSED;
R3-A1 + R4-A3-L1 + R2-L3-L9 unchanged). Converges V166 §1
(STANDS-4TH re-read-97L-no-fork). Execution-never-DEF-2-leg;
0 flips. No clause touched.
D4. R260-state: PARTIAL-1ST-carried + NEARFULL-asserted —
first-hand leg-context via V166 §3 carried undisturbed
(PARTIAL-1ST 81L: ADOPT + STAGE-1..24 A182..A203 +
@@APPEND@@-open-flushing; V167 absent so +0 first-hand);
brief-asserted retry3-flushing ~221L near-FULL NOTED-as-
asserted (outside READ-ALLOW, no first-hand read here);
R259-FULL IS latest-complete; R260-FULL-or-partial-2nd
first-hand confirm owed next. Triage-substance never graded
here, never-fault-the-race. No spec impact.
D5. X261/X262-filed — brief-asserted FILED, NOTED-as-asserted
(outside READ-ALLOW, no first-hand read here; R16 X260/X261
superseded-as-asserted); first-hand confirm owed next;
never-pre-grade. Nothing asserted or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R16 D6 and V166 §4. Cite: file ends L5310 = R16 D6 L5310
(+0); R166/R167 triage-verify splits 3+0, no spec-query
answers, no 34-content. ZERO spec impact.
D7. Carried OWED (unchanged): FIX-F v3 A4 limit rule
(spec-candidate incl scope question; residues NARROWED per
ENC-R8 §4 interim-unchanged: A4e simple-key NEGATIVE, A4b
check owed, A4c/d open) + FIX-G phantom-zero degenerate meta
(cleanest single amend candidate; R5-A5 CLOSED per ENC-R8 §4).
Both ride next SPEC-APPLY/merge round; nothing new forces an
amend this round.

## §3 R17 verify ledger

v12 text UNCHANGED since R16 (full-body read converges: 1363L,
header L1-29 dual-merge identity, S3.7 L300-324 superset,
S5.6 pool L660-708, S5.7 battery+scratch L745-783, App-E R-032
L1200, §G-1..G-4 + C-NEW1/C-NEW2 tail L1359-1363 — all intact).
No clause contradicted by any drift item (D1-D6 record-only;
D7 candidates additive-only, decoder clauses unaffected). v12
REMAINS canonical. Gaps carried from R16 §3 (Q28 §8 .need
gates; V8-internal tension; App-E sequence gaps; R63-pin-95
re-grade; formal-grade + full-body-verify PART-SATISFIED by
full read) + carried: D7-scope question + D7-amend draft both
ride next merge round; Q80 batches ride probe lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q79-FULL 935L carried (Q80 PARTIAL-1ST
312L flushing, FULL-or-2nd owed; supersede awaits Q80-FULL)
(D2).
CD2. Verdict posture: V166 HOLD 11/21 0-flips carried (V167
absent; +0 rounds) (D1).
CD3. ENC ledger: R7 latest-FULL carried; R8 INTERIM-4TH-
STANDS (A4e NEGATIVE, A4b owed, 0 source edits); R5-A5
CLOSED carries (D3; converges R16 CD3).
CD4. Triage-latest-complete: R259 carried (R260 PARTIAL-1ST
81L first-hand-carried via V166 + ~221L near-FULL brief-
asserted, first-hand owed; X261/X262-filed brief-asserted,
first-hand owed) (D4/D5).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (A4e-negative narrows;
A4b owed) + FIX-G amend draft (D7).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R17-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
