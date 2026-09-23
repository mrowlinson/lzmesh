# CLAIMS-AUDIT-R22 — post-R17 rigor (G2-flip-back + R21 + PERFMUST-R5 + pack1-Task1)

Scope: (1) G2 flip-back triangulation (solid? circular?); (2) refresh21
weakest-2 + L0-COMP ticket data; (3) PERFMUST-R5 MUST coverage +
enc-growth numbers; (4) packer-Task1 plan soundness; (5) ONE refutation
experiment for weakest claim. Method: read_file ONLY (REFRESH17-NOTES,
REFRESH21-NOTES, PERFMUST-R5, CLAIMS-AUDIT-R21 FULL 284 lines,
GAPLOG-pack1 Task1, MAILBOX tail #24-#28). No .c, no base search, no
commits. NOTE: R17 graded audit-R21 as PARTIAL (ends L152); FULL 284-line
file read HERE (Tasks 3-5 present: census-reconcile, u34-validity,
refutation experiment) — R17's §§3-5-absent flag now STALE.

## 1. G2 flip-back: triangulation SOLID-for-scope, 2-leg not 3-leg

Claim (R17): G2 RED-ON-PINS -> GO on (i) R19 first-hand 933/0 live
re-green + (ii) testlane re-pin record + (iii) coordinator LIVE
verification. "No cause found to hold RED: flips oracle-CONFIRMED
intended, zero reverse."

Leg-by-leg:
- (i) R19 first-hand: STRONGEST leg. Timeline observed, not asserted:
  M35-T4 925/8 -> m24 already 19/0 at R19 first make (m26 still 21/3)
  -> m26 re-pinned 12:20:03 + rebuilt 12:20:13 -> direct 34/34 loop +
  `make unit` exit 0 -> 933/0 per-binary EXACTLY M33/M34 baseline.
  Arithmetic closes: m24 14/5 -> 19/0 (14+5=19); m26 21/3 -> 24/0
  (21+3=24). R19 did not re-pin itself into greenness (testlane owned
  the re-pin; R19 observed pre/post) — no self-grading. UPHELD.
- (ii) testlane re-pin record: the EVENT leg (ii) observes. Re-pin
  timestamps + unit exit 0 + value-match black-box vs M35 record
  (§2/§3: FLIP 31B tag01 x3, over-long accepts). Port-side re-measure
  EXACT — confirms flipped pins assert the behavior M35-T5 recorded.
  UPHELD as event + port-side value leg.
- (iii) coordinator LIVE verification: CORROBORATION, not independent
  leg. It verifies the SAME re-pin event (ii) that R19 (i) observed.
  Counting it as a third independent leg overstates: independent legs
  = 2 (R19 observation + M35-T5 record via value-match); coordinator
  = second witness to leg (ii), same class as R13/R17 proxy reasoning.
  DOWNGRADE "triangulation" -> "two-leg + corroboration".
- Circularity check: NO vicious circularity. The re-pin was not
  justified by R19 and R19 was not graded by the re-pin; adjudication
  basis (M23/M30-class intended flips) predates both (M35-T4 record +
  audit-R19 SOUND). Timeline direction is clean: record -> re-pin ->
  observation -> grade. The only loop risk — "green because pins were
  flipped to match code" — is discharged by the value-match leg (pins
  assert M35-T5-recorded oracle behavior, not just current port
  output) + zero-reverse (no accept->refuse anywhere) + audit-R19
  adjudication. Mild circularity noted: value-match confirms port ==
  M35-T5 record, but M35-T5 is itself single-source transient
  (audit-R18 T1 downgrade (a): corroboration-count 1). So the chain
  bottoms out at a record-only oracle leg. For G2's narrow scope
  (unit pins green, flips intended) that is SUFFICIENT — G2 never
  claimed S5.2. T5-replay still owed for full closure (unchanged).
