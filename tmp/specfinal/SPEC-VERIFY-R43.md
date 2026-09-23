# SPEC-VERIFY-R43 — v12 carry + drift-reconcile (V193-RE-READ-FULL-308L/V194-absent/Q88-PARTIAL-801L/Q87-FULL-carry/ENC-R11-INTERIM-2-135L/R10-latest/R275-FULL-307L-brief/X281-carry/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 7/7 HIT
(+1 prefer-V194 ABSENT-as-of-read → V193-carry; +1 Q88-
PARTIAL-801L first-hand NEW graded-as-read; +1 ENC-R11-
INTERIM-2-135L first-hand NEW graded-as-read): SPECFINAL-
v12.md windowed first-hand (header L1-29 + S3.7 L300-324 +
S5.6 L660-677 + S5.7.e L777-783 + App-E R-032 L1200 + tail
L1354-1363 EOF-confirmed) + SPEC-VERIFY-R42.md full (221L)
+ DEF2-CERT-R9.md full (96L; §§1-5 + §5-gaps) +
VERDICT-R193.md RE-READ-FULL-308L first-hand (HOLD 11/21
0-flips ~98% UNCHANGED vs R42-81L-read; +227L verdict-lane
flush post-R42-read incl §§1-6 + pooled; posture ADOPTED
wholesale; never-fault) + U34-Q88-LOG.md PARTIAL-801L
first-hand (ends L801 RUNNING SPLIT4TH-RE/RE2+DCM3-98/99-
RE/RE2-micro-driver-dispatched; legs-running race-open-
never-fault; graded-as-read) + ENC-BATT-R11.md INTERIM-2-
135L first-hand (STATUS INTERIM-2 + FIX-L/FIX-M-landed +
battery-pending; BREAKS 3x RE-READ-SAME chain; legs-
running race-open-never-fault; graded-as-read) +
MAILBOX.md tail L5270-5310 (ends R167). Writes 1/1: this
file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R42 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R42 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+
scratch, appendix) + drift ledger (§2: D1-D7) carried
undisturbed. VERDICT-R181..R193 folds CARRIED via R42 §1/D1
+ V193-re-read-HERE (V193 correct-at-R43: HOLD 11/21 0-
flips ~98% + §§1-6 + pooled; never-re-folded-henceforth);
V194 ABSENT-as-of-read, owed next. DEF2-CERT-R9 leg table
(§§1-5) STANDS; cert file itself STAYS R9 until a merge
round — deltas recorded in §4 only, never applied here.

## §2 Drift reconcile since R42 (each delta ADOPTED-or-OWED)

