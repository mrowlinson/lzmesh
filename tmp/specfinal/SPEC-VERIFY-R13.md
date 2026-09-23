# SPEC-VERIFY-R13 — v12 carry + drift-reconcile (V161/Q78-FULL/ENC-R8-INTERIM/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs read 7/7:
SPECFINAL-v12.md FULL (L1-1363, 3 windows) + SPEC-VERIFY-R12.md
full (108L) + DEF2-CERT-R9.md full (96L) + VERDICT-R161.md full
(237L; V162 ABSENT at read, ENOENT) + U34-Q78-LOG.md FULL (905L,
3 windows) + ENC-BATT-R8.md INTERIM (97L, STATUS-INTERIM §§1-5)
+ MAILBOX.md tail L5270-5310 (ends R167). Writes 1/1: this file.
No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R12 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R12 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D6) carried undisturbed.
DEF2-CERT-R9 leg table (§§1-5) STANDS; cert file itself STAYS R9
until a merge round — deltas recorded in §4 only, never applied
here.

## §2 Drift reconcile since R12 (each delta ADOPTED-or-OWED)

D1. V161 HOLD 11/21 0-flips (V162 ABSENT at read) —
ADOPTED-record, ZERO spec impact. Cite: V161 §5 (publish NO-GO
stands, DEF-2-leg flips 0, band-SELECT-CONFIRMED carries) + §1
(R7-FULL-fold R6-superseded) + §2 (Q77-FULL-fold Q76-superseded).
Verdict-never-spec; no clause touched.
D2. ENC-R8-INTERIM-1ST in flight (97L, §§1-5 flushed pre-battery;
§6/§7/§8 TBD) — INTERIM-record; R7-FULL REMAINS latest-FULL;
R8-FULL owed next; never-fault-the-race. Cite: R8 §1 (A4e tie-key
NEGATIVE: 128 PM-key variants x 6 data-ties, best 2/6 + 894 rows
broken; residual split ident-141/sym-ident-128/tie-6/cost-diff-4)
+ §2 (A4e REJECTED, A4b check owed, A4c open, ZERO source edits)
+ §4 ledger (R4-A4 A4e-negative/A4b-owed/A4c-d-open; R5-A5 CLOSED;
R3-A1 + R4-A3-L1 + R2-L3-L9 unchanged). Execution-never-DEF-2-leg;
0 flips. No clause touched.
D3. Q78-FULL 1+47 LANDED direct — SUPERSEDES R12 D3 Q77-latest
(V161 §2 Q78-owed-now-satisfied); ADOPTED-record hunter-latest
Q77 -> Q78. Cite: Q78 verdict letter L872-905 (1 ADOPTED + 47
CONFIRM, 0 OPEN/NULL clean sweep) + findings L537-714.
Headline law-moves (HUNT22 CLOSED 8852=8817+35 gap-35 x4,
pitch 35x4; 100 STALLS x5; RUNLEN 28/28=13; off-5 28/28, 28th
reset 8857 x5; SINGLE {13} 2nd singleton; DROPGATE x3 hunter-
grade; RES4MULTI pairs+triple x3 negatives; KVAL14 value-
INDEPENDENT x2 (^FF-only BREAKS, kill-value instance-dependent);
MARGGATE 50 = triples x26 + splits x22 + singles x2, match-rule
14th+15th, RVAL13 robust-6th + RVAL14 dep-9th; P2GEN5+6 Bc-don't-
care 5th+6th off-8407; KILL 9 combos/11 pos x3, ^FF-univ 14/14,
KMAT 10th, scan 0/32 pooled 10/528, age WATCH non-monotonic;
DCDC n=20 (5 fresh, endcap-cell 1st); dcM3 n=47 (5 fresh); dcM4
n=3 (#3 HIT 7th-hunt); DC33-NEW (3,3) + DC42-NEW (4,2) NEW rungs;
DCID n=68+S (6 fresh, S-only + reset-cell 1sts); FIRE n=16
0-fresh; MID8 n=2 3rd-miss; MIXED 0/12; DROPSKEW alt 58/147
WATCH; UNIFORM 93.1%/94.4%; PLATEAU 30/30 xera; DUPES 262/262;
TRIG A-STATE) are probe-lane oracle-behavior laws, not S1-S7
implementer clauses — hunter-never-spec, same ruling as R12 D3.
CONFIRMED: none of these laws appear in spec text, and none is
owed to it. No 34-valued Huffman content: pitch-list "34x8" is
8k-start gap pitch (distance), not a weight — S3.7 C1-RETRACT
(no-34-either-side) unaffected. Q78 gaps (L808-845: HUNT23 full,
RATIO 18th, SINGLE 3rd, RES4 mechanism, MARGGATE/KVAL15/split-
census, dc-ladder/DCDC21st/DCONLY, KILL-VALUE 2nd-all-kill,
MIXED/DROPSKEW/FIRE/MID8/DELTA7 followups) ride probe lane,
never pre-staged.
D4. R259 posture: R12 PARTIAL-1ST -> V161 PARTIAL-2ND (230L
STAGE-1..76 + @@APPEND@@-no-tail; R258 REMAINS latest-complete-
first-hand) — ADOPTED leg-context-only via V161 §3 first-hand;
brief-asserted 238L FULL NOTED-as-asserted (outside READ-ALLOW,
no first-hand read here); FULL first-hand confirm owed next.
Triage-substance never graded here, never-fault-the-race. No
spec impact either leg.
D5. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R12 D5 and V161 §4. Cite: file ends L5310 = R12 D5 L5310
(+0); R165/R166/R167 triage-verify splits 3+0, no spec-query
answers, no 34-content. ZERO spec impact.
D6. Carried OWED (unchanged): R12 D6 FIX-F v3 A4 limit rule
(spec-candidate incl scope question; residues NARROWED per
ENC-R8 §4 interim: A4e simple-key NEGATIVE, A4b check owed,
A4c/d open) + FIX-G phantom-zero degenerate meta (cleanest
single amend candidate; R5-A5 CLOSED per ENC-R8 §4). Both ride
next SPEC-APPLY/merge round; nothing new forces an amend this
round.

## §3 R13 verify ledger

v12 text UNCHANGED since R12 (full-body read converges: 1363L,
header L1-29 dual-merge identity, S3.7 L300-324 superset,
S5.6 pool L660-708, S5.7 battery+scratch L745-783, App-E R-032
L1200, §G-1..G-4 + C-NEW1/C-NEW2 tail L1359-1363 — all intact).
No clause contradicted by any drift item (D1/D2/D3/D4/D5
record-only; D6 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R12 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify now
PART-SATISFIED by this full read) + carried: D6-scope question
(A4e-negative narrows) + D6-amend draft both ride next merge
round; Q78 gaps ride probe lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest: Q77-FULL 1+42 -> Q78-FULL 1+47 (D3; V161
Q78-owed-now-satisfied by direct FULL read).
CD2. Verdict posture: V160 -> V161 HOLD 11/21 0-flips; V162
absent at read (D1).
CD3. ENC ledger: R7 latest-FULL carried; R8 INTERIM-1ST in
flight (A4e NEGATIVE, A4b owed, 0 source edits); R5-A5 CLOSED
carries (D2; converges R12 CD3).
CD4. Triage-latest-complete: R258 carried (R259 PARTIAL-2ND
first-hand via V161; brief-asserted 238L FULL owed first-hand)
(D4).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D5).
CD6. OWED still: FIX-F scope question (A4e-negative narrows;
A4b owed) + FIX-G amend draft (D6).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R13-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
