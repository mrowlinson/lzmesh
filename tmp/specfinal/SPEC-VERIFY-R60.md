# SPEC-VERIFY-R60 — v12 carry + drift-reconcile (V212-ABSENT-2ND/V211-CARRY/Q94-CARRY-latest/R285-CARRY-latest/R286-ABSENT-2ND-carry/R11-17TH-carry/X283-carry/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 3/3 HIT
(+1 V212-ABSENT-2ND-observation direct NEW never-pre-graded;
+1 mailbox-tail-DIRECT first-hand): SPECFINAL-v12.md windowed
first-hand (header L1-5 + tail L1354-1363 EOF-confirmed;
1363L; sha256 210edec0e0d027e9ff78154f432bb0b68035effbf35376a
537828e1936cea44b) + SPEC-VERIFY-R59.md full (269L) + DEF2-
CERT-R9 carried via R59 (cert file itself STAYS R9; deltas
§4 only) + VERDICT-R212 ABSENT-2ND-observation direct (no
tmp/verdict/VERDICT-R212.md as-of-read ls-0; NEVER-PRE-
GRADE per rule-(b); V211-FULL-352L REMAINS latest-verdict;
race-OPEN-owed-never-fault-never-a-flip; SUPERSEDES R59-
ABSENT-1ST-as-read; V212-body owed next, never-pre-staged)
+ MAILBOX.md tail DIRECT (ends L5310 = R59-L5310 +0; R167
latest STANDS). Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R59 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R59 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+
scratch, appendix) + drift ledger (§2: D1-D7) carried
undisturbed. VERDICT-R181..R211 folds CARRIED via R59 §1/D1
(correct-at-R59, never-re-folded-henceforth); V212-ABSENT-
2ND-observed-HERE (V212-ABSENT correct-at-R60: no-file-ls-0
+ V211-REMAINS-latest + race-open-owed-never-fault; never-
re-folded-henceforth); V212-body ABSENT-as-of-read, owed
next, never-pre-graded. DEF2-CERT-R9 leg table (§§1-5)
STANDS; cert file itself STAYS R9 until a merge round —
deltas recorded in §4 only, never applied here.

## §2 Drift reconcile since R59 (each delta ADOPTED-or-OWED)

