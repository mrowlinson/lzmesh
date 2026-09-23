# SPEC-VERIFY-R54 — v12 carry + drift-reconcile (V206-FULL-345L/Q93-PARTIAL-1ST-353L-latest/R283-ABSENT-1ST/R11-RE-READ-SAME-12TH/X283-carry/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 3/3 HIT
(+1 V206-FULL-345L first-hand NEW graded-as-read; +1 mailbox-
tail-DIRECT first-hand): SPECFINAL-v12.md windowed first-hand
(header L1-29 + S3.7 L300-314 + S5.6 L660-677 + S5.7.e
L777-783 + tail L1354-1363 EOF-confirmed;
1363L; sha256 210edec0e0d027e9ff78154f432bb0b68035effbf35376a
537828e1936cea44b) + SPEC-VERIFY-R53.md full (269L) + DEF2-
CERT-R9 carried via R53 (cert file itself STAYS R9; deltas
§4 only) + VERDICT-R206.md FULL-345L first-hand (HOLD 11/21
0-flips ~98% UNCHANGED-posture; §§1-7 + pooled; posture
ADOPTED wholesale; never-fault; satisfies R53-V206-owed
DIRECT) + MAILBOX.md tail DIRECT (ends L5310 = R53-L5310 +0;
R167 latest STANDS). Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R53 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R53 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+
scratch, appendix) + drift ledger (§2: D1-D7) carried
undisturbed. VERDICT-R181..R205 folds CARRIED via R53 §1/D1
(correct-at-R53, never-re-folded-henceforth); V206-folded-
HERE (V206 correct-at-R54: HOLD 11/21 0-flips ~98% + §§1-7
+ pooled; never-re-folded-henceforth); V207 ABSENT-as-of-
read, owed next. DEF2-CERT-R9 leg table (§§1-5) STANDS; cert
file itself STAYS R9 until a merge round — deltas recorded
in §4 only, never applied here.

## §2 Drift reconcile since R53 (each delta ADOPTED-or-OWED)

