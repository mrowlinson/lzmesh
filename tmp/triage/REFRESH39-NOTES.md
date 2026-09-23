# REFRESH39-NOTES.md — OPEN-FIXES refresh39 (A40-F1-REWORD FIRST + A40-fold + u7-FIX-LIVE + R28-DIRECT + #61/#62; R29 ABSENT)

Date: 2026-09-17. Base R38
(open 30: 1 P0 P0-R7R1
u7-running + 1 P1 ZA-415).
Folds: AUDIT-R40 FULL
direct (CHAIN SOUND, R37
MOSTLY UPHELD, 1 FLAG
direction-inverted + 5
INFO; F1 REWORD DONE HERE
first-order triage-wide;
F2 carry; F3 satisfied-
by-R38; F4 superseded-
by-u7; F5 sequencing
closes) + u7 FIX-LIVE
direct (GAPLOG-u7 VERDICT:
H4 1-hunk +49/-0 verdict-
monotonic, 29/29 ACCEPT-
exact byte-exact, REV-8/
R10/CC/PINSET/ACC51/Q8
all green+frozen, c19-
identical, m24-gap; P0
stays OPEN until merge+
tail) + R28-DIRECT (FIRST
direct; R38-second-hand
UPGRADED: 10/21 + G16-
REMOVE + P0 + ~98% +
blockers all CONFIRMED;
R28 states NO direction
— A40 corroborated
direct; 77 wrong-unit +
R36b-label direct-
confirmed; open-28 stays
SUPERSEDED) + #61/#62
intake (#61 PUBLISH/
TWOBUILD/TAIL/R37 rows
VERIFIED vs R38-direct,
H1-stale sequencing no-
fault, R7-path row
corroborated; #62 A40/u7
rows VERIFIED vs direct,
R40-F4-supersede
concurred). R29 ABSENT
(verdict lane holds R28
only — note which: R28
direct used). No .c read.
No commits.

## L0-COMP ticket status (REWORDED per R40-F1; HOLDS coordinator-owed; decision UNBLOCKED decoder-axis; NO decision; triage NO position)

- R7 DEC_A e00 =
  decoder-refuse-side
  residual (u6x UNDER-
  narrowed refuse gate,
  Q1-51B residual), NOT
  emission path.
  Substance "not
  emission" CORRECT,
  upheld per A40. Never
  conflate P0-R7R1
  refuse-side rows with
  emission question.
- R37-ERRATUM: R37
  "DECODER over-fire /
  accept-side rows" +
  R38-carry "decoder
  over-fire" INVERTED
  (see REWORD section).
  Corrected HERE.
  Never cite inverted
  forms.
- Addendum gaps STILL
  OWED (v2, not refold):
  (i) HUF-mass-gated
  32.9% (4389/13325);
  (ii) option-B run-
  list; (iii) option-C
  criteria + latest-
  decision round; +
  Q6 cite as second
  witness to non-
  transfer.
- e00 43B golden stays
  LANE-OUT until ticket
  rules. e00 stays RAW
  n+6. Never cite e00-
  E1 as closable; never
  lead any emission
  round with e00.

## R37-ERRATUM + R40-F1 REWORD (FIRST ORDER — done HERE, triage-wide + downstream)

- INVERTED (NEVER cite):
  "decoder-ACCEPT vs
  oracle-REFUSE" /
  "u6x over-fire / hunks
  widen ACCEPT past
  oracle" / "P0-R7R1
  accept-side" /
  "DECODER over-fire"
  (L0-COMP).
- CORRECT (cite these):
  "decoder-REFUSE vs
  oracle-ACCEPT" /
  "u6x residual/under-
  narrowed refuse gate
  (Q1-51B residual)" /
  "P0-R7R1 refuse-side".
- Evidence: #57 first-
  hand (oracle-ok-exact
  + port-refused-empty
  rc10 fail-closed) +
  A39 + R28 non-
  commitment (DIRECT-
  CONFIRMED HERE: R28
  states NO direction)
  + u7 TRACE (Q1 SOLE
  refuser, b8-key
  residual, verdict-
  monotonic H4).
