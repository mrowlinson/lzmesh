# SPEC-VERIFY-R51 — v12 carry + drift-reconcile (V203-FULL-315L/Q91-RE-READ-SAME-1ST-1246L-latest/R281-ABSENT-1ST/R11-RE-READ-SAME-9TH/X283-carry/mailbox)

Date: 2026-09-18. Clerk: spec lane (read_file only; no base
search; no main LZMESH; no evidence; no .c). Inputs 3/3 HIT
(+1 V203-FULL-315L first-hand NEW graded-as-read; +1 mailbox-
tail-DIRECT first-hand): SPECFINAL-v12.md windowed first-hand
(header L1-29 + S3.7 L300-314 + S5.6 L660-677 + S5.7.e
L777-783 + tail L1354-1363 EOF-confirmed;
1363L; sha256 210edec0e0d027e9ff78154f432bb0b68035effbf35376a
537828e1936cea44b) + SPEC-VERIFY-R50.md full (256L) + DEF2-
CERT-R9 carried via R50 (cert file itself STAYS R9; deltas
§4 only) + VERDICT-R203.md FULL-315L first-hand (HOLD 11/21
0-flips ~98% UNCHANGED-posture; §§1-7 + pooled; posture
ADOPTED wholesale; never-fault; satisfies R50-V203-owed
DIRECT) + MAILBOX.md tail DIRECT (ends L5310 = R50-L5310 +0;
R167 latest STANDS). Writes 1/1: this file. No commits.

## §1 Basis ADOPTED wholesale (no re-grade)

v12 CERTIFIED canonical sole v9-successor (R9 §1 via R50 §1);
v10+v11 SUPERSEDED merge-inputs-only. VERIFY-R50 checks (§3:
1363L, header, S3.7 superset, S5.6 pool, S5.7 battery77+
scratch, appendix) + drift ledger (§2: D1-D7) carried
undisturbed. VERDICT-R181..R202 folds CARRIED via R50 §1/D1
(correct-at-R50, never-re-folded-henceforth); V203-folded-
HERE (V203 correct-at-R51: HOLD 11/21 0-flips ~98% + §§1-7
+ pooled; never-re-folded-henceforth); V204 ABSENT-as-of-
read, owed next. DEF2-CERT-R9 leg table (§§1-5) STANDS; cert
file itself STAYS R9 until a merge round — deltas recorded
in §4 only, never applied here.

## §2 Drift reconcile since R50 (each delta ADOPTED-or-OWED)

