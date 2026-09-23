# SPEC-VERIFY-R58 — v12 carry + drift-reconcile (V210-FULL-376L/Q94-PARTIAL-1ST-470L/Q93-FULL-latest/R285-FULL-1ST-341L/R286-ABSENT-1ST/R11-RE-READ-SAME-16TH/X283-carry/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 3/3 HIT
(+1 V210-FULL-376L first-hand NEW graded-as-read; +1 mailbox-
tail-DIRECT first-hand): SPECFINAL-v12.md windowed first-hand
(header L1-5 + tail L1354-1363 EOF-confirmed;
1363L; sha256 210edec0e0d027e9ff78154f432bb0b68035effbf35376a
537828e1936cea44b) + SPEC-VERIFY-R57.md full (271L) + DEF2-
CERT-R9 carried via R57 (cert file itself STAYS R9; deltas
§4 only) + VERDICT-R210.md FULL-376L first-hand (HOLD 11/21
0-flips ~98% UNCHANGED-posture; §§1-7 + pooled; posture
ADOPTED wholesale; never-fault; satisfies R57-V210-owed
DIRECT) + MAILBOX.md tail DIRECT (ends L5310 = R57-L5310 +0;
R167 latest STANDS). Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R57 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R57 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+
scratch, appendix) + drift ledger (§2: D1-D7) carried
undisturbed. VERDICT-R181..R209 folds CARRIED via R57 §1/D1
(correct-at-R57, never-re-folded-henceforth); V210-folded-
HERE (V210 correct-at-R58: HOLD 11/21 0-flips ~98% + §§1-7
+ pooled; never-re-folded-henceforth); V211 ABSENT-as-of-
read, owed next, never-pre-graded. DEF2-CERT-R9 leg table
(§§1-5) STANDS; cert file itself STAYS R9 until a merge
round — deltas recorded in §4 only, never applied here.

## §2 Drift reconcile since R57 (each delta ADOPTED-or-OWED)