- Fix lane unaffected
  mechanically (works
  from round7/ files).
  Proof bar STANDS
  direction-neutral
  (29/29 + 0-new +
  no-growth + lineage).
- OPEN-FIXES sweep: 2
  inverted instances
  reworded in place
  (R37 header row + R37-
  New P0 row:
  "u6x-over-fire" ->
  "u6x-residual-refuse
  [R39 R40-F1]"). R37+
  sections fully swept
  (only possible P0-
  R7R1 locations; P0
  born R37). Legacy "P0
  R10-over-fire" (u6x-
  a8, closed R29) is a
  DISTINCT historical
  row name — out of
  scope, untouched by
  design; legacy R17/
  R19 mechanism "OVER-
  FIRE" means refuse-
  gates firing broadly,
  consistent with
  corrected form.
- Non-editable carriers:
  REFRESH37-NOTES +
  REFRESH38-NOTES L0-
  COMP wordings carry
  inverted form
  (historical, frozen)
  — erratum HERE
  governs; never cite
  those wordings. u6-
  FLUSH5 + GAPLOG-u7
  titles "u6x over-fire"
  stale-per-A40-F1
  (wording only; u7
  mechanism findings
  already describe
  residual refuse gate;
  reword at M38 intake).
- Downstream: R29 +
  publish B-row + TAIL-
  RUN must cite
  corrected direction.

## Source-by-source delta

- AUDIT-R40 FOLDED-FULL
  direct (CHAIN SOUND,
  R37 MOSTLY UPHELD, 1
  FLAG + 5 INFO):
  (1) Basis R7R1-29
  UPHELD (29 DEC_A e00
  olen-51/tag-01/n=50..
  100, 29/29 redrive,
  470-boundary 29/441,
  same-12B splits, F9c
  holds, zero misdecode;
  matches #57 first-
  hand EXACTLY; A39
  concurs). (2) F1 FLAG
  direction-inverted
  ADOPTED + REWORD DONE
  HERE (above). (3)
  P0-dead narrowing
  UPHELD (probed-
  classes-only Q8/Q12/
  Q13; independent
  convergence w/ R28
  B2-only + A39-F3).
  (4) Repro UPHELD +
  proof-bar UPHELD
  direction-neutral.
  (5) R36-stack UPHELD
  (no fork vs #58 FULL
  653L; 29+1-0=30
  EXACT; P1 1->1).
  Findings adjudicated
  HERE: F1 FLAG reword-
  done (above) + F2
  R36-notes-stale CARRY
  (file EXISTS 653L;
  correct-at-read lag,
  no fault; R39 direct-
  fold OPTIONAL-low-
  value, two downstream
  verifications already)
  + F3 30<->28 SATISFIED-
  by-R38 (R38 formal
  adjudication stands;
  A40 opinion 30-
  continuous CONCURRED;
  never-a-row adopted)
  + F4 u7-watch
  SUPERSEDED-by-u7-FIX-
  LIVE (below; "never
  cite u7-fixed"
  RETIRED) + F5
  sequencing (R37-
  rerun-2 CLOSED: R28
  filed + DIRECT HERE;
  R37-rerun-6 SPLIT-
  RESOLVED: R7-leg
  closed R38, A38
  DIRECT still owed;
  Q11-consume partial
  carries; grammar MOOT
  adopted). A39-carry
  ALL DISPOSED
  CONCURRED (open-28
  SUPERSEDED
  convention-not-fault;
  F1->R29; F2
  satisfied-by-absence;
  F3 matches; F4
  triage-leg R38 /
  verdict-leg R29; F5
  R20-spot owed; F6
  no-action). Fold-
  fidelity ALL UPHELD
  concurred (A37 FULL
  faithful; T5-R1
  triple-convergent;
  #56 VERIFIED vs
  R36-direct; ENC-937/
  E2a-0/COMP-45.2%
  INFO-no-rows). A40
  R7-fallback (#57
  mailbox-first-hand)
  SUPERSEDED by R7-
  DIRECT (R38).
  TRIAGE net-0.
