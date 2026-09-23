# SPEC-VERIFY-R31 — v12 carry + drift-reconcile (V181-FOLDED/V180-2nd-hand/Q84-PARTIAL-4TH+Q83-carry/ENC-R9-RE-READ-3RD/R267-FULL-2nd-hand+R268-HEADER/X271-filed/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 7/7 HIT
(+V181 prefer-HIT): SPECFINAL-v12.md anchor-windows (L1-29 +
S3.7 L295-334 + S5.6 L660-679 + S5.7.e L766-783 + App-E
L1196-1207 + tail L1344-1363 EOF) + SPEC-VERIFY-R30.md full
(140L) + DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT prefer-V181 check → V181-FULL-1ST-259L (HOLD 11/21
0-flips, ENC-R9-RE-READ-4TH + Q84-PARTIAL-3RD-683L + R268-
HEADER-17L + mailbox-0-row; V180 covered second-hand via
V181 basis-adopt, never-first-hand-never-re-graded)
+ U34-Q84-LOG.md PARTIAL-4TH-~965L first-hand (ends Findings
TRIG A-STATE, verdict-letter absent, file grew 726→965 mid-
read racing) + ENC-BATT-R9.md FULL-216L re-read (STATUS
COMPLETE UNCHANGED, agent-result-pending-race-never-fault,
graded-as-of-read) + MAILBOX.md tail L5270-5310 (ends R167).
Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R30 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R30 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D7) carried undisturbed.
VERDICT-R181 fold (§§1-4 + judgment + pooled) ADOPTED whole
here (D1); V180 covered second-hand via V181 basis-adopt
(never-first-hand-never-re-graded); verdict-never-spec.
DEF2-CERT-R9 leg table (§§1-5) STANDS; cert file itself STAYS
R9 until a merge round — deltas recorded in §4 only, never
applied here.

## §2 Drift reconcile since R30 (each delta ADOPTED-or-OWED)

D1. V181-FULL-1ST-259L FOLDED wholesale (HOLD 11/21 0-flips
~98%: §§1-4 + judgment + pooled — ENC-R9-RE-READ-4TH-216L
§1 + Q84-PARTIAL-3RD-683L §2 + R268-HEADER-17L §3 + mailbox-
0-row §4; correct-at-V181; V180 covered second-hand via
V181 basis-adopt (HOLD 11/21 + ENC-RE-READ-3RD + Q84-
PARTIAL-2ND-528L + R267-FULL-1ST-278L + mailbox-0-row),
never-first-hand-never-re-graded; SATISFIES R30 D1 V180-
owed + V181-new) + V182-FULL-1st owed next, never-fault-
the-race — FOLD-record, ZERO spec impact. Verdict-never-
spec; no clause touched.
D2. Q84-PARTIAL-4TH-~965L first-hand (ends Findings TRIG
A-STATE; TOTALS 2202 probes / 4404 encodes / 82 cells /
0 ENCFAIL / quota 11.0x; verdict-letter absent; file grew
726→965 mid-read, run open racing; never-fault-never-pre-
grade; SUPERSEDES R30 D2 PARTIAL-2ND-528L as latest-
partial) + Q84-PARTIAL-3RD-683L FOLDED via V181 §2
(DEV2ND/RHUNT/DROPGATE/HUNT29/XCHK84/RUN8993/PLATEAU/
AIDENT + 0-ENCFAIL; correct-at-V181) + Q83-FULL-1ST-
1165L CARRIED via V181 §2 ladder (REMAINS-latest-FULL;
partial-never-supersedes-latest) — RECORD; Q84-FULL-or-
5th owed next, never-pre-graded. Hunter-never-spec; no
34-valued content — S3.7 C1-RETRACT (no-34-either-side)
unaffected. Q84 batches ride probe lane, never pre-staged.
D3. ENC-R9-FULL-216L RE-READ-SAME-3RD first-hand (STATUS
COMPLETE UNCHANGED: FIX-I T1 LANDED PM-(w,idx) 37/37;
battery 47740 cells 3963 ENC_DIFF -36 e00 178->142;
FIXED-36 exact-offline-predicted 35-tie+K1 / REGRESSED-0
/ 75 same-key oracle-stable; T2 NEGATIVE; A4b-residue;
K1-resolved; SUB-WONTFIX; §6-FINAL §7-orders §8-artifacts;
agent-result-pending-race-never-fault, graded-as-of-read)
+ V181 §1 RE-READ-4TH carried correct-at-V181 (never-re-
fold) — FULL-record; R9-FULL REMAINS latest; R10-scope
rides enc lane (never-pre-staged). Execution-never-
DEF-2-leg; 0 flips. No clause touched.
D4. R267-FULL-1ST-278L CARRIED via V181 §3 ladder
(REMAINS-latest-complete; R266 SUPERSEDED-as-latest;
first-hand still owed, never-fault; SATISFIES R30 D4
R267-FULL-or-2nd-owed with FULL-second-hand) + R268-
PARTIAL-HEADER-1ST-17L FOLDED via V181 §3 (header +
ADOPT-R267-wholesale-declared + split-0+85-pending +
A264-check-pending; triage-RUNNING; correct-at-V181;
header-never-supersedes-latest) — FOLD-record; R268-
FULL owed next, never-pre-graded. Triage-substance
never graded here. No spec impact.
D5. X270-filed + X271-filed NEW brief-asserted (outside
READ-ALLOW, first-hand confirm still owed, never-pre-
graded-never-faulted) + X269-filed CARRIED (first-hand
still owed) + X268-carry + X267-carry + X265/X266-carry
(same-substance; X-folds owed next, never-pre-graded).
Nothing asserted or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R30 D6. Cite: file ends L5310 = R30 D6 L5310 (+0);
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

