# SPEC-VERIFY-R40 — v12 carry + drift-reconcile (V190-fold/V191-fold/Q88-absent/Q87-FULL-via-V191/ENC-R11-INTERIM-76L/R273-FULL-via-V191+R274-race/X280-filed/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 7/7 HIT
(+1 prefer-V191 LANDED folded-as-latest; +1 Q88-absent owed-
never-fault): SPECFINAL-v12.md windowed first-hand (header
L1-29 + S3.7 L300-324 + S5.6 L660-677 + S5.7.e L777-783 +
App-E R-032 L1200 + tail L1354-1363 EOF-confirmed) +
SPEC-VERIFY-R39.md full (176L) + DEF2-CERT-R9.md full (96L;
§§1-5 + §5-gaps) + VERDICT-R191.md FULL-309L first-hand
(HOLD 11/21 0-flips ~98% adopted-wholesale; prefer-V191
LANDED) + VERDICT-R190.md FULL-306L first-hand (HOLD 11/21
0-flips ~98% adopted-wholesale; R39-owed now LANDED) +
U34-Q88-LOG.md ABSENT-as-of-read (hunter-fresh race-open-
never-fault; Q88 owed-next-never-pre-graded; Q87-FULL-record
carried-via-R39 + advanced-via-V191-verdict-record) +
ENC-BATT-R11.md FULL-76L-INTERIM first-hand (STATUS INTERIM
+ §1-5 + T2-bit-lane-leg + PAD-L1-census-leg + QM-RIVAL-
watch + SUB-WONTFIX; legs-running race-open-never-fault;
graded-as-read) + MAILBOX.md tail L5270-5310 (ends R167).
Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R39 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R39 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+
scratch, appendix) + drift ledger (§2: D1-D7) carried
undisturbed. VERDICT-R181..R189 folds CARRIED via R39 §1/D1
(correct-at-R39, never-re-folded); V190-FULL + V191-FULL
folded NEW this round (§2 D1, adopted wholesale); V192 owed
next. DEF2-CERT-R9 leg table (§§1-5) STANDS; cert file itself
STAYS R9 until a merge round — deltas recorded in §4 only,
never applied here.

## §2 Drift reconcile since R39 (each delta ADOPTED-or-OWED)