- u7 FIX-LIVE FOLDED-
  DIRECT (GAPLOG-u7
  FLUSH1-5 + VERDICT;
  P0-R7R1 fix LIVE
  lane-grade): REPRO
  GREEN 29/29 x4
  (oracle 29/29 rc0:
  len-n, bin-port 29/
  29 rc10:0, lane+m36
  ret0 29/29; 29 blobs
  extracted via
  dec_triage.py recipe;
  run/vectors are RAW
  inputs NOT blobs;
  lane==M36 IDENTICAL
  baseline; S5.13 does
  NOT exist, S5 ends
  S5.9) + TRACE (Q1
  SOLE refuser: q1off
  29/29 ACCEPT, b1off
  0/29 change; B1
  uninvolved bo=11!=
  fo=40 SKIP; C16/C19/
  replay uninvolved;
  F7 sig<=>s01
  REFUTED; frame
  uniform non-
  discriminating; 441
  = 89 RAW-tag00 +
  352 COMP) +
  DISCRIMINANT L0[8]
  (R7R1 b8 17-value
  set never 02; REV8-
  sig {02,00,02};
  acc-sig-34 b8=02
  x28 + other x6 all
  N=1; near-miss
  pairs differ ONLY
  b8; ZERO H4
  contradictions) +
  H4 RULE (sig-L0:
  b8==02 full-path
  UNCHANGED; b8==00
  +N==1+no-tag11
  FAIL-A6; else SKIP;
  non-sig/59/75/B1/
  c19 UNTOUCHED) +
  FIX CUT (lz_u6v_q1_
  gate is51 sig-branch
  ~L602-652; pure-
  gated insertion,
  full path below
  byte-untouched;
  verdict-monotonic;
  compile CLEAN) +
  PROOF GREEN (R7R1
  29/29 ACCEPT byte-
  exact vs oracle;
  R10-47 47/47 pre/
  post IDENTICAL;
  REV-8 8/8 REFUSE
  zero reopen, all
  keep-classes
  intact; Q8-census
  18 pins / 30
  refuse-legs REFUSE
  no fail-open; CC
  64/64 IDENTICAL;
  PINSET-124 90/90
  exit-0 frozen-
  baseline-exact;
  ACC51-352 352/352
  IDENTICAL; freeze-
  diff EXACTLY 1
  hunk +49/-0 vs M36
  sha be43628b;
  c19 byte-IDENTICAL
  shifted +49;
  compile CLEAN;
  frozen testlane
  binaries untouched).
  Direction CORRECT
  in findings
  (decoder-REFUSE vs
  oracle-ACCEPT);
  lane title "u6x
  over-fire" stale-
  wording-only. Gaps
  carried: (i) m24
  out-of-wall (M38
  must supply
  substitute; no
  lane substitute
  in-wall); (ii)
  b8-key sets exact-
  observed n=small
  (revisit on new N-
  evidence); (iii)
  62880B scratch-
  ceiling vector
  absent (u6x gap 1).
  TRIAGE: P0 stays
  OPEN (fix-live
  lane-grade; CLOSE
  needs M38 merge +
  TAIL-RUN GREEN).
  "Never cite u7-
  fixed" RETIRED ->
  cite u7-FIX-LIVE
  lane-grade. Count
  net-0 (never a
  row; P0 row rides).