- Label nit: "oracle-CONFIRMED intended" OVERSTATES by one grade.
  M35-T5 legs are oracle-RECORDED (single-source, transient, rm
  after), confirmed port-side by R19 value-match. Should read
  "oracle-recorded (M35-T5) + port-side value-confirmed, zero
  reverse". Substance unaffected (adjudication + precedents stand),
  but the word CONFIRMED belongs to the T5-replay that has not run.
  DOWNGRADE the adverb, UPHOLD the flip.
- Perf-R5 adds a fourth corroboration (unit 933/0 over 34 bins,
  m24 19/0 + m26 24/0, smoke PASS per DECISIONS, same M35 DUT,
  frozen md5 859b2255 = R19's port_cli) — same pins, same DUT, so
  corroboration not independence. Consistent, zero delta.
- Blind-spot caveat (no TC1/TC2/trailing-short pins) correctly
  carried as follow-up not failure. No GREEN-blindness repeat: R17
  does not claim pins cover new shapes.

Task-1 VERDICT: flip-back UPHELD. Triangulation SOLID for G2's scope
but 2-leg + corroboration, not 3-independent (coordinator-verify =
second witness to same re-pin event). No vicious circularity;
chain bottoms at M35-T5 single-source record (inherited caveat,
T5-replay still owed). One label DOWNGRADE ("oracle-CONFIRMED" ->
"oracle-recorded + port-side value-confirmed").

## 2. Refresh21: weakest-2 challenged, L0-COMP ticket sufficient-with-gaps

6 closes re-read: (1) u33-NEGATIVE folded; (2) AUDIT-R20 folded (5+2
cut); (3) u6x-FLUSH7 a5-hunks folded w/ flags; (4) VERDICT-R16 folded
(8/21 + G2-flip + G4-stale-applied); (5) MAILBOX #24+#25 folded;
(6) G4-stale qualifier DONE. + 2 time-bounded notes (Q6/R19-absent
per T3b — both now STALE, filed; notes behaved exactly as designed).

Strong closes (not challenged): (1) u33 fold is faithful (B1/B2/B3/B4
+ freeze + sequence all carried verbatim-grade); (2) 5+2 cut applied
correctly incl "never cite R20 as 7 closes" trap; (4) R16 numbers
match (8/21, G2 flip, ~95%); (5) mechanical intake, harmless.

WEAKEST-2 (challenged):
- (6) "G4-stale qualifier DONE" as a close: THINNEST substance. The
  row is closed by applying a DOWNGRADE label (GO -> GO-STALE), i.e.
  the close records a worsening, not a completion. Bookkeeping is
  correct per audit-R18 T2 and the re-baseline-owed-R7 tail is
  carried, so no falsification — but a qualifier-application is an
  intake act, and "DONE" risks misread as "G4 handled". Residual
  risk is real: GO-STALE cited as GO elsewhere. CHALLENGE HELD as
  label hygiene: re-word row to "G4-stale qualifier APPLIED
  (re-baseline owed R7)" and never count qualifier-applications in
  close-counts without the intake tag. DOWNGRADE close -> intake-note
  grade; substance (qualifier itself) UPHELD.
- (3) "u6x-FLUSH7 a5-hunks folded" as a close: RISKIEST content. What
  landed: pre-Q5-plan code (51B-only/s01-signature + modes-first,
  both SUPERSEDED by Q5(a)/(b)/(e)), pre-gates unrun, 2-vector smoke
  with old-path by inspection only, HUNK1 baking the pow2-arm the
  L0[6]-boundary probe must arbitrate, HUNK2 resting on an unread
  footer/modes ASSUMPTION. Triage's 5 flags are honest and complete
  (pre-Q5-plan, pre-gates-overdue, bakes-probed-choice, all-RAW
  assumption, 2-vectors≠proof) — the fold text itself is accurate.
  The weakness is categorical: folding code-first pre-gate hunks as
  a "close" in the same count as verdict-folds invites proof-close
  misread. Subsequent FLUSH8 (real 0/47 + 0/8 + 0/40 BLOCKED) proves
  the fold's value was intake-only. CHALLENGE HELD as category:
  tag "intake-close (flags carry), not proof-close". Fold text
  UPHELD; close-count reading DOWNGRADED to intake grade.
- Net on counts: "6 closes + 2 notes" reads as 4 substance-folds +
  2 intake-folds + 2 notes. No content falsified; R20-cut precedent
  (7 -> 5+2) already established this hygiene — R21 needs the same
  sentence: never cite "6 closes" without the intake split.

L0-COMP ticket data completeness: SUFFICIENT to hold OPEN, 3 gaps
for a v2 addendum (not a refold):
- PRESENT and verified: mass (e00-E1 4515 cells ±0 frozen;
  4389/4515 = 97.2% HUF — arithmetic EXACT; census E1-HUF
  13325/16983 = 78.5% consistent); smallest e00 HUF n43 (x6+);
  exclusion (S5.7c no finder, want-arms 0, M35-T5 e00-RAW n+6 x5,
  zero COMP path = new level path not a region); non-transfer
  (u33 Task-1: L0 litc==n no-match artifact, Q4b-C3 match-eats-low-u,
  Q4c EXACT-gate forbids cross-level reuse); sequence R19 ->
  packer-core -> Q6 -> first-shape; options A/B/C with costs; NO
  triage position. Exclusion + non-transfer legs are the ticket's
  load-bearing walls and both are data-cited, not asserted.
- GAP (i) HUF-mass-gated %: ticket quotes cell counts but never the
  mass fraction the decision gates: 4389/13325 = 32.9% of all E1-HUF
  cells sit behind L0-COMP. A coordinator deciding A-vs-B needs that
  number (nearly 1/3 of Huffman mass, not just "4.5k cells"). ADD.
- GAP (ii) option-B battery scope: "full battery + fuzz re-gate
  (decode-0 + R11-class proof)" names the grade but not the runs:
  which batteries (R7-class fullbattery? R11-class fuzzdec? T5
  o79/tag-11 legs? Q1/B1-shape safety re-gate?). A cost without a
  run-list is not schedulable. ADD run-list or "scoped at decision".
- GAP (iii) option-C decision criteria: "decision with real numbers
  instead of census upper bounds" names no numbers: first-shape
  ident rate threshold? packer cost ceiling? deadline (before which
  merge/round)? Without criteria C is "later" not "when-X". ADD
  criteria + latest-decision round.
- Strengthening since filing (fold, not gap): Q6(a) upgrades the
  non-transfer basis (Q4b-C3 2u×2n -> 8u×dense×3sel, audit-R21 T2)
  and Q6(c) kills litc-threshold gating — both corroborate the
  ticket's exclusion/sequence data. Ticket v2 should cite Q6 as
  second witness. L0[6]-probe + Pass0/R16 do not touch the ticket
  (dec-side pre-gates, no e00-emission content) — no interaction.

Task-2 VERDICT: 4 substance-folds UPHELD; 2 intake-folds (G4-stale
DONE, FLUSH7 folded) DOWNGRADED to intake grade with re-wording;
"6 closes" needs the intake-split sentence. 2 time-bounded notes
behaved correctly (both filed since). L0-COMP ticket SUFFICIENT as
an open ticket; 3 addendum gaps (HUF-mass-gated 32.9%, option-B
run-list, option-C criteria/deadline) + Q6 second-witness cite.

## 3. PERFMUST-R5: MUST coverage COMPLETE, enc-growth QUANTIFIED

DUT hygiene first: M35 DUT (enc-u32 5735/206343B + dec-c19 1767),
frozen port_cli.r5 md5 859b2255 = R19's binary hash (cross-lane
DUT-identical, good); `make clean && make all` exit 0 zero warnings;
unit 933/0 over 34 (m24 19/0 + m26 24/0 = the re-pinned values —
consistent with R19/R17 G2-flip, fourth corroboration); zero port
edits, zero source reads. R4-owed u30 + NEW u32 both in DUT; c19
dec leg in DUT. Rig M1 Max shared + storm, min-of-11/15 throughout,
storm tails disclosed as worse than R4 (W4 med 105ms, deep max
177ms, MAXLEN single 551ms vs min 163ms) — noise handling is
explicit, single-shots INFO-only. Method wall-honest (CLI-built
binaries only, process-level timing same as R4).