D1. V191-FULL-309L first-hand NEW preferred-latest (HOLD 11/21
0-flips ~98% ADOPTED wholesale; ENC-R11-INTERIM-1ST-76L §1/
R10-latest + Q87-FULL-1ST-1341L §2/Q86-SUPERSEDED + R273-
FULL-1ST-298L §3/R272-SUPERSEDED + R274-ABSENT-1ST §3/race-
open + mailbox-0-row-ends-L5310 §4 + G21-96/20 + pins-1..
216) + V190-FULL-306L first-hand NEW (R39-owed now LANDED:
HOLD 11/21 0-flips ~98% ADOPTED wholesale; ENC-R10-FULL-
1ST-203L §1/R9-SUPERSEDED + Q87-PARTIAL-2ND-703L §2/Q86-
latest + R272-FULL-1ST-295L §3/R271-SUPERSEDED + R273-
HEADER-1ST-15L §3 + mailbox-0-row-ends-L5310 §4 + G21-96/20
+ pins-1..216) + V189-FULL CARRIED via R39 D1 (correct-at-
R39, never-re-folded-henceforth) + V181..V188 records
CARRIED via R39 (never-re-folded-henceforth) — RECORD, ZERO
spec impact. V190/V191 correct-at-filing; enc-latest +
hunter-read + triage-read advance by first-hand HERE (D2/D3/
D4 supersede-as-read, never a re-grade). V192 owed next,
never-pre-graded. Verdict-never-spec; no clause touched.
D2. Q88-ABSENT-as-of-read NEW (hunter-fresh race-open-never-
fault-never-pre-grade; Q88 owed next) + Q87-FULL-1ST-1341L
adopted-via-V191-verdict-record NEW (verdict-letter-L1291 +
1-ADOPTED-wholesale + 55-CONFIRM-fresh-clean-sweep + OPEN-
0-NULL-0 + HUNT31-CLOSED-gap36-x6-105-REGIME-BREAK + RES7/
RES8-HIT + SINGLETON-8TH-HIT + WIDE5-TRIPLE-NEW + AT-x14 +
PLATEAU-SPLIT-x3-NEW + PLATEAU-TAG-CLOSED + KVAL23-FF01-2ND
+ KILLAGE-CONTESTED-x2 + 2517-probes/5034-enc + 0-ENCFAIL +
race-CLOSED-landed; hunter-file first-hand still owed, never-
pre-graded-never-faulted) + Q87-PARTIAL-703L-as-of-read
record CARRIED via R39 D2 (correct-at-R39, SUPERSEDED-as-
read-BY-FULL-via-V191, never-re-graded) + Q86-FULL-1322L
SUPERSEDED-as-latest-BY-Q87-FULL-via-V191 (carried-never-re-
fold; R39-latest-record stands correct-at-R39) — RECORD.
Hunter-never-spec; no 34-valued content — S3.7 C1-RETRACT
(no-34-either-side) unaffected.
D3. ENC-R11-INTERIM-76L first-hand NEW (STATUS INTERIM L8:
R10-READ-FULL-verdict-ADOPTED + R9-baseline + 47740-cells-
3958-baseline + R10-T2-bit-lane-replica-leg + R10-PAD-L1-
e01-census-1822-leg + R10-SUB-WONTFIX-record-only + R10-QM-
RIVAL-mf3-vs-mf6-watch + offline-first + unit-green-required
+ RESULT-TBD-legs-running race-open-never-fault-never-pre-
grade; INTERIM-never-supersedes-latest-never-a-flip; R11-
FULL owed next) + R10-FULL-203L REMAINS-latest-FULL (carried
via R39 D3 first-hand: STATUS COMPLETE + FIX-J/FIX-K-landed
+ FIXED-5-exact + REG-0 + T2/PAD-negatives; V191-§1 concurs
via-adopt) + V190-§1-R10-FULL-1ST-record concurs (carried-
never-re-fold) — R10 STILL latest-FULL. Execution-never-
DEF-2-leg; 0 flips. No clause touched.
D4. R273-FULL-298L adopted-via-V191-§3 NEW (V191 first-hand:
adopt-R272-wholesale-+1 + 0+90-exact + STAGE-1..90 + A269-
1st-NEW-scope-CONFIRMED-34L + queue-5-UNTOUCHED + R167-
latest-pre-append + race-CLOSED-landed; triage-file first-
hand still owed, never-pre-graded-never-faulted) + R272-
FULL-295L brief-asserted supersede-claim CONFIRMED-via-V190-
§3-record (V190 first-hand R272-FULL-1ST: adopt-R271-+1 +
0+89 + STAGE-1..89 + A268-1st-NEW; R39-record stands
correct-at-R39) + R272 SUPERSEDED-as-latest-BY-R273-via-
V191 (carried-never-re-fold) + R274-ABSENT-1ST race-open NEW
via-V191 (triage-FRESH-race-open-never-faulted; R274 owed
next, never-pre-graded) + R271-FULL-291L carried (SUPERSEDED-
as-latest) — RECORD. Triage-substance never graded here. No
spec impact.
D5. X280-filed NEW brief-asserted + X279-filed carry + X278-
filed carry + X277-filed carry + X276-carry (all outside
READ-ALLOW, first-hand confirm still owed, never-pre-graded-
never-faulted) + X275-carry + X274-carry + X273-carry + X272-
carry + X271-carry + X270/X269-carry + X268-carry + X267-
carry + X265/X266-carry (X-folds owed next, never-pre-
graded). Nothing asserted or graded spec-side.
D6. Mailbox tail L5270-5310 (ends R167) — ADOPTED 0-row delta
vs R39 D6. Cite: file ends L5310 = R39 D6 L5310 (+0); R167
closes A181/P119/R132 + A182-scope-owed, triage-verify
splits 3+0, no spec-query answers, no 34-content. ZERO
spec impact.
D7. Carried OWED (substance narrowed, none landed spec-side):
FIX-F v3 A4 limit rule (spec-candidate incl scope question;
T1 RULE-FOUND+LANDED per R9-FULL: FIX-I PM-(w,idx) tie-break
37/37 + preservation-fuzz zero-non-tie + FIXED-36 exact-
predicted; T2 NEGATIVE no-fit-forced incl s-aware-totals-
REFUTED per R10-FULL; R11-T2-bit-lane-leg + R11-PAD-L1-
census-leg running INTERIM, never-pre-graded; A4b 3-cell
residue CLOSED-by-FIX-K: qm-UP5-gap45-mf3-rule 5-flips; K1
resolved-by-T1 no-gate-edit; s08/s22 ±1B residue CLOSED-by-
FIX-J: qm-M4-gap1-UP 3-flips + byte-identical; e00 142->137)
+ FIX-G phantom-zero degenerate meta (cleanest single amend
candidate; R5-A5 CLOSED). FIX-H enc-lane-only (emit pads),
no spec text implicated. FIX-J/FIX-K enc-lane LANDED (exec-
side, never spec text). All ride next SPEC-APPLY/merge
round; nothing new forces an amend this round.