D1. V206-FULL-345L first-hand NEW (HOLD 11/21 0-flips ~98%
ADOPTED wholesale UNCHANGED-posture; satisfies R53-V206-
owed DIRECT; §§1-7 + pooled: §1 ENC-R11-RE-READ-SAME-12TH-
135L/R10-latest + §2 Q93-PARTIAL-1ST-353L/Q92-latest +
§3 R282-FULL-1ST-332L/R281-SUPERSEDED + R283-ABSENT-1ST +
§4 mailbox-0-row-ends-L5310 + §5 JUDGMENT-stands + §6
POOLED + §7 RACES-3-open-1-closed-by-filing; growth-never-
a-flip-never-fault; V206 correct-HERE-never-re-folded-
henceforth) + V205-FULL-312L CARRIED via R53 D1 +
V204-314L/V203-315L/V202-325L/V201-296L/V200-311L/V199-
295L/V198-347L/V197-legs/V196-332L/V195..V191/V181..V190
CARRIED via R53 (all correct-at-R53, never-re-fold) —
RECORD, ZERO spec impact. Verdict-never-spec; no clause
touched.
D2. Q93-PARTIAL-1ST-353L verdict-record NEW-first-sight
(V206-§2 first-hand-HERE: 353L-EOF + STATUS-PARTIAL-1-per-
log + B0+RCAL+B1-graded + 336-probes/672-encodes-VALID-0-
ENCFAIL + HUNT37-ladder-9389-9413-intake + 9394-37th-
START-gap37-x5-BREAK + M106->107-stall-x4-ENDS + 9399-
RESET/DCDC-95?/DCID-146?/dcM3-113?/DCDC-96?/dcM3-114?-
intake + race-OPEN-never-fault-never-a-flip; PARTIAL-
never-supersedes-latest; Q93-FULL-or-PARTIAL-2ND owed
next, never-pre-staged; hunter-file still owed, never-
pre-graded-never-faulted) + Q92-FULL-1ST-
1331L verdict-record REMAINS-latest-complete (V206-§2:
1331L-EOF + 1+57+3-clean-sweep + HUNT36-CLOSED + UTIERLAW-
NEW-LAW + 2347/4694 via-adopt; correct-at-R53 first-hand,
never-re-folded-henceforth; V206-ladder concurs) + Q92-
PARTIAL-1ST-430L verdict-record CARRIED-superseded-as-read
(correct-at-R53, never-re-fold; V206-ladder concurs) +
Q91-FULL-RE-READ-SAME-1ST-1246L verdict-record CARRIED-
superseded-as-latest (correct-at-R53 first-hand, never-re-
folded-henceforth; V206-ladder concurs) + Q91-FULL-1ST-
1246L verdict-record CARRIED-superseded-as-read (correct-
at-R53, never-re-folded-henceforth; V206-ladder concurs)
+ Q91-PARTIAL-1ST-455L CARRIED-superseded-as-read
(correct-at-R53, never-re-fold; V206-ladder concurs) + Q90-FULL-1ST-1278L
verdict-record CARRIED-superseded-as-latest (V206-§2:
1278L-EOF + 1+52+3 + 2199/4398 + HUNT34-CLOSED + SPLIT-
8TH/9TH-HIT + RUN9283-mapped; correct-at-R53, never-re-
folded-henceforth; hunter-file still owed, never-pre-
graded-never-faulted) + Q90-PARTIAL-508L + Q89-FULL-
1445L-SUPERSEDED + Q89-PARTIAL-2ND/1ST + Q89-ABSENT-1ST
CARRIED-superseded via R53 (never-re-fold; hunter-files
still owed) + Q88-PARTIAL-3RD-801L CARRIED-latest-read
(V206-§2 concurs; Q88-FULL-retired-by-scope-never-fault)
+ Q88-681L/636L/465L/416L + Q87-FULL-SUPERSEDED + Q87-
PARTIAL + Q86-FULL CARRIED via R53 (never-re-fold) +
Q93-FULL-or-PARTIAL-2ND-scope OWED-
next (HUNT37-close-or-extend + 9394-43RD-RUN? + DCDC-95/
96-confirm + DCID-146-followup + dcM3-113/114-rung-ladder
+ KILLAGE-10TH + RHUNT20 + remaining-batches + followups,
never-pre-staged) — RECORD. Hunter-never-spec; S3.7 C1-
RETRACT (no-34-either-side) unaffected.
D3. ENC-R11-INTERIM-2-RE-READ-SAME-12TH-135L verdict-record
NEW (V206-§1 first-hand-HERE: 135L-EOF + STATUS-INTERIM-
2-SAME + FIX-L-L1-pads + FIX-M-qm-rival-landed-verified-
offline + battery-pending + T2-NEGATIVE-final + PAD-L1-
census-1/1822-s58 + QM-RIVAL-DECIDED-s112-splitter +
predicted-FIXED-1-moves-1 + unit-943-green + R10-READ-
FULL-adopted + R9-baseline + 47740-cells-3958-baseline +
e00-137 + SUB-WONTFIX + QM-GAP3-n2 + mtime-predates-R205-
same-file-same-substance + RESULT-battery-pending-race-
open-never-fault; RE-READ-SAME-never-a-flip; SUPERSEDES
11TH-as-read-SAME-substance; R11-FULL owed next, never-
pre-graded) + R11-RE-READ-SAME-11TH verdict-record
SUPERSEDED-as-read-BY-12TH (correct-at-R53 first-hand,
never-re-fold; V206-ladder concurs) + 10TH/9TH/8TH/7TH/
6TH/5TH/4TH SUPERSEDED-as-read (correct-at-R53 via R53
D3, never-re-fold) + 3RD spec-record CARRIED correct-at-
R53 (verdict-side 7TH..12TH never-read-spec-side-no-
fork-never-fault) + RE-READ-SAME-2ND/1ST + INTERIM-2-1ST
+ INTERIM-76L-3x CARRIED via R53 (never-re-fold) + V206-
§1-ladder concurs adopted-info-only + R10-FULL-1ST-203L REMAINS-latest-
FULL (V206-§1 via-adopt: COMPLETE + FIX-J/FIX-K +
battery-3958 + T2-negative + PAD-L1-confirmed; carried-
never-re-fold) — R10 STILL latest-FULL. Execution-never-
DEF-2-leg; 0 flips. No clause touched.
D4. R282-FULL-1ST-332L verdict-record NEW (V206-§3 first-hand-
HERE: 332L-EOF + STATUS-FULL-per-notes-carry+1-from-R281-
329L + split-0+99-STAGE-1..99 + A278-body-PRESENT-32L-1st-
NEW-CONFIRMED + A277-check-SATISFIED + V200-cited-+1 +
mailbox-L5310-zero-new + queue-5-UNTOUCHED + A279-owed +
race-CLOSED-by-filing-never-a-flip; SUPERSEDES-ABSENT-
as-read + SUPERSEDES-R281-as-latest; R282 correct-HERE-
never-re-folded-henceforth; triage-file still owed) + R283-ABSENT-1ST verdict-record
NEW-first-sight (V206-§3 first-hand-HERE: no-REFRESH283-
NOTES-file-as-of-read + NEVER-PRE-GRADE-per-rule-(b) +
R282-FULL-1ST-IS-latest + A279-body-or-1st-owed + A278-
check-owed-next-audit + A277-full-cycle + R252/3/4-
carries + queue-5 + race-open-owed-never-fault-never-a-
flip; ABSENT-first-sight-never-a-flip-never-a-fault;
R283-body-or-header-or-partial owed next, never-pre-
staged) + R282-ABSENT-1ST CARRIED-superseded-as-read-BY-
FULL-1ST (correct-at-R53 first-hand, never-re-fold; V206-
ladder concurs) + R281-FULL-1ST-329L CARRIED-superseded-as-latest-
BY-R282-FULL (correct-at-R53: 329L + 0+98 + A277-1st-
NEW; never-re-fold; V206-ladder concurs) + R281-ABSENT-
1ST CARRIED-superseded-as-read + R280-FULL-1ST-326L
CARRIED-superseded-as-latest (correct-at-R53, never-re-
fold; triage-file still owed) + R280-ABSENT-1ST CARRIED-
superseded-as-read + R279-FULL-1ST-323L CARRIED-
superseded-as-latest (correct-at-R53, never-re-fold;
triage-file still owed) + R279-
ABSENT-2ND/1ST + R278-FULL-1ST-320L-SUPERSEDED-as-latest
+ R278-ABSENT-1ST + R277-FULL-confirmed + R277-race +
R276-FULL-SUPERSEDED/PARTIAL + R275-FULL/HEADER + R274-
FULL/PARTIAL + R273/R272/R271-FULL-SUPERSEDED CARRIED
via R53 (never-re-fold; triage-files still owed, never-
pre-graded) + R283-body-owed-next (first-sight + A279-
body-or-1st + A278-check + A277-full-cycle + R252/3/4-
carries + queue-5 + Split-count + Gaps-ride, never-pre-
staged) — RECORD. Triage-substance never graded here.
No spec impact.
D5. X283-filed CARRY (brief-asserted via R53 D5 correct-at-
R53; first-hand confirm still owed, never-pre-graded-
never-faulted; V206 silent-on-X — silence-never-a-fault-
never-a-supersede) + X282-filed carry + X281-filed carry
+ X280-filed carry + X279-filed carry + X278-filed carry
+ X277-filed carry + X276/X275/X274/X273/X272/X271/X270/
X269/X268/X267/X265/X266 carries (all via R53 D5; X-
folds owed next, never-pre-graded). Nothing asserted or
graded spec-side.
D6. Mailbox tail DIRECT ends-L5310 — ADOPTED 0-row delta vs
R53 D6. Cite: file ends L5310 = R53 D6 L5310 (+0); R167
closes A181/P119/R132 + A182-scope-owed, triage-verify
splits 3+0, no spec-query answers, no 34-content; V206-§4
concurs ends-L5310 + R167-latest + G21-96/20-STANDS
adopted-info-only-never-re-fold. ZERO spec impact.
D7. Carried OWED (substance narrowed, none landed spec-side):
FIX-F v3 A4 limit rule (spec-candidate incl scope question;
T1 RULE-FOUND+LANDED per R9-FULL: FIX-I PM-(w,idx) tie-break
37/37 + preservation-fuzz zero-non-tie + FIXED-36 exact-
predicted; T2 NEGATIVE-final per R11-record (bit-lane-replica
+ new-seed-corpus + movers exhausted, residue accepted —
exec-record-only-never-graded-HERE; V206-§1 concurs T2-NO-
LAND-final-355-labels adopted-info-only); A4b qm rule
CORRECTED-by-FIX-M per R11-record (mf6>=9 splitter-s112;
landed-exec-side; V206-§1 concurs FIX-M-landed-battery-
pending adopted-info-only); R11-QM-GAP3 n2 residue noted
(V206-§1 concurs QM-GAP3-n2); A4b 3-cell residue CLOSED-by-
FIX-K: qm-UP5-gap45-mf3-rule 5-flips; K1 resolved-by-T1 no-
gate-edit; s08/s22 ±1B residue CLOSED-by-FIX-J: qm-M4-gap1-
UP 3-flips + byte-identical; e00 142->137 (V206-§1 concurs
e00-137 adopted-info-only)) + FIX-G phantom-zero degenerate
meta (cleanest single amend candidate; R5-A5 CLOSED). FIX-H
enc-lane-only (emit pads), no spec text implicated. FIX-J/K/L/M
enc-lane LANDED (exec-side, never spec text). All ride next
SPEC-APPLY/merge round; nothing new forces an amend this round.