D1. V203-FULL-315L first-hand NEW (HOLD 11/21 0-flips ~98%
ADOPTED wholesale UNCHANGED-posture; satisfies R50-V203-
owed DIRECT; §§1-7 + pooled: §1 ENC-R11-RE-READ-SAME-9TH-
135L/R10-latest + §2 Q91-FULL-RE-READ-SAME-1ST-1246L/Q91-
latest + §3 R281-ABSENT-1ST/R280-latest + §4 mailbox-0-row-
ends-L5310 + §5 JUDGMENT-stands + §6 POOLED + §7 RACES-2-
open-1-stays-closed; growth-never-a-flip-never-fault;
V203 correct-HERE-never-re-folded-henceforth) + V202-FULL-
325L record CARRIED via R50 D1 (correct-at-R50, never-re-
folded-henceforth) + V201-FULL-296L + V200-FULL-311L +
V199-FULL-295L + V198-347L + V197-legs records CARRIED via
R50 (correct-at-R50, never-re-fold) + V196-FULL-332L +
V195/V194/V193/V192/V191/V181..V190 records CARRIED via
R50 (never-re-fold) — RECORD, ZERO spec impact. Verdict-
never-spec; no clause touched.
D2. Q91-FULL-RE-READ-SAME-1ST-1246L verdict-record NEW-first-
read (V203-§2 first-hand-HERE: 1246L-EOF + STATUS-FULL-SAME-
per-log + 1+54+3-clean-sweep + HUNT35-CLOSED-9320-gap37-x3
+ RUN9320-mapped-41ST-x4 + 2163/4326-0-ENCFAIL + NEGSAV-2ND-
HIT + FIRE-HIT-x2 + SPLIT-10TH/11TH-HIT + SINGLETON-12TH+
13TH-HIT + AT20-25-CLOSED-x3 + AT-27TH + DROPGATE-x26-quint-
x5 + DCDC-x3-n90 + dcM3-x1-n109 + DCID-x1-n142 + RVAL41/
RMAT42/P2GEN19 + KVAL-FF-only-CLOSED + KILLAGE-CONTESTED-x6
+ GATEVAL-AT-stable-x10Q + RATIO-mfloor-.1132 + S6S7-carried-
adopted; race-stays-CLOSED-never-fault-never-a-flip;
SUPERSEDES-FULL-1ST-as-read-SAME-substance-never-a-flip;
Q92-scope owed next, never-pre-staged; hunter-file first-
hand still owed — outside READ-ALLOW, never-pre-graded-
never-faulted) + Q91-FULL-1ST-1246L verdict-record
SUPERSEDED-as-read-BY-RE-READ-SAME-1ST (correct-at-R50
first-hand, never-re-folded-henceforth; V203-ladder concurs)
+ Q91-PARTIAL-1ST-455L verdict-record SUPERSEDED-as-read
(correct-at-R50 via R50 D2, never-re-folded-henceforth;
V203-ladder concurs) + Q90-FULL-1ST-1278L verdict-record
REMAINS-superseded-as-latest-BY-Q91-FULL (V203-§2: 1278L-
EOF + 1+52+3 + 2199/4398 + HUNT34-CLOSED + SPLIT-8TH/9TH-HIT
+ RUN9283-mapped + DCID-x4/DCDC-x4/dcM3-x2 + DROPGATE-x24 +
GATEVAL-stable-x9Q; correct-at-R50, never-re-folded-
henceforth; hunter-file still owed, never-pre-graded-never-
faulted) + Q90-PARTIAL-1ST-508L + Q89-FULL-1ST-1445L +
Q89-PARTIAL-2ND-834L/1ST-580L + Q89-ABSENT-1ST records
CARRIED-superseded via R50 (never-re-fold; hunter-files
still owed, never-pre-graded) + Q88-PARTIAL-3RD-801L
verdict-record CARRIED-latest-read (V203-§2 ladder concurs
§R194: 801L-EOF + RUN9209-C/D + RUN9173-E + HUNT33-TOE-
UNGRADED + XCHK88 + MIXED; Q88-FULL-never-sighted-retired-
by-Q91-FULL-scope-only-never-fault; PARTIAL-never-
supersedes) + Q88-681L/636L/465L/416L + Q87-FULL-1341L-
SUPERSEDED + Q87-PARTIAL + Q86-FULL records CARRIED via R50
(never-re-fold) + Q92-scope OWED-next (RUNLEN-42ND-close +
HUNT36-vote-batches + STALLSTEP-107?-decide + SPLIT-12TH-
confirm + DCID143?/DCDC91/92?-confirms + NEGSAV3?/FIRE30?/
dcM3-110?-confirms + SINGLETON-14TH + DROPGATE-27TH +
KILLAGE-9TH-watch + followups, never-pre-staged) — RECORD.
Hunter-never-spec; S3.7 C1-RETRACT (no-34-either-side)
unaffected.
D3. ENC-R11-INTERIM-2-RE-READ-SAME-9TH-135L verdict-record NEW
(V203-§1 first-hand-HERE: 135L-EOF + STATUS-INTERIM-2-SAME
+ FIX-L-L1-pads + FIX-M-qm-rival + verified-offline +
battery-pending + T2-NEGATIVE-final + PAD-L1-census-1/1822-
s58 + QM-RIVAL-DECIDED-s112 + predicted-FIXED-1-moves-1 +
unit-943-green + 47740-cells-3958-baseline + e00-137 + SUB-
WONTFIX + QM-GAP3-n2 + RESULT-battery-pending-race-open-
never-fault; RE-READ-SAME-never-a-flip; SUPERSEDES 8TH-as-
read-SAME-substance; R11-FULL owed next, never-pre-graded)
+ R11-RE-READ-SAME-8TH verdict-record SUPERSEDED-as-read-
BY-9TH (correct-at-R50 first-hand, never-re-folded-
henceforth; V203-ladder concurs) + 7TH/6TH/5TH/4TH verdict-
records SUPERSEDED-as-read (correct-at-R50 via R50 D3,
never-re-folded-henceforth) + 3RD spec-record CARRIED
correct-at-R50 (first-hand R46/R47 D3; verdict-side 4TH..
9TH never-read-spec-side-no-fork-never-fault) + RE-READ-
SAME-2ND/1ST + INTERIM-2-135L-1ST + INTERIM-76L-3x records
CARRIED via R50 (never-re-fold) + V203-§1-ladder concurs
adopted-info-only-never-re-fold (R10-chain-§R190..§R184 +
R9-FULL-§R177 + R8/R7/R6-FULL) + R10-FULL-1ST-203L REMAINS-
latest-FULL (V203-§1 via-adopt: COMPLETE + FIX-J-qm-M4 +
FIX-K-qm-UP5 + battery-3958 + T2-negative + PAD-L1-
confirmed; carried-never-re-fold) — R10 STILL latest-FULL.
Execution-never-DEF-2-leg; 0 flips. No clause touched.
D4. R281-ABSENT-1ST verdict-record NEW-first-read (V203-§3
first-hand-HERE: file-absent-as-of-read + triage-fresh-or-
flight + race-open-never-fault-never-pre-grade-never-a-flip;
R281-body-or-header-or-partial owed next, never-pre-staged;
triage-file first-hand still owed — outside READ-ALLOW,
never-pre-graded-never-faulted) + R280-FULL-1ST-326L
verdict-record REMAINS-latest-complete (V203-§3 via-adopt:
326L-EOF + 0+97 + STAGE-1..97 + A276-1st-NEW-CONFIRMED +
A275-record-check-SATISFIED + V198-cited-+1 + mailbox-L5310-
zero-new-carry + queue-5-UNTOUCHED; correct-at-R50, never-
re-folded-henceforth; triage-file still owed, never-pre-
graded-never-faulted) + R280-ABSENT-1ST verdict-record
CARRIED-superseded-as-read (correct-at-R50 via R50 D4,
never-re-folded-henceforth; V203-ladder concurs) + R279-
FULL-1ST-323L verdict-record CARRIED-superseded-as-latest-
BY-R280-FULL (correct-at-R50 via R50 D4, never-re-folded-
henceforth; triage-file still owed, never-pre-graded-never-
faulted) + R279-ABSENT-2ND/1ST + R278-FULL-1ST-320L-
SUPERSEDED-as-latest + R278-ABSENT-1ST + R277-FULL-verdict-
confirmed + R277-race + R276-FULL-SUPERSEDED + R276-PARTIAL
+ R275-FULL/HEADER + R274-FULL/PARTIAL + R273/R272/R271-FULL
SUPERSEDED records CARRIED via R50 (never-re-fold; triage-
files still owed, never-pre-graded) + R281-body-owed-next
(body-or-header-or-partial-first-sight + A277-body-or-1st +
A276-record-check + A275-full-cycle + R253/R254/R255-carries
+ queue-5 + Split-count, never-pre-staged) — RECORD.
Triage-substance never graded here. No spec impact.
D5. X283-filed CARRY (brief-asserted via R50 D5 correct-at-R50;
first-hand confirm still owed, never-pre-graded-never-
faulted; V203 silent-on-X — silence-never-a-fault-never-a-
supersede) + X282-filed carry + X281-filed carry + X280-
filed carry + X279-filed carry + X278-filed carry + X277-
filed carry + X276/X275/X274/X273/X272/X271/X270/X269/
X268/X267/X265/X266 carries (all via R50 D5; X-folds owed
next, never-pre-graded). Nothing asserted or graded
spec-side.
D6. Mailbox tail DIRECT ends-L5310 — ADOPTED 0-row delta vs
R50 D6. Cite: file ends L5310 = R50 D6 L5310 (+0); R167
closes A181/P119/R132 + A182-scope-owed, triage-verify
splits 3+0, no spec-query answers, no 34-content; V203-§4
concurs ends-L5310 + R167-latest + G21-96/20-STANDS
adopted-info-only-never-re-fold. ZERO spec impact.
D7. Carried OWED (substance narrowed, none landed spec-side):
FIX-F v3 A4 limit rule (spec-candidate incl scope question;
T1 RULE-FOUND+LANDED per R9-FULL: FIX-I PM-(w,idx) tie-break
37/37 + preservation-fuzz zero-non-tie + FIXED-36 exact-
predicted; T2 NEGATIVE-final per R11-record (bit-lane-replica
+ new-seed-corpus + movers exhausted, residue accepted —
exec-record-only-never-graded-HERE; V203-§1 concurs T2-NO-
LAND-final-355-labels adopted-info-only); A4b qm rule
CORRECTED-by-FIX-M per R11-record (mf6>=9 splitter-s112;
landed-exec-side; V203-§1 concurs FIX-M-landed-battery-
pending adopted-info-only); R11-QM-GAP3 n2 residue noted
(V203-§1 concurs QM-GAP3-n2); A4b 3-cell residue CLOSED-by-
FIX-K: qm-UP5-gap45-mf3-rule 5-flips; K1 resolved-by-T1 no-
gate-edit; s08/s22 ±1B residue CLOSED-by-FIX-J: qm-M4-gap1-
UP 3-flips + byte-identical; e00 142->137 (V203-§1 concurs
e00-137 adopted-info-only)) + FIX-G phantom-zero degenerate
meta (cleanest single amend candidate; R5-A5 CLOSED). FIX-H
enc-lane-only (emit pads), no spec text implicated. FIX-J/
FIX-K/FIX-L/FIX-M enc-lane LANDED (exec-side, never spec
text). All ride next SPEC-APPLY/merge round; nothing new
forces an amend this round.

