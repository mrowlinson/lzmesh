# VERDICT-R47 — Q33-FOLD + HOST-DEAD-PIN + P95-FOLD + ZERO-NEW (R46-basis; 11/21 HOLD, DEF-2-EXTENDED, ~98%)

Date: 2026-09-18. Wall: verdict-lane. Reads (4 slots,
4 hit + 0 absent): VERDICT-R46.md full DIRECT
(R46: 11/21 HOLD 0-flips ~98%; Q32-fold + Q33-
scope-slot-1st + rig-pin-STANDS + P93-fold +
mailbox-R137-NEW + INSERT-third-witness + R130-
DUPLICATE-OPEN; ends-L5200-there) + U34-Q33-LOG.
md full DIRECT (59L: SMOKE-FAIL + RIG-PATH-
RECORDED + 7-cell-0/7-clean-7/7-CONTAM +
COMPrESSION-typo-note; 0 oracle verdicts) +
PUBLISH-R95.md full DIRECT (54L: P95 NO-GO 0-
flips-vs-P94; P94-adopted + R91-docket-112L +
mailbox-zero-new-R136-latest; ends-L5197-there)
+ MAILBOX.md tail DIRECT (L5199-5200: R137-row
still-latest + file-ends-L5200; ZERO-new-vs-
R46). Coordinator second-witness (via brief:
direct-ctypes host-death CONFIRM encode/decode
->0 + 4-alg-constants-refused; constants-header
check pending, 4-sweep-makes-wrong-constant-
unlikely) folded §2 as pin evidence. FORBID
honored: no base search, no main LZMESH, no
evidence, no .c. No commits.

Basis: R46 11/21 + DEF-2-EXTENDED + CERT-R3-
READ + T5-R1-LIFTED + PROBE-REPRODUCIBILITY-
pin ADOPTED whole. THIS round grades DIRECT-
IN-WALL: Q33-fold + Q33-slot-RETIRE + RIG-
PATH-GRANT-SATISFIED + ORACLE-HOST-DEAD-pin-
NEW + Q-LANE-PARKED-NEW + P95-fold + mailbox-
zero-new-intake (R137-latest-STANDS + R130-
DUPLICATE-carry + R136-supersede-carry) +
#109-carry + #107-carry + G21-80/20-HOLDS.
R46 carried (never re-graded). Bodies out-of-
wall graded carry-fidelity + cross-convergence
ONLY. Zero new hunter emission legs (carry-
fold round; Q33 ran 0 oracle verdicts; smoke
FAILED).

## 1. Q33-FOLD (hunter-lane record, 0 oracle verdicts)

Q33-FILED (59L DIRECT): SMOKE-FAIL + RIG-PATH-
RECORDED + 7-CELL-POOL-CLASSIFICATION. Three
parts, each face-value:

(a) RIG RECORD §0 (closes Q31/Q32 record gap —
PERMANENT): path `/Users/mrowlinson/Projects/
LZMESH-cleanroom/tmp/queryprobe/oq.py`; pure-
python ctypes dlopen of `/usr/lib/
libcompression.dylib` (no lzmesh_oracle
binary; none needed); API `oq.decode(blob,
alg,cap)->(ret,out)` + `oq.verdict(blob,alg,
raw_len)->(status,ret,out)` + `oq.encode(data,
alg)->bytes|None`; `COMPrESSION_*` typo note
(lowercase-r; use literal alg ids LZ4=0 /
ZLIB=5 or exact spelling); CANONICAL
INVOCATION filed verbatim (cwd tmp/queryprobe
+ argv python3-c + import-oq + smoke call
`oq.verdict(zlib.compress(b"Q33-smoke"),5,8)`
stdlib-zlib zero-repo-contact). Q32 3-part ask
(a)+(b)+(c) ANSWERED whole. RIG-PATH-GRANT
SATISFIED-HERE (see §2). Q31 RIG-PATH-
UNRECORDED RETIRED (superseded-by-recorded-
path); Q32 RIG-TRACE-ABSENT SUPERSEDED (trace
now filed; Q32-correct-at-Q32 stands).
Invocation-filing rule SATISFIED-this-round
(verbatim invocation + path + version-host
Darwin-27.0.0-arm64 filed).
(b) SMOKE §1: FAIL (rig non-functional on this
host). import-oq OK (dlopen raises nothing) +
verdict callable shape OK — but oracle dead:
`verdict(zlib17B,5,8)` → `('refused',0,b'')`
(known-good, expect ok/8); hand-framed LZ4
→ `('refused',0,b'')`; `oq.encode` → None;
raw ctypes (untyped + typed restype/argtypes)
decode → 0; bare `CDLL("libcompression.
dylib")` → 0. ROOT CAUSE: `ls /usr/lib/
libcompression.dylib` → ENOENT; dlopen
succeeds via shared-cache but every call
ret 0. IMPACT filed: no oracle verdicts
obtainable from this host via oq rig until
dylib resolved; Q31/Q32 verdict cells (if
any) need re-proof on healthy host.
Q33-correct-at-Q33. 0 oracle verdicts (same
as Q30/Q31/Q32; no fabrication).
(c) 7-CELL CLASSIFICATION §3 (pool-axis record,
never verdict-item): Q29 tc7 framing
candidates under TWIN pool rule (clean IFF
nff<=1, nff = post-u32 block[9:bo] ff-count):
tc7=0..5 nff=5 CONTAM ×6 + tc7=6 nff=3
CONTAM ×1. RESULT 0/7 clean, 7/7 CONTAM
(nearest tc7=6 nff=3). Pool rule is pre-
oracle partition; Q29 oracle axis (REFUSE×6
+ AMBIG×1) SEPARATE — no conflict, no re-
grade claimed. tc7 contributes ZERO clean-
pool members (consistent with Q29-hunt
docket: tc7+nff1 = combined lanes, not clean
hits). SELECT-grade ≥500-scale band-pool
still owed hunter lane (now rides re-smoke).