D1. V210-FULL-376L first-hand NEW (HOLD 11/21 0-flips ~98%
ADOPTED wholesale UNCHANGED-posture; satisfies R57-V210-
owed DIRECT; §§1-7 + pooled: §1 ENC-R11-RE-READ-SAME-16TH-
135L/R10-latest + §2 Q94-PARTIAL-1ST-470L/Q93-FULL-latest
+ §3 R285-FULL-1ST-341L/R284-SUPERSEDED-as-latest/R286-
ABSENT-1ST + §4 mailbox-0-row-ends-L5310 + §5 JUDGMENT-
stands + §6 POOLED + §7 RACES-1-open-owed-Q94-open-R285-
closed-R286-open;
growth-never-a-flip-never-fault; V210 correct-HERE-never-
re-folded-henceforth) + V209-359L/V208-352L/V207-382L/
V206-345L/V205-312L/V204-314L/V203-315L/V202-325L/V201-
296L/V200-311L/V199-295L/V198-347L/V197-legs/V196-332L/
V195..V191/V181..V190 CARRIED via R57 (all correct-at-R57,
never-re-fold; V210 cites R209-basis-§1..§4-ladders-
carried-whole — concurring-no-racing-rewrite-flagged-
this-round; NEVER-FAULT-A-RACE honored-vacuous) — RECORD,
ZERO spec impact. Verdict-never-spec; no clause touched.
D2. Q94-PARTIAL-1ST-470L verdict-record NEW-first-sight
(V210-§2 first-hand-HERE: 470L-EOF + STATUS-PARTIAL-1-
per-log + 907/1814-0-ENCFAIL + HUNT38-LANDED-9431-intake
+ RUN9431-mapped-intake + Q93-adopt-carry + race-OPEN-
for-FULL-or-PARTIAL-2ND-never-fault-never-a-flip;
SUPERSEDES Q94-ABSENT-1ST-as-read; PARTIAL-never-
supersedes-latest-complete-never-a-flip; Q94-FULL-or-
PARTIAL-2ND owed next, never-pre-staged) + Q94-ABSENT-
1ST SUPERSEDED-as-read-BY-PARTIAL-1ST (correct-at-R57
first-hand, never-re-fold; V210-ladder concurs) + Q93-
FULL-1ST-1404L REMAINS-latest-complete CARRIED via
R208-§2-adopt (V210-§2 first-hand-HERE: carry-never-
re-fold + 2226/4452 + clean-sweep-1+58+3 + HUNT37-
CLOSED + U-RESET-ABS-99 + race-CLOSED-carried-never-a-
flip; Q93-correct-at-R57 first-hand, never-re-fold;
V210-ladder concurs) + Q93-PARTIAL-5TH-anticipated-
never-observed verdict-record CARRIED-as-unborn (V210-
§2 concurs; never-pre-graded-never-faulted-never-a-
flip-per-(b)/(c)) + Q93-PARTIAL-4TH-1ST-643L verdict-
record CARRIED-superseded-as-read (correct-at-R57, never-re-fold;
V210-ladder concurs) + Q93-PARTIAL-2ND/3RD CARRIED-as-skipped-never-
read (V210-§2 concurs; never-pre-graded-never-faulted-never-a-flip) + Q93-PARTIAL-1ST-
353L verdict-record CARRIED-superseded-as-read (correct-
at-R57, never-re-fold; V210-ladder concurs) + Q92-FULL-
1ST-1331L verdict-record CARRIED-superseded-as-latest-
BY-Q93-FULL (correct-at-R57 first-hand, never-re-fold;
V210-ladder concurs: 1331L + 1+57+3 + HUNT36-CLOSED +
UTIERLAW-NEW-LAW + 2347/4694 via-adopt) + Q92-PARTIAL-
1ST-430L + Q91-FULL-RE-READ-SAME/1ST-1246L + Q91-PARTIAL-455L + Q90-
FULL-1ST-1278L + Q90-PARTIAL-508L + Q89-FULL-1445L + Q89-PARTIAL-2ND/1ST
+ Q89-ABSENT-1ST CARRIED-superseded via R57 (never-re-fold; V210-ladder
concurs; hunter-files still owed) + Q88-PARTIAL-3RD-801L CARRIED-latest-
read (V210-§2 concurs; Q88-FULL-retired-by-scope-never-fault) + Q88-
681L/636L/465L/416L + Q87-FULL-SUPERSEDED + Q87-PARTIAL
+ Q86-FULL CARRIED via R57 (never-re-fold) + Q94-FULL-
or-PARTIAL-2ND-scope OWED-next (HUNT38-ladder-vote +
9431-run-votes + M70-leg-law + U-CAP-99-generality +
U-dead-sig-boundary + DCNZ-2ND + NEGSAV3? + FIRE-
regime? + DCIDRATE + SPLIT13TH + KILLAGE-11TH +
RHUNT21-remainder + remaining-batches + followups,
never-pre-staged) — RECORD. Hunter-never-spec;
S3.7 C1-RETRACT (no-34-either-side) unaffected.
D3. ENC-R11-INTERIM-2-RE-READ-SAME-16TH-135L verdict-record
NEW (V210-§1 first-hand-HERE: 135L-EOF + STATUS-INTERIM-
2-SAME + FIX-L-L1-pads + FIX-M-qm-rival-landed-verified-
offline + battery-pending + T2-NEGATIVE-final + PAD-L1-
census-1/1822-s58 + QM-RIVAL-DECIDED-s112-splitter +
predicted-FIXED-1-moves-1 + unit-943-green + R10-READ-
FULL-adopted + R9-baseline + 47740-cells-3958-baseline +
e00-137 + SUB-WONTFIX + QM-GAP3-n2 + mtime-predates-R209-
flush-same-file-same-substance + RESULT-battery-pending-
race-open-never-fault; RE-READ-SAME-never-a-flip;
SUPERSEDES 15TH-as-read-SAME-substance; R11-FULL owed
next, never-pre-graded) + 15TH SUPERSEDED-as-read-BY-16TH
(correct-at-R57 first-hand, never-re-fold; V210-ladder
concurs) + 14TH..4TH SUPERSEDED-as-read + 3RD spec-record
(correct-at-R57 via R57 D3, never-re-fold; verdict-side
8TH..16TH never-read-spec-side-no-fork) + 2ND/1ST +
INTERIM-2-1ST + INTERIM-76L-3x CARRIED via R57 (never-re-
fold) + V210-§1-ladder concurs adopted-info-only + R10-
FULL-1ST-203L REMAINS-latest-FULL (V210-§1 via-adopt:
COMPLETE + FIX-J/FIX-K + battery-3958 + T2-negative +
PAD-L1-confirmed; carried-never-re-fold) — R10 STILL
latest-FULL. Execution-never-DEF-2-leg; 0 flips. No
clause touched.
D4. R285-FULL-1ST-341L verdict-record NEW-first-sight (V210-§3
first-hand-HERE: 341L-EOF + STATUS-FULL-per-notes +
carry+1-from-R284-338L + split-0+102-STAGE-1..102 + A281-
body-PRESENT-32L-1st-NEW-CONFIRMED + A280-record-check-
SATISFIED + V203-HOLD-cited-+1-queue + mailbox-L5310-carry
+ queue-5-UNTOUCHED + #107-STANDS + race-CLOSED-by-filing-
never-fault-never-a-flip; SUPERSEDES ABSENT-1ST-as-read +
SUPERSEDES R284-FULL-as-latest; R285-FULL-1ST-IS-latest-
complete; R285-R209-same-window-landing-race-closed-never-
fault-per-(c); A282-body-or-1st + A281-record-check +
A280-full-cycle owed next, never-pre-staged) + R286-
ABSENT-1ST verdict-record NEW-first-sight (V210-§3 first-
hand-HERE: no-REFRESH286-NOTES-file-as-of-read + ls-latest-
REFRESH285 + NEVER-PRE-GRADE-per-rule-(b) + R285-FULL-IS-
latest + race-open-owed-never-fault-never-a-flip; ABSENT-
1ST-observation-never-a-flip-never-a-fault; R286-body-or-
header-or-partial owed next, never-pre-staged) + R285-
ABSENT-1ST SUPERSEDED-as-read-BY-FULL-1ST (correct-at-R57
first-hand, never-re-fold; V210-ladder concurs) + R284-
FULL-1ST-338L SUPERSEDED-as-latest-BY-R285-FULL (correct-
at-R57 first-hand, never-re-fold; V210-ladder concurs:
338L + 0+101 + A280-1st-NEW + queue-5) + R284-ABSENT-2ND/
1ST CARRIED-superseded-as-read (never-re-fold via-adopt)
+ R283-FULL-1ST-335L/ABSENT-1ST + R282-FULL-1ST-332L/ABSENT-1ST +
R281-FULL-1ST-329L/ABSENT-1ST + R280-FULL-1ST-326L/ABSENT-1ST + R279-
FULL-323L/ABSENT-2ND/1ST + R278-FULL-SUPERSEDED/ABSENT-1ST + R277-FULL-
confirmed/race + R276-FULL-SUPERSEDED/PARTIAL + R275-FULL/HEADER + R274-
FULL/PARTIAL + R273/R272/R271-FULL-SUPERSEDED CARRIED via R57 (never-re-fold;
V210-ladder concurs; triage-files still owed, never-pre-
graded) + R286-body-scope OWED-next (A282-body-or-1st +
A281-record-check + A280-full-cycle + R253/R254-carries +
queue-5 + Split-count + Gaps-ride, never-pre-staged) —
RECORD. Triage-substance never graded here. No spec impact.
D5. X283-filed carry CARRIED via R57 D5 (correct-at-R57;
first-hand confirm still owed, never-pre-graded-never-
faulted; V210 silent-on-X — silence-never-a-fault-
never-a-supersede) + X282-filed carry + X281-filed carry
+ X280-filed carry + X279-filed carry + X278-filed carry
+ X277-filed carry + X276/X275/X274/X273/X272/X271/X270/
X269/X268/X267/X265/X266 carries (all via R57 D5; X-
folds owed next, never-pre-graded). X284/X285/X286 NOT
brief-asserted this round — no new X-carry staged, never-
pre-graded-never-faulted. Nothing asserted or graded spec-
side.
D6. Mailbox tail DIRECT ends-L5310 — ADOPTED 0-row delta vs
R57 D6. Cite: file ends L5310 = R57 D6 L5310 (+0); R167
closes A181/P119/R132 + A182-scope-owed, triage-verify
splits 3+0, no spec-query answers, no 34-content; V210-§4
concurs ends-L5310 + R167-latest + G21-96/20-STANDS
adopted-info-only-never-re-fold. ZERO spec impact.
D7. Carried OWED (substance narrowed, none landed spec-side):
FIX-F v3 A4 limit rule (spec-candidate incl scope question;
T1 RULE-FOUND+LANDED per R9-FULL: FIX-I PM-(w,idx) tie-break
37/37 + preservation-fuzz zero-non-tie + FIXED-36 exact-
predicted; T2 NEGATIVE-final per R11-record (bit-lane-replica
+ new-seed-corpus + movers exhausted, residue accepted —
exec-record-only-never-graded-HERE; V210-§1 concurs T2-NO-
LAND-final-355-labels adopted-info-only); A4b qm rule
CORRECTED-by-FIX-M per R11-record (mf6>=9 splitter-s112;
landed-exec-side; V210-§1 concurs FIX-M-landed-battery-
pending adopted-info-only); R11-QM-GAP3 n2 residue noted
(V210-§1 concurs QM-GAP3-n2); A4b 3-cell residue CLOSED-by-
FIX-K: qm-UP5-gap45-mf3-rule 5-flips; K1 resolved-by-T1 no-
gate-edit; s08/s22 ±1B residue CLOSED-by-FIX-J: qm-M4-gap1-
UP 3-flips + byte-identical; e00 142->137 (V210-§1 concurs
e00-137 adopted-info-only)) + FIX-G phantom-zero degenerate
meta (cleanest single amend candidate; R5-A5 CLOSED). FIX-H
enc-lane-only (emit pads), no spec text implicated. FIX-J/K/L/M
enc-lane LANDED (exec-side, never spec text). All ride next
SPEC-APPLY/merge round; nothing new forces an amend this round.

