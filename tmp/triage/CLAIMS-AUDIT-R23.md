# CLAIMS-AUDIT-R23 — FLUSH9a + ios-R3 + specappend-R10 rigor

Scope: (1) FLUSH9a recon (method? reopen-risk? R11-falsifiable?);
(2) ios-R3 GO (fire-nowhere = untested-new-code? GO or CONDITIONAL?);
(3) specappend-R10 second-hand marks; (4) refresh23 weakest-2;
(5) ONE refutation experiment for weakest claim.
Method: read_file ONLY (GAPLOG-u6x FLUSH9a+b+c, IOS-R3, AMENDLOG
SPECAPPEND-R10, REFRESH23-NOTES, CLAIMS-AUDIT-R22 FULL, MAILBOX
tail #24-#30). No .c, no base search, no commits.
NOTE: GAPLOG-u6x now carries FLUSH9b (baseline) + FLUSH9c
(fix+proof) BEYOND the brief's FLUSH9a center — used as
confirmation legs where they decide F9a-stage grades, flagged
where they obsolete R23's fold.

## 1. FLUSH9a recon: method SOUND, reopen-risk CORRECT, R11-falsifiable YES

Claims (F9a): RECON 47/47 valids from header-preserving mutants
(append/dup prefixes, >=2 agreeing sibs each, 6 typical) + repro
xcheck 2/2 MATCH (R10R1 26B e05 + R10R3 51B e00); 51B 13/13
SKIP-predicted; 59/75 defect CONFIRMED 13/13; REV-8 N-shared;
reopen-risk REALIZED structurally 3/6. Zero edits.

Method sound? SOUND-in-design, 3 flags (all label/tail, not data):
- Agreement-across-sibs is the right primitive for header recon:
  append/dup-prefix ops preserve L0/header by construction, so
  sib agreement measures base truth, not op artifact — PROVIDED
  sibs span >1 op family. "6 typical" gives that cover for most
  rows. UPHELD as design.
- Calibration leg REAL but thin: 2/2 repro xcheck vs F6 manifest
  head-hex (R10R1/R10R3) validates the full pipeline end-to-end
  (analyze.py stdlib parser mirroring dec.c, no oracle/port
  contact). 2/44 remaining rows is a thin anchor — adequate for
  recon-grade, not proof-grade. No overclaim IN the method text
  itself; the overclaims sit in labels (below). UPHELD with note.
- FLAG (a) thin tail unnamed: >=2 minimum with op-diversity
  UNSTATED. Two sibs sharing one op family = one witness, not
  two. Which rows sit at 2-3 sibs? Unnamed in F9a. Owed: per-row
  sib-count + op-family table (feeds the §5 experiment). FLAG.
- FLAG (b) "51B-class REAL-PROVEN pending redrive": oxymoron.
  Recon is prediction-grade until the binary executes it. F9b
  HAS since executed it (51B 13/13 ACCEPT ret==raw on F7
  binary) — so the substance is now confirmed, but the F9a-stage
  label overstated by one grade. DOWNGRADE label ->
  "REAL-RECONNED, proof pending (F9a); CONFIRMED at F9b".
- FLAG (c) "59/75 LIVE DEFECT CONFIRMED on real bytes" (F9a):
  recon bytes are reconstructed headers, not the original valid
  vectors — CONFIRMED overstated at F9a stage. F9b baseline
  (59B 0/8 + 75B 0/5 Q1 FAIL on F7 binary + full-SKIP probe ->
  13/13 decode clean ret==raw) supplies the TRUE confirmation
  leg. DOWNGRADE at F9a -> "recon-indicated (F8 Q9/Q11
  predicted exactly this)"; UPHELD at F9b as defect CONFIRMED.
  Two-legged confirmation (recon-predict + baseline-execute)
  is stronger than either alone — credit the pair, not F9a solo.

Reopen-risk analysis correct? CORRECT + empirically confirmed.
F8 predicted: any REV-8 row with non-sig L0[4..6] => SKIP F7
pre-gate (fail-open) => per-row redrive MANDATORY. F9a realized
it structurally (3/6 51B REV-8: s07-n100 m39, s09-n64 m31,
s15-n64 m38 — non-sig L0 == base-valid L0, heads-only mutation).
F9b baseline CONFIRMS exactly those 3 reopen (full clean decodes
100B/64B/64B) with the other 5 held. Prediction -> structural
realization -> baseline execution: all three agree on the same
3 rows. UPHELD. Note the direction: F9a alone was
prediction-grade ("downstream-refusal decides REOPEN or HOLD"
— correctly hedged); F9b closed it. Credit F9b as the decider.
Corollary UPHELD: REV-8 59/75 rows SHARE N=1 with valids =>
  N-alone-cannot-split is MEASURED (not inferred), forces
  context-or-downstream split. F9c's exact-triple arm is the
  context split — out of audit scope (F9c), carried as gap
  (2-sample generalization, overfit watch).