MUST coverage: COMPLETE vs the R4 MUST set. Every row re-gated or
carried with a stated reason: determinism PASS 96/96; self-roundtrip
PASS 384 (96 + 288 dec rows); (a)/(b) UNVERIFIED wall with R6 ctx
(not dropped, not soft-passed); A1-ENC-NOINV PASS 0/40 + 40/40
identical; A2-DEC-LEVELBLIND PASS (outputs identical all lvls; skew
1.23-1.77 vs R4 1.16-1.32 honestly attributed to storm, functional
levelblind holds); enc-2x PASS; dec-no-growth PASS; ceiling-no-cliff
PASS; Huffman-dec GAP CARRIED (not buried — blocks PM-D1, stated);
over-long-5B-accept GAP added NEW (refuse-path fast 3-4ms measured,
accept unforgeable black-box with ds-sweep-10..1000-all-refuse as
negative evidence, not bare assertion); A5-RATIO carried INFO
(vacuous pre-parity, not re-gated — correct). No MUST silently
dropped, no GAP promoted to PASS. UPHELD.

Enc-growth: QUANTIFIED, not hand-waved. Two legs:
- Drift-immune leg (internal e01+/e00 overhead, same binary):
  192-row matrix (256K + 1M/4M 3-seed + 16M, 6fam x 4lvl), full
  ratio table per size/family. Worst systematic = runs reject-path
  1.69-1.70x (4M) + mixed 1.64x (16M, disclosed drift-confounded);
  typical non-run ~1.2x; zeros e01+ FLAT 0.73-1.01x (COMP fast path);
  e00 FLAT (L0 untouched). Pattern matches R4 shape (runs 1.57-1.65x
  -> 1.65-1.70x; text-etc 1.09-1.41x -> 1.06-1.61x) — the "u30+u32
  add zero new overhead class" inference rests on this leg and it is
  the right leg (same-binary ratios cancel rig drift). The delta vs
  R4 (+0.05-0.08x on runs top end) is within storm noise; claiming
  "zero new class" rather than "zero growth" is correctly hedged.