D1. V193-RE-READ-FULL-308L first-hand NEW (HOLD 11/21 0-
flips ~98% ADOPTED wholesale UNCHANGED-posture; +227L vs
R42-81L-read = verdict-lane flush post-R42 (§1 ENC-RE-
READ-SAME-2ND-76L/R10-latest + §2 Q88-PARTIAL-2ND-636L/
Q87-latest + §3 R274-FULL-1ST-301L/R273-SUPERSEDED +
R275-HEADER-1ST-20L/race-open + §4 mailbox-0-row-ends-
L5310 + §5 JUDGMENT-stands + §6 POOLED); growth-never-a-
flip-never-fault; R42-V193-81L-record SUPERSEDED-as-read
BY-FULL-308L-carried) + V194-ABSENT NEW (prefer-V194
miss; owed next, never-pre-staged) + V192-record CARRIED
via R42 D1 (correct-at-R42, never-re-folded-henceforth)
+ V191-FULL-309L record CARRIED via R42 (correct-at-R42,
never-re-folded-henceforth) + V181..V190 records CARRIED
via R42 (never-re-fold) — RECORD, ZERO spec impact.
Verdict-never-spec; no clause touched.
D2. Q88-PARTIAL-801L first-hand NEW (ends L801 RUNNING
SPLIT4TH-RE/RE2+DCM3-98/99-RE/RE2-micro-driver; new-vs-
R42-681L: B-DEV2ND-NEW3 CLOSED (lead-X/Y/Z/AA/AB + DCID-
133/134 + DROP9219 + dcM3-97) + B-DEV3RD-NEW2 CLOSED
(19/19 EXACT 3rd) + B-DCLADDER-GAP8 (18/18 dead) + B-
DCM5RE8 (18/18 dead; 9227-44 contig) + B-HUNT33-TOE
(33rd start TOE 9246 S12/M106 + DROP9248 + DCDC-toe33 +
DCID-toe33; UNGRADED-Q89-leads) + B-DEV2ND-NEW4 + B-
DEV3RD-NEW3 CLOSED + B-KILLSCAN (0/32 NEW) + B-XCHK88
(mapping VALIDATED) + B-MIXED + B-PLATEAU (SPLIT-4TH
single-touch) + B-AIDENT + B-DCDC-EXT9 + B-MID8HUNT
(dcM3-98? rung) + B-FIRERATE (dcM3-99? rung) + B-SPLIT-
RE4 (PLATEAU-SPLIT CLOSED) + 0-ENCFAIL; no-verdict-
letter-as-of-read; race-open-never-fault-never-pre-
grade; Q88-FULL owed next; PARTIAL-never-supersedes-
latest-never-a-flip) + Q88-PARTIAL-681L-3RD record
CARRIED via R42 D2 (correct-at-R42: RUN9209-C/D +
RUN9173-E + DEV2ND-NEW2 + NEW3/3RD-NEW2-dispatched;
never-re-folded-henceforth) + Q88-PARTIAL-636L-2ND +
465L + 416L-1ST records CARRIED via R42 (never-re-fold)
+ Q87-FULL-1341L REMAINS-latest-FULL (carried via R42
D2 verdict-record: 1+55-clean-sweep + HUNT31-CLOSED +
race-CLOSED; hunter-file first-hand still owed, never-
pre-graded) + Q87-PARTIAL + Q86-FULL SUPERSEDED records
CARRIED via R42 (never-re-fold) — RECORD. Hunter-never-
spec; S3.7 C1-RETRACT (no-34-either-side) unaffected.
D3. ENC-R11-INTERIM-2-135L first-hand NEW (ends L135 plan-
order; BREAKS R42-3x-RE-READ-SAME-76L chain with new
substance — recorded-info-only-never-pre-graded: STATUS
INTERIM-2 L8 (FIX-L + FIX-M landed verified-offline;
battery pending) + FIX-L (L1 B-TAB pads; e01-census
1/1822 s58; FIXED={s58}) + FIX-M (qm mf6>=9 swap;
splitter s112; rival DECIDED) + T2-NO-LAND (bit-lane-
replica + new-seed + movers all NEGATIVE; residue
accepted) + R11-QM-GAP3 residue (2 cells) + unit-943-
green + RESULT-TBD-legs-running race-open-never-fault;
INTERIM-never-supersedes-latest-never-a-flip; R11-FULL
owed next) + R11-INTERIM-76L 3x-RE-READ-SAME records
CARRIED via R42 D3 (correct-at-R42, never-re-folded-
henceforth) + V193-§D1/V192-basis concur records
carried-never-re-fold + R10-FULL-203L REMAINS-latest-
FULL (carried via R42 D3 first-hand: STATUS COMPLETE +
FIX-J/FIX-K-landed + FIXED-5-exact + REG-0 + T2/PAD-
negatives) — R10 STILL latest-FULL. Execution-never-
DEF-2-leg; 0 flips. No clause touched.
D4. R275-FULL-307L brief-asserted NEW (SUPERSEDES-R274-as-
latest per brief; triage-file first-hand still owed —
outside READ-ALLOW, never-pre-graded-never-faulted;
satisfies R42-D4-R275-owed as brief-record, file-
confirm still owed) + R276-race brief-asserted NEW
(race-open-never-fault-never-pre-grade; R276 body owed
next, never-pre-staged) + R274-FULL-301L record CARRIED
via R42 D4 (correct-at-R42: split-0+91 + STAGE-1..91 +
A270-1st-NEW; SUPERSEDED-as-latest-BY-R275-FULL per
brief) + R275-HEADER-20L record CARRIED via R42/V193
(correct-at-R42; SUPERSEDED-as-read-BY-R275-FULL per
brief) + R274-PARTIAL-284L + R273-FULL-298L + R272-
FULL-295L + R271-FULL-291L SUPERSEDED records CARRIED
via R42 (never-re-fold) — RECORD. Triage-substance
never graded here. No spec impact.
D5. X281-filed CARRY (brief-asserted via R42 D5 correct-
at-R42; first-hand confirm still owed, never-pre-
graded-never-faulted; no new X asserted this round) +
X280-filed carry + X279-filed carry + X278-filed carry
+ X277-filed carry + X276-carry + X275-carry + X274-
carry + X273-carry + X272-carry + X271-carry + X270/
X269-carry + X268-carry + X267-carry + X265/X266-carry
(X-folds owed next, never-pre-graded). Nothing asserted
or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R42 D6. Cite: file ends L5310 = R42 D6 L5310 (+0); R167
closes A181/P119/R132 + A182-scope-owed, triage-verify
splits 3+0, no spec-query answers, no 34-content. ZERO
spec impact.
D7. Carried OWED (substance narrowed, none landed spec-side):
FIX-F v3 A4 limit rule (spec-candidate incl scope question;
T1 RULE-FOUND+LANDED per R9-FULL: FIX-I PM-(w,idx) tie-break
37/37 + preservation-fuzz zero-non-tie + FIXED-36 exact-
predicted; T2 NEGATIVE-final per R11-INTERIM-2-record (bit-
lane-replica + new-seed-corpus + movers exhausted, residue
accepted — exec-record-only-never-graded-HERE); A4b qm rule
CORRECTED-by-FIX-M per R11-record (mf6>=9 splitter-s112;
landed-exec-side); R11-QM-GAP3 2-cell residue noted; A4b 3-
cell residue CLOSED-by-FIX-K: qm-UP5-gap45-mf3-rule 5-flips;
K1 resolved-by-T1 no-gate-edit; s08/s22 ±1B residue CLOSED-
by-FIX-J: qm-M4-gap1-UP 3-flips + byte-identical; e00 142->
137) + FIX-G phantom-zero degenerate meta (cleanest single
amend candidate; R5-A5 CLOSED). FIX-H enc-lane-only (emit
pads), no spec text implicated. FIX-J/FIX-K/FIX-L/FIX-M enc-
lane LANDED (exec-side, never spec text). All ride next
SPEC-APPLY/merge round; nothing new forces an amend this
round.

