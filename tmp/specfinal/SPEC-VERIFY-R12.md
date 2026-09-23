# SPEC-VERIFY-R12 — v12 carry + drift-reconcile (V160/Q77-FULL/ENC-R7-FULL/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs read 7/7:
SPECFINAL-v12.md FULL (L1-1363, 5 windows) + SPEC-VERIFY-R11.md
full (101L) + DEF2-CERT-R9.md full (96L) + VERDICT-R160.md full
(219L; V161 ABSENT at read, ENOENT) + U34-Q77-LOG.md FULL (759L,
2 windows) + ENC-BATT-R7.md FULL (111L) + MAILBOX.md tail
L5270-5310 (ends R167). Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R11 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R11 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+scratch,
appendix) + drift ledger (§2: D1-D6) carried undisturbed.
DEF2-CERT-R9 leg table (§§1-5) STANDS; cert file itself STAYS R9
until a merge round — deltas recorded in §4 only, never applied
here.

## §2 Drift reconcile since R11 (each delta ADOPTED-or-OWED)

D1. V160 HOLD 11/21 0-flips (V161 ABSENT at read) —
ADOPTED-record, ZERO spec impact. Cite: V160 §5 (publish NO-GO
stands, DEF-2-leg flips 0, band-SELECT-CONFIRMED carries).
Verdict-never-spec; no clause touched.
D2. ENC-R7-FULL LANDED direct (111L COMPLETE) — SUPERSEDES V160
§1 R7-INTERIM-1ST (stale: V160 read 69L interim pre-battery)
and R11 D2 R6b-latest; ADOPTED-record R7 = latest-FULL. Cite:
ENC-R7 §6-FINAL (47740 cells, 4036 DIFF, every-other-bucket
zero, e00-215/e01-1822/e05-996/e09-1003, failset BYTE-IDENTICAL
to R6b: 0 FIXED / 0 REGRESSED / 0 same-key byte diffs, §1 §8)
+ §4 ledger (R4-A4 fitted+landed residues-open, R5-A5 CLOSED by
FIX-G, R3-A1 + R4-A3-L1 still open, R2-L3-L9 untouched) +
§7 (R6-A4b/c/d/e + multi-block walk + P0-hunt ride R8+).
Execution-never-DEF-2-leg per V160 §1(b); 0 flips. No clause
touched.
D3. Q77-FULL 1+42 LANDED direct — SUPERSEDES R11 D3 Q76-latest
(V160 §2 Q77-owed-now-satisfied); ADOPTED-record hunter-latest
Q76 -> Q77. Cite: Q77 verdict letter L728-759 (1 ADOPTED + 42
CONFIRM, 0 OPEN/NULL clean sweep) + findings L429-581.
Headline law-moves (HUNT21 CLOSED 8817=8782+35 gap-35 x3,
pitch 35x3; 100 STALLS x4; RUNLEN 27/27=13; off-5 27/27, 27th
reset 8822 x3, 8787 x5; SINGLE {14} NEW revive shape; DROPGATE
drops gate-distinct 0/16 1st; RES4 workup CLOSED all-negative
P1+P2+RMAT+RVAL; DCDC-on-reset #14 on 8787; RATIO-SPLIT holds
reset .1075 7th-11th / main [.115,.386]; MARGGATE 47 =
triples x25 + splits x21 + singles x1, match-13th, dep-8th;
P2GEN4 Bc-don't-care 4th off-8407; KILL 4 combos/5 pos x3,
^FF-univ 13/13, KVAL ^FF-only 3rd, KMAT 9th, double-pos 7th,
scan 0/32 pooled 10/496, age WATCH non-monotonic; DCDC n=15;
dcM3 n=42; DCID n=63 5-fresh; FIRE n=16 0-fresh; MID8 n=2 3rd
miss; MIXED 0/12; DROPSKEW alt 56/144 WATCH; UNIFORM 94.8%/
96.3%; PLATEAU 20/20 xera; DUPES 158/158; TRIG A-STATE) are
probe-lane oracle-behavior laws, not S1-S7 implementer clauses
— hunter-never-spec, same ruling as R11 D3. CONFIRMED: none of
these laws appear in spec text, and none is owed to it. No
34-valued Huffman content: pitch-list "34x8" is 8k-start gap
pitch (distance), not a weight — S3.7 C1-RETRACT
(no-34-either-side) unaffected. Q77 gaps (L662-704: 8817-run
4th batch, 22nd hunt, RATIO 12th, SINGLE-shape, DROPGATE 2nd,
RES4 mechanism, MARGGATE/dc-ladder/MIXED/DROPSKEW/FIRE/MID8
followups) ride probe lane, never pre-staged.
D4. R259-PARTIAL-1ST + R258-carry (V160 §3: 88L STAGE-1..27 +
@@APPEND@@-no-tail; R258 REMAINS latest-complete) — ADOPTED
leg-context-only; triage-substance never graded here,
never-fault-the-race; R259-FULL owed next. No spec impact.
D5. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R11 D5 and V160 §4. Cite: file ends L5310 = R11 D5 L5310
(+0); R165/R166/R167 triage-verify splits 3+0, no spec-query
answers, no 34-content. ZERO spec impact.
D6. Carried OWED (unchanged): R11 D6 FIX-F v3 A4 limit rule
(spec-candidate incl scope question; residues R6-A4b/c/d/e
OPEN per ENC-R7 §7) + FIX-G phantom-zero degenerate meta
(cleanest single amend candidate; R5-A5 CLOSED per ENC-R7 §4).
ENC-R7 §4 ledger converges with zero movement. Both ride next
SPEC-APPLY/merge round; nothing new forces an amend this round.

## §3 R12 verify ledger

v12 text UNCHANGED since R11 (full-body read converges: 1363L,
header L1-29 dual-merge identity, S3.7 L300-324 superset,
S5.6 pool L660-708, S5.7 battery+scratch L745-783, App-E R-032
L1200, §G-1..G-4 + C-NEW1/C-NEW2 tail L1359-1363 — all intact).
No clause contradicted by any drift item (D1/D2/D3/D4/D5
record-only; D6 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R11 §3
(Q28 §8 .need gates; V8-internal tension; App-E sequence gaps;
R63-pin-95 re-grade; formal-grade + full-body-verify now
PART-SATISFIED by this full read) + carried: D6-scope question
+ D6-amend draft both ride next merge round; Q77 gaps ride
probe lane only.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest: Q76-FULL 1+42 -> Q77-FULL 1+42 (D3; V160
Q77-owed-now-satisfied by direct FULL read).
CD2. Verdict posture: V159 -> V160 HOLD 11/21 0-flips; V161
absent at read (D1).
CD3. ENC ledger: R6b -> R7 latest-FULL (4036 DIFFs
byte-identical to R6b, 0/0/0); R5-A5 CLOSED; R4-A4
fitted+landed residues open (D2; converges R11 CD3).
CD4. Triage-latest-complete: R258 carried (R259 PARTIAL-1ST,
FULL owed) (D4).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D5).
CD6. OWED still: FIX-F scope question + FIX-G amend draft (D6).
Apply at next SPEC-MERGE/cert round; no cert write here.
SPEC-VERIFY-R12-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
