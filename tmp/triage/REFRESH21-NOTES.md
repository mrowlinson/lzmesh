# REFRESH21-NOTES.md — OPEN-FIXES refresh21 (u33-NEGATIVE + AUDIT-R20-cut + u6x-FLUSH7-a5 + VERDICT-R16 + MAILBOX-#24/#25 + L0-COMP-ticket)

Date: 2026-09-17. Folds: GAPLOG-u33 CLEAN NEGATIVE (no pickable cell,
zero edits, sequenced R19->packer-core->Q6->first-shape, e00-E1 ticketed)
+ CLAIMS-AUDIT-R20 (P0-label downgrades, R20 7 closes -> 5 + 2 notes,
GO-M34-STALE + re-run PRE-M36, R8-honest/testlane-unproven, L0[6]-probe,
GAP-1/GAP-2) + GAPLOG-u6x FLUSH7 (attempt-5: HUNK1 Q1-51B + HUNK2 B1-modes
+ compile clean + 2-vector smoke; a6 proof in flight) + verdict REFRESH16
FILED direct (8/21, G2 RED-ON-PINS, G4-STALE applied, ~95% HOLD; R15
SUPERSEDED) + MAILBOX #24 + #25 FOLDED (#24: testlane-2ndhand + R8 +
mech-CLOSED + R16-grade; #25: R16-fold + R20-restatement + oweds; #25's
"audit-R20 ENOENT / u33 ENOENT" now STALE, both filed HERE) + Q6-ANSWERS
still ABSENT (ENOENT, no round, NOTE not close) + COMPVERIFY-R19 still
ABSENT (ENOENT, unrun runnable, NOTE not close) + prior OPEN-FIXES +
REFRESH20-NOTES. No .c read. No commits.

## L0-COMP architecture ticket (CENTRAL FOLD — data + options + costs, NO decision; coordinator-owned)

- DATA-mass: e00-E1 = 4515 cells (R6 per-sel e00 4515, +-0 frozen);
  4389/4515 = 97.2% HUF per census (E1-HUF overall 13325/16983 =
  78.5%). Smallest e00 HUF cell n43 (x6+). Q4a: ALL 13 onset rows e00
  (u1 21->22 REPEAT ... u2 41->42 MINIMAL HUF 43B ... u26 106->107);
  single-symbol NEVER HUF n=8..51; k=11-as-minimal REFUTED (true
  minima u2/n42 e00, litc14 e05-fam).
- DATA-exclusion (standing): S5.7c no finder; every want-arm 0 at e00;
  M35 T5 pins e00 RAW n+6 x5; zero e00 COMP path exists (cutting one =
  new level path, not a region). Triple-countermand vs e00-first: census
  "Do NOT lead with e00 n=43"; triage-R20 "NOT e00-n43 lane-out"; u32
  triage "e00-E1 = Huffman lane (out)".