D1. V212-ABSENT-2ND-observation direct NEW (no-tmp/verdict/
VERDICT-R212.md-as-of-read-ls-0 + NEVER-PRE-GRADE-per-
rule-(b) + V211-FULL-352L-IS-latest-verdict + race-open-
owed-never-fault-never-a-flip; SUPERSEDES R59-V212-ABSENT-
1ST-as-read; ABSENT-2ND-observation-never-a-flip-never-a-
fault; V212-body-or-partial owed next, never-pre-staged)
+ V212-ABSENT-1ST SUPERSEDED-as-read-BY-ABSENT-2ND
(correct-at-R59 direct-observation, never-re-fold) +
V211-FULL-352L verdict-fold CARRIED-correct-at-R59 (HOLD
11/21 0-flips ~98% + §§1-7 + pooled: §1 ENC-R11-17TH/R10-
latest + §2 Q94-FULL-1ST-1460L/Q93-SUPERSEDED-as-latest +
§3 R285-CARRY-latest/R286-ABSENT-2ND + §4 mailbox-0-row-
ends-L5310 + §5 JUDGMENT-stands + §6 POOLED + §7 RACES-
R11-open-Q94-closed-R285-closed-R286-open; correct-at-R59
first-hand, never-re-fold; V211-correct-HERE-carried)
+ V210-376L/V209-359L/V208-352L/V207-382L/V206-345L/
V205-312L/V204-314L/V203-315L/V202-325L/V201-296L/V200-
311L/V199-295L/V198-347L/V197-legs/V196-332L/V195..V191/
V181..V190 CARRIED via R59 (all correct-at-R59, never-re-
fold; NEVER-FAULT-A-RACE honored-vacuous — no racing
verdict rewrite asserted this round) — RECORD, ZERO spec
impact. Verdict-never-spec; no clause touched.
D2. Q94-FULL-1ST-1460L verdict-record CARRY-latest (correct-
at-R59 first-hand-via-V211-§2, never-re-fold: 1460L-EOF-
stable + STATUS-FULL-per-log + 2518/5036-VALID-76-cells-
0-ENCFAIL + 1-ADOPTED + 59-CONFIRM-fresh + 3-records-0-
OPEN-0-NULL-clean-sweep + HUNT38-CLOSED + RUN9431-13 +
JUMP-70-NEW-ERA + U-RESET-CAP-99-NEW + growth-race-
CLOSED-by-filing-never-a-flip; Q94-FULL-1ST-IS-latest-
complete STANDS; no new verdict read this round — no new
hunter fold staged, never-pre-graded-per-(b)) + Q94-
PARTIAL-1ST-470L CARRIED-superseded-as-read-BY-FULL-1ST
(correct-at-R59, never-re-fold) + Q94-ABSENT-1ST CARRIED-
superseded-as-read (never-re-fold via-adopt) + Q93-FULL-
1ST-1404L CARRIED-superseded-as-latest-BY-Q94-FULL
(correct-at-R59 first-hand, never-re-fold) + Q93-PARTIAL-
5TH-anticipated-never-observed verdict-record CARRIED-
as-unborn (never-pre-graded-never-faulted-never-a-flip-
per-(b)/(c)) + Q93-PARTIAL-4TH-1ST-643L CARRIED-
superseded-as-read (correct-at-R59, never-re-fold) +
Q93-PARTIAL-2ND/3RD CARRIED-as-skipped-never-read
(never-pre-graded-never-faulted-never-a-flip) + Q93-
PARTIAL-1ST-353L CARRIED-superseded-as-read (correct-at-
R59, never-re-fold) + Q92-FULL-1ST-1331L CARRIED-
superseded-as-latest (correct-at-R59 first-hand, never-
re-fold) + Q92-PARTIAL-1ST-430L + Q91-FULL-RE-READ-SAME/
1ST-1246L + Q91-PARTIAL-455L + Q90-FULL-1ST-1278L + Q90-
PARTIAL-508L + Q89-FULL-1445L + Q89-PARTIAL-2ND/1ST +
Q89-ABSENT-1ST CARRIED-superseded via R59 (never-re-fold;
hunter-files still owed) + Q88-PARTIAL-3RD-801L CARRIED-
latest-read (Q88-FULL-retired-by-scope-never-fault) +
Q88-681L/636L/465L/416L + Q87-FULL-SUPERSEDED + Q87-
PARTIAL + Q86-FULL CARRIED via R59 (never-re-fold) +
Q95-toe-scope OWED-next (HUNT39-toe-9468 + 70-stall-x2-
vs-71-step + U-CAP-99-2nd-sample + SINGLETON-16TH-3rd +
remaining-followups, never-pre-staged) — RECORD. Hunter-
never-spec; S3.7 C1-RETRACT (no-34-either-side)
unaffected.
D3. ENC-R11-INTERIM-2-RE-READ-SAME-17TH-135L verdict-record
CARRY (correct-at-R59 first-hand-via-V211-§1, never-re-
fold: 135L-EOF + STATUS-INTERIM-2-SAME + FIX-L-L1-pads +
FIX-M-qm-rival-landed-verified-offline + battery-pending
+ T2-NEGATIVE-final + PAD-L1-census-1/1822-s58 + QM-
RIVAL-DECIDED-s112-splitter + e00-137 + same-file-same-
substance + RESULT-battery-pending-race-open-never-
fault; RE-READ-SAME-never-a-flip; no new verdict read
this round — no 18TH fold staged, never-pre-graded-per-
(b)) + 16TH..4TH SUPERSEDED-as-read + 3RD spec-record +
2ND/1ST + INTERIM-2-1ST + INTERIM-76L-3x CARRIED via R59
(never-re-fold; verdict-side 8TH..17TH never-read-spec-
side-no-fork) + R10-FULL-1ST-203L REMAINS-latest-FULL
(COMPLETE + FIX-J/FIX-K + battery-3958 + T2-negative +
PAD-L1-confirmed; carried-never-re-fold) + R11-FULL owed
next, never-pre-graded — R10 STILL latest-FULL.
Execution-never-DEF-2-leg; 0 flips. No clause touched.
D4. R285-FULL-1ST-341L verdict-record CARRY-latest (correct-
at-R59 first-hand-via-V211-§3, never-re-fold: 341L +
STATUS-FULL-per-notes + split-0+102-STAGE-1..102 + A281-
body-PRESENT-32L-1st-NEW-CONFIRMED + A280-record-check-
SATISFIED-verdict-only-carry + V203-HOLD-cited-+1-queue +
mailbox-L5310-carry + queue-5-UNTOUCHED + #107-STANDS +
#109/#110/#111-staging-STANDS + race-CLOSED-by-filing-
carried-never-fault-never-a-flip; R285-FULL-1ST-REMAINS-
latest-complete) + R286-ABSENT-2ND verdict-record CARRIED
(correct-at-R59 first-hand-via-V211-§3, never-re-fold:
no-file-2ND + NEVER-PRE-GRADE + R285-IS-latest + race-
open-owed-never-fault-never-a-flip; no new verdict read
this round — no ABSENT-3RD staged spec-side, never-pre-
graded-per-(b); R286-body-or-header-or-partial owed next,
never-pre-staged) + R286-ABSENT-1ST CARRIED-superseded-
as-read-BY-ABSENT-2ND (correct-at-R59, never-re-fold) +
R285-ABSENT-1ST CARRIED-superseded-as-read (never-re-fold
via-adopt) + R284-FULL-1ST-338L CARRIED-superseded-as-
latest (correct-at-R59 first-hand, never-re-fold: 338L +
0+101 + A280-1st-NEW + queue-5) + R284-ABSENT-2ND/1ST
CARRIED-superseded-as-read (never-re-fold via-adopt) +
R283-FULL-335L/ABSENT-1ST + R282-FULL-332L/ABSENT-1ST + R281-FULL-329L/
ABSENT-1ST + R280-FULL-326L/ABSENT-1ST + R279-FULL-323L/ABSENT-2ND/1ST +
R278-FULL-SUPERSEDED/ABSENT-1ST + R277-FULL-confirmed/race + R276-FULL-
SUPERSEDED/PARTIAL + R275-FULL/HEADER + R274-FULL/PARTIAL + R273/R272/
R271-FULL-SUPERSEDED CARRIED via R59 (never-re-fold;
triage-files still owed, never-pre-graded) + R286-body-
scope OWED-next (A282-body-or-1st + A281-record-check +
A280-full-cycle + R253/R254-carries + queue-5 + Split-
count + Gaps-ride, never-pre-staged) — RECORD. Triage-
substance never graded here. No spec impact.
D5. X283-filed carry CARRIED via R59 D5 (correct-at-R59;
first-hand confirm still owed, never-pre-graded-never-
faulted) + X282-filed carry + X281-filed carry + X280-
filed carry + X279-filed carry + X278-filed carry + X277-
filed carry + X276/X275/X274/X273/X272/X271/X270/X269/
X268/X267/X265/X266 carries (all via R59 D5; X-folds owed
next, never-pre-graded). X284/X285/X286 NOT brief-
asserted this round — no new X-carry staged, never-pre-
graded-never-faulted. Nothing asserted or graded spec-
side.
D6. Mailbox tail DIRECT ends-L5310 — ADOPTED 0-row delta vs
R59 D6. Cite: file ends L5310 = R59 D6 L5310 (+0); R167
closes A181-CLOSED + P119-CLOSED-DIRECT + XWALL-R132-
INTAKE-CLOSED + A182-scope-owed, triage-verify splits
3+0, queue-5-UNTOUCHED, #109/#110/#111-staging-STANDS,
no spec-query answers, no 34-content; no verdict-row
folded spec-side. ZERO spec impact.
D7. Carried OWED (substance narrowed, none landed spec-side):
FIX-F v3 A4 limit rule (spec-candidate incl scope question;
T1 RULE-FOUND+LANDED per R9-FULL: FIX-I PM-(w,idx) tie-break
37/37 + preservation-fuzz zero-non-tie + FIXED-36 exact-
predicted; T2 NEGATIVE-final per R11-record (bit-lane-replica
+ new-seed-corpus + movers exhausted, residue accepted —
exec-record-only-never-graded-HERE; V211-§1 concurs T2-NO-
LAND-final-355-labels adopted-info-only-carried); A4b qm rule
CORRECTED-by-FIX-M per R11-record (mf6>=9 splitter-s112;
landed-exec-side; V211-§1 concurs FIX-M-landed-battery-
pending adopted-info-only-carried); R11-QM-GAP3 n2 residue noted
(V211-§1 concurs QM-GAP3-n2-carried); A4b 3-cell residue CLOSED-by-
FIX-K: qm-UP5-gap45-mf3-rule 5-flips; K1 resolved-by-T1 no-
gate-edit; s08/s22 ±1B residue CLOSED-by-FIX-J: qm-M4-gap1-
UP 3-flips + byte-identical; e00 142->137 (V211-§1 concurs
e00-137 adopted-info-only-carried)) + FIX-G phantom-zero degenerate
meta (cleanest single amend candidate; R5-A5 CLOSED). FIX-H
enc-lane-only (emit pads), no spec text implicated. FIX-J/K/L/M
enc-lane LANDED (exec-side, never spec text). All ride next
SPEC-APPLY/merge round; nothing new forces an amend this round.