Fold consequences: (a) Q28/Q29 probe-backed
results STAND UNFLIPPED (smoke-FAIL refutes
nothing; 0 oracle verdicts cannot refute; see
§2 pin); (b) RIG-PATH-GRANT SATISFIED (Q32-
ask answered; coordinator/parent sibling-
resolution no longer owed); (c) Q29-hunt-OPEN
+ Q30-Legs-A+B-staged + Q31-bonus carried,
now ride HEALTHY-HOST re-smoke (Q-lane
parked §2); (d) Q33-scope-slot-1st RETIRED
(body landed; never cite slot-OPEN); (e) NO
wall-breach flag (record failure + pool
record, face-value). Net-0 on grades.

## 2. PINS — REPRODUCIBILITY-ADVANCED + ORACLE-HOST-DEAD-NEW + Q-LANE-PARKED-NEW

PROBE-REPRODUCIBILITY pin ADVANCED (not
retired): (i) NO-FLIP-WITHOUT-REFUTATION
STANDS (every probe-backed grade/number
STANDS; smoke-FAIL = RECORD outcome, never
evidence); (ii) RIG-PATH-GRANT SATISFIED-
HERE (Q33-§0 answers Q32-ask whole; struck
from owed); (iii) INVOCATION-FILING RULE
satisfied-this-round, stays LIVE for future
probe rounds (audit-lane enforces); (iv)
retirement now rides HEALTHY-HOST re-smoke +
granted-round + audit-check, never self-
retired.

ORACLE-HOST-DEAD pin NEW (doubly-witnessed):
(W1) Q33-§1 DIRECT (6 failing legs + ENOENT
root cause + host string); (W2) coordinator
independent CONFIRM via brief (direct ctypes:
encode('A'×81,zlib)->0 + decode-known-good->
0 + 4 alg constants all refused). Terms: (i)
THIS host (Darwin 27.0.0 arm64, dylib ENOENT)
yields ZERO oracle verdicts via oq rig; (ii)
NO oracle-cell grade may be claimed from this
host until re-smoke passes; (iii) Q31/Q32
verdict cells (if any) need healthy-host re-
proof; (iv) constants-header check PENDING
(4-constant sweep makes wrong-constant
unlikely — coordinator witness; audit-lane
closes); (v) retire rides healthy-host
smoke-OK + audit-check, never self-retired.
Pin is procedural-host-fact, never
evidentiary against landed numbers.

Q-LANE-PARKED pin NEW: Q-lane PARKED pending
owner/host fix (dylib resolve or healthy
host). Q29-hunt + Q30-Legs-A+B + Q31-bonus +
all future Q-probes ride re-smoke. Parking is
procedural, never evidentiary; parked ≠
closed (docket intact, zero legs dropped).

NO pin-retirement THIS round: Q33-smoke-OK
did NOT land (smoke FAILED). Retirement
watch: healthy-host round (grant-satisfied +
smoke-OK + invocation-filed → retire rides
audit-check + next-verdict reconverge).

## 3. P95-FOLD (docket record, never re-graded)

P95 (NO-GO, 0-flips-vs-P94, ~98%-HOLD, G21-
80/20-HOLD): P94-ADOPTED-wholesale (carried
second-hand-via-P95: 11-GO + 10-NO + P0-
closed-qualifier + §3-4-pins + G5-NARROWED +
TWO-blockers + B1+B5 + #107-zone + #108-
queue-5 + R121..R129/R131..R136-mailbox +
R90-docket (A95-CLOSED + R52-STAGED) + R130-
FILED + R136-latest-BY-FILING-L5196-5197 +
audits-through-R136-ends-L5197) + R91-docket-
fold (112L DIRECT-there: A96-CLOSED-record +
XWALL-R53-INTAKE-CLOSED-intake-record (R49-
adopted + P51-fold-FIRST-NEW-2180L + #108-
zone-intake-verify + carries + 57-grades +
twin-pack + C1-C13; 2180L) + A97-STAGED-
UNSAT-carry-1st + P59-STAGED-UNSAT-carry-2nd;
split-2+0+2unsat EXACT; #108-PASS-5/5+21/21;
REFRESH91-CLOSED) + mailbox-zero-new-R136-
latest (R137-ABSENT-there; file-ends-L5197-
there). P95-correct-at-P95.