- DATA-non-transfer (u33 Task-1 proof): L0 has no matches (S5.7c) so
  litc==n always; at L1/5/9 match parse eats low-u periodic textures
  (Q4b-C3: ALL COMP NON-HUF litc<=12, "low-u never reaches HUF under
  L5"); Q4a uniform-cycle family is low-u => same fate in-lane. e00
  RAW/HUF edge = no-match-parse artifact. Cross-level byte reuse
  (emit e00-shape bytes at L1/5/9) = unmeasured cell, wall-forbidden
  (Q4c litc EXACT-gate, H2 stricter than H1, texture-dependent).
- DATA-sequence (u33 VERDICT, re-confirmed): (1) R19 TC2 census post-M35
  (runnable NOW); (2) packer-core round (S3.7 package-merge + quantum +
  canonical-bitreverse maxlen 10/5 + S3.8 two-level header + S3.5 batch-40
  + S3.3 index + S5.6 pads + S5.5 tests/rollback/residue; VERDICT vs
  R-081 vectors at merge battery); (3) Q6 (higher-u onset u>26, C2-vs-C4
  texture = S5.5 bits>=8n per-substream, H1/H2 split, R-081 bisection
  completion, tag-11 round-2); (4) THEN first shape: smallest winning
  in-lane lit-only with constructible input (census nominates e01/e05/
  e09 n52..64 class: attackable 406/181/201 n>=52, once input bytes are
  wall-legible). u33 built ZERO bytes (B2 no-packer six subsystems +
  B3 byte-identity unprovable in-wall + B4 sequencing; blind build =
  S5.2-forbidden + M31-class defect factory).
- OPTION-A hold exclusion: e00 stays RAW n+6. COSTS: ~4.5k E1 cells
  permanently out of reach; E1 ceiling keeps e00 mass; S5.7c stands;
  zero arch risk; first-shape path unaffected.
- OPTION-B build L0-COMP path: new level path + finder design + S5.7c
  amendment. COSTS: architecture change (not a region); full battery +
  fuzz re-gate (decode-0 + R11-class proof); M31-class defect risk on
  an accept path; needs Q6 gating data first anyway. UNLOCKS: up to
  ~4.4k HUF cells IF oracle-identical.
- OPTION-C decide later: after R19 + packer-core + first-shape land,
  with measured first-shape ident rate + packer cost actuals. COSTS:
  decision latency; E1 stays open meanwhile. BENEFIT: decision with
  real numbers instead of census upper bounds.
- Triage takes NO position. Ticket stays OPEN coordinator-side until
  decided. Never cite e00-E1 as closable without this decision; never
  lead any emission round with e00.

## Source-by-source delta

- u33 CLEAN NEGATIVE FOLDED (was QUEUED after R19, packer-core first):
  Task-1 HONEST NEGATIVE (NO CELL: zero measured-ACCEPT HUF-winning
  cells simultaneously in-lane + measured + constructible; B1
  dominates; Q4b-D2 litc14 / Q4e text240 / census n52-n56 footers all
  unconstructible in-wall, EXACT-gate forbids forged extrapolation) +
  Task-2 BLOCKED zero edits (B2 no-packer u31-B2 stands thru M35; B3
  identity unprovable, validity-proof machinery exists for future
  round; B4 sequencing + Q6 gating data owed) + Task-3 none claimed +
  Task-4 frozen-by-zero-edit (5735/206343B M35-verbatim, grep u33 = 0)
  + Task-5 compile PASS. ## VERDICT CLEAN NEGATIVE. Enc docket row
  u33-queued -> packer-core-queue (net-0 rename with sequence); L0-COMP
  ticket split out (above). "Clean negative beats M31-class defect."
- AUDIT-R20 FOLDED (was ENOENT at #25; direct HERE): Task-1 P0 labels
  DOWNGRADED (Q1: tables PROVEN-grade, attribution PROBED-predicted,
  close-owed-at-Pass0; B1: mechanism UPHELD, prediction OPEN; exclusion
  UPHELD CLOSED; REV-8 predicate ANSWERED stands) + GAP-1 (09-led-59B
  unprobed vs FILLABLE trap -> re-word "59/75 partial-fill; 09-led-59B
  SKIP-unknown") + GAP-2 (B1 tok-pattern/L-form unpinned -> pin from
  P1+(b) BEFORE HUNK rework). Task-2 refresh20 closes 7 -> 5 + 2 notes
  (Q6-absent + REFRESH16-absent DOWNGRADED per audit-R19 T3b precedent;
  no content falsified; TESTLANE-GREEN non-fold independently UPHELD).
  Task-3 GO-M34 UPHELD-on-DUT, transfer REFUSED -> GO-M34-STALE, re-run
  owed PRE-M36 (sharpened: c19 16-line accept-path parsing attacker
  length bytes incl escape-31 full-u32 + u32 566 lines = zero sanitizer
  executions; "accept-only" is direction-proof not memory-safety-proof;
  F1 re-triage at re-run, don't carry "low" blindly). Task-4 SPECAPPEND-
  R8 marks HONEST (2 second-hand genuine; 6 direct verified/consistent)
  + testlane-green line HONEST but claim UNPROVEN (RED-ON-PINS stands;
  coordinator-inline 933/0 note does NOT repair missing DECISIONS
  record). Task-5 L0[6]-BOUNDARY probe QUEUED pre-hunk (sweep L0[6] x
  {s01ctx-n100, S1, 09-led-59B mint} ~30 cells/<60 decodes; ANY mismatch
  REFUTES extrapolation; draws ctx boundary before HUNK bakes one-hot
  OR nonzero universal). Schedule unaffected throughout; labels only.
- u6x FLUSH7 FOLDED (was FLUSH6 pre-code ZERO hunks; attempt-4/5 brief-
  flagged ONLY): attempt-5 code-only HUNK1 Q1-51B pre-gate (arm iff
  L0[4] even-nonzero + L0[5]==00 + L0[6] pow2 else SKIP fail-open; 59/75
  untouched; c19/u6w-priors untouched) + HUNK2 B1 modes narrow (arm iff
  all 4 mode lanes ==0 else SKIP; subsumes no-mode2 kept-harmless;
  R10R1 modes~0x40 -> SKIP) + COMPILE clean C11 -Wall -Wextra + SMOKE
  2-vector PASS (V1 R10R1-analog B1 -> ACCEPT ret1, was FAIL pre-hunk
  by inspection; V2 REV8-Nkill-analog Q1 sig-intact N=0-vs-1 -> REFUSE
  ret0 via A1 exactly-N; minted gate-level, no evidence). FLAGS (triage,
  not lane): (i) PRE-Q5 PLAN — HUNK1 = FLUSH6 51B-only/s01-signature
  (Q5(a) SUPERSEDES: 59/75 partial-fill, GAP-1 SKIP-unknown for 09-led-
  59B); HUNK2 = modes-first (Q5(b) SUPERSEDES: tc==1 + tok-pattern +
  L-form; GAP-2 unpinned); Q5(e) keyed-conjunction NOT implemented;
  Q5-consumption STILL OWED, reconcile may REWORK hunks. (ii) PRE-GATES
  OVERDUE — Pass0 + R16 cut-without (was "before first hunk"; hunk
  exists now; run before a6-proof-concludes/M36). (iii) HUNK1 bakes the
  one-hot arm choice the L0[6]-boundary probe must arbitrate (A5
  refuted one-hot at ONE point s01ctx-n100; fail-open SKIP->accept is
  valid-safe but REV-8-risky: non-one-hot REV rows would SKIP->accept;
  a6 MUST show 8/8 still refused). (iv) HUNK2 P1-modes==all-RAW is
  ASSUMPTION (footer/modes layout unread, wall); mut-sample must confirm
  no B1-cover loss (lane's own gap). (v) 2 vectors != proof; old-path
  check by inspection only. NEXT: attempt-6 full proof (47/47 + 8/8 +
  o79-shape + L0cap-class + 422-spot + freeze + VERDICT-or-partial).
- VERDICT-R16 FOLDED direct (was ABSENT-ENOENT at R20; R15 latest): 8/21
  hard-GREEN (G1/G3/G4-STALE/G7/G9/G10/G13/G15 + wall/iOS). ONE flip:
  G2 GO->RED-ON-PINS (M35 T4 925/8 intended-flips, test-owned). G4
  GO-STALE qualifier APPLIED (audit-R18 T2; re-baseline owed R7) ->
  CLOSES the G4-stale row. G6/G8 UP-in-red/partial; G12/G17/G19 UP-in-
  red; G16 HOLDS narrow red (u6x pre-code + reconcile-owed + pre-gates
  unrun); G21 DOWN-in-red STALER (4-rounds-stale). ~95% HOLD (dec96 /
  enc92->93 / ver94 / pub54->55). R15 SUPERSEDED (9/21 HOLD basis dead).
- MAILBOX #24 + #25 FOLDED (was tail #23): #24 (testlane-green 2ndhand
  unverified + SPECAPPEND-R8 8 entries H24-H30 normative-NONE + R19-
  mech-CLOSED rows + verdict-R16 grade + u6x-a5/Q6/R19/R11 oweds) +
  #25 (R16-fold direct + R20-restatement 7-closes/open-26 + oweds u6x/
  u33/Q6/R19/perfR5). #25's "AUDIT-R20 ENOENT / u33 ENOENT / FLUSH6"
  all STALE vs HERE (both filed, FLUSH7 landed). #22/#23 chain already
  closed R20, carried.
- Q6-ANSWERS still ABSENT (ENOENT direct, no round): time-bounded NOTE
  (not a close per T3b precedent). Q6-owed row HOLDS (Q5-open-1-6 +
  Q4b+ scope, queryprobe lane).
- COMPVERIFY-R19 still ABSENT (ENOENT direct, unrun): time-bounded NOTE
  (not a close). R19 HOLDS runnable post-M35 (u32 TC2 census gate
  unchanged).
- TESTLANE-GREEN: still NOT folded. Audit-R20 independently verifies
  absence (M35 record ends "pin flips owed", zero re-pin entry) +
  holds RED-ON-PINS (SPECAPPEND-R8 second-hand mark honest but claim
  unproven). Standing = RED-ON-PINS, cheapest close. Unchanged.

## P0 update (a5-hunks-landed + a6-proof-owed + pre-gates-overdue; R11 critical path; M36 gated)

- P0 row: u6x-a5 CUT (HUNK1+HUNK2, compile clean, 2-vector smoke PASS).
  a6 proof IN FLIGHT (47/47 ACCEPT + REV-8 8/8 refused + o79-shape +
  L0cap-class + 422-mut spot + freeze c19/u6w-priors + compile +
  VERDICT-or-partial). Fail-open SKIP direction = valid-safe,
  REV-8-risky until a6 shows 8/8 refused.
- Q5-consumption STILL OWED (a5 = pre-Q5 FLUSH6 plan; reconcile per
  Q5(a)+(b)+(e) + GAP-1/GAP-2 may REWORK hunks before M36).
- Pre-gates OVERDUE: Pass0 confirmatory (259 e00 tc>1 + 26-ctx census)
  + R16-probe narrowed (QA-blob legs, <50 decodes) + L0[6]-boundary
  probe URGENT (HUNK1 pow2-arm bakes the choice it arbitrates; run
  before a6-proof-concludes). All three BEFORE M36.
- M36 (dec-u6x post-VERDICT) still sole merge-pending; T5 mandatories
  STAND (o79-guard TRUE-o79 self+cross + tag-11-shape legs + REV-8
  re-close + q1-gate review + c19a/c19b extensions). NEW gate:
  sanitizer re-run on M35 tree PRE-M36 (GO-M34-STALE until then).
- R11 post-M36 CRITICAL PATH, unrun (0-new-rows gate + R10R1/R10R3
  regression + REV-8 8/8 re-close + 422-triage + R9R1/R9R2 lineage;
  same pools/seeds/pinned oracle; R10 DUT=M33; M35 lands first).
  Doubles as P0-close proof + attribution close (Pass0/R11 per audit).
- Bake warning STANDS + A5-trap (HUNK1's pow2-arm is live-fire on the
  trap boundary: fail-open side, probe + proof decide).
- Labels per audit-R20: "P0-Q1 tables-closed, attribution predicted
  (Pass0 confirms)"; "P0-B1 mechanism closed, attribution predicted".
  Never "CLOSED" unqualified.

## Counts

- Closed this refresh21: 6 (u33 CLEAN NEGATIVE folded; AUDIT-R20 folded
  with 5+2 cut applied; u6x-FLUSH7 a5-hunks folded with flags; VERDICT-
  R16 folded 8/21 + G2-flip + G4-stale-applied; MAILBOX #24+#25 folded;
  G4-stale qualifier DONE) + 2 time-bounded notes (Q6-still-absent,
  R19-still-absent; NOT closes per T3b precedent) + R20-bundle ROLLED
  to R21-bundle. R20 close-count CORRECTED 7 -> 5 + 2 notes (audit-R20
  Task-2; never cite R20 as "7 closes").
- New/updated this refresh21: L0-COMP-ticket NEW (coordinator arch
  decision, data + 3 options + costs, NO decision) + L0[6]-boundary-
  probe NEW (verify pre-hunk, URGENT post-HUNK1) + packer-core-queue NEW
  (enc docket, replaces u33-queued net-0: R19 -> packer-core -> Q6 ->
  first-shape e01/e05/e09 n52..64) + P0 UPDATED (a5-landed/a6-owed/pre-
  gates-overdue/labels-narrowed) + M36 UPDATED (+ sanitizer-pre-M36
  gate) + sanitizer row -> GO-M34-STALE (bundle sharpened, re-run PRE-
  M36 + F1 re-triage) + testlane-pins HOLDS (RED-ON-PINS audit-held) +
  R19 HOLDS runnable + R11 HOLDS critical path + Q6-owed HOLDS + R7
  HOLDS staged + G4-stale CLOSED + R21-bundle rollover.
- Open: 27 (R20 26 -1 G4-stale-closed +1 L0-COMP-ticket +1 L0[6]-
  boundary; u33->packer-core net-0): 1 P0 (a5-landed / a6-owed / pre-
  gates-overdue / R11-post-M36) + 1 P1 (ZA-415 remainder; REV-8
  predicate-answered re-close-owed-post-narrow inside P0); split-
  deciders 3 (Pass0 confirmatory-overdue + R16-probe narrowed-overdue +
  L0[6]-boundary-urgent); intake 1 (IOS-R2 PENDING-direct); audit-owed
  1 (S5.2-gap/T5-replay-EXTENDED; G4-stale DONE); encoder docket 5
  (E1-remainder + E2c-floor + E-B2-general + ENC-PARITY + packer-core-
  queue; TC2 merged, u33-negative); test-pins 1 (8-pin flips owed,
  red-on-pins); merges-pending 1 (M36 dec-u6x post-VERDICT); coordinator
  1 (L0-COMP-ticket OPEN); rerun bundle R21; models lump (R-002/R-100/
  Q26/U9-beyond/U15-G4LONG/G8/R-015-mech/R-116/dup-slot/S4.4-C-NEW1/
  U25-HUF/j==0/U27-REM9-live/g2b-reverse/rem<9-analogs/U23-TOKREPEAT-
  watch/wider-trail+NARROWED/QE-modes+wording-fixed/tag-11-REFUTED/
  N-regime-Q5-corrected+L4-basis/Q4b+-followups/S5.7c-L1-DENIED-M34/
  U32-TC2-MERGED/c19-MERGED/u6x-FLUSH7-a5-pre-Q5-plan/Q5-ANSWERED-abcdef/
  R-081-partial/audit-R17-split-PROBED/Pass0-confirmatory-overdue/
  R10-books/R18-books/audit-R18-split+label/S5.2-gap/T5-replay-EXTENDED/
  publish-B1-B10/R19-runnable/perf-R4-MUSTs/Q5-open-1-6/Q6-owed/packer-
  core-queued/testlane-8pin-owed/audit-R19-SOUND/sanitizer-GO-M34-STALE/
  R7-staged-60080c8a/SPECAPPEND-R6-intake-only/Q5-absent-vacated/
  audit-R20-cut-5+2/R20-closes-corrected/L0-COMP-ticket/L0[6]-boundary/
  GAP-1-09-led-59B-SKIP/GAP-2-B1-tok-pattern/u33-NEGATIVE-clean/R16-
  filed-8/21/R15-superseded/G4-stale-APPLIED; R12C/D closed, F5-moves
  reclassified, OVH/LENORD refuted, TOKREPEAT done, E2c-floor live,
  U29-labels CLOSED-out, U30-TC1 CLOSED-out, u6v-B1 refuted out,
  QB-closed-untestable out, Cand-A-DEAD out, k11-REFUTED out, s313-
  CLOSED out, REV-8-closed-leg out, R16-probe narrowed-IN, IOS-R2-GO
  out-to-intake, A5-one-hot REFUTED out, u33-queued RESOLVED-out);
  batch-7 (+publish-R2 feeder).

## Ranking rationale (P0 a6-proof TOP; pins cheapest; pre-gates overdue; M36+R11 critical path; R19 runnable)
Decoder is P0: a5 cut code-first on the pre-Q5 plan with pre-gates
unrun — a6 proof (47/47 + 8/8 re-close + o79 + L0cap + 422-spot) is now
the TOP item, with Pass0/R16/L0[6]-boundary owed before it concludes
(HUNK1's pow2-arm makes the boundary probe urgent; fail-open direction
puts REV-8 re-close at risk until shown refused). Q5-consumption +
GAP-1/GAP-2 reconcile may rework the hunks before M36. M36 (dec-u6x
post-VERDICT, + sanitizer-pre-M36 gate) + R11 re-fuzz (47/47 + 8/8 +
0-new-rows) decide the P0 + close attribution. REV-8 8/8 stays binary-
proven-but-UNSAFE. ZA-415 persists P1. Testlane 8-pin flips stay the
cheapest close overall (RED-ON-PINS audit-held; 933/0-green talk is
second-hand until a direct re-pin record lands). Encoder: u33 negative
clears the queue — R19 census (RUNNABLE post-M35) then packer-core
round, Q6 gating data, first-shape e01/e05/e09 n52..64; e00-E1 waits
the coordinator's L0-COMP decision (ticketed, no triage position).
Proof bundle third (M36 + R11 + R19 + R7-staged + COMP-R10 fold + Pass0
+ R16 + L0[6]-boundary + T5-replay-extended + wrap + M12 + o79-guard +
pins + C-NEW1 + primes-defs; sanitizer GO-M34-STALE, re-run PRE-M36).
Models fourth. Perf/docs batch last (+publish-R2 feeder: promote only
after B1-license + B5-GO-verdict; perf-R4 enc-2x PASS filed, oracle
MUSTs unverified, R5 owed post-u30/u32).
Re-rank u6x/u33/L0-COMP: u6x = P0-REMEDY coding (FLUSH7 a5-hunks landed
pre-Q5-plan, a6-proof owed, pre-gates overdue, reconcile-may-rework;
M36 depends on its VERDICT); u33 = CLOSED-NEGATIVE clean (no cell, no
shape, zero edits, sequence filed); L0-COMP = COORDINATOR ticket OPEN
(~4.5k e00 cells, exclusion data + 3 options + costs, NO decision).

## Reruns owed (verify lanes, not triage; DUT currency pinned)

1. Testlane 8-pin flips (CHEAPEST, test lane): m24-u6q-dec 5 ->
   accept-exact over-long-5B pins + m26-shaper12b-veto 3 -> COMP-exact
   D1-family pins -> G2 re-green 925/8 -> green. DUT=M35. Zero code
   risk (M23/M30 adjudicated, audit-R20 held). Direct re-pin record
   lands in-wall (DECISIONS addendum or test-lane log).
2. COMP-R19 u32 TC2 census post-M35 — RUNNABLE (still unrun, ENOENT):
   TC1-style flips? R-class legs? 0 other rows move vs R18 DUT=M34
   baseline? R18 132-flip + TRAIL/R12CD pins are the frozen compare.
   DUT=M35. Precedes all Huffman work.
3. Sanitizer re-run on M35 tree PRE-M36 (SHARPENED per audit-R20; was
   post-M35/M36 window): GO-M34-STALE until then; never cite
   sanitizer-GO for M35. Covers c19 16-line accept-path (escape-31
   full-u32 parsing, zero executions) + u32 566 lines (zero coverage).
   F1 re-triage at re-run (M34-DUT "low" does not carry blindly);
   F2 test-lane fix rides along.
4. L0[6]-boundary probe URGENT post-HUNK1 (audit-R20 experiment, oracle
   lane, pre-hunk gate now overdue-adjacent): sweep L0[6] over {00,
   one-hot-8, nonzero-non-one-hot x4} x {s01ctx-n100, S1, 09-led-59B
   mint} all-else-fixed (~30 cells + controls, <60 decodes, o5.py
   harness). ANY mismatch REFUTES extrapolation, draws ctx boundary
   before M36 bakes HUNK1's pow2-arm. Run before a6-proof-concludes.
5. Pass0 confirmatory + R16-probe narrowed (OVERDUE — HUNK1 cut without
   them): Pass0 parse 259 e00 + 21-valid tc census (no build); R16 QA
   frozen oracle-accept tag-11 blobs + R8R1/s01 control to M33 port
   decoder (<50 decodes, no oracle). Run BOTH before a6-proof-
   concludes/M36. Pass1 (1 build, only if Pass0 inconclusive): B1-
   SKIP-only redrive 259+21.
6. GAP-1 + GAP-2 (u6x docket, before HUNK rework): re-word trap to
   "59/75 partial-fill; 09-led-59B SKIP-unknown" + implement SKIP in
   09-led-59B (fail-closed accept per Q5(e)); pin B1 tok-pattern +
   L-form from P1 + Q5(b) edges.
7. u6x-a6 full proof (dec lane): 47/47 ACCEPT + REV-8 8/8 refused +
   o79-shape + L0cap-class + 422-mut spot (confirm no B1-cover loss
   from HUNK2 all-RAW assumption) + freeze c19/u6w-priors + compile +
   VERDICT-or-partial. Q5-reconcile rework first if needed (Q5(a)
   59/75-fill + Q5(b) tc==1-gate + Q5(e) predicate).
8. M36 dec-u6x merge (after u6x VERDICT; sole merge-pending): Q1
   ctx-narrow per Q5(a)+(d) + B1 tc==1 re-gate per Q5(b) + predicate
   per Q5(e); o79-guard + tag-11 + REV-8 re-close MANDATORY at T5;
   q1-gate pin review; c19a/c19b extension legs cheap-queue (escape-31
   point + explicit tag-11 forges). DUT-becomes M36. Sanitizer pre-gate
   (item 3) runs BEFORE this merge.
9. FUZZDEC-R11 post-M36(u6x) — CRITICAL PATH (0-new-rows gate + R10R1/
   R10R3 regression + REV-8 8/8 re-close + 422-mut triage + R9R1/R9R2
   lineage; same pools/seeds/pinned oracle; R10 DUT=M33; M35 lands
   u32+c19 first; doubles as P0-close proof + attribution close).
10. Fullbattery-R7 post-clean-dec — STAGED, campaign owed post-M36 (E1
    drop incl u27+u29+u30+u32 + TC1/TC2 flips + E2b-640/E2c-108 HEAD
    counts + TRAIL 96 + g2b E1 growth + E2a ceiling hold; decode-0 MUST
    hold = Q1/B1 safety re-gate; s313 already closed Adv-0; R6 DUT=M28c
    stale). RE-STAGE MANDATORY per checklist (M35-close MET, u6x-merge
    owed; dry-run shards pre-u6x must NOT mix into campaign; re-point
    probe.py PORT). R7-on-M35 = enc-census-only, FLAG not campaign.
11. Packer-core round post-R19 (census attack order; enc lane): S3.7 +
    S3.8-header + S3.5 + S3.3 + S5.6 + S5.5-tests/rollback/residue,
    VERDICT vs R-081 vectors at merge battery. THEN Q6 gating data
    (item 22) THEN first-shape e01/e05/e09 n52..64 (smallest winning
    in-lane lit-only with constructible input). NEVER e00-first
    (L0-COMP ticket OPEN).
12. COMP-R10 fold (implied ran; u23 census compverify-grade; cite
    nothing beyond R11/R12/R13/R14/R17/R18 restatements until folded;
    verdict10 graded R10 direct — triage still owes fold).
13. T5-REPLAY at wall-lift, EXTENDED (audit-R18 + audit-R19 experiments):
    TC1-replay (6 goldens x4 legs ~72 execs + freeze) + TC2/B2-replay
    (5 TC2 goldens + flip cell + 5 c19 forges, ~24 cells x4 legs <150
    execs + freeze/o79). Predict 18/18 TC1-ident + 18/18 TC2-ident at
    pinned sizes + 12/12 both-accept + cross-legs exact. ANY nonident/
    refuse REFUTES the load-bearing M34-T5 / M35-T5 legs. Extensions:
    escape-31 over-long + u=254/255 point (c19a) + explicit tag-11
    forges (c19b) + 12-cell sweep-flip oracle-accepts samples (TC1 +
    TC2).
14. S5.2 battery at wall-lift: sweep-132 (TC1) + sweep-126 (TC2) oracle-
    confirm (E1 re-baseline) + TRAIL/R12CD oracle re-compare on M35+
    DUT + R12CD lane-exact inputs (GAPLOG-u27 out-of-wall). Nothing
    sweep-level citable as S5.2 until then (gap NARROWED by TC2/B2
    record-only, still OPEN).
15. Wrap-probe rerun with updated offsets (79B 3-block frames) + oracle
    cross-legs (closes #53 forged-vector + #58 u6r legs beyond merge-
    proof; R18 also no wrap coverage).
16. M12-62879/80 re-probe vs 3-block frames (CLI rc vs byte-exactness;
    enc/fuzz lanes).
17. R-R15 discriminating cell (§G-2) + R-116 dual-fault battery (NO wrap-
    adjacent shapes until C-NEW1 ruled).
18. D-B7 positive boundary probe (audit #14) + Huffman-emit cell + oracle
    cross-decode (audit #28) + Q26 collision cell + F §2 MTF vector + A2
    quiet-rig rerun + Linux LSan/ASan + HUF-bearing dec rate (perf-R4
    GAP) + sanitizer F1/F2 follow-up at re-run (item 3 covers schedule).
19. U23-TOKREPEAT watch (unobserved; R12B zero COMP/COMP non-ident,
    R12+R13+R14+R17+R18 add zero; R17 discovery gap/lead/xyz families
    silent) + u21/u23 rem<9 analogs (sibling-owned; u23 n29 golden needs
    re-proof if gated; u27 carries its own U27-REM9 live).
20. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/M6/M7 controls as CR
    battery) + D-G1..D-G4 coordinator application to SPECFINAL-v2 + Q1
    family-gating rule (QA P1-UNSAFE: (i)/(ii) s01-scoped or dropped;
    coordinator-owned; P0-urgent, Q5 tables + L0[6]-probe are the
    evidence base) + S5.7c L1-ticket (e01 take-point lane ticket; DENIED
    for M34 per R18, stays lane-owned, oracle-side arbitration) + S5.2
    conformance-battery spec (audit-R18 T4).
21. o79-leg guard (M31 lesson): multi-block L0 legs (self + oracle-cross
    on TRUE o79 79B/62880B) + tag-11-shape legs (QA) mandatory for every
    dec merge; M36 must run both + REV-8 re-close legs.
22. Test lane: 8-pin flips NOW (item 1) + trailing-short + TC1 unit/
    battery pins (pin-able NOW vs M32 202/202 + R17 96/96 + M34 279/279)
    + R10-shape pins (469 shapes unit-blind; pin vs R10R1/R10R3 +
    added_r10.log valid list) + TC2-shape pins post-M35 (pin-able vs
    M35-T5 + u32 1721-probe record) + m31-q1-gate 20/0 REVIEW (s01-scope,
    must not bake the refuted universal; A5 adds: must not bake L0[6]
    one-hot; HUNK1 arm under review until probe + proof) + idx-8B rule
    check for N-rule consumers + n39-shape pins (M28 green-but-blind
    note carried).
23. Primes definitions (coordinator): r0l/r3c/x8vo shape bytes or claim-
    set pointer + "R12EF+R13 legs per c19" definitions (R18 re-check
    BLOCKED; proxy is NOT confirmation).
24. Q6 round (queryprobe lane; Q5 answers P0-mech, NOT these): Q5-open-
    1-6 (T=0-outside, S7-L0[8]-FULL, 09-led-59B, 01-led-N7, true-R10-
    bytes via Pass0-lane, L0[6]-boundary) + higher-u onset formula (u>26)
    + C2-vs-C4 HUF texture mechanism (S5.5 bits>=8n per-substream) + Q4d
    L4-vs-context basis + H1/H2 confound split (dc=0 vs dc=1) +
    outpos-shift + abc-pin + 59B/75B multi-context + R-081 bisection +
    tag-11 round-2. Gates packer-core emission rule + first shape.
25. IOS-R2 direct fold (when file lands in read-allow; intake-only until
    then; agree-cells-only blind spot needs absolute pins next round).
26. Publish-R2 (after B1-license + B5-GO-verdict; refresh on R11+R19+R7
    verdicts + M35 tail; feeds B8/B9). (G4-stale DONE R16, out.)

## Traps (R21 new/changed; all R20 traps carry unless superseded below)

- R20 close-count CORRECTED 7 -> 5 + 2 time-bounded notes (audit-R20
  Task-2 per audit-R19 T3b precedent). Never cite R20 as "7 closes".
  Absence-of-file is never a close (Q6/R19 still-absent = notes).
- P0 labels NARROWED per audit-R20: "P0-Q1 tables-closed, attribution
  predicted (Pass0 confirms)"; "P0-B1 mechanism closed, attribution
  predicted". Never "CLOSED" unqualified. Schedule unaffected.
- 59/75 trap RE-WORDED (GAP-1): "59/75 partial-fill (42/82-led only);
  09-led-59B SKIP-unknown" (fail-closed accept per Q5(e)). Never cite
  "59/75 FILLABLE" unqualified. B1 tok-pattern/L-form MUST pin from
  P1+Q5(b) before HUNK rework (GAP-2).
- Sanitizer = GO-M34-STALE (transfer to M35 REFUSED). Never cite
  sanitizer-GO for M35. Re-run owed PRE-M36 (not post-M36 window).
  c19 accept-path + u32 566 lines = zero sanitizer executions. F1
  "low" does not carry to re-run (re-triage there).
- u33 = CLEAN NEGATIVE (no cell, no shape, zero edits). Never cite u33
  emission/bytes. Emission order fixed: R19 -> packer-core -> Q6 ->
  first-shape e01/e05/e09 n52..64. Never e00-first.
- L0-COMP ticket OPEN, coordinator-owned. Triage takes NO position.
  Never cite e00-E1 (~4.5k cells, 97.2% HUF) as closable without the
  decision. e00 stays RAW n+6 until decided.
- u6x = FLUSH7 a5-hunks (attempt-5 code-first, PRE-Q5 plan, pre-gates
  unrun, 2-vector smoke only). Never cite u6x as Q5-consumed /
  proof-complete / VERDICTED. HUNK1 pow2-arm + HUNK2 all-RAW-arm are
  fail-open (valid-safe, REV-8-risky); a6 proof + L0[6]-probe decide.
  Never cite "FLUSH6 pre-code" (stale) or "a4/a5 unconfirmed" (a5
  LANDED in-file; a6 in flight).
- Testlane RED-ON-PINS STANDS (audit-R20 held; SPECAPPEND-R8 mark
  honest, claim unproven; coordinator-inline note repairs nothing).
  Never cite 933/0-green in-wall until a direct re-pin record lands.
- R16 FILED 8/21 (G2 RED-ON-PINS, G4 GO-STALE APPLIED). R15 SUPERSEDED.
  Never cite R15-latest. G4-stale row CLOSED (re-baseline owed R7).
- R7 dry-run "SHRINK visible" (ENC_DIFF 1586 vs 1664) = uninterpretted
  dry-run delta, never a result (re-stage + rm shards still owed).
- DUT currency: R10 DUT=M33; M35 = u32+c19 (enc 5735/206343B + dec
  1767); R19 runs post-M35; R11 runs post-M36 (never post-M35); R7
  campaign post-M36 (R7-on-M35 = enc-census-only FLAG); sanitizer
  M34-STALE.
