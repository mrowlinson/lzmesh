# SPEC-VERIFY-R11 — v12 carry + drift-reconcile (V159/Q76-FULL/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs read 6/6:
SPECFINAL-v12.md FULL (L1-1363, 3 windows) + SPEC-VERIFY-R10.md
full (102L) + DEF2-CERT-R9.md full (96L) + VERDICT-R159.md full
(196L) + U34-Q76-LOG.md FULL (766L, 2 windows) + MAILBOX.md tail
L5270-5310 (ends R167). Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R10 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R10 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D10) carried undisturbed.
DEF2-CERT-R9 leg table (§§1-5) STANDS; cert file itself STAYS R9
until a merge round — deltas recorded in §4 only, never applied
here.

## §2 Drift reconcile since R10 (each delta ADOPTED-or-OWED)

D1. V159 HOLD 11/21 0-flips — ADOPTED-record, ZERO spec impact.
Cite: V159 §5 (publish NO-GO stands, DEF-2-leg flips 0,
band-SELECT-CONFIRMED carries). Verdict-never-spec; no clause
touched.
D2. ENC-R6-FULL §6-FINAL-R6b graded (4,036 ENC_DIFF, R5 4213
−177) — ADOPTED-record, CONVERGES with R10 D2/D5 (R6b already
latest-FULL via direct R6 read; V159 D1 INTERIM->COMPLETE adds
no new substance). Cite: V159 §1(a) (§6-FINAL: 47740 cells,
4036 DIFF, every-other-bucket zero, e00-215/e01-1822/e05-996/
e09-1003, FIXED-185 all-e00, REGRESSED-8 corpus-predicted) +
§1(b) (execution-never-DEF-2-leg, 0 flips). Ledger converges:
R4-A4 RULE-FITTED+LANDED residues-open, R5-A5 CLOSED-by-FIX-G,
R3-A1 + R4-A3-L1 still open, R2-L3-L9 untouched. No clause
touched; R10 D3/D4/D6 carried undisturbed.
D3. Q76-FULL 1+42 LANDED direct — SUPERSEDES V159 §2
Q76-ABSENT-2ND (stale: V159 read ENOENT pre-landing) and R10 D8
absent-1st; ADOPTED-record hunter-latest Q75 -> Q76. Cite: Q76
verdict letter L737-766 (1 ADOPTED + 42 CONFIRM, 0 OPEN/NULL
clean sweep) + findings L449-591. Headline law-moves (HUNT20
CLOSED 8782=8747+35 gap-35 x2, pitch 35x2; 100 STALLS x3;
RUNLEN 26/26=13; off-5 26/26, 26th reset 8787 x3; RATIO-SPLIT
holds reset .1075 5th+6th / main [.115,.386]; RESISTANT #4
CONFIRMED 0/16 x2; MARGGATE 44 = triples x24 + splits x20,
match-12th, dep-7th; P2GEN3 Bc-don't-care 3rd off-8407; KILL
10 combos/12 pos x4, ^FF-univ 12/12, KVAL ^FF-only 2nd, KMAT
8th, double-pos x2, scan 0/32 pooled 10/464, age WATCH; DCDC
n=12 marg-cell 1st; dcM3 n=40; dcM4/dcM5 misses; FIRE n=16;
DCID n=58; MID8 NEW class n=2; MIXED 0/12; DROPSKEW alt 56/142
WATCH; UNIFORM 93.8%/96.4%; PLATEAU 8/8; DUPES 98/98; TRIG
A-STATE) are probe-lane oracle-behavior laws, not S1-S7
implementer clauses — hunter-never-spec, same ruling as R10 D7.
CONFIRMED: none of these laws appear in spec text, and none is
owed to it. No 34-valued Huffman content: pitch-list "34x8" is
8k-start gap pitch (distance), not a weight — S3.7 C1-RETRACT
(no-34-either-side) unaffected. Q76 gaps (L671-722: 8782-run
4th batch, 21st hunt, RATIO 7th, RESIST4 workup, MID8 3rd,
MARGGATE/dc-ladder/MIXED/DROPSKEW followups) ride probe lane,
never pre-staged.
D4. R259-ABSENT-1ST + R258-carry (V159 §3) — ADOPTED
leg-context-only; triage-substance never graded here, no spec
impact.
D5. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R10 D10 and V159 §4. Cite: file ends L5310 = R10 D10 L5310
(+0); R165/R166/R167 triage-verify splits 3+0, no spec-query
answers, no 34-content. ZERO spec impact.
D6. Carried OWED (unchanged): R10 D3 FIX-F v3 A4 limit rule
(spec-candidate incl scope question; residues R6-A4b/c/d/e
OPEN) + R10 D4 FIX-G phantom-zero degenerate meta (cleanest
single amend candidate; R5-A5 CLOSED). V159 §1(a) ledger
converges with zero movement. Both ride next SPEC-APPLY/merge
round; nothing new forces an amend this round.

## §3 R11 verify ledger

v12 text UNCHANGED since R10 (full-body read converges: 1363L,
header L1-29 dual-merge identity, S3.7 L300-324 superset,
S5.6 pool L660-708, S5.7 battery+scratch L745-783, App-E R-032
L1200, §G-1..G-4 + C-NEW1/C-NEW2 tail L1359-1363 — all intact).
No clause contradicted by any drift item (D1/D2/D3/D4/D5
record-only; D6 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R10 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify now
PART-SATISFIED by this full read) + carried: D3-scope question
+ D4-amend draft both ride next merge round; Q76 gaps ride
probe lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest: Q75-FULL 1+40 -> Q76-FULL 1+42 (D3; V159
absent-2nd superseded by direct FULL read).
CD2. Verdict posture: V158 -> V159 HOLD 11/21 0-flips (D1).
CD3. ENC ledger: R6b latest-FULL graded §6-FINAL (4036 DIFFs);
R5-A5 CLOSED; R4-A4 fitted+landed residues open (D2; converges
R10 CD1-CD3).
CD4. Triage-latest-complete: R258 carried (R259 absent-1st) (D4).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D5).
CD6. OWED still: FIX-F scope question + FIX-G amend draft (D6).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R11-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