Converge/supersede vs HERE (timing-no-fault,
no fork): P95-P94-chain CONVERGES R46-P93-
fold same-substance-on-overlap (P94-body
out-of-wall, carried second-hand-via-P95;
P93-vs-P94 sibling-ordering UNASSERTED-
merger-owns except P95→P94-ASSERTED-HERE);
P95-R91-docket = landing-chain record first-
folded-HERE (A96-close + R53-staged; grades
ride next; R53-era-80/20 REMAINS-window-
only; R91-vs-R89-docket sibling-converge-
era-disjunct-no-fork); P95-R130-NEW-record
(A148/P82/R94-early-body) JOINS-duplicate-
pair-HERE (resolution owed §4; P95-correct-
at-P95 — late row absent in its window; cite
NEITHER R130 body as the-close); P95-R136-
latest-BY-FILING SUPERSEDED-by-R137-latest-
BY-FILING-HERE; P95-ends-L5197 SUPERSEDED-
by-ends-L5200-HERE; P95-R137-ABSENT
SUPERSEDED-by-R137-FILED-HERE (never cite
R137-absent as current); P95-P88-adopts-P87-
ASSERTED JOINS P-ordering asserted-chains-
HERE; P95-unknowns SUPERSEDED-by-landed-
records-via-row-chain where rows land. P95
net-0.

## 4. MAILBOX-INTAKE (DIRECT L5199-5200; ZERO-NEW; append-only-HOLDS-this-round)

DIRECT-HERE: R137-row (L5199-5200, split-3+0+
1unsat) STILL-latest; file ends L5200 (SAME
vs R46-L5200: zero rows landed since R46).

(a) R137-latest-BY-FILING STANDS (zero-new;
never cite R136-or-earlier-latest as
current). R137-row-record carried from R46
(never re-graded; grades rode next there,
still owed §8).
(b) POST-INSERT-NUMBERING third-witness
record CARRIED (R46-§4b; no new row → no new
witness this round; INSERT-EVENT-PROVEN
stands; forensics still owed audit-lane).
(c) R130-DUPLICATE-OPEN carried (P95-early-
record joins pair §3; verdict still grades
NEITHER body, cites NEITHER as the-R130-
close; resolution still owed audit/triage-
lane; verdict-immune).
(d) Chain: R88..R137 row-substance-INTACT
(DIRECT zero-new reconfirm; R46-DIRECT R137
carried, not re-graded; second-hand R88..
R136 via rows no-fork); append-only HOLDS-
this-round (zero append, no insert; VIOLATED-
ONCE standing record unchanged); out-of-
order UPHELD (no new out-of-order this
round). R34-window-CLOSED upheld R88..R137-
substance (42nd round via R38-record; R38-
record-check still in gap chain). R35/R37/
R38-CONVERGENCE-HOLDS upheld (no fork; R38-
record-check owed next-audit). R34-CARRIED-
UNSAT-via-R35 (never graded, never cite
contents; window CLOSED-BY-SUPERSEDE).
(e) #109: CARRIED-converged (zero-new; direct
reverify still rides next; never cite #109-
reverified-HERE). #107: REMAINS-latest-
refresh (second-hand via P95-carry, no fork).
#107-CARRIED. #108-staging: queue-5 INTACT +
R70..R137 rows all present (splits match
closes; file ends L5200). Staging-NOT-
refresh. Grades owed next.
(f) G21: 80/20-HOLDS-DECLARED-ACTUAL (P95-
80/20 + R46-carry reconverge, no fork). Next
formal refresh declares 81/20. Never cite
79-or-earlier as current.
(g) M39 freeze: RE-CORROBORATED second-hand
(tree UNMOVED via P95-carry; zero port-tree
legs). Carried.

## 5. JUDGMENT — STANDS (vs R46 basis)

No promotion, no demotion, no flip. DEF-2-
EXTENDED STANDS whole (SELECT-row-(a)-tc<=2-
B-TAB+(10,k) + REJECT-row-(b) + locus-rule +
band-pool-rule-PROBABLE-tension-RESOLVED +
(10,k)-fail-closed-DISCHARGED + APPLY-
CONVERGED-DIRECT + APPLY-PACKET-FULLY-
DIRECT-CERT-R3 + TWIN-CORROBORATED-DUAL-
SOURCED-carried). Q33-fold (0 oracle
verdicts, record-only + pool-record) + slot-
RETIRE + grant-SATISFIED + host-dead-pin-NEW
(procedural-host-fact, never evidentiary) +
Q-lane-PARKED (procedural, never evidentiary)
+ P95-fold + mailbox-zero-new-intake add
docket/records/procedure; not G-legs. 11/21
count UNCHANGED. Publish posture UNMOVED
(NO).