## §3 R51 verify ledger

v12 text UNCHANGED since R50 (first-hand windowed: 1363L EOF,
sha256 210edec0e0d027e9ff78154f432bb0b68035effbf35376a
537828e1936cea44b, header L1-29 dual-merge identity, S3.7
L300-314 superset + 3+31-notation gloss, S5.6 L660-677 pool
(519/500 POOL-CONFIRMED + 56 band cleans), S5.7.e L777-783
scratch (E00/E01/E05/E09 + 0x4000-iff-level>1), C-NEW1/C-NEW2
tail L1359-1363 — all intact). No clause contradicted by any
drift item (D1-D6 record-only; D7 candidates additive-only,
decoder clauses unaffected). v12 REMAINS canonical. Gaps
carried from R50 §3 (Q28 §8 .need gates; V8-internal tension;
App-E sequence gaps; R63-pin-95 re-grade; formal-grade FULL-
SATISFIED R37 by head-to-EOF read, windowed-reconfirm this
round) + carried: D7-scope question + D7-amend draft both ride
next merge round; V204 rides verdict lane; Q92-scope + Q91/
Q90/Q89-file-confirm + Q88-retired-scope ride probe lane;
R281-body rides triage lane; R11-FULL + battery-failset-diff
ride enc lane.

## §4 Cert-delta section (recorded only; CERT stays R9)