- R28-DIRECT FOLDED
  (FIRST direct;
  R29 ABSENT this
  round; upgrades
  R38 second-hand):
  CONFIRMED-direct
  (zero correction):
  10/21 HOLD zero
  flips + G16-REMOVE
  FIRST (B2-only
  scope ruled; T4-
  record CLOSED
  first-hand R1-R4 +
  UNREPRODUCIBLE-
  rest; 469 CLOSED-
  carried; R20 split
  R7R1-watch-fired-
  to-G6 + rest GLOBAL
  post-R11 INFO;
  HYGIENE adopted) +
  G6 P0-OWNED (R7
  COMPLETE VALID
  second-hand; DEC-
  29 FAIL-valid;
  artifact REFUTED)
  + G5 decode-leg
  DONE-WITH-P0 (two-
  build absent) + G8
  PRE-EMISSION (ENC
  pool-measure; Q11
  owed; F4-satisfied/
  F3-carries) + ~98%
  (dec98 DOWN-1/
  enc94 HOLD/ver99
  UP-1/pub55 HOLD;
  NOT-99 bar 7) +
  blockers #1-13 +
  cheapest 1-19 +
  open-28 PREDICTED
  (stays SUPERSEDED
  per R38). New
  direct-grade notes:
  (a) R28 states NO
  P0 direction — A40
  "wisely states NO
  direction"
  CORROBORATED
  direct; (b) R28
  "77/77" wrong-unit
  DIRECT-CONFIRMED
  (77 = checkpoints,
  11 = slices; R38
  correction stands);
  (c) R28 "R36b"
  label DIRECT-
  CONFIRMED (R36b
  DEAD per A39-F2;
  read R36-remainder/
  R37); (d) R28 F4
  "SATISFIED HERE
  (port leg NAMED
  second-hand u6z
  structural-
  carried)" — triage
  HOLDS F4-CLAIMED
  per A39-F1 (exhibit
  owed R29 verdict-
  grade; R29 owns
  exhibit-or-
  downgrade); (e) R28
  8-guess R7-ENOENT
  DIRECT-CONFIRMED
  (canonical path
  resolves class).
  "R28 DIRECT fold
  owed" CLOSED. R28-
  owns (R27 demoted).
  Never cite R28-
  second-hand
  caveat; never cite
  verdict-grade
  beyond R28 text.
  Count net-0
  (verdict grade,
  never rows).