## §3 R58 verify ledger

v12 text UNCHANGED since R57 (first-hand windowed: 1363L EOF,
sha256 210edec0e0d027e9ff78154f432bb0b68035effbf35376a
537828e1936cea44b, header L1-5 dual-merge identity, tail
L1354-1363 C-NEW1/C-NEW2 + R-116 note — all intact; S3.7
superset + 3+31-notation gloss, S5.6 pool (519/500 POOL-
CONFIRMED + 56 band cleans), S5.7.e scratch carried via
R57-window-never-re-read-henceforth).
canonical-hash: sha256 210edec0e0d027e9ff78154f432bb0b68035effbf35376a537828e1936cea44b
canonical-len: 1363L EOF-confirmed (SPECFINAL-v12.md sole canonical)
No clause contradicted by any drift item (D1-D6 record-only;
D7 candidates additive-only, decoder clauses unaffected).
v12 REMAINS canonical. Gaps carried from R57 §3 (Q28 §8 .need
gates; V8-internal tension; App-E sequence gaps; R63-pin-95
re-grade; formal-grade FULL-SATISFIED R37 by head-to-EOF read,
windowed-reconfirm this round) + carried: D7-scope question +
D7-amend draft both ride next merge round; V211 rides verdict
lane; Q94-FULL-or-PARTIAL-2ND + Q93/Q92/Q91/Q90/Q89-file-confirm
+ Q88-retired-scope ride probe lane; R286-body rides triage lane;
R11-FULL + battery-failset-diff ride enc lane.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-PARTIAL-first-sight + FULL-carry: Q94-PARTIAL-1ST-
470L NEW (V210-§2 first-hand-HERE: 470L + STATUS-PARTIAL-1
+ 907/1814 + HUNT38/RUN9431-intake + race-OPEN-for-FULL-
or-PARTIAL-2ND-owed-never-fault-never-a-flip;
SUPERSEDES ABSENT-1ST-as-read; PARTIAL-never-supersedes-
latest-never-a-flip; Q94-next owed next, never-pre-staged)
+ Q94-ABSENT-1ST-SUPERSEDED-as-read + Q93-FULL-1ST-1404L-
REMAINS-latest-complete CARRIED via R208-§2-adopt (V210-
§2 first-hand-HERE: carry-never-re-fold + race-CLOSED-
carried-never-a-flip; correct-at-R57 first-hand, never-
re-fold) + Q93-PARTIAL-5TH-as-unborn + Q93-PARTIAL-4TH-
1ST-643L + Q93-PARTIAL-2ND/3RD-as-skipped + Q93-PARTIAL-
1ST-353L + Q92-FULL-1331L-SUPERSEDED-as-latest + Q92-PARTIAL-430L +
Q91-FULL-RE-READ-SAME/1ST + Q91-PARTIAL-455L + Q90-FULL-1278L + Q90-
PARTIAL-508L + Q89-FULL/PARTIAL-2ND/1ST/ABSENT-1ST + Q88-PARTIAL-3RD-
801L-latest-read (Q88-FULL-retired-by-scope) + Q88-681L/636L/465L/416L
+ Q87-FULL-SUPERSEDED/PARTIAL + Q86-FULL CARRIED
(correct-at-R57/V210-ladder; never-re-fold; hunter-files
still owed) (D2; carries +1 Q94-next +1 file-confirm +1
Q88-retired-scope).
CD2. Verdict posture: V210-FULL 376L HOLD 11/21 0-flips ~98%
ADOPTED wholesale NEW (posture-UNCHANGED; satisfies R57-
V210-owed DIRECT; §§1-7+pooled; 1-open-1-open-1-closed-
1-open-owed-never-fault; correct-HERE-never-re-fold) +
V209-359L/V208-352L/V207-382L/V206-345L/V205..V191/
V181..V190 CARRIED via R57-never-re-fold (D1; carries
V211-owed). NO HOLD→GO shift: HOLD 11/21 0-flips ~98%
UNCHANGED vs R57 — CERT STAYS R9.
CD3. ENC ledger: R11-RE-READ-SAME-16TH 135L NEW (V210-§1
first-hand-HERE: INTERIM-2-SAME + FIX-L/M-landed-
verified-offline + battery-pending + T2-NEGATIVE +
GAP3-n2 + e00-137 + same-file-same-substance; race-open-
never-faulted; SUPERSEDES 15TH-as-read; R11-FULL owed
next, never-pre-graded) + 15TH-SUPERSEDED-as-read +
14TH..4TH/3RD/2ND/1ST/INTERIM-chain carried-never-re-
fold + ladder concurs + R10-FULL-203L REMAINS-latest-
FULL (D3).
CD4. Triage-FULL-1ST + ABSENT-1ST + FULL-carry: R285-FULL-
1ST-341L NEW (V210-§3: 341L + FULL-per-notes + 0+102 +
A281-1st-NEW + race-CLOSED-by-filing-never-a-flip;
SUPERSEDES ABSENT-1ST-as-read + R284-as-latest; R285-
IS-latest-complete) + R286-ABSENT-1ST NEW (V210-§3: no-
file-1ST + NEVER-PRE-GRADE + R285-IS-latest; race-OPEN-
owed-never-fault-never-a-flip; R286-body owed next,
never-pre-staged) + R285-ABSENT-1ST-SUPERSEDED-as-read
+ R284-FULL-338L-SUPERSEDED-as-latest (V210-§3 via-
R209-§3-adopt; triage-file still owed) + R284-ABSENT-
2ND/1ST + R283-FULL-335L/ABSENT-1ST + R282-FULL-332L/ABSENT-1ST +
R281-FULL-329L/ABSENT-1ST + R280-FULL-326L/ABSENT-1ST + R279-FULL-323L/
ABSENT-2ND/1ST + R278-FULL-SUPERSEDED/ABSENT-1ST + R277-FULL-confirmed/
race + R276-FULL-SUPERSEDED/PARTIAL + R275-FULL/HEADER + R274-FULL/
PARTIAL + R273/R272/R271 carried-never-re-fold + X265..X283 carries
(V210-silent-on-X-carried; first-hand owed; X284/X285/
X286-unasserted-no-carry) (D4/D5; carries +1 R286-body
+1 R286/R285-triage-file-first-hand +1 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows; FIX-J/
FIX-K/FIX-L/FIX-M-landed + e00-137 narrow further; T2-
residue-accepted + GAP3-n2 per R11-record/V210-§1-concur
never-graded-HERE, substance rides merge round) + FIX-G
amend draft (D7). Apply at next SPEC-MERGE/cert round; no
cert write here.
SPEC-VERIFY-R58-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