CD1. Hunter-RE-READ-SAME: Q91-FULL-RE-READ-SAME-1ST 1246L NEW
(V203-§2 first-hand-HERE: STATUS-FULL-SAME-per-log + 1+54+3
+ HUNT35-CLOSED + RUN9320-41ST + 2163/4326; race-stays-
CLOSED-never-fault-never-a-flip; SUPERSEDES-FULL-1ST-as-
read-SAME-substance; hunter-file still owed) + Q91-FULL-1ST-
1246L SUPERSEDED-as-read-BY-RE-READ-SAME-1ST (correct-at-
R50; never-re-fold) + Q91-PARTIAL-1ST-455L SUPERSEDED-as-
read + Q90-FULL-1ST-1278L REMAINS-superseded-as-latest-BY-
Q91-FULL (correct-at-R50, never-re-fold; hunter-file still
owed) + Q90-PARTIAL-1ST-508L + Q89-FULL-1ST-1445L-
SUPERSEDED + Q89-PARTIAL-2ND/1ST + Q89-ABSENT-1ST carried-
never-re-fold + Q88-PARTIAL-3RD-801L CARRIED-latest-read
(Q88-FULL-retired-by-scope-only) + Q88-681L/636L/465L/416L
+ Q87-FULL-SUPERSEDED + Q87-PARTIAL + Q86-FULL carried (D2;
carries +1 Q91/Q90/Q89-file-confirm +1 Q92-scope +1 Q88-
retired-scope).
CD2. Verdict posture: V203-FULL 315L HOLD 11/21 0-flips ~98%
ADOPTED wholesale NEW (posture-UNCHANGED; satisfies R50-
V203-owed DIRECT; §§1-7+pooled; 2-races-open-1-stays-closed-
never-fault; growth-never-a-flip; correct-HERE, never-re-
folded-henceforth) + V202-FULL-325L-record + V201-FULL-296L/
V200-FULL-311L/V199-FULL-295L/V198-347L/V197-legs +
V196-FULL-332L/V195/V194/V193/V192/V191/V181..V190-records
CARRIED via R50-never-re-fold (D1; carries V204-owed). NO
HOLD→GO shift: posture HOLD 11/21 0-flips ~98% UNCHANGED vs
R50 — CERT STAYS R9.
CD3. ENC ledger: R11-RE-READ-SAME-9TH 135L verdict-record NEW
(V203-§1 first-hand-HERE: INTERIM-2-SAME + FIX-L/M +
battery-pending + T2-NEGATIVE + GAP3-n2; race-open-never-
faulted; SUPERSEDES 8TH-as-read; R11-FULL owed next,
never-pre-graded) + 8TH SUPERSEDED-as-read-BY-9TH (correct-
at-R50 first-hand; never-re-fold) + 7TH/6TH/5TH/4TH
SUPERSEDED-as-read + 3RD-spec-record + 2ND/1ST + INTERIM-
2-1ST + INTERIM-76L-3x carried-never-re-fold + ladder
concurs adopted-info-only + R10-FULL-1ST 203L COMPLETE
REMAINS-latest-FULL (R10 STILL latest) (D3).
CD4. Triage-first-read: R281-ABSENT-1ST NEW (V203-§3 first-hand-
HERE: file-absent + triage-fresh-or-flight + race-open-
never-fault-never-pre-grade-never-a-flip; R281-body owed
next, never-pre-staged; triage-file still owed) + R280-FULL-
1ST-326L REMAINS-latest-complete (V203-§3 via-adopt: 326L-
EOF + 0+97 + STAGE-1..97 + A276-1st-NEW-CONFIRMED; correct-
at-R50, never-re-fold; triage-file still owed) + R280-
ABSENT-1ST CARRIED-superseded-as-read (correct-at-R50;
never-re-fold) + R279-FULL-1ST-323L CARRIED-superseded-as-
latest-BY-R280-FULL (correct-at-R50, never-re-fold; triage-
file still owed) + R279-ABSENT-2ND/1ST + R278-FULL-
SUPERSEDED + R278-ABSENT-1ST + R277-FULL-verdict-confirmed
+ R277-race + R276-FULL-SUPERSEDED + R276-PARTIAL + R275-
FULL/HEADER + R274-FULL/PARTIAL + R273/R272/R271 carried-
never-re-fold + X265..X283 carries (V203-silent-on-X-
carried; first-hand owed) (D4/D5; carries +1 R281-first-
sight +1 R280/R279-triage-file-first-hand +1 X).
CD5. Mailbox EOF: R167 L5310 UNCHANGED, +0 triage-only (D6).
CD6. OWED still: FIX-F scope question (T1-landed narrows; FIX-J/
FIX-K/FIX-L/FIX-M-landed + e00-137 narrow further; T2-
residue-accepted + GAP3-n2 per R11-record/V203-§1-concur
never-graded-HERE, substance rides merge round) + FIX-G
amend draft (D7). Apply at next SPEC-MERGE/cert round; no
cert write here.
SPEC-VERIFY-R51-CLOSED. DEF2-CERT-R9-CARRIED (deltas §4).