R11-falsifiable? YES, cleanly. R11 replays same pools/seeds/
pinned oracle with TRUE vectors. Every F9a prediction faces a
named falsifier: any 51B valid refused post-fix; any 59/75 valid
refused post-fix; REV-8 != 8/8 re-closed; any new row. UPHELD.
Caveat (not a hole): recon-vs-true divergence surfaces AS an
R11 mismatch — that IS the falsifiability mechanism. The risk
is attribution (recon wrong vs fix wrong), discharged by R10R1/
R10R3 lineage pins + the §5 concentration probe.

Task-1 VERDICT: recon method SOUND (2-sib tail unnamed — FLAG);
reopen-risk analysis CORRECT (triple-agree F8->F9a->F9b —
UPHELD); R11-falsifiable YES (UPHELD). 2 label DOWNGRADEs
(REAL-PROVEN, CONFIRMED-at-F9a); substance confirmed at F9b.

## 2. ios-R3 GO: STANDS as scoped (floors + no-drift); CONDITIONAL as M35-delta coverage

Claims: 558/558 sim + 558/558 host ZERO drift (PASS lines
byte-identical, diff clean — stronger than agree); u32/c19 fire
nowhere (trailing-short vetoes hold RAW; zero over-long-5B
forges); floors GO (device 7.0 / sim-x86_64 7.0 / sim-arm64 14.0
ld-floor); M35 DUT frozen (shas + mtimes + DECISIONS re-verified
twice, no racer window); build zero warnings all slices.

Regression-grade: STRONG. Byte-identical sim-vs-host on 558
cells + set-identical imports + libSystem-only + minos honest +
DUT triple-pinned = no-drift PROVEN, floors PROVEN. The file's
own gap list (a: no physical device; b: new shapes no absolute
sim pins; c: 8 flips via shape-absence only) is complete and
honest — no hidden caveat found. UPHELD.

Coverage-grade for M35: BLIND by the file's own record. M35
delta = enc-u32 SHAPE-R-TC2 + dec-c19 B2-accept; suite contains
zero vectors firing either path (D1-family needs r2-live+trail,
absent; over-long-5B target shape absent). Suite proves the
delta breaks nothing old; says NOTHING about the delta working.
Fire-nowhere = untested-new-code: YES, exactly — and R3 SAYS so
("suite proves no-drift, not new-shape coverage", "same
blind-spot class the merge lane flagged for unit, M28/M32/M34").
No audit finding against the file; the finding is for CITERS.

Inference-direction note (not a finding): "u32 fires NOWHERE"
is inferred from vetoes-holding + byte-identity, not
instrumented. Safe direction: if u32 fired but emitted identical
bytes, the no-drift claim (bytes are the claim) still holds, and
the coverage claim is already disclaimed. No action.

M35 8-pin FAILs via shape-absence: same blind-spot class as
unit lane, disclosed, consistent with audit-R19 SOUND + R19
value-match. Carry, don't re-litigate.

Task-2 VERDICT: GO STANDS as floors + no-regress verdict.
Any citation as M35-delta coverage -> CONDITIONAL (absolute
pins owed: u32-golden + over-long-5B, per R3's own suggestion).
Qualifier-carry MANDATORY: "GO (no-drift + floors; new-shape
coverage blind)". UPHELD with qualifier enforcement.

## 3. Specappend-R10 second-hand audit: HONEST, zero unmarked

H38-H44 re-read line by line. Direct-read entries (Q6, R19,
audit-R21, refresh21, perf-R5, pack1-Task1, MAILBOX-#27) all
name in-allow files with section/line pointers — verified
present in this audit's own read set (Q6/R19/R21/R21-notes/R5/
pack1 cited; mailbox tail read direct). Second-hand marks
found, all genuine:
- R19 line: "Oracle cross-legs WALL-BLOCKED (M35-T5 178/178
  stands second-hand)" — marked, correct (R19 is the SECOND
  oracle-less round; T5 legs transient single-source).