- #61 FOLDED-intake
  (PUBLISH/TWOBUILD/
  TAIL/R37): PUBLISH
  rows MATCH R38-
  direct (NO; 10 GO
  + wall/iOS; 11
  NO-GO; zero flips;
  B2/B3 CLOSE B4
  HOLD B-NEW P0
  HOLD; 13->11
  blockers) with ONE
  sequencing stale:
  hard-blocker (d)
  "H1/H2 parent-side"
  vs R38 H2-only
  (pack6d postdates
  #61 lanes — no
  fault, R38 stands)
  + TWOBUILD rows
  MATCH (PASS/PASS
  one-vendor; M38
  owed; caveat
  ceiling) + TAIL
  rows MATCH (PLAN
  ONLY u7-gated;
  GREEN bar; runner-
  owed; SH "77/77
  slices" SUPERSEDED
  by 77-checkpoints;
  R10-47 mint_b1
  TRUE intake-grade,
  TAIL-RUN owns) +
  R7-path row
  CORROBORATED
  (independent same-
  path record
  tmp/fullbattery/
  round7/) + R37
  rows VERIFIED
  (2+2+1, open 30,
  P0-new; consistent
  w/ #60). No fork.
- #62 FOLDED-intake
  (A40/u7): A40 rows
  MATCH A40-direct
  (F1 FLAG + hunt
  line u6/u7 titles;
  F2-F5 INFO; A39-
  carry disposed;
  fold-fidelity;
  never-cites) + u7
  rows MATCH u7-
  direct (H4 + proofs
  + gaps; direction
  CORRECT in findings
  noted) + R40-F4
  SUPERSEDE concurred
  (u7-watch -> FIX-
  LIVE lane-grade).
  No fork.

## P0/P1 update (P0 1 HOLDS fix-live; P1 1 HOLDS; open 30 HOLDS; P0 closing? NO — merge+tail gate)

- P0 count 1->1
  (P0-R7R1: fix LIVE
  lane-grade (u7 H4
  1-hunk +49/-0,
  29/29 ACCEPT-exact
  + full anti-
  regression green);
  P0-CLOSE needs M38
  merge (m24
  substitute owed at
  merge) + TAIL-RUN-
  R1 GREEN; then G6/
  G5-decode re-grade
  + dec98->99).
  Direction REWORDED
  (refuse-side).
  Never cite inverted
  direction; never
  cite u7-fixed-bare
  (use FIX-LIVE lane-
  grade); never cite
  P0-closed until
  tail GREEN.
- P1 count 1->1
  (ZA-415 byte-stable
  lane-owned, REV-8
  held 8/8 third-leg
  on merged binary).
- DIRECTION-REWORDED
  ADOPTED (R40-F1):
  decoder-REFUSE vs
  oracle-ACCEPT; u6x-
  residual-refuse;
  P0-R7R1-refuse-
  side. New never-
  cites (inverted
  forms: decoder-
  ACCEPT-vs-oracle-
  REFUSE / u6x-over-
  fire-accept / P0-
  R7R1-accept-side /
  DECODER-over-fire).
- u7-FIX-LIVE ADOPTED
  (H4 + proofs; gaps
  m24 / b8-n-small /
  62880B). Never cite
  u7-running (now
  fix-live); never
  cite P0-fix-merged
  (merge owed).
- R28-DIRECT-CITABLE
  (verdict leg now
  direct; R38 "never
  cite R28-direct"
  SUPERSEDED;
  second-hand caveat
  lifted). Never cite
  beyond R28 text.
- R29-ABSENT (verdict
  lane holds R28
  only; R29 owns
  next: Q11-grade +
  R7-DIRECT + 77-pin
  verdict-leg + F3 +
  F4-exhibit + R1/
  PINSET + P0-state).
- R37-rerun-2 CLOSED
  (R28 filed +
  DIRECT HERE);
  R37-rerun-6 SPLIT-
  RESOLVED (R7-leg
  closed R38; A38
  DIRECT still owed).
  R38-rerun-8 (A40)
  CLOSED HERE (A40
  filed + folded).
- New-row
  adjudication: ZERO
  new rows (A40 =
  flag-noted +
  carries; u7 = lane
  proof, P0 rides;
  R28-direct =
  grade; #61/#62 =
  intake; erratum =
  note). Open +0 -0.
- Gaps carried NON-
  BLOCKING: R38 set
  minus closes (R28
  DIRECT CLOSED; A40
  CLOSED; u7-watch
  CLOSED-superseded;
  R37-rerun-2
  CLOSED; R37-rerun-6
  SPLIT-RESOLVED w/
  A38 DIRECT still
  owed) + NEW (m24-
  substitute merge-
  owed; b8-n-small
  caveat; R36-notes
  DIRECT optional-
  low-value) + rest
  carried (R39-F1 F4-
  exhibit; R39-F4
  verdict-leg 77-pin;
  R39-F5 R20 spot-
  check; A38-INFO-2
  bytes; R1/PINSET-
  DIRECT; Q14-round;
  pack6d gaps 1-5
  parent-side; H2/
  H3; TWOBUILD M38
  re-run; TAIL-RUN-R1
  gated; one-vendor
  ceiling; R22-
  direct + COMP-R10 +
  S5.2/T5-EXTENDED +
  post-R11 set +
  wrap/M12 + pins +
  IOS-R2/R3 + G21
  H38+H39+H40 queue +
  budget-cap +
  cleanup-HELD +
  e00-LANE-OUT).

## Counts

- Closed this
  refresh39: 3
  substance (A40 FULL
  + u7 FIX-LIVE +
  R28-DIRECT) + 2
  intake (#61 + #62)
  + 1 note (R37-
  erratum/R40-F1-
  reword). Grade
  split 3 + 2 + 1
  — never cite bare
  "3", "5", or "6".
- New/updated this
  refresh39: R40-F1-
  reword (erratum +
  sweep + never-
  cites) + A40-carry
  (upholds + F1-F5
  adjudicated) + u7-
  fix-live (H4 +
  proofs + gaps; P0
  rides) + R28-direct
  (CONFIRMED + 5
  direct-grade notes;
  second-hand debt
  CLOSED) + #61-#62-
  folded (VERIFIED/
  corroborated; H1-
  stale sequenced;
  F4-supersede
  concurred) +
  posture-appends
  (direction-
  reworded; u7-fix-
  live; R28-citable;
  R29-absent; rerun
  closes) + R39-
  bundle rollover.
- Open: 30 HOLDS
  (R38 30 +0 -0:
  every fold net-0;
  P0 rides fix-live):
  1 P0 (P0-R7R1
  refuse-side, u7-H4
  fix-live lane-
  grade, M38-merge +
  TAIL-gated) + 1
  P1 (ZA-415 byte-
  stable, REV-8 8/8)
  + 3 split-deciders
  (Pass0/R16-overdue
  + L0[6]-urgent,
  post-R11
  confirmatory) + 1
  intake (IOS-R2
  PENDING-direct +
  R3 absolute-pins;
  R3 DUT=M35 one-
  tree-behind) + 1
  audit-owed (S5.2-
  gap / T5-replay-
  EXTENDED both-
  refuse, G2-caveat
  load-bearing) + 6
  enc-docket (E1-
  remainder + E2c-
  floor + E-B2-
  general + ENC-
  PARITY + packer-
  core-RUNNING
  P3-gated + Q10/
  Q12/Q11-answered
  lines; Q11 line
  EXTENDED: H1-
  symbolic-PINNED
  pack6d-evidence,
  grammar-MOOT,
  H2/H3 + gaps-1-5
  + consume remainder
  still owed) + 5
  verify experiments
  (S5.5-predicate
  (k,g) + P3-
  fallback; TRIPLE-
  ARM; T4-NATIVE;
  T5-FROZEN-hygiene;
  PACK1-COUNT-
  REPLAY-at-P4
  weakest, 8 legs,
  never conflated) +
  0 merges-pending
  (M36 CLOSED; M37
  VACATED; M38? P0-
  gated in reruns) +
  1 coordinator
  (L0-COMP OPEN-
  sufficient,
  UNBLOCKED decoder-
  axis, addendum
  owed) + R12-CC +
  Q13-floors CLOSED
  legs + R7-DIRECT-
  closed leg + R28-
  DIRECT-closed leg
  + TAIL-filed +
  TWOBUILD-ready +
  R39-bundle +
  models + batch-7.

## Reruns-owed R39 (in priority order)

1. M38? u7-H4 MERGE
   (P0-R7R1 fix-live
   -> merge; 1 hunk
   +49/-0 verdict-
   monotonic, compile
   clean; o79-guard +
   REV-8 8/8 re-close
   + 29-row regression
   MANDATORY; m24
   substitute OWED at
   merge (lane gap
   out-of-wall); b8-
   key n-small caveat
   rides; reword
   over-fire->residual-
   refuse at intake
   per R40-F1; merge
   M38 coordinator-
   decides; then
   TAIL-RUN-R1).
   TOP — sole P0.
2. TAIL-RUN-R1 post-
   merge (Blocks 1-4
   + GREEN bar per
   TAIL-PLAN w/ R38+
   R39 corrections;
   correct path
   tmp/fullbattery/
   round7/; 77-
   checkpoint unit;
   single-freeze;
   oracle budget 29
   rows; ENC/COMP
   invariance exact;
   corrected
   direction cites).
   Closes P0. Gates
   G6 + G5-decode-leg
   + dec98->99.
3. R29 VERDICT (OWNS:
   Q11-GRADE w/ pack6d
   H1-symbolic evidence
   -> G8/H1/H2 REAL +
   R7-DIRECT first-hand
   correct-path + 77-
   pin (R39-F4 verdict
   leg) + F3 enumerate-
   or-soften + R39-F1
   F4-exhibit-or-
   downgrade + R1/
   PINSET-DIRECT ->
   G19 REAL + R39-F5
   R20-spot + A38-
   INFO-2 bytes + P0-
   fix-state -> G6/G5
   + R40-F1 reword
   carry + ~98%
   re-derive). GRANTS
   (full tmp/ paths):
   Q11-ANSWERS +
   DIVERGENCE-R7 +
   RUN-R7
   (tmp/fullbattery/
   round7/) + R26-text
   + R20-text to
   verdict allow.
4. TWOBUILD M38 re-run
   (sh rig.sh <M38-tree>
   ~12s; expect unit @
   M38-freeze + pins
   identical; ceiling
   PASS-WITH-CAVEAT
   one-vendor; any A/B
   divergence = UB
   smell blocks G5).
5. Q11-CONSUME pack6
   remainder (pack6d
   SATISFIES len44 +
   H1-golden-symbolic;
   still owed: H2-flag
   + rollback margins
   + residue-in-pads +
   Test4-T-HUF + T6-enc
   + enc-reverify +
   rig HUF rows + F1/F2
   + d17 errata +
   pack6d gaps 1-5
   parent-side incl H3
   payload-decode;
   grammar-grant MOOT).
   Enc moves on
   emission bytes only.
6. R1-DIRECT + PINSET-
   DIRECT grants ->
   G19 REAL (M36-CLEAN-
   with-residuals) +
   G2 banked. R33b
   remainder (#51 +
   A33-F1/F2/F5/F6 +
   #49-final-flush) +
   R39-F5 R20-spot ride
   same intake.
7. Q14-ROUND (FRESH
   number per A37-F1,
   never Q13): gap-i
   9-pair spot + F4
   1-decode headroom-7
   + F3 19-vec replay
   + Q13-1B WATCH-
   record. AFTER P0-
   fix (tail-GREEN
   preferred). Owner:
   queryprobe/runner.
8. NEXT-AUDIT A41
   (OWNS: R29/R39 fold
   check + R39-F1/F4-
   verdict/F5 exhibits
   + A38-INFO-2 bytes
   + R7-DIRECT verdict-
   leg check + u7-merge
   check). R38-rerun-8
   (A40) CLOSED HERE
   (A40 filed +
   folded); R37-rerun-2
   CLOSED (R28 filed +
   DIRECT HERE); R37-
   rerun-6 SPLIT-
   RESOLVED (R7-leg
   closed R38; A38
   DIRECT still owed).
9. Post-R11
   confirmatory OWED:
   T4 (ZERO decodes) +
   T5-FROZEN-hygiene +
   q1-gate + pre-gates
   L0[6]/Pass0/R16 +
   sanitizer residuals
   (leak-check +
   longer soak +
   oracle-linked
   smoke/full) +
   (floor,cap) sweep +
   triple-arm moot-or-
   redesign + small-
   cap INFO (lane-
   owned).
10. Publish? NO (FOUR
    hard-blockers: P0-
    R7R1 open + G5
    two-build absent +
    emission ZERO +
    H2-flag parent-
    side). PUBLISH-R5
    preview after M38
    + TAIL-GREEN.
11. Carries (no lane
    action): A38
    DIRECT fold owed
    (second-hand via
    #58); R36-notes
    DIRECT OPTIONAL-
    low-value (two
    downstream
    verifications
    already); R22
    direct + COMP-R10;
    469 CLOSED-via-
    R21; 540x closed-
    record; S5.5 (k,g)
    + P3 fallback
    BEFORE P3; solver
    + P2->P4 ->
    VERDICT (PACK1-
    COUNT-REPLAY at P4
    weakest, 8 legs);
    wrap #53/#58 + M12
    rerun; pins batch
    (TC1/trailing/R10/
    R11 + R12-refuse
    DONE-via-PINSET +
    iOS absolute + M36
    re-green); Q7-
    followups; two-
    build + perf-GAPs/
    docs/license batch;
    T5-visibility
    remainder; H38+H39+
    H40 merge queue
    (merger applies;
    H40-G7 + D5-H1
    marked stale-per-
    pack6d AT MERGE;
    A36-F1 16/18 AT
    APPLY) + R27/R28
    draft queue; R26
    SUPERSEDED-second-
    hand; d17 erratum;
    T1-canonical; e-
    path ABANDONED;
    framing-gate rule;
    rig patch-spec +
    MOOT + Test4-T/N;
    budget-cap ruling
    (coordinator per-
    round); m24/unit
    port-repo; cleanup
    HELD 0-freed.