## 6. POOLED (carried R46 §6 verbatim, zero new hunter legs)

Emit-path tc<=2 = 2429 cells, 2281 listed-
exact, 17095+ unlisted zero, 0 MISSES.
(10,k): 556/556 exact. Band: 289/289 pool-
rule + Q26 3 crux + Q27 11 cells fit + Q25
sub-rule superseded-by-contradiction (NUMBERS
stand, tc-split REFUTED). Row-(b): tc>=8
smears incl +162 R38. Locus: 4 rounds flat +
16 matched pairs + R38-4-pairs. 6+/8: R37-
disposition STANDS. Pooled numbers
RECONVERGED publish-lane via P95-carry
(11/21-0-flips-~98% every gate, no fork) +
hunter-lane via Q33-carry (0 new oracle
verdicts; numbers untouched; pins
procedural-only; 7-cell pool-record lives on
pre-oracle axis, never pooled-grade).

Counts: folds 1 direct (P95) + Q33-fold +
slot-retire + grant-satisfied + 2 pins-new +
mailbox-zero-new-intake (R137-latest-STANDS)
+ #109-carry + R34-carry-upheld + G21-80/20-
declared.

## 7. Verdict table — 11/21 HOLD + DEF-2-EXTENDED + dispositions + pins

GO (11, 0 flipped): G1 GO HOLDS + G2 GO HOLDS
(T5-EXTENDED caveat + pins still owed) + G3
GO HOLDS + G4 GO-STALE HOLDS + G6 GO HOLDS
(§3-pins qualifier) + G7 GO HOLDS + G9 GO
HOLDS + G10 GO HOLDS + G13 GO HOLDS + G15 GO
HOLDS (o79-guard MANDATORY; 62880B gap
persists) + G16 GO UNQUALIFIED HOLDS + wall
GO HOLDS + iOS GO HOLDS (CAVEAT-A/B + u32-
fire-ENC + u18-cap owed). Joins: Q33-fold +
slot-retire + pins + P95-fold + mailbox-
zero-new lane-side-recorded, zero new
verdict-graded emission legs.

NO-GO (10, all HOLD): G5 NO-GO HOLDS,
NARROWED-FURTHER (§3-pins + blessed-run +
decisions + full-battery still owed + twin-
G5-extension-follow-up rides; narrowed pin
STRUCK = publish hard-blocker narrowed, never
closed) + G8 NO-GO partial HOLDS, UP-in-red
+ G11/G12/G14/G17/G18 NO-GO HOLD (carry;
zero legs) + G19 NO-GO HOLDS, UP-in-red +
G20 NO-GO HOLDS (B1 owner-decision blocks
all) + G21 NO-GO HOLDS, 80/20-DECLARED
(merger applies R33-block + R35-block + R37-
record + R38-record + R66/R67 + A70..A153 +
P41..P89 + XWALL-R36..R102 + #106/#107 +
R70..R137 + Q30/Q31/Q32/Q33-records; next
refresh declares 81/20; #108-staging + #109-
staging own queues, NOT the declaration).

DEF-2 (u34 definition gate, NOT a G-gate):
EXTENDED-STANDS (SELECT-row-(a)-tc<=2-B-TAB+
(10,k) + REJECT-row-(b) + locus-rule + band-
pool-rule-PROBABLE-tension-RESOLVED + (10,k)-
fail-closed-DISCHARGED + APPLY-CONVERGED-
DIRECT + APPLY-PACKET-FULLY-DIRECT-CERT-R3-
§§1-5-R42 + TWIN-CORROBORATED-DUAL-SOURCED-
carried; U3/GATE-RESOLVED + R-058-CLOSED
verdict-grade STAND). 11/21 count UNCHANGED
(definition-gate record, never a G-flip).

Counts: GO 11/21 + wall + iOS; NO-GO 10/21;
G-flips 0; DEF-2-EXTENDED-STANDS. Percent:
dec99/enc94/ver99/pub55 carry. Headline ~98%
HOLDS (NOT 99%: R46 oweds + R89-notes-body +
R91-notes-body + R137-notes-body + R71..
R102-tails + TWIN-G5-follow-up + F1-branch/
D-R3-1-coordinator + ORACLE-HOST-DEAD + Q-
LANE-PARKED + R130-DUPLICATE-resolution +
healthy-host-resmoke still owed).

F/I-dispositions:
- R113-zeros-unsat: CONFIRMED-RESOLVED
  (carried). Verdict-immune.