## §3 R43 verify ledger

v12 text UNCHANGED since R42 (first-hand windowed: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R42
§3 (Q28 §8 .need gates; V8-internal tension; App-E sequence
gaps; R63-pin-95 re-grade; formal-grade FULL-SATISFIED R37
by head-to-EOF read, windowed-reconfirm this round) +
carried: D7-scope question + D7-amend draft both ride next
merge round; V194 rides verdict lane; Q88-FULL rides probe
lane; R274/R275-triage-file-first-hands + R276 ride triage
lane; R11-FULL rides enc lane.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q87-FULL 1341L REMAINS-latest via-
R42-D2-verdict-record (1+55-clean-sweep + HUNT31-CLOSED +
race-CLOSED; hunter-file first-hand still owed) +
Q88-PARTIAL-801L recorded first-hand NEW (ends L801
RUNNING; DEV2ND-NEW3/DEV3RD-NEW2-CLOSED + HUNT33-TOE +
KILLSCAN/XCHK88/MIXED/PLATEAU/AIDENT/DCDC-EXT9/MID8HUNT/
FIRERATE/SPLIT-RE4 + SPLIT4TH/DCM3-98/99-RE-running;
race-open-never-faulted; PARTIAL-never-supersedes; Q88-
FULL owed next) + Q88-PARTIAL-681L-3RD via-R42 + 636L-
2ND + 465L + 416L-1ST + Q87-PARTIAL + Q86-FULL
SUPERSEDED records carried (D2; carries +1 Q87-file-
confirm +1 Q88-FULL; Q85-file-confirm still owed).
CD2. Verdict posture: V193-RE-READ-FULL 308L HOLD 11/21 0-
flips ~98% ADOPTED wholesale NEW (posture-UNCHANGED vs
R42-81L-read; +227L §§1-6+pooled flush; growth-never-a-
flip; correct-HERE, never-re-folded-henceforth) +
V194-ABSENT NEW (owed next, never-pre-staged) + V192/
V191/V181..V190-records CARRIED via R42-never-re-fold
(D1; carries V194-owed).
CD3. ENC ledger: R11-INTERIM-2 135L first-hand NEW (STATUS
INTERIM-2; FIX-L + FIX-M-landed-verified-offline +
battery-pending + T2-NEGATIVE-final + QM-RIVAL-DECIDED
+ GAP3-residue; legs-running race-open-never-
faulted; INTERIM-never-supersedes; R11-FULL owed next,
never-pre-graded) + R11-INTERIM-76L 3x-RE-READ-SAME
records carried-never-re-fold + R10-FULL 203L COMPLETE
REMAINS-latest-FULL (carried via R42 D3 first-hand)
(D3; R10 STILL latest-FULL).
CD4. Triage-latest: R275-FULL 307L brief-asserted NEW-latest
(SUPERSEDES-R274-as-latest per brief; triage-file
first-hand still owed, never-pre-graded) + R276-race
brief-asserted NEW (race-open; body owed next, never-
pre-staged) + R274-FULL SUPERSEDED-as-latest + R275-
HEADER SUPERSEDED-as-read + R274-PARTIAL + R273/R272/
R271 SUPERSEDED records carried-never-re-fold + X265/
X266-carry + X267-carry + X268-carry + X269/X270-carry
+ X271-carry + X272-carry + X273-carry + X274-carry +
X275-carry + X276-carry + X277-filed carry + X278-filed
carry + X279-filed carry + X280-filed carry + X281-
filed carry (brief-asserted, first-hand owed) (D4/D5;
satisfies R42-R275-owed-as-brief-record, carries +1
R274/R275-triage-file-first-hands +1 R276 +1 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows;
FIX-J/FIX-K/FIX-L/FIX-M-landed + e00-137 narrow further;
T2-residue-accepted + GAP3-residue per R11-INTERIM-2-
record never-graded-HERE, substance rides merge round)
+ FIX-G amend draft (D7). Apply at next SPEC-MERGE/cert
round; no cert write here.
SPEC-VERIFY-R43-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