## §3 R31 verify ledger

v12 text UNCHANGED since R30 (anchor-windows converge: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R30 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify
PART-SATISFIED by anchor read) + carried: D7-scope question +
D7-amend draft both ride next merge round; Q84 batches ride
probe lane only; R9 battery rides enc lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q83-FULL 1165L COMPLETE CARRIED via
V181 §2 ladder (REMAINS-latest-FULL); Q84-PARTIAL-4TH ~965L
recorded racing first-hand (PARTIAL-3RD-683L folded via
V181 §2; FULL-or-5th owed next) (D2; satisfies R30 CD1
Q84-FULL-or-3rd-owed with 4TH).
CD2. Verdict posture: V181 HOLD 11/21 0-flips FOLDED (§§1-4 +
judgment + pooled; R9-RE-READ-4TH + Q84-PARTIAL-3RD +
R268-HEADER + mailbox-0-row folds; V180 covered via basis-
adopt); V182-FULL-1st owed next (D1; satisfies R30 CD2
V180-owed, carries +1 V182-owed).
CD3. ENC ledger: R9-FULL 216L COMPLETE RE-READ-SAME-3RD latest-
FULL (FIXED-36 exact-predicted / REGRESSED-0 / 75 same-key
oracle-stable; FIX-I in tree; T2-negative; A4b-residue;
K1-resolved; §6/§7 orders; pending-agent-race never-
faulted); V181 RE-READ-4TH carried correct-at-V181 (D3;
R9 REMAINS latest).
CD4. Triage-latest-complete: R267-FULL 278L CARRIED via V181 §3
as latest (R266 SUPERSEDED; first-hand still owed);
R268-HEADER-17L folded (FULL owed) + X265/X266-carry +
X267-carry + X268-carry + X269-carry + X270/X271-filed
brief-asserted (first-hand owed) (D4/D5; satisfies R30 CD4
R267-FULL-or-2nd-owed with FULL-2nd-hand, carries +1 R268
+2 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows; R9-
FULL substance rides merge round) + FIX-G amend draft (D7).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R31-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
