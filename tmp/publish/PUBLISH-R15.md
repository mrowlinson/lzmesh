# PUBLISH-R15 — publish-prep round 15 (NO; R58 + N2CLOSE + XWALL-R7 + #97-tail folds)

Date: 2026-09-17. Basis (FIRST-hand IN-WALL HERE): PUBLISH-R14.md
full (P14: NO-11/21-zero-gate-flips-vs-P13-verdict-grade +
TWO + 15-blockers + D1-D7 + W1-W7 + N2N3/IOS-R7/VERIFY/
FLIPFOLLOW/#97-folds + file-ends-L4504-no-#98) +
REFRESH58-NOTES.md full (R58: 2+6+0 — A61-CLOSED + P13-
CLOSED DIRECT + R6/M39-VERIFY/M39-TWOBUILD/FLIPFOLLOW-
recorded + #96/#97-folded + open-28 + P0-0 + G21-70/20 +
R58-owns-next) + V3-N2GAP1-CLOSE.md full (N2-CLOSE 7/7:
P1-P6-MATCH + P7-GAP-minor + R1/R2-non-blocking + S3.13-
P6-behavioral-pin) + XWALL-R7.md full (XWALL-R7: P14 +
N2N3 folds + C12-narrowed-further + H53-EXTENDED + stale-
marks-R7 + ends-L4504-no-#98) + MAILBOX.md tail (#97-
zone L4470-4504 re-read DIRECT, file ends L4504, #98
absent — UNCHANGED vs P14). Everything else carried
SECOND-HAND via P14/R58/N2CLOSE/XWALL-R7/#97-tail folds
ONLY; DIRECT owed at NEXT-VERDICT / NEXT-AUDIT. No .c
read. No commits.

Verdict: Publish? NO. 11 GO + wall/iOS GO; 10 NO-GO; ZERO
gate flips vs P14 (advances recorded HERE, graded THERE):
R58-FOLDED + N2-CLOSED-recorded + XWALL-R7-folded + #97-
tail-CONFIRMED + G21-70/20-HOLDS. Tree UNMOVED (M39
freeze: enc 0a4122e0 + dec 549d27ab). TWO STANDS (v3-
carry NARROWED by N2-close to N4+N5, emission-leg ZERO).

## 1. Delta vs P14 (fold-by-fold)

- R58 (triage-lane, DIRECT HERE): 2+6+0 (never bare-2/8).
  2-substance: A61-CLOSED (R56-SOUND + A60-SOUND + R31-
  SUPPLEMENT-BASIS-SOUND + 0-faults + F1-F6-INFO; R57-
  observed-only-never-graded; window never re-open) +
  P13-CLOSED (NO-11/21-zero-flips + TWO + 15-blockers +
  D1-D7 + W1-W7 + N1-CLOSED-second-hand + XWALL-R4-
  second-hand-C10-RESOLVED-C12-NEW + IOS-R6-second-hand
  + #96-folded + G21-69/20-combined; verdict-grade rides
  NEXT-verdict). 6-intake: R6-RECORDED (PLAN-ONLY +
  SPLIT-CLOSED-records + sha256-one-liner-FILED + R5-G5-
  CLOSED + byte-reconcile-RETIRED + G7-NEW + R6-exec-
  SCOPED-A/B + zero-execs-NO-CLAIM; R5-exec-owed
  SUPERSEDED-by-R6-scoped) + M39-VERIFY-RECORDED (B0/B1-
  CONFIRM + B2-PARTIAL + B3/B4-NOT-VERIFIED + B5-file-
  CONFIRM + B6-NOT-RUN + T1-T4-NO-FIRE + T5-FLAG-
  CONFIRMED + gaps; converges P14-VERIFY every checkable
  cell, no fork) + M39-TWOBUILD-RECORDED (rig-PASS-a/b +
  934/0/20/6-IDENTICAL + pins-194/194 + 0-warnings + B4-
  proxy-CONFIRMED-canonical + one-vendor-ceiling; B4-rig-
  gap-CLOSED framing: manual-proxy SUPERSEDED-by-
  canonical — ADVANCES P14-B4-NOT-VERIFIED) +
  FLIPFOLLOW-RECORDED (A10/S4-PORT-WINS + controls +
  drift-caveat + gaps; converges P14-FLIPFOLLOW, no
  fork) + #96-folded (69/19 value-verified mailbox-EXACT
  count-stale; staleness-marks timing-no-fault) + #97-
  folded (70/20-EXACT value-verified; A61-in-flight-MOOT-
  per-A61-filed). Open 28->28 (+0 new -0 close); P0 0-
  >0 HOLDS (campaign-pool + §3-pins qualifier ALWAYS);
  P1 1 HOLDS (ZA-415). G21-70/20-HOLDS (chain #94-67 ->
  #95-68 -> #96-69 -> #97-70 EXACT + supplement-20).
  R58-owns-OPEN-NEXT filed (R53-remainder + R56-F1..F5 +
  #86/#87-DIRECT + R4-residuals-R6-exec-tracking + v3-
  N2-N5-tracking-STALE-per-N2-close-HERE + P12/P13-grade
  + T5-flip-grade + XWALL-R4 + V3-ADOPT-grade + §3-pins
  + enc-plan + M39-verify/rig-grade + R6-exec + IOS-R6-
  DIRECT + R59-F-remainder + R55-F + R61-F1..F6 + 13/13-
  pin; rides R59/next-verdict). R57-owns PARTIAL-
  ADVANCED-by-R58. NEXT-audit scope EXTENDED (+A61 +P13
  +R6 +M39-verify +rig +flips +#96 +#97 +R61-F). NEXT-
  verdict scope EXTENDED (+same +REFRESH58 grants).
  #98-ABSENT (file ends L4504; next declares 71/20).
  v3-tracking inside R58 says N2-N5-owed: STALE-per-N2-
  CLOSE-HERE (timing, no fault — N2CLOSE filed same-
  window post-R58). Zero emission legs (audit/publish/
  plan/verify/rig/replay/mailbox rows only). L0 zero
  contact (R37-ERRATUM + e00-LANE-OUT carried).
- N2CLOSE (spec-lane testlane, DIRECT HERE): N2-GAP-1
  CLOSED — N2 verdict CLOSE (code leg MATCH per P14-
  N2N3 + testlane leg MATCH HERE). 7 claims: P1 MATCH-
  strong-discriminating (REPLACE escape+u32: m23 MAX-
  edge clamp-ACCEPT vs REFUSE L195/221-226; +255+u32
  would refuse both) + P2 MATCH-strong-discriminating
  (rest-255->5B / 254->1B: m24_u6q twin ladders + m19_c21
  mc261-1B/mc262-ffu32 + forge lb=(extra<=254)?1:5 L76;
  absolute-255 refuted by mc261-1B + lit257-1B accepts)
  + P3 MATCH (escapes 3/7/31: P2 ladders esc3/esc7 via
  exact ds sums + m16 N35 7f+00->mc31 ml33 25B pins
  esc31) + P4 MATCH (lit_run=lit: m19_m12 first/later
  extra=ds-4/ds-3 + m19_c21 lit0->0 + m24/m31 exact-fill
  twins; headers lit_run=extra+3 = same relation, NOT
  v2 lit-1) + P5 MATCH (5B form ff+u32LE iff extra==255:
  forges m19c21/m21/m23/m24/m31 + check_l0_block o79
  family L60-106) + P6 MATCH-form-exact (S3.13 worked
  07+ff-f6-ff-ff-00 -> mc16777213: m21_wrap_split P6
  L173-175 clamp-ACCEPT 18x'E'; byte form EXACT; exact-
  value discrimination rides P1 MAX-edge pins) + P7 GAP-
  minor-non-normative (run64 07+36 / N34 74 / rep7esc
  c7+41-01-01 / N200p3 bf+a4 / N263-265 ladder: ZERO
  byte-pins in tests/, sizes-only non-discriminating;
  illustrative vectors only, no normative rule rides
  them). Over-long M35-flip note MATCH (5B u<=254
  ACCEPT, no over-long clause; audit N2-2 fail-open
  correct-under-v3). Residuals NON-BLOCKING: R1 test-
  hardening (byte-pin the P7 vectors) + R2 doc re-pin
  (headers cite SPEC-v2, values already v3; re-pin at
  adoption, zero behavior risk). S3.13 behavioral re-
  proof CLOSED-BY-P6 (P6 IS the behavioral pin: accept
  + fill; exact-mc rides m23 MAX-edge; NOTHING further
  owed — P14-residual SATISFIED). Adopt nits N2-GAP1+N4+
  N5 -> N4+N5 (D4-ADVANCED-HERE; N1+N2+N3 ALL CLOSED).
  Zero emission legs (testlane-audit-only). Never-cites
  honored (no adopted/superseded/closed/GREEN/P0-closed).
  Guards UNCHANGED (v2 FROZEN until close; v3 never
  battery blocker).
- XWALL-R7 (derivation-lane, DIRECT HERE): merge-prep
  round-7, record-never-row. NEW derivation-side folds:
  P14 (P14-NO carry: zero flips, TWO-narrowed-further,
  D4-advanced-further, 15-blocker roll 4/8/9+12/14,
  G21-70/20-combined; P13-latest SUPERSEDED; converges
  every checkable cell, no fork) + N2N3 (N2-HOLD-1 code-
  DONE + GAP1-testlane + N3-CLOSE record; adopt-legs
  N2-GAP1+N4+N5-there — NARROWED-HERE to N4+N5 per
  N2CLOSE fold; residuals ride lanes). CARRIED (already
  folded R6 derivation-side, not re-folded): VERIFY /
  TWOBUILD / FLIPFOLLOW / IOS-R7 / #97 (P14 DIRECT-
  there converges, no fork). C12 NARROWED-FURTHER (v3-
  adopt-N2-GAP1+N4+N5-there -> N4+N5-HERE; never-cite-
  adopted until close + next-verdict spec-leg grade).
  H53-owns-next scope EXTENDED (+P14 +N2N3 +XWALL-R6;
  packet unfiled; additive H38..H53; merger applies).
  Stale-marks AT MERGE filed (R6 marks + R7: P13-latest
  SUPERSEDED-by-P14 + N2-N5-owed SUPERSEDED-by-N2-GAP1+
  N4+N5-there + zero-tree-movement SUPERSEDED-by-M39-
  EXECUTED + M39-merged-never-cite SUPERSEDED-by-
  EXECUTED-record + RESMOKE11-M30 SUPERSEDED-by-R7-
  fresh + T5-flips-open SUPERSEDED-by-PORT-WINS + N2/N3-
  open SUPERSEDED-by-CODE-DONE/CLOSED; G21 value-diff
  70/20 latest, next 71/20). #97/mailbox UNCHANGED
  (ends L4504, #98 absent). Grade-riders ADDED: P14 +
  N2N3 to next-verdict/next-audit. Checklist 1-8 + C1-
  C13 carry (C9/C10 RECORD-only; C13 M39-sequencing
  grade-owed-next-audit; no new contradiction). No-
  contact in force. Zero emission legs.
- #97-tail (mailbox, DIRECT HERE, RE-READ vs P14): #97-
  zone L4470-4504 re-read (R57-formal + A60 + #96-
  VERIFIED + 11/21-PARTIAL-GO + P0-CLOSED + G21-70/20-
  declared + gate-delta + still-OPEN + next-round-1-
  12). File ends L4504. #98 ABSENT (UNCHANGED vs P14;
  next mailbox owns #98, declares 71/20). No new
  mailbox content vs P14 fold. G21-70/20 STANDS (R58
  chain EXACT converges: 70-69=1 / 70-68=2 / 70-67=3 /
  70-66=4). #97 staleness-marks carry: N1-owed / v3-
  head-only / C10-tension / M39-sanction-pending (all
  SUPERSEDED-or-advanced post-#97: N1+N2+N3 closed,
  C10-RESOLVED-record, M39-EXECUTED+VERIFIED-record;
  timing, no fault).

## 2. Decisions owed (owner/parent — nothing decided HERE)

- D1 LICENSE (G20, blocker-11 lineage): UNCHANGED. O1 ruling
  still owed (choice + header/attribution + third-party
  notices). Blocks spec-final + any public tree.
- D2 L0-COMP ticket (coordinator, UNBLOCKED decoder-axis,
  addendum owed): UNCHANGED + corroborated. e00 LANE-OUT
  (RAW n+6) until ruled; addendum gaps (i)-(iii) + Q6 still
  owed (P10-D2 verbatim via P11/P12/P13/P14). R58/N2CLOSE/
  XWALL-R7/#97-tail zero L0 contact (R58 L0-section carries
  posture + zero-contact note; N2CLOSE/XWALL-R7 never-cites
  honored; posture-CORRECT). Enc-plan e00-E1-4515-EXACT-
  expected tripwire carries (any e00 move = contamination).
- D3 N5 acceptance ceremony (parent/owner): UNCHANGED, pins
  sharpened. "N5 demonstrated, acceptance-owed" ONLY;
  ceremony scorer-side. §3-pins (N4-reconcile + N5 + N8/F2
  + second-vendor-twin) ride post-close follow-ups, never
  re-opening. R58-rerun-1 TOP-pins converges (nothing
  satisfied THERE either).
- D4 SPEC-v3 compile + adopt (parent/spec-lane): ADVANCED
  (N2-CLOSED-HERE: code-3/3-MATCH + testlane-7/7 P1-P6-
  MATCH/P7-GAP-minor; N1 closed P13; N3 closed P14).
  COMPILE leg DONE + MAP leg DONE (N1) + N2-code-3/3-MATCH
  + N2-testlane-7/7 + N3-all-arms-MATCH. Adopt owed on N4
  + N5 ONLY — NOT N4-only (N5 = L106-fix doc-lane, still
  owed per R58 carries; N4 = R31-leg/next-audit spec-leg
  grade). Residuals non-blocking: N1-MAP-bytes parent
  double-check (fully determined) + N2-NIT comment re-pin
  + R1 test-hardening (P7 byte-pins) + R2 header re-pin
  (SPEC-v2 cites -> v3 at adoption) + OBS-N3-1 large-p2-p1
  cell (verify lane) + dead-v2-helper hygiene. S3.13
  behavioral re-proof CLOSED-BY-P6 (no longer owed). v2
  FROZEN until close. Never cite v3-adopted / v2-
  superseded / SPECAMEND-closed / spec-final-closed
  (XWALL-R4-C12). (P14-D4 "N2-GAP1+N4+N5 owed" SUPERSEDED-
  by-N4+N5.)
- D5 M38 commit (parent): UNCHANGED + XWALL-R7-converges.
  Freeze 549d27ab (dec) staged, not a git repo; M39
  executed enc-merge onto it (enc 0a4122e0) + VERIFIED.
  Parent owns commit/carry decision (M38-commit vs M39-
  tree-commit); lanes never invent repo. XWALL-R7
  checklist-1 + C13 carry: no FURTHER merge on a staged
  tree (M39 ran pre-R8-GREEN per explicit sanction; T5-
  FLAG recorded; sequencing graded next-audit).
- D6 L106-t5b-typo fix (parent/doc-lane): UNCHANGED. 65-char
  -> JSON-sha; u34-bar uses corrected sha. Adopt-N5
  carries; R58/N2CLOSE/XWALL-R7 do not touch L106.
- D7 R4/R5 hash reconcile (lane/parent): CLOSED byte+records
  level (P13-carried) + VERIFY-REPRODUCED (P14) + R6-
  RECORDED (R58: SPLIT-CLOSED-records + sha256-one-liner-
  FILED + R5-G5-CLOSED + byte-reconcile-RETIRED + cite-
  rule-algorithm-NAMED + G7-NEW; zero execs). BOTH pins on
  ONE byte string (sha1-29b69ff9 + sha256-0a4122e0-prefix,
  262577B/7413L); DISTINCT-HASH-BASIS, zero byte delta.
  PRE-BAR-0 (a)+(b) DONE/DECLARED; (c) parent ruling
  OWED-but-trivial (record both). Cite rule: algorithm-
  NAMED ONLY, never bare-8-hex. R5-exec SUPERSEDED-by-R6-
  scoped (R5-exec-NEVER-RAN; legs re-homed R6-A/B; sanction
  does-NOT-auto-transfer to merged tree). Verdict-immune,
  merge-bar-immune, never-a-fault.

## 3. Artifact checklist (publish tree inputs)

- spec-v3? COMPILED+ADOPT-AUDITED+N1+N2+N3-CLOSED, not
  shippable. Adopt owed on N4 + N5 ONLY (D4). v2 FROZEN =
  current bible; V2-V3-MAP cites VERIFIED (N1), file-bytes
  double-check residual parent-side non-blocking. Gaps: N4
  R31-leg-grade (line-GIVEN) + next-audit, N5 L106-fix +
  OBS-N3-1 cell (verify lane) + R1/R2 test/doc hardening
  (non-blocking). S3.13 behavioral re-proof CLOSED-BY-P6.
- portrepo? M39-MERGED+VERIFIED (freeze UNCHANGED). Enc
  262577B/7413L sha1-29b69ff9 + sha256-0a4122e0-EXACT;
  dec 70901B/1928L 549d27ab-EXACT intact; clean rebuild 0
  warnings; unit 934/0/20/6 exit-0 bodies-IDENTICAL;
  exactly-1-line improvement flip CONFIRMED; selftest OK
  cells=1232. NEW: B4-rig-gap-CLOSED (R58-TWOBUILD:
  canonical rig PASS a/b + B4-proxy-CONFIRMED; manual-
  proxy SUPERSEDED; one-vendor ceiling -> §3-pin-4).
  pack9-state testlane enc is R14 DUT, NOT merge record —
  never conflate; M39 stages FROZEN bytes (B0-CONFIRM).
  M38-commit question parent-owed (D5). #97-tail re-read
  confirms pre-#97 tree; VERIFY+IOS-R7 confirm M39 tree.
- DERIVATION? STAGED through H52, merger-owned. H53-owns-
  next ADVANCED (XWALL-R7 + R58: R31-row + R8-row BOTH
  satisfiable post-supplement; add R57 + R58 + A60 + A61 +
  P11 + P13 + P14 + SUPPLEMENT + N1/N2/N3-close + IOS-R6/
  R7 + T5-FLIPFOLLOW + XWALL-R4 + XWALL-R6 + XWALL-R7 +
  #96/#97-intake + VERIFY + TWOBUILD + R6-records + R4-
  delta + v3-draft/adopt-deltas; additive H38..H53; packet
  itself unfiled). H54-owns-next TBD-after-H53-files.
  Promote = merger applies H38..H53 post-merge; NO direct
  claim in any packet row HERE. H50-trim body-one-liner
  owed next body touch. Stale-marks AT MERGE filed (XWALL-
  R7 §3.6 + P14/P15 supersessions §6).
- battery pins? TAIL-GREEN, §3-pins-owed. TAIL bar CLOSED-
  campaign-pool (P13-carried FULL 59752 DEC=0 + ENC==
  16794 + COMP==45.2% EXACT + RAW-89 + fresh-unit + one-
  vendor-re-run, supplement-verdict-graded; TAIL-RETIRED
  framing + POST-GREEN-SPLIT-FIRED). §3-pins owed (N4 +
  N5-ceremony + N8/F2 + second-vendor-twin; R58-rerun-1
  TOP-pins, nothing satisfied). ENC-untouched 4-marker +
  18/18 + 24/24 baseline stands (M38-era); post-M39 ENC-
  baseline RE-CENSUS owed (new bytes; contamination-
  NEGATIVE holds per VERIFY T1-NO-FIRE). ENC-PLAN STAGED
  post-M39 (plan-only; PRE-BAR-0 R8-confirm SATISFIED-
  record; coordinator confirms; bar G1-G5; new-baseline
  post-merge, never EXACT-compare). Pin batches DONE:
  PINSET-90/90 (M38), R14-IDENT-13 GOLDEN-7 ENC-18 (R14-
  FULL), IOS-R4 absolute pins (CLI-path), m24/m26 re-pins
  (R19), m29-e2b-term (M30), M39-R14-legs (B3 owed re-run;
  LOG-claimed), TWOBUILD-194/194 (rig-recorded, grade
  owed). Pin batches OWED: §3 pins + u18-cap-caveat c042/
  c043 CLI-path batch + u32-fire-ENC + L106-t5b corrected
  pins at u34 + TC1/trailing-short unit/battery pins +
  R10-shape pins + M28-T4 n39-shape pins + post-M39 ENC-
  baseline (G2/G3/G4 re-census at grind) + OBS-N3-1
  large-p2-p1 cell + R1 P7 byte-pins (test-hardening).
- T5-PLAN? STAGED plan-only (zero execs) + FLIPS-PORT-WINS-
  recorded. Unchanged plan (P14 §3 carried): wall-lift
  battery-replay PLAN + riders + GREEN-bar + sequencing;
  T5-FROZEN hygiene pre-lift; T5 NEVER gates R31/P0/
  supplement; grade rides next-verdict/next-audit. A10 +
  S4 PORT-WINS truth recorded; A10b RECORD-ONLY; S5a/A1/
  R1 IDENT-controls; relink-caveat + unrebuilt-carries
  filed. Publish input = plan-record + flip-records only.
- XWALL? STAGED merge-prep round-7 (record-never-row).
  XWALL-R7 FILED+folded-DIRECT-HERE (P14 + N2N3 folds +
  C12-NARROWED-FURTHER + H53-EXTENDED + stale-marks-R7 +
  grade-riders-P14/N2N3 + checklist-1-8 + C1-C13 + no-
  contact). C10-RESOLVED-record + C12-adopt-guard (N4+N5-
  HERE) + C13-sequencing-grade-owed carry. Merge owns
  wall-lift. Grade rides next-verdict/next-audit. M39-
  executed note: M39 ran WITHOUT XWALL lift (enc-merge
  pre-R8-GREEN per sanction, T5-FLAG); wall-lift still
  merger-owned post-verdict. (XWALL-R5/R6 bodies second-
  hand-via-R7-HERE, DIRECT owed next.)
- sanitizer pins? LANE-CLEAN + SPLIT-CLOSED + R6-RECORDED +
  B4-CANONICAL + VERIFY-B6-OWED, exec-owed. R2 CLEAN-M36
  (R44) + R3 CLEAN-M38 (R46, A49-corroborated) + R4 CLEAN-
  lane-enc-pack9-state (R54 FIRST direct; verdict-graded-
  R31-lane-state sha-pinned; BOTH-hashes-now-pinned M39 +
  VERIFY-reproduced). R6 RECORDED (SPLIT-CLOSED + sha256-
  one-liner-FILED + R5-G5-CLOSED + byte-reconcile-RETIRED
  + G7-NEW + R6-exec-SCOPED-A/B; R5-exec SUPERSEDED;
  PLAN-ONLY, zero execs). M39 CLOSES the hash leg byte-
  level (D7; zero re-runs FOR THE SPLIT; next-touch one-
  liner: sha256-full + algorithm-rule). Residuals owed:
  B6 merged-tree re-round (post-M39 sanitizer lane, R6 leg-
  set-B NEVER-pre-merge) + R6-exec parent-sanctioned run
  (leg-set-A frozen-pack9 L0-L6 G7-gated + leg-set-B
  merged-tree; sanction does-NOT-auto-transfer) + byte-
  level 739 close (L4) + byte-IDENT goldens re-run if-lift
  (else substituted+carried) + G2-OUT (u34-bar AFTER M39)
  + LSan-Darwin-blind + time-bound extension + R3-
  residuals-7 + A49-F1-one-liner + F2-29-exact + F3-
  Linux/M9.
- iOS pins? IOS-R7-GREEN + verdict-owed. IOS-R4 179/179 +
  WATCH-29 + one-tree-behind-CLOSED + CAVEAT-A/B-OPEN +
  gaps (P14-carried). IOS-R5/R6 record-only carried (R58:
  DIRECT-owed-next). IOS-R7 GREEN FILED+folded-P14 (post-
  M39 rebuild + resmoke: 3-slice-0warn + verify-PASS +
  27/27-roundtrip + 27/27-sim-host-ident; M39-pins-pre/
  post; iOS GO HOLDS+STRENGTHENED; verdict-grade DIRECT
  still owed; M35-delta CONDITIONAL; u32-fire-ENC + u18-
  cap owed; CAVEAT-A/B OPEN; sim-only; re-smoke triggers
  filed P14-carried; XWALL-R7 carries, not re-folded).
  iOS-DROPS-OUT STANDS.
- docs? STALER-HOLDS. G21-70/20 HOLDS (R58 chain EXACT #94-
  67->#95-68->#96-69->#97-70 + supplement-20 COMBINED;
  mailbox-leg diffs 70-69=1 / 70-68=2 / 70-67=3 / 70-66=4
  exact; value-diff-preferred). #96-69/19-declared count-
  stale-per-supplement (timing, no fault). R57-wall-68/20
  stale-by-two (timing, no fault). R58-v3-N2-N5-tracking
  STALE-per-N2-close-HERE (timing, no fault). Next-
  mailbox-#98 declares 71/20. Never cite 69-or-earlier as
  current mailbox / /19-or-earlier as current verdict-
  count.

## 4. Redaction / wall-audit needs (before ANY public tree)

- W1 Full re-audit owed (G19 red): R2/R3/R4 lane-CLEAN legs +
  A49-corroboration + A50/A51-mailbox + A52..A61 uphold-carry
  + supplement-verdict-grade + R6-plan + v3-adopt + N1/N2/N3-
  close + M39-merge + VERIFY + TWOBUILD + enc-plan + IOS-R5/
  R6/R7 + R57/R58 + T5/XWALL-R1..R7-staged + FLIPFOLLOW all
  lane-side; full-tree re-audit incl u19-u35/u6-series/c19/
  u7/M39-tree at final freeze still owed. Current wall:
  audit PASS standing.
- W2 Oracle-byte hygiene: UNCHANGED (P14-W2 carried). NO
  oracle-derived bytes ship (queryprobe goldens, M28 OPIN +
  R13 hex, R4 rebuilds-not-goldens, battery corpus cells,
  FLIPFOLLOW oracle REF/ACC legs, oracle-cache anchors
  counts-only). Enc-plan oracle zips = grind inputs, NEVER
  publish bytes.
- W3 Evidence separation: UNCHANGED (P14-W3 carried) +
  R58/N2CLOSE/XWALL-R7/#97-tail lane gaplogs NEVER in
  publish tree. Publish tree = M39 freeze + compiled spec +
  test pins + DERIVATION-promoted + audit/sanitizer/iOS
  verdict-grades only.
- W4 Derivation-vs-claim discipline: UNCHANGED (P14-W4
  carried) + R58/N2CLOSE/XWALL-R7 carries (H53-owns-
  ADVANCED incl R58 + N2-close + XWALL-R7; merger applies
  H38..H53; PROVEN-vs-MERGED + #53/#58 STANDS verbatim;
  T5-R-WRAP-planned-unrun + XWALL-C1 NOT forged cross-legs;
  R8 pool legs NOT forged cross-legs; U34-G4-explicit NOT
  oracle cross-legs; FLIPFOLLOW oracle legs = replay-
  decider legs NOT forged cross-legs; N2CLOSE P1/P2
  discriminating pins are testlane pins NOT forged cross-
  legs).
- W5 L0 hygiene: UNCHANGED (P14-W5 carried). e00 + L0-COMP
  ticket text ship ONLY ruled posture (D2); until ruled,
  e00-LANE-OUT + R37-ERRATUM cites. Enc-plan e00-4515-
  EXACT expectation is a tripwire, not an e00 leg.
  R58/N2CLOSE/XWALL-R7/#97-tail zero L0 contact.
- W6 Sanitizer honesty carries: UNCHANGED (P14-W6 carried) +
  R6-RECORDED (SPLIT-CLOSED-records + one-liner-FILED +
  R5-G5-CLOSED + G7-NEW + R6-exec-SCOPED + zero-execs-NO-
  CLAIM) + B4-CANONICAL (rig PASS a/b, manual-proxy
  SUPERSEDED, one-vendor ceiling) + algorithm + full hash
  + sizes on every merged-tree cite. 739 records-note +
  byte-close-owed + LSan-Darwin-blind + substituted-
  goldens list + scratch-leg-owed (until R6-exec/B6 green)
  + G2-OUT (u34) + M39 next-touch one-liner — all must
  appear in published sanitizer section, never silently
  dropped at verdict-grade.
- W7 P9-F3-nit CLOSED + R58-F5(a) CORRECTED (P14-W7 carried)
  + R59-F5(a)(b)(c) CLOSED-supplement + R60-F1..F6
  DISPOSED-supplement + R61-F1..F6 INFO-recorded-R58
  (F1-directness + F2-69/20-staleness-SUPERSEDED-by-#97-
  70/20 + F3-R56-§-absent + F4-citation-nit-pin-R55-§-
  L7277-7292 + F5-docket-grants + F6-carries; disposition
  rides next-audit/next-verdict; all verdict-immune) +
  R57-F5(b)-H50-trim body-one-liner owed + R57-F4 brief-
  nit owed + R59-remainder/R55/R56-F CARRIED + R60-F5-
  count-basis-pin UNPINNED. All verdict-immune except
  carried remainders; next touch checks carries only.

## 5. Blockers + sequence (15 rolled; 0 RETIRED, 0 FILED, 5 ADVANCED, 0 NEW-GREEN)

1. TAIL-REGRIND post-M38/post-R23: RETIRED-carried (R8-GREEN
   FIRED-supplement; P0 CLOSED; rerun-1 BECOMES §3-PINS,
   NEVER re-owed as grind). §3-4-pins (N4 + N5-ceremony +
   N8/F2 + second-vendor-twin) ride follow-ups, never
   re-opening. R58-rerun-1 converges (TOP-pins, nothing
   satisfied).
2. R31-SUPPLEMENT / NEXT-VERDICT: SUPPLEMENT FILED (P14-
   carried) -> NEXT full verdict OWNS full docket EXTENDED
   (+R58 +N2CLOSE-grade +XWALL-R7-grade +P14 +N2N3 +A61 +
   P13 +R6 +M39-verify +rig +FLIPFOLLOW +#96/#97 +R61-F;
   number coordinator-confirms): full OWNS-docket (P14-
   docket + R58-fold-check + N2-close-check (P1-P6-MATCH +
   P7-GAP-minor + R1/R2-carry + S3.13-P6-closed-check) +
   XWALL-R7-check + §3-pins-check + R61-F-dispositions +
   re-derive) + P10/T5/XWALL-body grades + A61-grade-
   recorded + v3-adopt-grade + M39-grade + enc-plan-grade.
   GRANTS per supplement §6-item-2 (+P11 +P12 +P13 +P14 +
   v3-adopt +N1/N2/N3-close +M39-merge +VERIFY +TWOBUILD +
   R6 +enc-plan +R57 +R58 +XWALL-R4 +XWALL-R7 +IOS-R6 +
   IOS-R7 +FLIPFOLLOW +#96 +#97 +R61-F). ADVANCED (docket
   +R58 +N2CLOSE +XWALL-R7).
3. Q11-CONSUME remainder (narrowed, UNCHANGED): e5-parse +
   h1-payload PINNED-class CLOSED; owed = u34-generalization
   (pack9 gaps 1-4) + H3 + 43B-source + u18-skew + BODY-
   erratum + L106-fix + per-vector-C + nSym + overflow +
   ib1 + U3/PAD1 + g6 + estimator + remainder. Enc moves on
   emission bytes only. R58 (audit/publish/plan/verify/rig/
   replay/mailbox, zero emission) + N2CLOSE (testlane-
   audit, zero emission) + XWALL-R7 (merge-prep, zero
   emission) + #97-tail corroborate hold-while-generalizing.
4. SPEC-v3 adopt + audits (parent; D4; ADVANCED-HERE): N1-
   CLOSED (P13) + N3-CLOSED + N2-CODE-DONE (P14) + N2-
   TESTLANE-CLOSED (N2CLOSE: P1-P6-MATCH incl 2
   discriminating + P7-GAP-minor-non-normative + R1/R2
   non-blocking). Adopt owed on N4 + N5 ONLY (N4 R31-leg/
   next-audit + N5 L106-fix). Residuals non-blocking:
   N1-MAP-bytes double-check + N2-NIT comment re-pin + R1
   P7-byte-pins + R2 header re-pin + OBS-N3-1 cell + dead-
   hygiene. S3.13 behavioral re-proof CLOSED-BY-P6. Blocks
   spec-final, never battery. v2-FROZEN STANDS. (P14-
   blocker-4 "N2-GAP1+N4+N5 owed" NARROWED-to-N4+N5.)
5. LICENSE O1 (D1). Blocks any public tree. UNCHANGED.
6. L0-COMP ticket ruling + addendum (D2). Blocks e00/E1-
   closure claims; decoder-axis UNBLOCKED meanwhile.
   UNCHANGED.
7. NEXT-AUDIT FRESH (scope EXTENDED; A61 CLOSED never re-
   open; R57/R58-CLOSED never re-open): OWNS P14-docket +
   R58-check (A61 +P13 +R6-records +M39-verify +rig-PASS +
   flips +#96 +#97 +R61-F +B4-canonical +R5-SUPERSEDED) +
   N2CLOSE-check (P1-P6-MATCH + P7-GAP-minor + R1/R2 +
   S3.13-P6-closed) + XWALL-R7-check (P14 +N2N3 +C12-
   narrowed +H53-EXTENDED +stale-marks-R7) + #97-tail-
   check + §3-pins-check + R61-F-disposed-check + R60-F-
   disposed-check + R59-F5(a/b/c)-closed-check + M39-
   merge-DIRECT-check + enc-plan-check + R6/IOS-R6-
   DIRECT-check + hash-CLOSED/739 checks + C10-resolved-
   record-check + C13-sequencing-grade + s313/hygiene
   notes. ADVANCED (scope +R58 +N2CLOSE +XWALL-R7).
8. H53 packet + DERIVATION promote (merger applies H38..H53;
   R31-row + R8-row BOTH satisfiable-post-supplement;
   add R58 + N2-close + XWALL-R7 + P14 rows; H50-trim body
   line rides next body touch; H54-owns-next TBD-after-
   H53-files; stale-marks AT MERGE filed XWALL-R7-§3.6 +
   §6; XWALL checklist 1-8 + C1-C13 at lift, no-contact in
   force). ADVANCED.
9. M38-commit (D5) + portrepo freeze hygiene (M39 EXECUTED+
   VERIFIED: freeze enc-0a4122e0 + dec-549d27ab UNCHANGED;
   M38-commit question parent-owed; pack9-state enc never
   conflated with merge record; B4-rig-gap-CLOSED R58;
   XWALL-R7-C13 sequencing-grade-owed-next-audit).
   ADVANCED (B4-canonical; freeze UNMOVED).
10. #53/#58 forged-vector cross-legs (STANDS through R58/
    N2CLOSE/XWALL-R7/#97-tail: zero wrap probes anywhere;
    pool + adv legs NOT forged cross-legs; T5 R-WRAP
    planned-UNRUN; FLIPFOLLOW oracle legs are replay-
    decider legs NOT forged legs; N2CLOSE P1/P2
    discriminating pins are testlane pins NOT forged legs;
    XWALL-C1 carries tension; R6 framing-oracle + API-gates
    NOT forged legs; U34-G4-explicit NOT oracle cross-legs;
    credit ONLY M23-T6-7/7; compverify-grade 7/7 + oracle
    cross-legs owed). UNCHANGED.
11. Q15-ROUND probe half AFTER-GREEN (SATISFIABLE NOW —
    GREEN landed; still OWED): gap-i + F4 + F3 + Q13-1B-
    WATCH + tc14 + skew-candidate; pack7-ask half CLOSED;
    T5 R-Q15R rider carries as wall-lift fallback ONLY-if-
    still-unrun. R58-rerun-5 converges (flips are NOT Q15
    legs; zero Q15 satisfaction THERE). UNCHANGED.
12. R4/R6 sanitizer residuals (§3 sanitizer pins: B6 merged-
    tree re-round + R6-exec (A-frozen-pack9-L0-L6-G7-gated
    + B-merged-tree-NEVER-pre-merge) + byte-level 739 +
    goldens-if-lift + G2-OUT + LSan + time + M39 one-
    liner) + R3-residuals-7 + A49-F1-one-liner + F2-29-
    exact + F3-Linux/M9. Hash leg CLOSED (D7) + VERIFY-
    reproduced + R6-RECORDED. R5-exec SUPERSEDED-by-R6-
    scoped; B4 CANONICAL (rig PASS). ADVANCED (R6-exec
    framing + B4-canonical).
13. R1/R2/R3/R4/PINSET-DIRECT verdict-grade -> G19 REAL + G2
    banked (R2/R3/R4 triage-folded; R4 verdict-graded-R31-
    lane-state + BOTH-hashes-pinned + VERIFY-reproduced +
    R6-RECORDED joins chain; R6-exec + M39 + VERIFY +
    TWOBUILD folds ride next-verdict; A51-DIRECT triage-
    fold still owed; R33b + R39-F5 ride). UNCHANGED.
14. Post-R11 confirmatory + §3-pins (T4-zero + T5-FROZEN-
    hygiene-pre-lift + q1-gate + L0[6]/Pass0/R16 + u32-fire-
    ENC + u18-cap pin-batch + L106-fix + (floor,cap) sweep
    + small-cap INFO + N4-note + N8/F2-note + N5-ceremony +
    second-vendor-twin + N1-MAP-bytes parent double-check
    (non-blocking) + R1-P7-byte-pins + R2-header-re-pin
    (non-blocking) + OBS-N3-1 large-p2-p1 cell (verify
    lane) + VERIFY gaps (smoke-fresh + B3-R14 + B5-full +
    B6 + sweep re-run; B4-CLOSED-canonical) + R6-exec
    (A/B parent-sanctioned) + R61-F dispositions; N2-GAP1-
    testlane-cites DONE (N2CLOSE); S3.13 behavioral re-
    proof CLOSED-BY-P6; IOS-R7 re-smoke triggers filed
    (merge notice / verdict-grade-intake / pin-batch-filing
    / coordinator-order; R7-fresh = latest proof); T5-
    EXTENDED staging at wall-lift per T5-§2/§4). EXTENDED.
15. Battery two-build -> G5 + R-130 breadth -> G14 (publish
    hard-blockers; G5 NARROWED decode-leg-DONE + §3-pin-4
    second-vendor-twin; all single-host27 clauses
    provisional until then). UNCHANGED.

Sequence: §3-PINS + NEXT-VERDICT (2) + NEXT-AUDIT (7) in
parallel post-GREEN (dockets now incl R58 + N2CLOSE +
XWALL-R7 + P14 + #97-tail) -> H53/merger+XWALL-lift (8)
-> ENC-BATTERY grind (coordinator confirms, plan §0-§4;
M39 ALREADY merged pre-GREEN per sanction, T5-FLAG) ->
u34-bar -> v3-adopt (4, N4+N5) + license/L0 rulings (5,6)
-> wall-audit W1-W7 -> publish. Q11 (3) + Q15-probe (11,
satisfiable) + R6-exec/B6 (12) + post-R11 (14) run
parallel. M38/M39-commit (9) anytime parent-side. G5/G14
(15) last. T5-EXTENDED stages at lift, never gates
supplement/battery.

## 6. Status lines (carry-forward, exact-wording)

- Publish? NO (11 GO + wall/iOS GO, 10 NO-GO, zero gate
  flips vs P14; advances: R58-folded + N2-closed +
  XWALL-R7-folded + #97-tail-confirmed + G21-70/20-holds
  + B4-canonical + R6-exec-framing — verdict-grade rides
  supplement/next-verdict, recorded HERE).
- TWO: emission-partial-lane-CLOSED (covered-shapes 13/13
  IDENT + FULL-CLOSED + Q15-inputs-CONSUMED + P9/P10/P11/
  P12/P13/P14-graded + A56/A57/A58/A59/A60/A61-upheld +
  R57/R58-carried, u34-generalization ZERO, verdict-grade
  owed; P0-blocker CLEARED-supplement) + H2/H3-parent-side
  + SPECAMEND-v3-parent-carry (COMPILED + ADOPT-WITH-NITS-
  N1+N2+N3-CLOSED-N4+N5-owed; adopt on N4+N5; blocks
  spec-final only).
- G8 holds lane-side (13/13 IDENT lane-CLOSED, verdict-grade
  owed; ordinal NOT re-asserted HERE per R59-F4(c) fold-
  count-basis wobble — R60-F5 STILL UNPINNED, pin-basis
  owed next full-verdict touch; R58/N2CLOSE/XWALL-R7/#97-
  tail add zero emission legs). G19 UP-pressure within red
  (R4 CLEAN verdict-graded-R31-lane-state + BOTH-hashes-
  pinned + VERIFY-reproduced + R6 one-liner-FILED records-
  level + B4-canonical; R6-exec + B6 + byte-739 owed).
- N5-phrase + POST-GREEN-SPLIT STAND (R31-INTAKE-FILED-PRE-
  GREEN; close-grade FIRED-supplement; §3-pins ride post-
  close follow-ups). #53/#58 STANDS. e00 LANE-OUT. R37-
  ERRATUM governs. G21-70/20-in-window (next touch re-
  declares; never cite 69-or-earlier as current mailbox /
  /19-or-earlier as current verdict-count).
- Supersessions HERE: P14-"N2-GAP1-testlane-owed" SUPERSEDED-
  by-N2-CLOSED (P1-P6-MATCH + P7-GAP-minor; D4/blocker-4/
  checklist-spec); P14-"adopt-N2-GAP1+N4+N5" SUPERSEDED-
  by-N4+N5 (N2 done code+testlane); P14-"S3.13-behavioral-
  re-proof-owed" CLOSED-BY-P6 (P6 IS the behavioral pin);
  P14-"B4-proxy-filed-rig-owed" SUPERSEDED-by-B4-CANONICAL
  (R58-TWOBUILD rig PASS a/b; manual-proxy SUPERSEDED;
  blocker-9/12/14 + checklist-portrepo/sanitizer); P14-
  "R5-exec-owed" SUPERSEDED-by-R6-SCOPED (R5-exec-NEVER-
  RAN, legs re-homed R6-A/B; sanction-NOT-auto-transfer;
  D7/blocker-12); P14-"XWALL-R4-latest-folded" SUPERSEDED-
  by-XWALL-R7 (C12-narrowed-further + H53-EXTENDED + stale-
  marks-R7; R5/R6 bodies second-hand-via-R7); P14-"R57-
  latest-triage" SUPERSEDED-by-R58 (2+6+0 + R58-owns-next;
  R58-v3-N2-N5-tracking STALE-per-N2-close-timing); P14-
  "#97-folded" CONFIRMED-by-tail-re-read (file ends L4504,
  #98 absent, UNCHANGED); P14-G21-70/20-in-window HOLDS
  (R58 chain EXACT); R61-F2-next-69/20 SUPERSEDED-by-#97-
  70/20-carried (timing, no fault); R12-OPIN/"u28-hedge"
  N/A (enc-lane history, no publish leg); R59-F5(a)(b)(c)
  CLOSED-carried; R60-F1..F6 DISPOSED-carried; R61-F1..F6
  INFO-recorded-carried; P11-67/19 + #95-68/19 + #96-69/19
  + P13-69/20 + P14-70/20 STALE-or-HOLDS (70/20 latest).
- Second-hand ledger (DIRECT owed): R8-bodies + R55/A60-
  bodies + A59/R59-bodies + R31-body + T5/XWALL-R1-R3-
  bodies + XWALL-R5/R6-bodies (via R7-HERE) + R52/R53/R54/
  R56/R57 + A61-body (via R58-HERE) + R6-body + TWOBUILD-
  body (via R58-intake-HERE) + P9/P10/P11/P12 + SPECAMEND-
  R1 + R14-FLOOR/FULL + Q15 + R2/R3 + IOS-R4 + H52/H53 +
  #86-#96 (via P14/R58/N2CLOSE/XWALL-R7/#97-tail folds
  ONLY). PUBLISH-R5 DIRECT fold still owed (second-hand
  via #67 only). A54-DIRECT still owed (second-hand via
  R51/#89 only). A51-DIRECT triage-fold still owed. A60/
  A61 bodies DIRECT owed if challenged (verdict/triage-
  folded, second-hand HERE). R14-FULL freeze record DIRECT
  owed if algorithm challenged (M39 §6 caveat; B3 re-run
  owed granted lane). V2-V3-MAP.md file bytes DIRECT owed
  (N1 residual parent double-check; content fully
  determined). M39-LOG/PLAN/RECONCILE bodies DIRECT owed
  if challenged (VERIFY-folded, second-hand HERE).
- Gaps: R59-F-remainder + R55/R56-F + R61-F dispositions ride
  next-verdict/next-audit; R60-F5 count-basis pin rides
  next full-verdict; R6-exec + B6 + byte-739 + M39-one-liner
  rides parent/lane; N4+N5 adopt legs ride parent/spec-lane
  (N4 R31-leg/next-audit + N5 L106-fix); N1-MAP-bytes
  double-check rides parent (non-blocking); R1/R2 test/doc
  hardening rides test/doc lanes (non-blocking); OBS-N3-1
  cell rides verify lane; trivial-(c) ruling rides parent;
  ENC-grind rides parent sanction (coordinator confirms
  first); H54-owns-next TBD-after-H53-files; next-mailbox-
  #98 declares 71/20; #98 absent (file ends L4504, never
  cite #98).
- Never cite: publish-YES / P0-closed-bare (cite WITH
  campaign-pool + §3-pins qualifier) / TAIL-green-bare /
  regrind-waived / R8-pins-waived / N5-accepted-bare /
  second-vendor-done / G5-closed / 99%-bare / R4-closes-P0
  / R4-closes-G19 / R5-closes-P0 / R5-exec-owed / R5-exec-
  green / R6-exec-green / B6-green / B4-rig-gap-open /
  A58-closes-P0 / A59-closes-P0 / A60-closes-P0 / A61-
  closes-P0 / R31-closes-P0 / next-verdict-filed / v3-
  adopted / v2-superseded / SPECAMEND-closed / spec-final-
  closed / v3-graded-HERE / N1/N2/N3-close-adopt / N2-open
  / N2-GAP1-open / S3.13-reproof-owed / adopt-N2-owed /
  adopt-N4-only (N5-L106 still owed) / e00-closable / r43-
  is-e00 / 69-or-earlier-as-current / /19-or-earlier-as-
  current-count / R8-graded-HERE-beyond-pool / P9-nit-open
  / sanitizer-closes-emission / hash-mismatch-as-fault /
  bare-8-hex-hash (algorithm-NAMED ONLY) / pack9-filed /
  enc-merged-bare (M39-executed+verified-record WITH
  grade-owed qualifier) / u34-closed / M38-committed /
  H53-filed / derivation-current-HERE / enc-battery-run /
  ENC-closed / contamination-waived / pre-GREEN-grind-
  unflagged (T5-FLAG-CONFIRMED always) / IOS-R7-re-smoke-
  waived-bare / IOS-verdict-graded / T5-run / T5-GREEN /
  A10/S4-filed-ACCEPT (PORT-WINS-corrected) / wall-lifted
  / merged-HERE / G8-ordinal-asserted-HERE / XWALL-R6-
  latest / R58-unfolded / R57-latest-triage / gate-flip /
  #98-cited / wrap-proven / inverted-P0-direction.
