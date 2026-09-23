# REFRESH32-NOTES.md — OPEN-FIXES refresh32 (Q9-ANSWERS + R21 + pack4 + AUDIT-R31 + MAILBOX-#48)

Date: 2026-09-17. Folds: Q9-ANSWERS DIRECT
(all-RAW 24/24, NEITHER, pads unpinned,
Test4-rescope — SUPERSEDES Q9-REQUEST
intake + "Q9b running") + COMPVERIFY-R21
DIRECT (pair-prov-replay 490/490 PASS,
R12 skeleton, gate now CLEARABLE) +
GAPLOG-pack4 DIRECT (masking rule, Q10
30/60 filed, Test4-C/T/N, H-gate) +
AUDIT-R31 FULL (chain SOUND, F1/F2
minor, C1-C4 carries) + MAILBOX #48
intake (R31/A31/R21/pack4-rows verified).
No .c read. No commits.

## L0-COMP ticket status (HOLDS coordinator-owed; decision UNBLOCKED decoder-axis; addendum owed; NO decision; triage NO position)

- No Q9 / R21 / pack4 / A31 / #48 content
  on ticket (all queryprobe/compverify/
  packer/audit lanes; masking/Q10/R12-
  stage carry no ticket interaction).
- Addendum gaps STILL OWED (v2, not refold):
  (i) HUF-mass-gated 32.9% (4389/13325);
  (ii) option-B run-list; (iii) option-C
  criteria + latest-decision round; + Q6
  cite as second witness to non-transfer.
  Mailbox #48 carries L0-UNBLOCKED correctly
  (decoder axis closed-verified by R11;
  R21 provenance adds no gate; coordinator
  bandwidth only).
- e00 43B golden stays LANE-OUT until ticket
  rules. e00 stays RAW n+6. Never cite e00-
  E1 as closable; never lead any emission
  round with e00.

## Source-by-source delta

- Q9-ANSWERS FOLDED-DIRECT (was REQUEST
  intake 21/60 tracked, Q9b-retry RUNNING;
  now ANSWERS filed, intake SUPERSEDED):
  24/60 spent (21 + 3 c11 fault-probe),
  ALL 24 container-RAW (outlen n+6, tag
  00, verbatim + END, rt-ok, full hex +
  sha12 per vector, alg e01). Leg (a)
  NEITHER no-flip: a01..a10 + a11
  unanimous RAW (no split -> no A/B
  signal); c05 PASS; c11 (n=11 alleq)
  MISSED under BOTH readings -> per
  REQUEST rule (controls MUST match else
  no ruling) NO ruling for A or B;
  shared assumption (n=11 alleq yields
  byte-visible REPEAT) REFUTED at
  container layer; c11 fault probe byte-
  identical all 4 levels (e00/e01/e05/
  e09 same sha12 fe0aad9aa6c8) =
  level-independence at n=11 ONLY. Leg
  (b) pads NOT pinned: b1..b4 n=51 u=44
  all RAW 57B, no lanes/pads/Q00-R02,
  rollback taken/not INDISTINGUISHABLE
  in-wall, len[44] NOT provisionable;
  b1 bytes = PROPOSED P-T5 conditional
  only (oracle-suite T5 == b1 shape
  unverifiable in-wall). Leg (c) Test4
  NOT pinned: c1..c4 n=11..14 mixed all
  RAW; byte-HUF AS CONTAINER-LAYER
  CLAIMS refuted per REQUEST rule ->
  Test4 re-scope DIRECTED; tok reading
  NOT confirmed (no HUF bytes, no tok
  counts observable); P-T1 NOT
  provisionable (canonical undefined
  in-wall). Cross-leg: container framing
  (RAW-store vs COMP) MASKS S5.5 token-
  layer mode selection for ALL Q9 vectors
  (n<=51); every miss at container layer.
  Pack3 verdict legs (precedence flip-or-
  keep, H1/H2/T5 golden, Test4 domain)
  ALL still owed -> Q10 re-scope (see
  pack4). G8 stays PRE-EMISSION. Never
  cite Q9-answered-precedence / Q9-pinned-
  pads / Q9-T1-T5-goldens (all NEGATIVE).
