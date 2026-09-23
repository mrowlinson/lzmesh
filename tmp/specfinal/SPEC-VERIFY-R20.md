# SPEC-VERIFY-R20 — v12 carry + drift-reconcile (V169-carry/Q80-FULL-1007L/ENC-R8-INTERIM-2-UNCHANGED/R261-FULL-250L-brief/R262-race+X263/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs read 7/7:
SPECFINAL-v12.md anchor-windows (L1-29 + S3.7 L295-330 +
S5.6 L660-677 + S5.7.e L766-783 + App-E L1196-1205 + tail
L1344-1363 EOF) + SPEC-VERIFY-R19.md full (124L) +
DEF2-CERT-R9.md head (L1-60; §§1-2 + §3-merge carried) +
VERDICT-R169.md direct (L1-228; V168-ADOPT chain, HOLD
11/21 0-flips; V170 absent, R169 preferred-per-brief) +
U34-Q80-LOG.md FULL (1007L, verdict-letter L971-1007
LANDED; clean sweep; Q79-FULL-SUPERSEDED-as-latest) +
ENC-BATT-R8.md INTERIM-2 (131L, §§1-6 landed, §7-interim
+ §8 pending, R8b RUNNING; re-read converges) + MAILBOX.md
tail L5270-5310 (ends R167). Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R19 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R19 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D7) carried undisturbed.
DEF2-CERT-R9 leg table (§§1-5) STANDS; cert file itself STAYS R9
until a merge round — deltas recorded in §4 only, never applied
here.

## §2 Drift reconcile since R19 (each delta ADOPTED-or-OWED)

D1. V169-carry HOLD 11/21 0-flips ~98% (+1 round vs R19 D1;
V169 direct-read FULL L1-228 V168-ADOPT §§1-6; V170 absent
(file-missing first-hand), owed next) — ADOPTED-record, ZERO
spec impact. Cite: V169 title + §§1-4 (ENC-INTERIM-7TH +
Q80-PARTIAL-3RD + R261-PARTIAL-1ST + mailbox-0-row; 0
DEF-2-flips) + basis (R169 chain carried). Verdict-never-spec;
no clause touched.
D2. Q80-FULL 1007L LANDED (verdict-letter L971-1007: 1 ADOPTED
+ 46 CONFIRM fresh + S6S7 record, 0 OPEN 0 NULL clean sweep;
+446L vs R19 561L-as-of-read PARTIAL-3RD; 1810 probes / 3620
encodes 0 ENCFAIL; quota 9.0x; SUPERSEDES Q80-PARTIAL-3RD +
Q79-FULL 935L as hunter-latest-FULL) — FULL-record; Q81 owed
next. Cite: log direct (HUNT24-CLOSED gap-35 x6 + RUNLEN-30TH
x4 + STALLSTEP-revert 101->66 + PITCH21-35x6 + RATIO-track-
break-refine + SINGLETON-3rd + KVAL16-{FF+00} + FIRE17/18 +
DCDC-n30 + DROPGATE-x8 + dcM3-n54 + verdict-letter L971-1007).
Probe-lane oracle-behavior laws, not S1-S7 implementer clauses
— hunter-never-spec, same ruling as R19 D2. Batch substance
never graded here. No 34-valued Huffman content: pitch "34x8"
carried distance-pitch only — S3.7 C1-RETRACT (no-34-either-
side) unaffected. Q81 rides probe lane, never pre-staged.
D3. ENC-R8-INTERIM-2-UNCHANGED (131L direct re-read, +0L vs
R19; ends L131 artifacts-pending; §6 no-fix FINAL 47,740
cells 4,036 ENC_DIFF byte-identical R7, 0/0/0; §7 interim
legs; §8 pending; R8b FIX-H battery RUNNING) — INTERIM-
record; R7-FULL REMAINS latest-FULL; R8-FULL owed next;
never-fault-the-race. Cite: R8 §§6-8 direct (no-fix-by-
selector e00-215/e01-1822/e05-996/e09-1003 all ==R7; R8b
expect e00-178 total-3999; §7 37-tie-fit + 18-tree-refit +
3-qm-hunt + sparse-WONTFIX pending; §8 artifacts pending) +
§§1-5 carried (A4e tie-key NEGATIVE 128x6 best-2/6 +
894-broken; FIX-H L0 B-TAB pads LANDED 37/215 repro; A4b
VALIDATED singleton-only; 287 sparse oracle-subopt
WONTFIX-class; unit green). Execution-never-DEF-2-leg;
0 flips. No clause touched.
D4. R261-FULL-250L-brief-asserted SUPERSEDE — R260-FULL-241L
carried pending first-hand confirm (R261 body outside
READ-ALLOW here; brief-asserted FULL 250L supersedes R260 as
latest-complete triage-leg record; R261-PARTIAL-1ST-67L folded
at R19 D5 advances to FULL-claim); first-hand fold owed next,
never-pre-graded. Triage-substance never graded here. No spec
impact.
D5. R262-race + X263-filed — brief-asserted (outside READ-ALLOW,
first-hand confirm still owed; advances R19 D5 X262/X263-filed;
R262 body-or-partial-1st owed next, never-pre-graded,
never-fault-the-race). Nothing asserted or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R19 D6, V169 §4. Cite: file ends L5310 = R19 D6 L5310
(+0); R167 closes A181/P119/R132 + A182-scope-owed,
triage-verify splits 3+0, no spec-query answers, no
34-content. ZERO spec impact.
D7. Carried OWED (unchanged): FIX-F v3 A4 limit rule
(spec-candidate incl scope question; residues NARROWED per
ENC-R8 interim: A4e simple-key NEGATIVE, A4b singleton
VALIDATED, A4c 18 crisp tree-miss samples R9, ties 6->37
samples R9, sparse-subopt WONTFIX-class) + FIX-G phantom-zero
degenerate meta (cleanest single amend candidate; R5-A5
CLOSED per ENC-R8 §4). FIX-H enc-lane-only (emit pads),
no spec text implicated. All ride next SPEC-APPLY/merge
round; nothing new forces an amend this round.

## §3 R20 verify ledger

v12 text UNCHANGED since R19 (anchor-windows converge: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R19 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify
PART-SATISFIED by anchor read) + carried: D7-scope question +
D7-amend draft both ride next merge round; Q81 batches ride
probe lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q80-FULL 1007L SUPERSEDES Q79-FULL
935L (verdict-letter L971-1007 landed: 1 ADOPTED + 46 CONFIRM
fresh, 0 OPEN 0 NULL; Q81 owed next) (D2).
CD2. Verdict posture: V169 HOLD 11/21 0-flips carried (+1
round; V170 absent first-hand, owed next) (D1).
CD3. ENC ledger: R7 latest-FULL carried; R8 INTERIM-2 UNCHANGED
131L (no-fix 0/0/0 vs R7; R8b RUNNING; §7-interim + §8 owed;
FIX-H landed; A4e NEGATIVE, A4b validated, 0 source-spec
edits); R5-A5 CLOSED carries (D3; re-confirms R19 CD3).
CD4. Triage-latest-complete: R261-FULL 250L brief-asserted
SUPERSEDE (first-hand fold owed; R260-FULL 241L carried
pending confirm); R262-race + X263-filed brief-asserted,
first-hand owed (D4/D5).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (A4e-negative narrows;
ties-37/A4c-18 R9 samples) + FIX-G amend draft (D7).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R20-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