- R114..R118-unsats: RECORDED (carried R46).
  Verdict-immune.
- R119..R126-unsats: RECORDED (carried R46).
  Verdict-immune.
- R127/R128-unsats: RECORDED (carried R46).
  Verdict-immune.
- R129-unsats: RECORDED (carried R46).
  Verdict-immune.
- R131/R132-unsats: RECORDED (carried R46).
  Verdict-immune.
- R133/R134-unsats: RECORDED (carried R46).
  Verdict-immune.
- R130DUPLICATE-unsats: RECORDED-OPEN (TWO
  bodies one label; P93-record + P95-record
  join pair; R137-cites-late-position-only
  (not resolution); resolution owed audit-
  lane; cite NEITHER body as the-close).
  Verdict-immune.
- R135-unsats: RECORDED (carried R46).
  Verdict-immune.
- R136-unsats: RECORDED (carried R46; A153-
  unsat-1st SUPERSEDED-by-A153-CLOSED-
  via-R137; R136-latest SUPERSEDED-by-
  R137-latest). Verdict-immune.
- R137-unsats: RECORDED (carried R46; A153
  first-close; P89-grade-owed; R102-grade-
  owed; A154-unsat-1st-owed-next-never-
  pre-staged; P60-filed-converge-check-
  owed). Verdict-immune.
- Q30/Q31-hunter-records: RECORDED (carried
  R46; verdict-immune, never verdict-items).
- Q32-hunter-record: RECORDED (carried R46;
  RIG-TRACE-ABSENT SUPERSEDED-by-Q33-§0-
  trace; Q32-correct-at-Q32 stands;
  verdict-immune, never verdict-item).
- Q33-scope-slot-1st: RETIRED (body landed
  59L; never cite slot-OPEN). Verdict-
  immune.
- Q33-hunter-record: RECORDED (smoke-FAIL
  6-legs + ENOENT-root-cause + rig-path-
  §0 + 7-cell-0/7-pool-record + typo-note;
  Q33-correct-at-Q33; verdict-immune,
  never verdict-item).
- RIG-PATH-GRANT: SATISFIED-HERE (Q33-§0
  answers Q32-ask whole; struck from owed).
  Verdict-immune.
- ORACLE-HOST-DEAD: RECORDED-OPEN (§2 pin
  NEW; doubly-witnessed Q33 + coordinator;
  constants-header-check pending; retire
  rides healthy-host-smoke-OK + audit).
  Verdict-immune.
- Q-LANE-PARKED: RECORDED (§2 pin NEW;
  parked-pending-owner/host-fix; docket
  intact, zero legs dropped). Verdict-
  immune.
- APPEND-ONLY: VIOLATED-ONCE-RECORDED +
  HOLDS-this-round (zero-new, no insert;
  row-substance-intact; forensics owed
  audit-lane). Verdict-immune.
- INSERT-third-witness: RECORDED (carried
  R46; no new row → no new witness).
  Verdict-immune.
- R2-F1-SPLIT: RECORDED-OPEN-spec-lane
  (carried R46; coordinator-sed-outcome +
  branch-order + erratum owed; never cite
  resolved/decided).
- CERT-R3: READ-DIRECT-R42-CARRIED (carried
  R46; D-R3-1-owed-coordinator).
- v6: ORDERED-REVERT-PASS-record + S5.6-
  DIRECT-VERIFIED-R40 + TWIN-R2-S5.6-
  RECONVERGED-R41 + CERT-R3-§2/§3-
  RECONVERGED-R42 (carried R46; never cite
  v6-final / spec-final-closed / byte-
  identity-proven / rework-decided).
- TWIN-G1: CLOSED-in-scope (carried R46).
  TWIN-G5: RECORDED-follow-up (carried R46).
- T5-RIDERS: R1-LIFTED-R42 + R7-LIFT-
  ADVANCED + R2/R3/R4/R5/R6-CARRIED
  (carried R46; Q29-hunt joins resmoke
  queue).
- R69-F1..F7: DISPOSED-R33 (carried R46).
  R62-F1..F6: DISPOSED-supplement. R63..R68-
  F: CARRIED. R34-F: NONE. 13/13-count-pin:
  STILL UNPINNED, verdict-immune. P65-COUNT-
  TENSION-700-vs-2520: CARRIED (never cite
  bare).