- Absolute leg (R4-pinned comparison): runs-e09 16M R5 295.5ms vs R4
  389ms = 0.76x FASTER on the pinned worst cell (no generational
  growth where R4 predicted movers); edge/mix 1.2-1.7x gen+drift
  CONFOUNDED, still <2x. Confound disclosed, not hidden (§5: "gen +
  drift confounded", "approximate (different bytes, shared-rig
  drift)"). Bound holds under either attribution — worst case <2x
  regardless of how much is gen vs drift. That is a bound, not a
  measurement of u30+u32's contribution, and it is presented as one.
- Precision limit (flagged, not a finding): single-DUT round cannot
  split u30 vs u32 contribution (no M34-vs-M35 A/B; R4 binary
  out-of-wall). Growth is attributed to "u30+u32" jointly — adequate
  for the may-grow gate, note for precision. Also 256K verdicts
  correctly down-weighted (codec ~7ms vs floor ~5ms); verdicts rest
  on 1M/4M/16M per R4 precedent. Sub-1.0 zeros ratios (0.73x) =
  floor/noise dominance, reported not smoothed. Honest throughout.

Dec leg + worst-cases: 288 own-bytes rows all ok; c19/u6w gates zero
measurable cost (same as R4 u6w finding); W4 2.6us/blk vs R4 2.4
(noise-banded, storm rerun 5.5us disclosed); L0cap 5.0/5.2ms;
W1-equiv 54.5ms/308MB/s PASS (0.80x vs R4; exact sha-forge noted
out-of-wall, equiv used — disclosed proxy); DEEP-NEST 7.3ms vs
41ms single-shot = storm noise (correct min-vs-single discipline);
MAXLEN no cliff; ALL-L0 refuse-fast INFO with walk-exact caveat.
PM-D1/D10 CLI-floor limit stated (§6.5, needs in-process/R-123/
quiet-rig). Gaps §6.1-6.6 all carried with proposes + owners
(battery-lane Huffman corpus, decoder-lane emit-harness) — none
dropped.

Task-3 VERDICT: MUST coverage COMPLETE (all R4 rows re-gated or
carried; new over-long-accept GAP added honestly). Enc-growth
QUANTIFIED via drift-immune overhead table + bounded absolute leg
(worst systematic 1.70x, pinned-worst-cell 0.76x, all <2x); "zero
new overhead class" supported by the right leg with correct hedge.
UPHELD. Precision note: u30-vs-u32 split unmeasurable single-DUT
(joint attribution adequate for gate).

## 4. Packer-Task1 plan: SOUND with one P3 gap

Reads: allow-list-only, and the list is the right list (S2.5/S2.6/
S3.1-S3.8/S4.1-Q18/S5.3/S5.5/S5.6 + App-A/C/D/E/R-081 + App-G/H-as-
Q4/Q6 + AMENDLOG Q1-Q37 + lzmesh.h API-only + DECISIONS M28-M35 +
u31/u32-head/u33-FULL + Q6-FULL + Q4 + HUF-CENSUS-R1-FULL +
REFRESH21 + OPEN-FIXES-r21 + COMPVERIFY-R19-FULL). Scope discipline
carries the u31/u33 lessons explicitly (no want_comp arm, no seam,
no emission; zero behavior change by construction; MANDATORY
real-decoder proof per claim; VERDICT-or-HELD; clean-negative-beats-
defect). Base pinned M35-verbatim; priors frozen; terminator
untouched (E2b CLOSED compverify-grade). Sequencing IMPROVED vs
u33's minimum: u33 ordered R19 -> packer-core -> Q6 -> first-shape;
pack1 starts with R19 DONE-port-side AND Q6 FILED (both read) — the
packer round inherits MORE gating data than u33's floor required.
Q6-owed/R19-owed both CLEARED on the record. Good.

Build order P1 -> P4 follows spec dependency (S3.7 tables before
S3.8 header before S3.3 index before S5.5 tests; self-tests last):
sound. Spec pins are concrete, not gestural: quantum
w23=min(34-clz(nSym),maxlen) + overflow-doubles + rebuild;
canonical ascending bit-reversed LSB-first; Kraft==0x10000 +
maxlen 10/5 + 2^maxlen table-index; S3.8 refill/meta/bitmap/Kraft1024
chain + used=8*popcount via S3.5; degenerate single-value -> two
1-bit codes; h_skew250 lane0 bytes + bitmap 0x100 dissection; S3.5
batch-40 i%8 (suffix batch-16); S3.3 index_size=max(4,(7*ib+12)>>3)
+ u32le idiom; c_code200k ib5 dissection; S5.5 MUST-exact rule list
(0->RAW, all-eq->REPEAT, n<=10->RAW, speculative+rollback iff
bits>=8n, tok-RAW 10-13 HUF@14, Test4 11-13 RAW + multi-distinct
rollback, residue-in-pads, const73); S5.6 RULE-PAD1 + RULE-PADHI;
S4.1-Q18 lit0-reject; S2.6 count0->RAW; S2.5 footer order. Two
in-file dissection anchors (h_skew250, c_code200k) give P1/P2
checkable vectors. Proof bar states validity-not-identity with the
full leg list (lane-decode exact + framing/C1-C12/Kraft/TIER/footer/
bo/walk + determ + cap-ladder + merge-battery oracle cross-legs) —
the audit-R15/R16 self-consistency≠conformance warning is
pre-answered in the plan. L0-COMP respected: NO e00 emission this
round; Q4a e00-u2-n42 shape as LANE-INTERNAL vector only, never an
emission claim. P4 calibration on Q6 goldens' shapes (modes/counts/
bo/fo/lens) complies with audit-R21 T4 constraint (ii): shape
reproduction, not threshold generalization — exact-shape-routed,
never edge-gated. Watch (not a gap): lane-internal e00-shape testing
must not accrete e00-emission scaffolding; plan's "never" line
holds iff P4 vectors stay shape-only.