## §3 R60 verify ledger

v12 text UNCHANGED since R59 (first-hand windowed: 1363L EOF,
sha256 210edec0e0d027e9ff78154f432bb0b68035effbf35376a
537828e1936cea44b, header L1-5 dual-merge identity, tail
L1354-1363 C-NEW1/C-NEW2 + R-116 note — all intact; S3.7
superset + 3+31-notation gloss, S5.6 pool (519/500 POOL-
CONFIRMED + 56 band cleans), S5.7.e scratch carried via
R59-window-never-re-read-henceforth).
canonical-hash: sha256 210edec0e0d027e9ff78154f432bb0b68035effbf35376a537828e1936cea44b
canonical-len: 1363L EOF-confirmed (SPECFINAL-v12.md sole canonical)
No clause contradicted by any drift item (D1-D6 record-only;
D7 candidates additive-only, decoder clauses unaffected).
v12 REMAINS canonical. Gaps carried from R59 §3 (Q28 §8 .need
gates; V8-internal tension; App-E sequence gaps; R63-pin-95
re-grade; formal-grade FULL-SATISFIED R37 by head-to-EOF read,
windowed-reconfirm this round) + carried: D7-scope question +
D7-amend draft both ride next merge round; V212-body rides
verdict lane; Q95-toe + Q94/Q93/Q92/Q91/Q90/Q89-file-confirm +
Q88-retired-scope ride probe lane; R286-body rides triage lane;
R11-FULL + battery-failset-diff ride enc lane.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-FULL-carry-latest: Q94-FULL-1ST-1460L CARRY (correct-
at-R59 first-hand-via-V211-§2, never-re-fold: 1460L + STATUS-
FULL + 2518/5036 + 1+59+3-clean-sweep + HUNT38-CLOSED + U-
RESET-CAP-99-NEW + growth-race-470→682→1460-never-faulted +
race-CLOSED-by-filing-never-a-flip; Q94-IS-latest-complete
STANDS; no new verdict read — no new fold, never-pre-graded)
+ Q94-PARTIAL-1ST + Q94-ABSENT-1ST-SUPERSEDED-as-read + Q93-
FULL-1ST-1404L-SUPERSEDED-as-latest + Q93-PARTIAL-5TH-as-
unborn + 4TH-1ST-643L + 2ND/3RD-as-skipped + 1ST-353L + Q92-
FULL-1331L-SUPERSEDED-as-latest + Q92-PARTIAL-430L + Q91-FULL-
RE-READ-SAME/1ST + Q91-PARTIAL-455L + Q90-FULL-1278L + Q90-
PARTIAL-508L + Q89-FULL/PARTIAL-2ND/1ST/ABSENT-1ST + Q88-
PARTIAL-3RD-801L-latest-read (Q88-FULL-retired-by-scope) +
Q88-681L/636L/465L/416L + Q87-FULL-SUPERSEDED/PARTIAL + Q86-
FULL CARRIED (correct-at-R59; never-re-fold; hunter-files
still owed) (D2; carries +1 Q95-toe +1 file-confirm +1 Q88-
retired-scope).
CD2. Verdict posture: V212-ABSENT-2ND-observation direct NEW (no-
file-ls-0 + NEVER-PRE-GRADE + V211-IS-latest + race-open-
owed-never-fault-never-a-flip; SUPERSEDES ABSENT-1ST-as-read;
correct-HERE-never-re-fold; V212-body owed next, never-pre-
staged) + V211-FULL-352L-HOLD-11/21-0-flips-~98% CARRIED-
correct-at-R59 (§§1-7+pooled; never-re-fold) + V210-376L/
V209-359L/V208-352L/V207-382L/V206-345L/V205..V191/V181..
V190 CARRIED via R59-never-re-fold (D1; carries V212-body-
owed). NO HOLD→GO shift: latest-posture V211 HOLD 11/21 0-
flips ~98% UNCHANGED vs R59 — CERT STAYS R9.
CD3. ENC ledger: R11-RE-READ-SAME-17TH-135L CARRY (correct-at-R59
first-hand-via-V211-§1, never-re-fold: INTERIM-2-SAME + FIX-
L/M-landed-verified-offline + battery-pending + T2-NEGATIVE +
GAP3-n2 + e00-137 + same-file-same-substance; race-open-
never-faulted; no new verdict read — no 18TH fold, never-pre-
graded) + 16TH..4TH/3RD/2ND/1ST/INTERIM-chain carried-never-
re-fold + R10-FULL-203L REMAINS-latest-FULL + R11-FULL owed
next, never-pre-graded (D3).
CD4. Triage-CARRY-latest + ABSENT-2ND-carry: R285-FULL-1ST-341L
CARRY-latest (correct-at-R59 via-V211-§3; 341L + FULL-per-
notes + 0+102 + A281-1st-NEW + same-file + race-CLOSED-by-
filing-carried-never-a-flip; R285-REMAINS-latest-complete) +
R286-ABSENT-2ND CARRIED (correct-at-R59 via-V211-§3; no-file-
2ND + NEVER-PRE-GRADE + R285-IS-latest; race-OPEN-owed-
never-fault-never-a-flip; no ABSENT-3RD staged spec-side;
R286-body owed next, never-pre-staged) + R286/R285-ABSENT-
1ST-SUPERSEDED-as-read + R284-FULL-338L-SUPERSEDED-as-latest
+ R284-ABSENT-2ND/1ST + R283-FULL-335L/ABSENT-1ST + R282-
FULL-332L/ABSENT-1ST + R281-FULL-329L/ABSENT-1ST + R280-FULL-
326L/ABSENT-1ST + R279-FULL-323L/ABSENT-2ND/1ST + R278-FULL-
SUPERSEDED/ABSENT-1ST + R277-FULL-confirmed/race + R276-FULL-
SUPERSEDED/PARTIAL + R275-FULL/HEADER + R274-FULL/PARTIAL +
R273/R272/R271 carried-never-re-fold + X265..X283 carries
(first-hand owed; X284/X285/X286-unasserted-no-carry) (D4/D5;
carries +1 R286-body +1 R286/R285-triage-file-first-hand +1 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows; FIX-J/
FIX-K/FIX-L/FIX-M-landed + e00-137 narrow further; T2-
residue-accepted + GAP3-n2 per R11-record/V211-§1-concur-
carried never-graded-HERE, substance rides merge round) +
FIX-G amend draft (D7). Apply at next SPEC-MERGE/cert round;
no cert write here.
SPEC-VERIFY-R60-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