## §3 R40 verify ledger

v12 text UNCHANGED since R39 (first-hand windowed: 1363L
EOF, header L1-29 dual-merge identity, S3.7 L300-324 superset
+ 3+31-notation gloss, S5.6 L660-677 pool, S5.7.e L777-783
scratch, App-E R-032 L1200, C-NEW1/C-NEW2 tail L1359-1363 —
all intact). No clause contradicted by any drift item (D1-D6
record-only; D7 candidates additive-only, decoder clauses
unaffected). v12 REMAINS canonical. Gaps carried from R39
§3 (Q28 §8 .need gates; V8-internal tension; App-E sequence
gaps; R63-pin-95 re-grade; formal-grade FULL-SATISFIED R37
by head-to-EOF read, windowed-reconfirm this round) +
carried: D7-scope question + D7-amend draft both ride next
merge round; V192 rides verdict lane; Q88-body rides probe
lane; R273-triage-file-first-hand + R274 ride triage lane;
R11-FULL rides enc lane.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-latest-FULL: Q87-FULL 1341L NOW-latest via-V191-
verdict-record (verdict-letter + 1+55-clean-sweep + HUNT31-
CLOSED + race-CLOSED; hunter-file first-hand still owed,
never-pre-graded; Q88-ABSENT race-open-never-faulted, Q88
owed next) + Q87-PARTIAL-703L-as-of-read record carried via
R39 (correct-at-R39, SUPERSEDED-as-read-BY-FULL-via-V191) +
Q86-FULL-1322L SUPERSEDED-as-latest-BY-Q87-FULL-via-V191
(carried-never-re-fold) (D2; carries +1 Q87-file-confirm +1
Q88; Q85-file-confirm carried still owed).
CD2. Verdict posture: V191-FULL 309L HOLD 11/21 0-flips
ADOPTED wholesale preferred-latest + V190-FULL 306L HOLD
11/21 0-flips ADOPTED wholesale (R39-owed now LANDED; V189
correct-at-R39 carried-never-re-fold) (D1; V192 owed next,
never-pre-graded; carries V192-owed).
CD3. ENC ledger: R11-INTERIM 76L recorded first-hand (STATUS
INTERIM; T2-bit-lane-leg + PAD-L1-census-leg + QM-RIVAL-
watch + SUB-WONTFIX; legs-running race-open-never-faulted;
INTERIM-never-supersedes; R11-FULL owed next, never-pre-
graded) + R10-FULL 203L COMPLETE REMAINS-latest-FULL
(carried via R39 D3 first-hand; V190-§1 + V191-§1 concur via-
adopt, carried-never-re-fold) (D3; R10 STILL latest-FULL).
CD4. Triage-latest: R273-FULL 298L via-V191-§3 NOW-latest
(adopt-R272-+1 + 0+90 + STAGE-1..90 + A269-1st-NEW; triage-
file first-hand still owed, never-pre-graded) + R272-FULL-
295L supersede-claim CONFIRMED-via-V190-§3-record (R39-record
stands correct-at-R39; SUPERSEDED-as-latest-BY-R273-via-V191)
+ R274-ABSENT race-open-never-faulted (owed next) + X265/
X266-carry + X267-carry + X268-carry + X269/X270-carry +
X271-carry + X272-carry + X273-carry + X274-carry + X275-
carry + X276-carry + X277-filed carry + X278-filed carry +
X279-filed carry + X280-filed NEW brief-asserted (first-hand
owed) (D4/D5; satisfies nothing-new, carries +1 R273-triage-
file-first-hand +1 R274 +1 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows;
FIX-J/FIX-K-landed + e00-137 narrow further; R11-T2/PAD legs
running INTERIM never-pre-graded, substance rides merge
round) + FIX-G amend draft (D7). Apply at next SPEC-MERGE/
cert round; no cert write here.
SPEC-VERIFY-R40-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