ONE gap (P3): "S5.5 mode tests + speculative/rollback + residue"
does not name the unpinned S5.5 per-substream accounting (bits>=8n)
— Q6 Still-OPEN #3, k-gate PROBED-not-PROVEN (audit-R21 T1), the
exact rule P3 must implement ("rollback iff bits>=8n") resting on
an unpinned bit-accounting formula. The plan lists S5.5 rules as
MUST-exact without stating the fallback if the accounting formula
is underdetermined by spec text + Q6: implement pinned tests first
and flag per-substream accounting as merge-battery-decided? gate P3
on a Q6-followup (S5.5 accounting probe)? This is the plan's only
load-bearing assumption stated as a build step. ADD one fallback
line before P3 starts; do not let P3 silently bake a guessed
accounting rule (M31-class factory with a spec-shaped mold).
FLAGGED, plan-grade (no code exists to be wrong yet).

Task-4a VERDICT: plan SOUND (reads right, order right, pins
concrete, proof bar honest, L0-COMP + edge-margin constraints
respected, sequencing improved vs u33 floor). ONE gap: P3 needs a
fallback line for unpinned S5.5 per-substream accounting. UPHELD-
AS-PLAN with the P3 flag.

## 5. ONE refutation experiment (weakest claim in scope)

Weakest NEW load-bearing claim: pack1-P3's premise that "S5.5 mode
tests [are] MUST-exact [implementable]" from spec text alone —
specifically speculative-HUF + rollback-iff-bits>=8n and the
tok-RAW/Test4 rules — while the per-substream bit-accounting is
unpinned (Q6 #3) and Q6's own data shows onset is family/keyed, not
count-ruled (u14 island 75..78/79..81/82+; C2 RAW-to-24 vs C2b
HUF@15; oscillation holes @64/@68/@70; e01s7-clean-vs-e05s7-holed
same bytes). If the S5.5 rule text cannot reproduce Q6's 2374
measured verdicts, P3 would bake a guessed predicate. (Not
repeating queued probes: dense-island (audit-R21 T5), L0[6]-
boundary (audit-R20 T5), T5-replay (audit-R18/R19), Pass0/R16 —
all already owned elsewhere.)

S5.5-PREDICATE vs Q6-CORPUS re-analysis (zero decodes, 1 script,
packer lane, BEFORE P3 builds):
- Implement the S5.5 emission predicate PURELY from spec text
  (S5.5 rule list as pack1 pins it: 0->RAW; all-eq->REPEAT; n<=10->
  RAW; speculative HUF + rollback iff bits>=8n with the lane's
  current best accounting; tok-RAW 10-13 HUF@14; Test4 11-13 RAW +
  multi-distinct rollback) as a pure function over (family, n,
  tc/lc/lic/dc, lit-leg k) — no tuning to Q6 outcomes; freeze the
  predicate text first.
- Run it over every Q6-measured cell with logged counts (Q6(a)
  24-cell edges + extensions; Q6(b) T1/T2/T4 minima + T3 RAW runs;
  Q6(c) u14 island + C2/C2b/D3; Q6(d) D-legs; Q6(e) onset grids) and
  score predicted-vs-measured (RAW vs REPEAT vs COMP-non-HUF vs
  HUF) per cell.
- Prediction if P3's premise holds: predicate reproduces ALL Q6
  verdicts incl island/hole/oscillation cells (exact-shape, not
  just regime) — S5.5 is implementable MUST-exact and P3 proceeds
  with the frozen predicate.
- ANY systematic misprediction class (e.g. island band, C2 family,
  hole cells, e01-vs-e05 same-bytes splits) REFUTES MUST-exact-from-
  text and converts P3's premise to "S5.5-partial + accounting-owed":
  P3 then builds pinned tests only, carries the mispredicted classes
  as merge-battery-decided, and queues the S5.5 per-substream
  accounting probe as a Q6-followup BEFORE any emission round. A
  clean pass simultaneously retires Q6 Still-OPEN #3's accounting
  half and hardens the u34 (family,k)+margin gate with a second
  derivation.
- Cost: zero oracle decodes (re-analysis of in-wall Q6 file), one
  reviewable script, predicate text frozen before scoring (no
  post-hoc tuning — the tuning temptation IS the M31-class risk
  being fenced).

## 6. Final verdicts

- G2 flip-back: UPHELD (2-leg + corroboration, no vicious
  circularity; chain bottoms at M35-T5 single-source — inherited
  caveat, T5-replay owed). Labels: 1 DOWNGRADE ("oracle-CONFIRMED"
  -> "oracle-recorded + port-side value-confirmed"); "triangulation"
  -> "two-leg + corroboration".
- Refresh21: 4 substance-folds UPHELD; 2 intake-folds DOWNGRADED to
  intake grade (G4-stale DONE -> "qualifier APPLIED"; FLUSH7 folded
  -> "intake-close, not proof-close"); "6 closes" needs the
  intake-split sentence (4 + 2 + 2 notes). Time-bounded notes
  behaved correctly.
- L0-COMP ticket: SUFFICIENT-AS-OPEN (mass/exclusion/non-transfer/
  sequence/options all data-cited; 97.2% arithmetic EXACT).
  Addendum gaps: (i) HUF-mass-gated 32.9% (4389/13325); (ii)
  option-B run-list; (iii) option-C criteria + deadline; + Q6 as
  second witness to non-transfer.
- PERFMUST-R5: MUST coverage COMPLETE; enc-growth QUANTIFIED
  (drift-immune table worst 1.70x + absolute bound <2x + pinned
  worst-cell 0.76x); "zero new overhead class" correctly hedged on
  the right leg. UPHELD. Precision note: u30/u32 joint attribution
  (single-DUT split impossible).
- Packer-Task1: plan SOUND, UPHELD-AS-PLAN. ONE flag: P3 fallback
  line owed for unpinned S5.5 per-substream accounting (do not bake
  a guessed predicate).
- Refutation experiment: S5.5-predicate vs Q6-corpus re-analysis
  (zero decodes, frozen-predicate scoring; systematic misprediction
  class REFUTES MUST-exact-from-text, reroutes P3 to pinned-only +
  merge-battery-decided).
- Gaps (owed, not findings): ticket v2 addendum (3 items); P3
  fallback line; experiment script + frozen predicate; dense-island
  + T3-4pt (audit-R21 T5, still owed); L0[6]-boundary + Pass0 + R16
  pre-gates (still unrun, CRITICAL); T5-replay at wall-lift (closes
  G2's inherited single-source caveat + TC1/TC2/B2 legs); a7 live
  redrive 47/47 + 8/8 + o79-TRUE + L0cap + 422-spot; sanitizer
  re-run PRE-M36; goldens' merge-battery legs (self + o-dec-p +
  p-dec-o + byte-ident); R17's "AUDIT-R21 PARTIAL" + "PERFMUST-R5
  ABSENT" lines now STALE (both filed — fold at next verdict).
- No fabrication signal anywhere in scope; all findings are
  label-breadth, category hygiene, or addendum gaps — not data.