- COMPVERIFY-R21 FOLDED-DIRECT (was T5-
  visibility full-fold carry; now direct):
  DUT M36 tree (live == M36 pins), fresh
  DUT via make -B port_cli in scratch
  (exit 0, zero warnings, 109720B),
  oracle R11-frozen 5bd4fef5, fresh
  r21_redrive.py, zero source edits, zero
  live-tree contact. Task 1 PAIR-PROV-
  REPLAY PASS 490/490 F1/F2/F3 ALL
  GREEN: F1 oracle cmp SILENT 34064B
  sha 5bd4fef5 == pin; F3 fresh build
  cmp-identical to R11 frozen (109720B
  sha 8fcc95b8 == M36 pin) + R11 frozen
  == R20 bin-freeze cmp-identical
  (reproducible-build proof); lane-vs-
  port 1 comment line only (1317,
  wording, zero code delta); F2 re-
  redrive vs FRESH pair 469 closure
  both-ok-equal (422 MUT + 47 VALID)
  + 8 REV-8 both-refused + 10 ZA
  (rows+order+lens EXACT) + 3 lineage
  EQUAL (31/64/63B), 0 diverge, verdicts
  byte-identical to record; extras
  422/422 seed-regen ident, R10 sha16
  3/3 + head24 3/3 ("MISMATCH" = 23B-
  vs-24B checker artifact, bytes pin-
  exact), 0 crash/nondet ~980 execs.
  Frozen-pair provenance HOLDS on fresh
  M36 build. Task 2 R12 SKELETON filed
  (PLAN ONLY, was gated on u6z VERDICT):
  refuse-equality (port==oracle==REFUSE),
  gate items (i) DUT name (ii) u=18
  disposition (iii) 30-count reconcile
  (29 visible legs vs "30/30") (iv)
  pin-hygiene (M35-T5 12/12 NEVER pins
  accepts; R19 stays question not pin),
  battery A-E (campaign 0-NEW gate +
  B2 census 25 unique ol + 4 redrive +
  u=18 RECORD-only + REV-8 standing +
  pair-prov pre-gate). Triage consequence
  folded HERE: gate NOW CLEARABLE (u6z
  NO-DEFECT filed post-R21; R21 read NO
  u6z by wall): DUT=M36 (M37 vacated),
  u=18 document-diverge (RECORD-only, gate
  NOTHING), 30-count reconcile owed at
  staging (25 unique ol + 4 redrive legs
  per #48), M35-T5 never-pin-accepts
  STANDS; pair-prov pre-gate GREEN
  CARRIES on M36 (no re-run for DUT=M36);
  R21 lane-gaps UPDATED: R19-question now
  ANSWERED-compatible via u6z (update at
  staging), M35-T5 revision T4-split
  carries, CC-battery R13-candidate
  carries, (floor,cap) sweep carries,
  T5-FROZEN hygiene carries. Weakest
  claim ROTATES: pair-provenance-PROVEN
  on M36 -> next-weakest PACK1-COUNT-
  REPLAY at P4 (packer leg). Never cite
  R12-ran (skeleton only, staging owed).
- GAPLOG-pack4 FOLDED-DIRECT (was absent;
  Q9-CONSUME + Q10-DESIGN + TEST4-RESCOPE
  + H-GATE, zero enc edits, no commits):
  Task 1 Q9-CONSUME: MASKING RULE new pin
  (container-RAW-store n<=51 @e01 all
  content: alleq 1..11, mixed 5/11..14,
  T5-shape n=51 u=44 x4; level-indep
  ONLY n=11; upper edge UNBRACKETED 51 <
  N* <= ? owed Q10 leg d); precedence
  AMBIGUOUS-standing; pads unpinned;
  byte-HUF container-claims refuted;
  24 spent. Task 2 Q10-DESIGN FILED
  (tmp/queryprobe/q10/Q10-REQUEST.md):
  (d) 17 alleq boundary n=12..64 + 0x00
  x{16,48} -> N* + first-COMP golden +
  Cmin (Cmin>16 PROVES precedence moot
  at container layer); (e) 6 T5-at-scale
  b1 x2/x4/x10 + b3 x10 + repeats-first
  + reversed (u=44 fixed) + len[44] x2
  -> H1 x2 + H2 pad map + rollback
  margins; (f) 4 periodic n=512 -> tok-
  mode-at-scale; (g) 3 entropy controls
  (00..FF x2/x8, 512 LCG) expect RAW ->
  size-driven CONFIRM/FALSIFY. 30/60,
  HEADROOM 30. All legs A/B-identical by
  construction (precedence resolves via
  mootness proof, not flip). Task 3
  TEST4-RESCOPE: token-layer spec-HUF/
  REPEAT predictions STAND unrefuted
  (no token bytes emitted); Test4-C
  asserts NOW (T4-C1 c1..c4 sha12
  964c/24b3/46dd/641d; T4-C2 b1..b4
  sha12 54e3/4e58/f80b/48c8; T4-C3
  a01..a10+c11 RAW n+6; e01 qualifier
  + c11 level spot); Test4-T HELD for
  Q10 COMP vectors (mode tags + rollback
  + FULL pads + len[44], asserts on
  answers); Test4-N owed leg (d) (exact
  N* + Cmin; N*>11 constrained). Enc
  untouched (6356 carried, NO re-verify
  — no read grant this round, zero
  edits); rig patch-spec FILED not
  applied (container-kind column + MOOT
  ruling + T4-C1/C2 rows; runner-owner
  applies). Task 4 H-GATE: H1/H2 HELD
  with REFINED Q10 unblock paths (e3/e4
  provisions @n=510, first-COMP pads);
  H3 = Q10 pending; precedence MOOT-FOR-
  BYTES pending Cmin>16 (oracle order
  stays A + comment owed; token-layer
  A-vs-B needs internal mode tags,
  optional for byte-ident). Triage
  consequence folded HERE: NEW tracked
  rows net-0 enc-docket (N*/Cmin
  threshold question; Test4-C assert-
  now; H-gate re-state; Q10 30/60
  running answers-owed); all packer
  progress now GATED on Q10. Never cite
  Q10-answered / N*-pinned / Cmin-known
  / H1-H2-unblocked / enc-reverified.
- AUDIT-R31 FOLDED-FULL (was absent; chain
  SOUND, 2 minor + 4 carry-overs, no
  fabrication): (1) triage-R31 ALL
  UPHELD (R19-compatible: FLUSH2 numbers
  match GAPLOG exactly, drift root cause
  justified; M37-vacated: conditional
  correctly applied; u18 explained+kept:
  mechanism matches, P1 2->2 correct,
  T3 tail carried; T4-split: follows
  u6z-(c), revision owed; T2-flag:
  correct, never cite bare; S5.13
  hygiene UPHELD, spec-unverifiable
  caveat; counts 2+2+0 / 31 net-0 /
  0/2/10-21 UPHELD, OPEN-FIXES split
  matches). (2) verdict-R22 UPHELD (10/21
  zero-flips: u6z touches no R11/R7R1/
  emission row, Q9 absent at read, G6
  HOLD correct; G16 narrow RIGHT CALL —
  drops mechanism + R19 legs, one leg
  BEYOND A30 "mechanism only", JUSTIFIED
  u6z-Final post-A30 answers R19, made
  explicit; CC-leg WELL-FOUNDED frozen-
  class-only cite-form binding; ~97%
  HOLD legs-gained-vs-record-debt wash;
  R22 REFRESH31-ENOENT->R30 fallback
  expected not error). NOTE: R22 itself
  NOT in triage read-allow — R22 rows
  carried SECOND-HAND via A31 only
  (never cite beyond audit grade);
  verdict-R22 DIRECT fold owed. (3) Q9-
  answers SOUND all calls UPHELD (24/60
  honest negative, full hex+sha12; leg-a
  NEITHER per REQUEST rule correct; c11
  level-indep supports n=11; masking
  SUPPORTED sample-bounded, boundary
  hunt correctly owner-scoped; leg-b
  pads sound, conditional-b1 flagged
  correctly; leg-c re-scope directed
  correctly; pack3 legs ALL still owed;
  fold owed R32 HERE). (4) promote-block
  LEGITIMATE stage-COMPLETE (DERIVATION
  ENOENT 2x verified, fresh-author =
  fabrication; A1-A6/B1-B6/C1-C7 BLOCKED-
  with-staged-text; U6Z-ROW + #46 deltas
  match). Findings folded HERE: F1 MINOR
  merger-owned (staged B5 "R22 may drop
  mechanism leg only" STALE vs filed R22
  mechanism+R19 — one-line fix at merge,
  rides ADDENDUM-R36 Block D); F2 MINOR
  (Q9 headroom now 36 = 60-24, NOT 39 —
  CORRECTED here; CC-extension routes
  against 36); C1 Q9-fold owed R32
  SATISFIED here; C2 CC-probe homeless
  CARRIES (R12 CC expectations BLOCKED);
  C3 T2-reconcile R12-owned CARRIES
  (u6z-(ii) stays flagged); C4 T5-full-
  fold PARTIAL here (R21 leg DONE direct,
  remainder #44/#45+u6y-FLUSH2/3+pack2
  still owed, not assumed). Gaps carried
  (Q9 level e01-qualified; replica/seed
  own-record; len44/rollback/tok/T1-T5-
  canonicals unobservable in-wall).
- MAILBOX #48 FOLDED-intake (was tail #47):
  R31-rows (2+2+0 closes + R19/M37/u18/
  T4/CC/T2/T7/S5.13/Q8-guard/T5-partial/
  T6 — all fold-correct) + A31-rows
  (SOUND + R31-upheld + R22-upheld +
  Q9-sound + promote-legit + F1/F2/C1-
  C4 — fold-correct) + R21-rows (F1/F2/
  F3 PASS + skeleton + gate-clearable +
  battery A-E + gaps — fold-correct) +
  pack4/Q10-rows (masking + Q10-d/e/f/g
  + Test4-C/T/N + H-gate + F2-correction
  ride — fold-correct) + gate delta
  (10/21 HOLDS formally, R22 still owns,
  R23 owed, no color, proof-states
  advance, G21 STALER-21/10) + next-
  round list (7 items — verified,
  rescoped HERE: R12-stage clearable,
  CC-home 36, Q10-running, R7-stalled,
  T4-split-revision + Block-D+F1 + R32-
  fold-done-here, post-R11-confirmatory,
  carries). "Q9b running / answers owed"
  SUPERSEDED-correct (answers filed HERE).
  No fork: #48 counts match R31/A31
  (0/2/31/10-21 pre-fold).
- No time-bounded note this refresh (nothing
  newly ENOENT in read-allow; all 7 reads
  hit). No carried note to resolve (R31 set
  none). T5-partial/C4-remainder is a carried
  finding, not a T3b-note.

## P0/P1 update (P0 stays DEAD; P1s KEPT; pair-prov PROVEN-carry; packer re-scoped COMP-framed)

- P0 count 0->0 (slot VACANT). Nothing in
  Q9/R21/pack4/A31 re-opens P0 (Q9 all-
  RAW is encoder-side negative, no decode
  accept signal; R21 490/490 zero flips;
  u6z NO-DEFECT audit-upheld). Never cite
  B2-P0-open; never re-owe as P0. CC-
  predict (oracle-refuse vs lane-accept)
  stays P0-OPPOSITE, never P0-tail.
- P1 count 2->2 (ZA-415 byte-stable lane-
  owned, REV-8 held 8/8 third-leg on
  merged binary; u18-twin CAP-EXPLAINED
  lane-owned, port@70000 tail owed, R12
  closes via document-diverge RECORD-only
  spot). No P0-pending anywhere.
- PAIR-PROV-REPLAY CLOSED-PROVEN (was
  verify-experiment owed pre-R12; now
  490/490 PASS on fresh M36, F1/F2/F3
  green, R12 pre-gate GREEN carries):
  open -1. Weakest claim ROTATES to
  PACK1-COUNT-REPLAY at P4 (packer lane).
  Never cite pair-prov-owed; cite R21-
  proven-M36.
- Packer re-scoped COMP-framed (was Q9-
  legs tracked net-0; now Q9-answered-
  negative + Q10 30/60 running tracked
  net-0 enc-docket): masking rule n<=51
  RAW-store @e01 PINNED (level-indep
  n=11 only); N*/Cmin threshold question
  NEW net-0 (Q10 leg d owns; N*>11
  constrained; Cmin>16 proves mootness);
  Test4-C asserts NOW (Q9 goldens, e01-
  qualified); Test4-T HELD (Q10 COMP
  vectors); Test4-N owed leg d; H1/H2
  HELD refined paths (e3/e4 @n=510,
  first-COMP pads); H3 = Q10 pending;
  precedence AMBIGUOUS-standing + MOOT-
  FOR-BYTES pending Cmin>16 (oracle
  order stays A + comment owed). Never
  cite N*-pinned / pads-pinned / H1-H2-
  unblocked / precedence-decided.
- CC-oracle probe STILL HOMELESS (A31-C2
  carry; queryprobe/R12-owned): R12 CC
  expectations BLOCKED until probe
  exists. Home owed: Q9-extension
  (headroom 36 per F2 correction, NOT
  39) vs R12-oracle-leg. Tracked net-0
  in B2-agree/R12 line.
- Discriminants audit-CONFIRMED carry as
  CLOSED record (B1 mechanism-PROVEN
  structural; 51B fail-open sound;
  C16/C19-structural frozen-refuse TRACE-
  PROVEN + both-tree + oracle-agree +
  R19-CC both-tree repro) with carried
  caveats (keyed n-small; tag11-FAIL
  branch ZERO traversal; armed-B1 ZERO
  post-fix traversal; 2 tag11 valids
  family-UNNAMED). N-alone DEAD both
  fronts; full-SKIP REJECTED; Q5-
  consumption CLOSED a8-scope; GAP-1/
  GAP-2 CLOSED; REV-8-base recon
  IMPOSSIBLE (documented inference);
  R19-record STANDS CC-method (record-
  only, never cite as M35-accepts-
  frozen); R21-lane-vs-port 1-comment
  residual (1317, zero code delta).
- Gaps carried NON-BLOCKING: R31 set (CC-
  vs-oracle UNTESTED T1 gates R12; port@
  70000 u18 direct UNPROBED T3 tail; u6z-
  (ii) bare prescription FLAGGED T2 open;
  REV-8 proof_y 0/0 vacuous; m24/unit
  second-hand; REPEAT-len over-long
  inexpressible; L2R5-exact unprobed;
  T6 enc-226 provenance gap; 62880B TRUE-
  vector absent; B1 hi-leg untouched;
  sanitizer-M36 ASAP breach STANDS; T5-
  FROZEN hygiene; M35-T5 bases
  UNRECOVERABLE; u254-value native NOT
  FOUND; pre-gates Pass0/R16/L0[6] UNRUN
  confirmatory; o79 + MUT-SPOT T5-only
  record-only) + R32 additions: N*
  upper edge UNBRACKETED (51 < N* <= ?);
  Cmin UNMEASURED (mootness proof
  incomplete); Q9 level-indep ONLY n=11
  (e01-qualified elsewhere); len[44]/
  rollback/tok-modes/T1-canonical
  unobservable in-wall; enc 6356 carried
  NO re-verify (no read grant); rig
  patch-spec FILED-not-applied (runner-
  owner applies); Q8 30-count reconcile
  owed at staging (25 unique ol + 4
  redrive); R22 direct fold owed (A31
  second-hand only); T5-full remainder
  (#44/#45+u6y-FLUSH2/3+pack2) still
  owed; F1 B5 one-liner merger-owned.
- Weakest claim ROTATED per above: PAIR-
  PROVENANCE-REPLAY PROVEN (R21, pre-R12
  on M36) -> PACK1-COUNT-REPLAY next-
  weakest (packer P4) -> T5-FROZEN
  (hygiene) + T5-replay-EXTENDED (wall-
  lift oracle, B2-prediction both-
  refuse) + CC-probe (FIFTH leg, T1-
  gated) all owed, never conflated.
- Post-R11 confirmatory owed UNCHANGED
  (process flag T2; grade-confirmatory
  not predictive): T4 native-11-x-key +
  T5-FROZEN replay + q1-gate review +
  pre-gates L0[6]/Pass0/R16 + sanitizer-
  M36. Triple-arm inventory: window
  MISSED, moot-or-redesign via q1-gate
  (post-hoc freeze = M31-class tuning
  risk, FORBIDDEN). SIB: RETIRED-
  recorded, row CLOSED. 540x re-read
  DONE at R30 (fail-open-direction; GO-
  M35 STANDS) — carried closed-record;
  G19 nuance folded (540x STANDS as port-
  side executions; only oracle-accepts
  half refuted). No 540x rerun.

## Counts

- Closed this refresh32: 4 substance (Q9-
  ANSWERS DIRECT: NEITHER + pads-unpinned
  + Test4-rescope + masking n<=51,
  SUPERSEDES request-intake; R21 DIRECT:
  490/490 PASS + skeleton + gate-
  clearable + weakest-rotate; pack4
  DIRECT: masking + Q10-filed + Test4-
  C/T/N + H-gate; A31 FULL: R31-upheld
  + R22-upheld + Q9-sound + promote-
  legit + F1/F2/C1-C4) + 1 intake
  (MAILBOX #48 folded-intake) + 0 notes
  (no carried note; nothing newly ENOENT).
  Grade split: 4 substance + 1 intake + 0
  notes — never cite bare "4" or "5".
- New/updated this refresh32: Q9-ANSWERED-
  negative (precedence AMBIGUOUS-standing,
  pads unpinned, Test4 container-claims
  refuted, masking n<=51 @e01) + R21-
  PROVEN (pair-prov 490/490, pre-gate
  GREEN carries, weakest rotates to
  PACK1-COUNT-REPLAY) + R12-STAGEABLE
  (gate clearable: DUT=M36 + u18-record-
  only + 30-count-reconcile + never-pin-
  accepts; T1-gated CC legs) + Q10-
  TRACKED 30/60 (legs d/e/f/g, HEADROOM
  30, answers owed, running) + N*/Cmin
  NEW net-0 (threshold question, leg d
  owns, N*>11, mootness pending Cmin>16)
  + Test4-C/T/N (C asserts NOW Q9
  goldens; T HELD Q10 COMP; N owed leg
  d) + H-GATE re-state (H1/H2 HELD
  refined e3/e4 + first-COMP paths; H3
  Q10-pending; moot-for-bytes pending) +
  F2-CORRECTED headroom 36 (not 39) +
  F1-carry (B5 one-liner merger-owned) +
  C1-SATISFIED + C4-PARTIAL (R21 leg
  done, remainder carries) + R22-
  second-hand-carry (direct fold owed) +
  L0-COMP UNBLOCKED-decoder-axis (ticket
  still open, addendum owed) + R32-bundle
  rollover.
- Open: 30 (R31 31 -1: PAIR-PROV closed-
  proven; Q9-answers net-0 + Q10 tracked
  net-0 + N*/Cmin/Test4-C/H-gate net-0
  enc-docket + R12-stageable net-0 + CC-
  homeless carry + #48 net-0 + note
  none): 0 P0 (slot VACANT; P0 DEAD) +
  2 P1 (ZA-415 remainder byte-stable
  lane-owned, REV-8 held 8/8 third-leg
  on merged binary; u18-twin CAP-
  EXPLAINED lane-owned, port@70000 tail
  owed, R12 closes RECORD-only); split-
  deciders 3 (Pass0-overdue + R16-
  overdue + L0[6]-boundary-urgent, all
  post-R11 confirmatory); intake 1 (IOS-
  R2 PENDING-direct + R3 absolute-pins
  follow-up; R3 DUT=M35 one-tree-behind);
  audit-owed 1 (S5.2-gap / T5-replay-
  EXTENDED both-refuse, G2-caveat load-
  bearing); encoder docket 5 (E1-
  remainder + E2c-floor + E-B2-general +
  ENC-PARITY + packer-core-RUNNING P3-
  gated Task5-index-DONE-rollback-HELD +
  Q10-legs + N*/Cmin + Test4-C/T/N + H-
  gate + T6-query net-0; TC2 merged,
  u33-negative); verify experiments 5
  (S5.5-predicate-vs-Q6-corpus (k,g)-
  informed + P3-fallback; TRIPLE-ARM-
  moot-or-redesign-post-R11; T4-NATIVE-
  11-x-key-confirmatory; T5-FROZEN-
  hygiene; PACK1-COUNT-REPLAY-at-P4;
  PAIR-PROV CLOSED-PROVEN OUT; SIB
  RETIRED OUT; CC-probe FIFTH leg net-0
  B2-agree/R12 line, never conflated);
  merges-pending 0 (M36 CLOSED; M37
  VACATED-recorded in B2-agree line;
  packer/u31 merges future in enc-
  docket); coordinator 1 (L0-COMP-ticket
  OPEN sufficient-as-open, decision
  UNBLOCKED decoder-axis, addendum owed);
  rerun bundle R32; models lump + batch-7
  carry (R32 deltas: Q9-answered-negative /
  masking-n51 / R21-proven-490 / R12-
  stageable / Q10-filed-30-60 / N*-Cmin-
  owed / Test4-CTN / Hgate-restate /
  A31-sound-F1F2 / C1-done-C4-partial /
  headroom-36 / #48-folded / weakest-
  rotates-PACK1).

## Reruns-owed R32 (in priority order)

1. R12 STAGE (gate CLEARABLE now; NOT
   running in read-allow; close-on-green):
   name DUT=M36 + u=18 document-diverge
   (RECORD-only, gate NOTHING) + 30-count
   reconcile (25 unique ol + 4 redrive
   legs) + M35-T5 12/12 NEVER-pin-
   accepts -> PAIR-PROV CARRIES (R21
   GREEN, no re-run) + frozen Q8-30
   refuse-equality (expect port==oracle
   REFUSE) + u=18 spot @70000 cap-
   controlled (closes u18-P1 on green) +
   CC legs ORACLE-FIRST ONLY (after T1
   probe exists; T1-gated, never bake
   lane-accept) + 0-new + REV-8 standing
   + R11-lineage; doubles B2-P1-close.
2. CC-oracle probe home OWED (T1 MAJOR,
   A31-C2): Q9-extension (headroom 36
   per F2, NOT 39) vs R12-oracle-leg —
   coordinator routes; R12 CC
   expectations BLOCKED until probe
   exists.
3. Q10 answers OWED (RUNNING per brief;
   30/60 filed, HEADROOM 30): (d) N* +
   Cmin + first-COMP golden (mootness
   proof iff Cmin>16); (e) H1 len[44]
   x2 + H2 pad map + rollback margins;
   (f) tok-mode-at-scale; (g) size-
   driven CONFIRM/FALSIFY -> pack3/
   Test4-T asserts; T6 enc-226 reconcile
   rides packer lane; enc re-verify rides
   next read grant; rig patch-spec apply
   rides runner owner. Never cite Q10-
   answered.
4. R7 RESUME + R7R1 Task3 triage OWED
   (stalled 14/77 e00.zip infra; gates
   G6; cheapest gate-moving work) ->
   G5 (full + two-build still absent,
   publish hard-blocker).
5. T5-replay-revise OWED x2: (a) T5-
   replay-EXTENDED experiment (both-
   refuse expectation, wall-lift, G2-
   caveat load-bearing); (b) M35-T5
   revision record correction (T4-split,
   ZERO decodes, record-only, bases
   unrecoverable).
6. Post-R11 confirmatory OWED (grade-
   confirmatory, predict nothing): T4
   (ZERO decodes) + T5-FROZEN-hygiene +
   q1-gate + pre-gates L0[6]/Pass0/R16
   + sanitizer-M36 ASAP (breach STANDS)
   + (floor,cap) sweep + triple-arm
   moot-or-redesign.
7. Carries (no lane action): R22 direct
   fold owed (A31 second-hand only);
   540x closed-record (re-read done R30;
   G19 executions-stand); m24/unit port-
   repo rerun (out of wall); S5.5 (k,g)-
   informed; wrap-probe #53/#58 + M12;
   pins batch (TC1/trailing/R10/R11 +
   R12-refuse + iOS absolute + M36 re-
   green); Q7-followups; two-build +
   perf-GAPs/docs/license batch; T5-
   visibility full-fold remainder
   (#44/#45+u6y-FLUSH2/3+pack2; R21 leg
   DONE); ADDENDUM-R36 merge (mark B2
   PROVISIONAL->PROVEN frozen-class-only
   + F1 B5 one-liner).