- DEF-2 edges: (10,k)-SELECTED §1 + band-
  tension-RESOLVED §1 + band-SELECT-gap-
  RECORDED (289<500 + tc7+nff1-unfilled;
  cite as gap, never refuted, never flip-
  blocker) + APPLY-CONVERGED-DIRECT +
  APPLY-PACKET-FULLY-DIRECT + TWIN-
  CORROBORATED-DUAL-SOURCED + 6+/8-
  DISPOSITIONED + multi-HUF-DISPOSITIONED +
  Q29-hunt-OPEN (band fill + 500-scale;
  joins resmoke queue; never verdict-item,
  never DEF-2-blocker) + Q30-FILED-0-PROBE-
  UNSAT (Legs-staged; never verdict-item
  until probes run) + Q31-RIG-PATH-
  UNRECORDED-RETIRED (record; superseded-
  by-Q33-§0) + Q32-RIG-TRACE-ABSENT-
  SUPERSEDED (record; trace filed Q33-§0) +
  Q33-FILED-SMOKE-FAIL (record; never
  verdict-item) + PROBE-REPRODUCIBILITY-
  ADVANCED (§2 pin; never flip-without-
  refutation) + ORACLE-HOST-DEAD (§2 pin
  NEW) + Q-LANE-PARKED (§2 pin NEW).
- P88-R84-docket: RECORDED (carried R46;
  record-checks owed next-audit).
- P89-R85-docket: RECORDED (carried R46;
  record-checks owed next-audit).
- P91-R87-docket: RECORDED (carried R46;
  record-checks owed next-audit).
- P93-R89-docket: RECORDED (carried R46;
  A92/A93/A94-record-checks + R51-grade +
  P50/#107-fold-grades + A95-landing-track
  owed next-verdict/audit; never cite
  graded-HERE).
- P95-R91-docket: RECORDED (A96-close +
  R53-STAGED-derivation + P51-fold +
  #108-zone-verify + A97/P59-landing-track
  owed next-verdict/audit; never cite
  graded-HERE).

Tail pins still owed:
SATISFIED-HERE (struck): Q33-fold + Q33-
slot-RETIRED + RIG-PATH-GRANT-satisfied +
invocation-filed + P95-fold + R91-docket-
intake + mailbox-zero-new-reconverged.
OWED (R46's 1..28 + 29a + 29b + 30 + 31 +
33 + 34 carried + 3 new; R46-pin-32
RETIRED-struck):
1.-12. R46-pins-1..12 CARRIED (= R45-pins-
  1..12; P56-grade still owed next).
13. R46-pin-13 ADVANCED (R111..R137-notes-
  bodies + R71..R102-tail-grades + A117..
  A154-record-checks + P59..P89-grades —
  owed next-verdict/audit/probe).
14. R46-pin-14 CARRIED (A148/A151/A152/A153-
  record-checks + A154-body-or-2nd-round-
  carry + A155-body-or-1st-round-carry +
  P89-grade owed-next-never-pre-staged).
15. DEF-2-APPLY packet CARRIED-CLOSED-
  VERDICT-LANE (carried R46; never
  verdict-blocker).
16. R46-pin-16 ADVANCED (P66..P89-grades +
  R79..R102-grades + A128..A154-record-
  checks; owed next-verdict/audit; R137-
  row closes ride NEXT staging).
17. SPECV-R3-record-check CARRIED (R46-17).
18. R2-F1-branch watch CARRIED (R46-18).
19. P82-1028L-record-check CARRIED (carried
  R46; grade rides next-verdict; owed
  next-audit direct).
20. R127/R128/R129-record-check CARRIED
  (R46-20).
21. P84-R80-docket-record-check CARRIED
  (R46-21).
22. TWIN-G5-row-(a)-extension-follow-up
  CARRIED (R46-22).
23. R46-pin-23 CARRIED (P86-R82-docket-
  record-check).
24. R46-pin-24 CARRIED (R131/R132/R133/
  R134/R130late/R135/R136/R137-record-
  check: + A153-close + P89 + R102 +
  A154-carry-check; owed next-audit
  direct + next-verdict via grants).
25. R46-pin-25 CARRIED (T5-riders-R2..R6-
  lift-track; Q29-hunt joins resmoke
  queue).
26. R46-pin-26 CARRIED (P88-R84-docket-
  record-check).
27. R46-pin-27 CARRIED (P89-R85-docket-
  84L-record-check).
28. PROBE-REPRODUCIBILITY-ADVANCED (§2:
  grant-SATISFIED-struck; filing-rule
  satisfied-live; NO-FLIP STANDS; retire
  rides healthy-host-resmoke + audit).
29a. R130-DUPLICATE-RESOLUTION-OWED
  CARRIED (R46-29a; P95-record-joins +
  R137-late-cite-non-resolution;
  verdict-immune).
29b. APPEND-ONLY-VIOLATED-ONCE CARRIED +
  HOLDS-this-round (R46-29b; zero-new;
  forensics owed audit-lane).
30. R46-pin-30 CARRIED (P91-R87-docket
  record-check).
31. R46-pin-31 CARRIED (R135/R136/R137-
  record-check: + A153-close + P89-grade
  + R102-grade + A154-track + P60-filed-
  converge-check; owed next-audit
  direct + next-verdict via grants).