## §3 R54 verify ledger

v12 text UNCHANGED since R53 (first-hand windowed: 1363L EOF,
sha256 210edec0e0d027e9ff78154f432bb0b68035effbf35376a
537828e1936cea44b, header L1-29 dual-merge identity, S3.7
L300-314 superset + 3+31-notation gloss, S5.6 L660-677 pool
(519/500 POOL-CONFIRMED + 56 band cleans), S5.7.e L777-783
scratch (E00/E01/E05/E09 + 0x4000-iff-level>1), C-NEW1/C-NEW2 tail — all intact).
canonical-hash: sha256 210edec0e0d027e9ff78154f432bb0b68035effbf35376a537828e1936cea44b
canonical-len: 1363L EOF-confirmed (SPECFINAL-v12.md sole canonical)
No clause contradicted by any drift item (D1-D6 record-only;
D7 candidates additive-only, decoder clauses unaffected).
v12 REMAINS canonical. Gaps carried from R53 §3 (Q28 §8 .need
gates; V8-internal tension; App-E sequence gaps; R63-pin-95
re-grade; formal-grade FULL-SATISFIED R37 by head-to-EOF read,
windowed-reconfirm this round) + carried: D7-scope question +
D7-amend draft both ride next merge round; V207 rides verdict
lane; Q93-FULL-or-PARTIAL-2ND-scope + Q93/Q92/Q91/Q90/Q89-file-
confirm + Q88-retired-scope ride probe lane; R283-body rides
triage lane; R11-FULL + battery-failset-diff ride enc lane.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-PARTIAL-first-sight: Q93-PARTIAL-1ST 353L NEW
(V206-§2 first-hand-HERE: PARTIAL-1 + B0+RCAL+B1 + 336/
672-VALID + HUNT37-ladder + 9394-37th-START + RESET/DCDC/
DCID/dcM3-intake; race-OPEN-never-fault; PARTIAL-never-
supersedes-latest; Q93-FULL-or-2ND owed next; hunter-file
still owed) + Q92-FULL-1ST-1331L REMAINS-
latest-complete (correct-at-R53; V206-ladder concurs;
never-re-fold) + Q92-PARTIAL-430L + Q91-FULL-RE-READ-SAME-1246L +
Q91-FULL-1ST + Q91-PARTIAL-455L CARRIED-superseded (never-
re-fold) + Q90-FULL-1278L CARRIED-superseded-as-latest
(correct-at-R53; hunter-file still owed) + Q90-PARTIAL-
508L + Q89-FULL-SUPERSEDED + Q89-PARTIAL-2ND/1ST + Q89-
ABSENT-1ST carried-never-re-fold + Q88-PARTIAL-3RD-801L
CARRIED-latest-read (Q88-FULL-retired-by-scope) + Q88-
681L/636L/465L/416L + Q87-FULL-SUPERSEDED + Q87-PARTIAL
+ Q86-FULL carried (D2; carries +1 Q93-scope +1 file-
confirm +1 Q88-retired-scope).
CD2. Verdict posture: V206-FULL 345L HOLD 11/21 0-flips ~98%
ADOPTED wholesale NEW (posture-UNCHANGED; satisfies R53-
V206-owed DIRECT; §§1-7+pooled; 3-open-1-closed-never-
fault; growth-never-a-flip; correct-HERE-never-re-fold) +
V205-312L/V204-314L/V203-315L/V202-325L/V201-296L/
V200-311L/V199-295L/V198-347L/V197-legs/V196-332L/
V195..V191/V181..V190 CARRIED via R53-never-re-fold (D1;
carries V207-owed). NO HOLD→GO shift: HOLD 11/21 0-flips
~98% UNCHANGED vs R53 — CERT STAYS R9.
CD3. ENC ledger: R11-RE-READ-SAME-12TH 135L NEW (V206-§1
first-hand-HERE: INTERIM-2-SAME + FIX-L/M-landed-verified-
offline + battery-pending + T2-NEGATIVE + GAP3-n2 + e00-
137 + same-file-same-substance; race-open-never-faulted;
SUPERSEDES 11TH-as-read; R11-FULL owed next, never-pre-
graded) + 11TH SUPERSEDED-as-read-BY-12TH (correct-at-
R53; never-re-fold) + 10TH..4TH SUPERSEDED-as-read +
3RD-spec-record + 2ND/1ST + INTERIM-2-1ST + INTERIM-76L-
3x carried-never-re-fold + ladder concurs + R10-FULL-1ST
203L REMAINS-latest-FULL (D3).
CD4. Triage-FULL-first-sight + ABSENT-first-sight: R282-FULL-
1ST 332L NEW (V206-§3: FULL + 0+99 + STAGE-1..99 + A278-
1st-NEW-CONFIRMED + race-CLOSED-by-filing-never-a-flip;
SUPERSEDES-ABSENT-as-read + SUPERSEDES-R281-as-latest;
R282 correct-HERE; triage-file still owed) + R283-
ABSENT-1ST NEW (V206-§3: no-file + NEVER-PRE-GRADE +
R282-IS-latest; race-OPEN-owed-never-fault-never-a-flip;
R283-body owed next, never-pre-staged) + R282-ABSENT-1ST
CARRIED-superseded-as-read + R281-FULL-329L CARRIED-
superseded-as-latest + R281-ABSENT-1ST + R280-FULL-326L
CARRIED-superseded-as-latest + R280-ABSENT-1ST + R279-
FULL-323L CARRIED-superseded-as-latest (all correct-at-
R53; triage-files still owed) + R279-ABSENT-2ND/1ST + R278-
FULL-SUPERSEDED/ABSENT-1ST + R277-FULL-confirmed/race +
R276-FULL-SUPERSEDED/PARTIAL + R275-FULL/HEADER + R274-
FULL/PARTIAL + R273/R272/R271 carried-never-re-fold +
X265..X283 carries (V206-silent-on-X-carried; first-hand
owed) (D4/D5; carries +1 R283-first-sight +1 R283/R282-
triage-file-first-hand +1 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows; FIX-J/
FIX-K/FIX-L/FIX-M-landed + e00-137 narrow further; T2-
residue-accepted + GAP3-n2 per R11-record/V206-§1-concur
never-graded-HERE, substance rides merge round) + FIX-G
amend draft (D7). Apply at next SPEC-MERGE/cert round; no
cert write here.
SPEC-VERIFY-R54-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