- R19 line: "CONFIRMS R8 second-hand green" — R8-line named AS
  second-hand, first-hand confirmation claimed only for the
  933/0 re-pin timeline (R19's own observation). Correct split.
- refresh21 line: testlane-RED + R19-runnable + Q6-owed rows
  flagged STALE HERE — marked, correct (all three superseded
  by filed rounds).
- MAILBOX-#27 line: PARTIAL-STALE on 3 enumerated points
  (audit-R21 FULL not Task-1-only; pack1 Task-1 FILED not
  ENOENT; perf-R5 FILED not owed) — marked with corrections,
  all three corrections VERIFIED true in this audit's reads.
- TC2 "PROVEN live port-side": uses audit-R18 downgrade
  vocabulary (port-side, not oracle-CONFIRMED) with the
  wall-block caveat carried in-line. No S5.2 overclaim; sweep
  oracle-owed stays owed. Consistent.
Sweep for unmarked second-hand: NONE found. No normative delta
claimed (NONE, append-only rule holds, v2.md unedited).
Labels "ORACLE-ONLY"/"ORACLE-GRADE" on Q6 match the harness
record (o6.py fresh, 2374/6000, 0 nondet) as restated — no
independent oracle leg exists in-wall by design, and R10 never
claims one beyond the Q6 file itself.

Task-3a VERDICT: second-hand marks HONEST (4 marked, all
genuine, corrections verified); zero unmarked; normative NONE
holds. UPHELD.

## 4. Refresh23 weakest-2: challenged, both category/label (no data falsified)

R23 structure: no numbered close-count (fold record: AUDIT-R22
FULL + FLUSH9a + R5-second-hand + pack1-T1 + #28/#29 + 2
time-bounded notes + verdict-R17-carry). Folds verified faithful
(R22-T1 2-leg+corroboration incl arithmetic 14+5/21+3; T2 4+2+2
split; T3 1.70x/0.76x/<2x; T4 P3-flag; T5 frozen-predicate;
F9a numbers 47/47, 13/13, 2/2, 3/6 all match GAPLOG text).
Strong folds (not challenged): audit-R22 FULL fold (verbatim-
grade incl traps), mailbox #28/#29 staleness calls (all three
#29 claims correctly marked STALE vs HERE), Q7/IOS-R3 time-
bounded NOTES (T3b precedent correctly applied, not closes),
verdict-R17 carry (no grade stolen — "re-grade owed verdict
lane" carried).

WEAKEST-2 (challenged):
- (i) "PERFMUST-R5 FOLDED-SECOND-HAND via audit-R22 T3" as a
  fold: RISKIEST category. Triage never read R5 direct (holds
  audit's grade). Containment is honest and complete ("DIRECT
  fold owed when file lands in read-allow. Never cite R5 numbers
  beyond audit's grade until direct") — the fold TEXT is
  accurate. The weakness is categorical: a second-hand hold
  filed under "folded" in the same breath as direct folds
  invites direct-fold misread. R20-cut (7->5+2) + R21-cut
  (6->4+2+2) precedents already established this hygiene.
  CHALLENGE HELD as category: tag "intake-fold (audit-grade
  hold), direct owed". Fold text UPHELD; fold-grade DOWNGRADED
  to intake.
- (ii) "u6x-FLUSH9a FOLDED" carrying F9a-stage labels + now
  STALE: carries "REAL-PROVEN pending redrive" (oxymoron, §1
  FLAG-b) and "LIVE DEFECT CONFIRMED on real bytes" (one grade
  early, §1 FLAG-c) without narrowing. AND: F9b (baseline 17/47
  + 5/8, exact-3-reopen) + F9c (fix + 30/47 + HONEST PARTIAL
  verdict) have since landed in-file; R23's "a7-fix + 5-item
  live redrive + VERDICT-or-partial still OWED" is STALE on all
  three (fix cut, redrive run, partial verdict filed — LIVE
  blockers now exactly the logged B1-17 + R8-3). Staleness is
  timing, not error — but never cite R23's u6x-owed list again.
  CHALLENGE HELD as labels + staleness: DOWNGRADE the two
  labels per §1; mark R23-u6x-row SUPERSEDED by F9b/F9c (fold
  owed next round).

Task-4 VERDICT: 5 substance-folds UPHELD; 1 intake-fold
DOWNGRADED to intake grade (R5-second-hand); 1 fold
DOWNGRADED on labels + marked STALE (FLUSH9a — F9b/F9c fold
owed). No content falsified.

## 5. ONE refutation experiment (weakest claim in scope)

Weakest NEW load-bearing claim: FLUSH9a recon's thin tail —
rows reconned from only 2-3 sibs and/or a single op family
(§1 FLAG-a). The 47/47 headline + "6 typical" cover the fat
middle; the minimum-2 rows are unnamed and carry the full
R11-mismatch risk. If a thin-tail recon is wrong, R11 shows a
valid-row mismatch whose attribution (recon-wrong vs fix-wrong)
is ambiguous — UNLESS the tail is fenced BEFORE R11. (Not
repeating queued probes: dense-island R21-T5, L0[6] R20-T5,
T5-replay R18/R19, Pass0/R16, S5.5-predicate R22-T5 — all owned
elsewhere. F9c exact-triple overfit watch noted as gap, out of
F9a-centered scope for the ONE slot.)

SIB-DIVERSITY fence + R11-concentration probe (u6x lane,
BEFORE R11; script-only, zero new decodes):
- Re-run u6x_redrive/analyze.py in report mode over the 47
  recons: per-row (sib count, op-family list append/dup/other,
  agreeing-fields mask N/L0[4..6]/tag). FREEZE the table.
- Flag rule (frozen pre-R11): THIN = sibs <3 OR single op
  family; FAT = >=4 sibs spanning >=2 op families. Publish the
  THIN row list (expect a handful; the 2/2 xcheck rows R10R1/
  R10R3 stay reference regardless of class).
- Prediction if recon method holds: at R11, any valid-row
  mismatch concentrates in THIN rows (tail error, method
  intact); FAT rows go 100% clean.
- Falsifiers: (i) ANY R11 valid-row mismatch on a FAT row
  REFUTES the recon method itself (agreement-across-diverse-
  sibs failed as a truth primitive — re-open ALL 47 recons,
  not just the tail); (ii) ZERO R11 mismatches anywhere
  retires the tail (thin recons vindicated, fence dissolves).
- Cost: one reviewable script + frozen table; R11 already runs
  the true vectors (same pools/seeds/pinned oracle). The fence
  converts an ambiguous R11 mismatch into a DECIDED one
  (tail-vs-method) at zero oracle cost.
- Guard: freeze BEFORE R11 results land. Post-hoc re-flagging
  after seeing mismatches = the M31-class tuning risk being
  fenced. (Same discipline as R22-T5's frozen predicate.)

## 6. Final verdicts

- FLUSH9a recon: method SOUND (UPHELD, 1 FLAG: thin tail
  unnamed); reopen-risk CORRECT (UPHELD, triple-agree F8->F9a->
  F9b); R11-falsifiable YES (UPHELD). 2 label DOWNGRADEs
  (REAL-PROVEN -> REAL-RECONNED/proof-pending; CONFIRMED-at-F9a
  -> recon-indicated, confirmed at F9b).
- ios-R3: GO STANDS as floors + no-regress (UPHELD); coverage
  for M35 delta BLIND (fire-nowhere = untested-new-code — the
  file's own correct disclosure); any M35-delta citation ->
  CONDITIONAL (absolute pins owed). Qualifier-carry mandatory.
- SPECAPPEND-R10: second-hand marks HONEST, zero unmarked,
  corrections verified, normative NONE holds. UPHELD.
- Refresh23: 5 substance-folds UPHELD; R5-second-hand fold
  DOWNGRADED to intake grade; FLUSH9a fold DOWNGRADED on
  labels + marked STALE (F9b/F9c fold owed). No falsification.
- Refutation experiment: SIB-DIVERSITY fence (§5) — frozen
  THIN/FAT table pre-R11; FAT-row R11 mismatch REFUTES recon
  method; THIN-only mismatches = tail error; zero mismatches
  retires the fence.
- Gaps (owed, not findings): F9b/F9c fold (R23-u6x-row
  SUPERSEDED); THIN-row table + frozen fence (this audit §5);
  ios absolute pins (u32-golden + over-long-5B); Pass0/R16/
  L0[6] pre-gates STILL UNRUN — now CRITICAL+ (TWO hunks cut:
  F7 a5 + F9c Q1-only, second bakes exact-triple arm from
  2 REV-8 samples, overfit watch); F9c LIVE blockers B1-17
  (L=0 all-RAW, L-field re-derive) + R8-3 (51B reopen, joint
  context+N rule — note N=0 shared with s14-n65 VALID, split
  must be L0-context); T5-replay wall-lift; sanitizer PRE-M36;
  R11 post-M36; T5-replay closes G2 inherited caveat.
- No fabrication signal anywhere in scope; all findings are
  label-breadth, category hygiene, staleness, or qualifier-carry
  — not data.