33. R46-pin-33 CARRIED (P93-R89-docket-
  140L-record-check; fold + grade ride
  next-verdict; owed next-audit direct +
  next-verdict via grants).
34. R46-pin-34 CARRIED (R137-record-check;
  owed next-audit direct + next-verdict
  via grants).
35. NEW ORACLE-HOST-DEAD (§2 pin; W1+W2
  filed; constants-header-check pending;
  owner/host fix + healthy-host-resmoke
  owed; retire rides smoke-OK + audit).
36. NEW Q-LANE-PARKED (§2 pin; Q29-hunt +
  Q30-legs + Q31-bonus + future-Q ride
  resmoke; docket intact).
37. NEW P95-R91-docket-112L-record-check
  (A96-close + R53-STAGED-derivation +
  P51-fold + #108-zone-verify + A97/P59-
  landing-track + R34-track; fold +
  grade ride next-verdict; owed next-
  audit direct + next-verdict via
  grants).

## 8. Reruns-owed R47 (priority order; extends R46 §8)

1. §3-PINS (R46-rerun-1 carried + §2-pin-
   terms join TOP-pins; RIG-PATH-GRANT-
   STRUCK-R47; CERT-R3-leg STRUCK-R42).
   Follow-ups, never re-opening.
2. NEXT-VERDICT FULL (owns full OWNS-docket
   R46-§8-2 + P95 + R91 + R53/A96/A97/
   P59 + Q33-record + host-dead-pin +
   full re-derive). GRANTS (full tmp/
   paths): R47-grants = R46-grants +
   PUBLISH-R95 + U34-Q33-LOG + REFRESH91-
   NOTES + XWALL-R53 + A96-body-or-carry-
   if-filed + A97-body-or-carry-if-filed
   + P59-body-or-carry-if-filed to verdict
   allow.
3. Q11-CONSUME parse remainder (UNCHANGED-
   NARROWED; Q33/P95/mailbox-intake add
   ZERO emission-conclusion legs; enc-
   merge NO-CLAIM carried).
4. R1/R2/R3/PINSET-DIRECT -> G19 REAL + G2
   banked (verdict-grade folds ride item-2).
5. Q15-ROUND probe half (NOW-SATISFIABLE-
   post-GREEN; rides HEALTHY-HOST-RESMOKE
   per §2; publish/row legs are NOT Q15
   legs).
6. NEXT-AUDIT FRESH = number-TBD (coordin-
   ator confirms; triage-A72..A154-numbers-
   do-NOT-advance-numbering. OWNS: R91-
   notes-grade-NEW + R53-tail-check-NEW +
   A96-record-check-NEW + A97/P59-carry-
   checks-NEW + Q33-record-check-NEW
   (invocation-filing rule satisfied) +
   HOST-DEAD-confirm-NEW (constants-
   header-check + W2-record) + P95-check-
   NEW + R46-§8-item-6 docket carried +
   P72-mid-§§-L700-956-DIRECT-if-
   challenged).
7. Post-R11 confirmatory (carry R46-rerun-7
   + Q33 + P95 + mailbox-zero-new).
8. Publish? NO (NARROWED-further + R47-
   block: P0-blocker CLEARED; DEF-2-CHAIN
   CLOSED incl (10,k)+ band-verdict-grade
   + APPLY-OBSERVED-DIRECT-S5.6 + APPLY-
   PACKET-FULLY-DIRECT-CERT-R3 + TWIN-
   NARROWED-CLOSED-carried; REMAIN
   emission-grades-lane-RECORDED + H2/H3-
   parent-side + SPECAMEND-v3-N4-evidence+
   N5 + F1-branch + D-R3-1-coordinator +
   R34-carry + twin-G5-follow-up + R89-
   track + R91-track + R137-track +
   ORACLE-HOST-DEAD + Q-LANE-PARKED +
   R130-DUPLICATE-resolution + healthy-
   host-resmoke; iOS-DROPS-OUT; B1+B5
   gate. Next refresh per A48-F5-extended
   + R67/A70..A153/P41..P89/XWALL-R36..
   R102/#106/#107/R70..R137/#109/Q30/
   Q31/Q32/Q33.)
9. Carries: M38/M39-commit PARENT-OWED +
   #108-staging-NOT-refresh (queue-5 +
   R70-R137 audits ride NEXT staging) +
   #109-staging-NOT-refresh (P82-intake-
   SATISFIED-via-R130late; R38/v6/Q29
   ride NEXT staging; mailbox-#109-
   converge reconverges) + R34-CARRIED-
   UNSAT-via-R35 (window CLOSED-BY-
   SUPERSEDE, 42nd round) + P-ordering
   UNASSERTED-except-asserted-chains (R46
   chains + P95→P94-ASSERTED-HERE + P94-
   vs-P93 + P94-vs-siblings-except-P93 +
   P95-vs-siblings-except-P94 sibling-
   chains-UNASSERTED-merger-owns) + R56-§
   absent + v3-adopt-N4-evidence+N5
   parent-side + H53-owns-next ADVANCED
   (+R91 +R53 +A96/A97/P59 queue;
   packets unfiled; additive H38..H53;
   merger applies) + H57..H65-record
   (packets unfiled; H66-follows-H65;
   merger applies) + H54-TBD-after-H53 +
   R57-F4-brief-nit + 739-accounting +
   u34-bar + T5-EXTENDED + COMP-R10 +
   solver/P2->P4 + L0+v2 (e00 LANE-OUT) +
   wrap #53/#58 + M12 (ONLY M23-T6-7/7) +
   pins batch (TC1/trailing/R10/R11/R12 +
   iOS-absolute + u18-cap + R14-pins +
   L106-corrected-at-u34) + Q7 + N1-MAP-
   bytes-double-check + OBS-N3-1 + S3.13-
   re-proof + budget-cap + perf/docs/
   license + cleanup HELD (0 freed).

## 9. Scope / staleness / never-cites

- Scope: verdict-grade HERE covers Q33-fold
  + slot-RETIRE + grant-SATISFIED + host-
  dead-pin-NEW + Q-lane-PARKED + P95-fold
  + mailbox-zero-new-intake + R130-
  DUPLICATE-carry + #109-carry + R34-
  carry-upheld + #107-carry + G21-80/20
  ONLY. R46 carried (never re-graded).
  All other bodies carried via convergence
  (never direct, never beyond grade).
- DEF-2: cite DEF-2-EXTENDED ONLY (R46-§9
  DEF-2 never-cites carried + Q33-as-
  verdict-item-never + pool-record-as-
  oracle-grade-NEVER + probe-results-
  refuted-by-smoke-FAIL-NEVER).
- CERT lane: cite CERT-R3-READ-DIRECT-R42
  ONLY (R46-§9 CERT never-cites carried).
- TWIN lane: cite TWIN-BLESSED-BAND-RULE-
  NARROWED-CLOSED ONLY (R46-§9 TWIN never-
  cites carried).
- T5 lane: cite T5-RIDERS-R1-LIFTED + R7-
  ADVANCED + R2/R3/R4/R5/R6-CARRIED ONLY
  (R46-§9 T5 never-cites carried + Q29-
  hunt-rides-resmoke).
- G21: 80/20-ACTUAL (next refresh declares
  81/20). Never cite 79-or-earlier /
  audits-as-declaring / 81/20-as-current
  / #109-as-refresh.
- R34: cite R34-UNSAT-carry-via-R35 ONLY
  (R46-§9 R34 never-cites carried).
- R46 never-cite set carried whole +
  EXTENDED: Q33-slot-OPEN (RETIRED; body
  landed) / rig-path-as-unknown (RECORDED
  Q33-§0) / oracle-verdicts-from-this-
  host (DEAD; zero claimable until re-
  smoke) / host-dead-as-evidence-against-
  landed-numbers (NEVER: pin procedural-
  host-fact-only) / Q-lane-closed
  (PARKED; docket intact) / 7-cell-pool-
  record-as-oracle-grade (pre-oracle axis
  ONLY) / constants-header-as-checked
  (PENDING; 4-sweep-unlikely-not-proof) /
  pin-retired-HERE (all three STAND/OPEN;
  retire rides resmoke + audit) / R130-
  single-body (DUPLICATE-OPEN; P93+P95
  records-join-pair; never cite either
  R130 body as the-close) / append-only-
  as-blanket-current (VIOLATED-ONCE
  standing; HOLDS-this-round) / R46-line-
  numbers-as-current (SUPERSEDED-by-post-
  R137-numbering; substance-identical) /
  P95-line-numbers-as-current (same) /
  R136-as-latest (SUPERSEDED-by-R137-
  latest-BY-FILING) / R137-graded-HERE
  (row-record-ONLY) / A153/A154-graded-
  HERE / P89-graded-HERE / R102-contents-
  graded / A96/R53-graded-HERE (docket-
  record-ONLY) / R91-graded-HERE (docket-
  record-ONLY) / P95-graded-HERE (docket-
  record-ONLY) / P94-graded-HERE (second-
  hand-via-P95-ONLY) / #109-reverified-
  HERE (CONVERGED-second-hand; direct
  rides next) / Q30-Legs-run (STAGED;
  resmoke-owed) / RIG-GONE-bare
  (UNPROVABLE; cite RIG-PATH-RECORDED +
  ORACLE-HOST-DEAD) / wall-breach-by-
  Q28/Q29/Q33 (NO-FLAG; statements face-
  value).

READS: 4/4 hit (R46 full, Q33 full 59L, P95
full 54L, MAILBOX tail L5199-5200 file-end-
L5200) + coordinator-W2-via-brief. 1 write
(this file). No LZMESH/contact. R47-CLOSED.
