# XWALL-R3 — cross-wall DERIVATION merge prep (round 3)

Date: 2026-09-17. Basis (derivation lane ONLY): XWALL-R2 (R2 basis);
M39-RECONCILE (SPLIT closed, fold); DIVERGENCE-R8 (R8-DONE, fold);
ENCODE-BATTERY-PLAN (enc plan, fold); SPECFINAL-v3 head ~60 lines
(v3 compiled, fold); MAILBOX.md tail #95 (no new round). No .c
contact. No main-tree reads. No commits.

## 0. R2 delta (what R3 folds)

- M39-reconcile? YES — M39-RECONCILE FILED lane-grade, SPLIT CLOSED
  as contradiction. Class DISTINCT-HASH-BASIS: R4 sha1-29b69ff9… +
  R14-FULL sha256-0a4122e0… are the SAME 262577B/7413L byte string
  (both reproduced EXACT; md5/cksum/crc32 ruled out). Byte delta ZERO.
  Disposition: BOTH pins govern jointly; M39 record pins BOTH full
  hashes + sizes + cmp-IDENTICAL; cite rule = never a bare hash again
  (algorithm-named always). PRE-BAR-0: (a) lane re-measure DONE-HERE
  (lane MOVED: 7478L/265438B sha1-c728224f, cmp DIFFERS at char 552);
  (b) 0a4122e0 basis DECLARED-HERE (sha256 prefix of pack9-state);
  (c) parent ruling still OWED but trivial (record both). Merge input
  MUST stage from FROZEN pack9-state bytes, never current lane (B0
  gates). Split itself owes ZERO re-runs. R2 C9 SPLIT-note now STALE
  (below). R5-exec still re-pins own DUT (unchanged).
- R8-DONE? YES — DIVERGENCE-R8 FILED lane-grade (STAGE-6, M38 build):
  11/11 slices CHAIN-DONE, 59752/59752 cells, ENC==16794 EXACT (every
  cut: per-slice cum / per-selector / E1 16032 / E2a 0 / E2b 654 /
  E2c 108 / smallest repros / bo-fo / tag census), DEC 0 + ADV 0,
  COMP-match 13746/30432 = 45.2% EXACT, P0-R7R1 CLOSED campaign-pool
  (29/29 flips + 470/470 e00-51B census), R23 Block-4 S-D RETIRED.
  TENSION (not graded here): mailbox #95 carries R8 as 6/11-partial
  "#87-stated, not re-verified", grade rides next-audit. R3 records
  R8-DONE lane-side; R8-GREEN verdict-grade + P0-close ride
  supplement/next-audit. Coordinator confirms GREEN per enc-plan §0
  PRE-BAR-0 before M39. Never cite R8-GREEN-verdict / P0-closed.
- Enc-plan? YES — ENCODE-BATTERY-PLAN STAGED (PLAN ONLY, zero execs).
  Post-M39 ENCODE battery: 77 seeds x 14938 inputs x 4 selectors =
  59752 cells + 180 adv, DUT = post-M39 merged-tree port_cli, same
  corpus/harness/oracle pin (60080c8a…). Bar G1-G5: DEC 0 + ADV 0 /
  ENC total < 16794 strict-narrowing / per-class (E2a stays 0, E1
  drops with e00 4515 EXACT, E2b/E2c downward-or-explained) /
  COMP >= 13746/30432 / NONDET 0 + unit/selftest + B1-B4 re-green.
  Contamination triggers ANY-fire-STOP (DEC>0, ENC>=16794, E2a>0,
  e00-move, COMP-drop, pin mismatch, DUT-sha drift, resume mismatch).
  Oraclecache zips MUST-KEEP (cleanup HELD stands). Slice recipe 11x7
  + resume (R8 method). Sequencing: R8-GREEN → supplement → M39 →
  battery → u34-bar → T5-EXTENDED-independent → v3-independent.
  Never gates supplement. Out of scope: u34-census, two-build, goldens.
- v3? YES — SPECFINAL-v3 COMPILED (head-verified: v3 = v2 +
  SPECAMEND-R1 2 slips, S3.10-only changelog, V2-V3-MAP). R2 v3-intake
  (draft head-only, B1-B7 + G-a..G-d parent-owed) now PART-STALE:
  compile step DONE-parent-side (file exists); full-body DIRECT verify
  here NOT done (head-only read); adopt gates + spec-leg grade still
  OWED supplement. v2 FROZEN until adopt. v3 still NEVER battery
  blocker. Clause lineage must pin v2 vs compiled-v3 at lift.
- Mailbox tail: NO NEW ROUND. Tail ends #95 (R55-FORMAL 2+5+0 +
  A59 SOUND, 10/21 HOLD, ~98%, open 29, G21-68/19, publish NO) +
  READS line. R2 already folded #93/#94/#95 — carried, not re-folded.
  H53 owns next, H54 follows (unchanged).

## 1. Cleanroom side owes at wall-lift (R1 + R2 + R3 delta)

R1 + R2 owes STAND (FINDINGS CR-001..062 + tags; spec-lineage; battery
pins; probe artifacts; DERIVATION-CLEANROOM log; H-queue; wall-incident
record; L0 posture; XWALL-R1/T5-plan/M39-plan/v3-intake tracking;
R4-residuals; L106 rule). R3 adds:
- XWALL-R2 staged + triage-filed tracking rides R56 + supplement
  (C1-C9 map-to-existing + C10/C11 NEW below; no-contact in force).
- M39-reconcile tracking: both-hash cite rule (sha1-29b69ff9 R4-CLEAN
  / sha256-0a4122e0 R14-FULL-freeze, algorithm-named, + 262577B/7413L);
  lane-move B0 gate (frozen pack9-state input, never c728224f lane);
  (c)-ruling trivial-owed noted.
- R8-DONE tracking: lane-side DONE record (11/11 grind pins above);
  GREEN-grade + P0-close explicitly NOT claimed (supplement owns).
- Enc-plan tracking: staging post-M39 per §0-§5 (bar G1-G5 +
  contamination triggers + MUST-KEEP zips + sequencing); battery never
  conflated with TAIL-REGRIND or T5-EXTENDED.
- v3-compiled tracking: head-carry upgrades draft→compiled-file carry
  (full-body verify owed before any clause cite beyond S3.10 head);
  lineage pins spec version per row at lift.
- H-queue: H38..H52 STAGED (unchanged); H53 owns next (R31-row
  satisfiable; R8-row now lane-DONE-grade-owed); H54 follows. Merger
  applies; cleanroom must NOT pre-merge.

## 2. Main side owes at wall-lift (R1 + R2 + R3 delta)

- M38 COMMIT (freeze 549d27ab staged, uncommitted, parent-owed). STILL
  OWED. Nothing merges before the freeze is a commit.
- R8 GREEN-grade + R31-supplement (grind DONE lane-side 11/11; grade
  OWED): coordinator confirms GREEN (§0 PRE-BAR-0: 11/11 + FULL 59752
  DEC=0 + ENC==16794 + COMP==45.2% EXACT + RAW-89 + N4 + N5-ceremony +
  N8/F2 + fresh unit + twobuild) → supplement P0-close → G6/G5/
  dec98→99 + full OWNS-docket (R2 list + R8-grade + M39-reconcile-grade
  + enc-plan-grade + v3-compiled-grade + T5/XWALL-grades). TENSION: if
  6/11 current, slices 42-76 run first under M38 freeze. Sole P0 closer.
- M39 enc-merge parent-sanctioned WHEN green+closed (plan + reconcile
  staged, NO-CLAIM stands): PRE-BAR-0 split CLOSED (record both; (c)
  trivial ruling owed), then §1 pins (BOTH hashes) + §2 bar B0-B6
  (B0 cmp-IDENTICAL vs frozen pack9-state) + §3 triggers. Merge lands
  on GREEN verdict-closed decode baseline only. Lane-move (c728224f)
  never an input.
- Post-M39 ENCODE battery grind (enc-plan staged, parent-sanctioned
  AFTER M39): fresh grind per §4 recipe, bar §3, MUST-KEEP zips. NEW
  baseline, never EXACT-compared to R8 except DEC/ADV-zero + E2a-zero
  + e00-EXACT legs. STILL OWED (plan only here).
- v3-compile DONE (file) → v3-adopt parent-side still OWED: adopt
  gates G-a..G-d + B1-B7 confirm-against-compiled (slip-verify x2 +
  S3.13-reconfirm + decoder/testlane-audit + non-u33/u35-arm-audit +
  L106-fix + MAP-check) + supplement spec-leg grade. v2 FROZEN until
  then. STILL OWED.
- G21 DERIVATION promote: 68/19 STALER (R31 count 19 FILED) — §2/§3/§4
  rewrite + root DERIVATION absorbs H38..H52 + DERIVATION-CLEANROOM log
  + R31-intake + T5/XWALL-staged + R4 + v3-compiled + M39-reconcile +
  R8-DONE + enc-plan deltas. Merger-owned, line-addressed. Stale-marks
  AT MERGE (below).
- DIRECT folds still owed: A44, A47, H44, H46, A50, A51, A54
  (second-hand only), PUBLISH-R5 (second-hand via #67). A55/A56/A57/
  A58-grade folds ride supplement. R31-supplement or NEXT-AUDIT grants.
- #53/#58 wrap-probe rerun (79B 3-block offsets) + oracle cross-legs.
  Credit today = ONLY M23 T6 7/7. R-WRAP rider carries first legs
  (planned-UNRUN). No PROVEN upgrade without it. STILL OWED.
- Battery pins main-side: DIVERGENCE two-build PASS (G5), post-M39
  enc-battery NEW baseline, R-130 breadth (G14), battery-14 enumerate
  (parse-fold leg; R47..R52 lapsed, carries). STILL OWED.
- Test-pin hygiene: n39-shape pins (M28-T4 gap), L106-t5b corrected sha
  at u34-bar, u18-cap caveat (exempt-or-re-cap), m22/m25/m27 pins green.
  STILL OWED.
- Publish batch: P10 FILED NO (10/21 zero-flips, 15 blockers, THREE,
  P9-F3-CLOSED, W1-W7); next publish owns P9-nit-check + R4-grade +
  verdict-grade. G20 license decision, G18 asserts, G19 full re-audit
  verdict-grade, PERFMUST-R4 post-M38, A2 quiet-rig + Linux LSan,
  cleanup (0 freed, HELD; oraclecache zips MUST-KEEP flagged vs any
  cleanup). STILL OWED.

## 3. Merge checklist + conflicts to resolve (R3 update)

Checklist (order matters):
1. M38 committed. Freeze sha on record. No merge on a staged tree.
   (STILL OWED.)
2. R8 GREEN confirmed + R31-supplement filed (grind DONE lane-side;
   close-grade owed). P0 formally closed, not lane-closed. T5-EXTENDED
   + enc-battery never gate this step.
3. Lineage join: build CR-xxx → spec-clause → port-hunk → test-pin table.
   Columns: clause, CR lineage (or UNLINED), spec version (v2 /
   compiled-v3), port hunk, pin file, status (PROVEN / MERGED-
   lane-only / UNLINED / CONFLICT). T5-plan + M39 + reconcile + R8 +
   enc-plan legs join as rows.
4. Orphan-pin quarantine: any pin with no CR lineage → re-pin to a
   cleanroom MEASURED value or demote to load-bearing-caveat. Precedent:
   m19-m12 even-split pins (oracle-refuted, test-lane fixed).
5. Conflict adjudication (below). MEASURED beats INFERRED, always. Oracle
   byte-identity beats lane prediction (M28-refusal precedent).
6. H38..H52 + DERIVATION-CLEANROOM merged into root DERIVATION by the
   merger (line-addressed, blind-copy precedent). Stale-marks applied AT
   MERGE: packet-15 "A56/R52-absent"; #94-gap-language MOOT-per-#93-filed;
   R58-F5(a) + P9-F3 CORRECTED (carries closed); R2-C9 SPLIT-note STALE
   (reconcile closed — record both-hash rule); R2 "R8-tail STILL OWED"
   SPLIT-STALE (grind done, grade owed); R2 "v3-draft/B1-B7-compile-owed"
   PART-STALE (compiled, adopt owed); H50-trim body-one-liner still owed;
   R57-F4 brief-nit owed; R59-F4(c) 13/13-count-basis pin owed;
   R59-F5(a)(b)(c) verdict one-liners owed; G21 counters value-diff.
7. Wall-lift verification runs (sequenced): R8-GREEN confirm →
   R31-supplement (P0-close) → T5-FROZEN hygiene (ZERO oracle) → M39
   enc-merge (bar B0-B6, refusal T1-T5, frozen-pack9 input) →
   post-M39 ENCODE battery (bar G1-G5, contamination triggers) →
   u34-bar gate → v3-adopt (INDEPENDENT, never battery gate) →
   T5-EXTENDED at lift (v2-baseline FIRST, v3-legs post-adopt, per-leg
   spec version) + riders (R-WRAP/R-S52/R-COMP/R-Q15R-fallback/R-U18S/
   R-T5FULL, separate verdicts) + S5.2 sweep + wrap rerun + cross-legs
   + M12-62879/80 re-probe + MTF V1/V2 + N35 + o53/B1 + O32 re-pin +
   u34-bar re-run GATE post-u34 (never watch-row).
8. Docs re-pin + verdict re-derive + publish re-grade (G2/G5/G6/G8/G16/
   G19/G21). Publish stays NO until B1+B5 CLOSED + H2/H3 resolved.

Conflicts to resolve (C1-C8 carry, C9 CLOSED, C10/C11 NEW):
- C1 #53/#58 forged-vector: unchanged (zero wrap probes; R-WRAP planned-
  UNRUN; credit ONLY M23 T6 7/7). At lift: run them or carry explicitly.
- C2 UNLINED spec clauses: unchanged + compiled-v3 dimension (clause must
  pin v2 vs compiled-v3; S3.10 slips shift semantics — backfill or demote).
- C3 Split-schedule style deltas: unchanged (both-valid posture needs
  cleanroom confirm both-directions; else count-neutral ENC_DIFF open).
- C4 L0-COMP ticket: unchanged (e00 LANE-OUT; v2 addendum must land first;
  R31/P10/T5/XWALL all carry e00-LANE-OUT; SPECAMEND e5/h1 = Q15-p/q
  defined inputs, NOT e00).
- C5 Battery-14 enumerate: unchanged (R47..R52 lapsed; parse-fold leg
  carries; needs enumerate or verdict-grade waiver in supplement).
- C6 u18-cap caveat pins (c042/c043): unchanged + distinct from u18-skew
  p33..56 (R50-F4 Q-item; skew-probe rides Q15-probe-half or R-U18S).
- C7 G2 single-source caveat: T5-PLAN STAGED (core + riders + GREEN-bar +
  staging checklist + sequencing). Lift runs FROZEN pre-lift, EXTENDED
  at lift. No lift-green on G2 without EXTENDED core GREEN.
- C8 SPECAMEND v2-FROZEN vs v3: v3-COMPILED filed (head-verified); adopt
  G-a..G-d + B1-B7-confirm + spec-leg grade parent/supplement-owed.
  Lift pins which spec version the battery certifies (v2 explicit unless
  adopted).
- C9 M39 sha-split: CLOSED as contradiction (DISTINCT-HASH-BASIS, zero
  byte delta). Carries as RECORD-RULE only: every merged-tree cite pins
  algorithm + full hash + 262577B/7413L; T3 cannot fire on this split.
  Lane-move (c728224f) is a staging gate (B0), not a split.
- C10 NEW R8-record tension: DIVERGENCE-R8 11/11 lane-DONE vs mailbox #95
  6/11-partial "#87-stated" carry. Coordinator confirms which record is
  GREEN before M39/enc-battery (enc-plan §0 PRE-BAR-0). Never grind or
  merge on ambiguity.
- C11 NEW post-M39 enc-battery bar: strict-narrowing (ENC<16794) +
  per-class budget + contamination triggers. Post-M39 cum is a NEW
  baseline (never EXACT-compared to R8 except zero-legs + e00-EXACT).
  Any trigger fire = STOP + flag, no baseline adoption.

## 4. No-contact rules until lift (R1 verbatim + R3 carries)

- R1 §4 wall statement stays in force verbatim (READ-ALLOW/READ-FORBID,
  no search on docs/02+docs/10, single pinned docs/10 window, tags on
  every finding, merger blind line-numbered, mailbox sole channel).
- T5-plan legs are wall-lift-window only: no oracle contact before lift
  except AFTER-GREEN-preferred probe-half (oracle-probes-independent).
  FROZEN (no oracle) vs EXTENDED (oracle) never conflated.
- M39-plan + reconcile are paper only: no merge execution, no code edits,
  no tree contact from derivation lanes. Parent sanctions + merger
  executes. Frozen-pack9 input rule binds the merger.
- v3-compiled is head-carry in-wall: no v3-adopted/v2-superseded cites
  until parent adopt lands + supplement grades the spec leg. Full-body
  v3 cites need DIRECT verify first.
- Enc-battery plan is paper only: no grind from derivation lanes; grind
  runner executes post-M39 on parent sanction; audit grades next-audit.
- R8-DONE is a lane record: no P0-closed/R8-GREEN-verdict cites until
  supplement grades. 11/11-vs-6/11 tension resolved by coordinator, not
  by lane assertion.
- No L0 contact expansion: Q15-r43 / SPECAMEND e5-h1 / R14-I06 legs are
  defined inputs, NOT e00 (R37-ERRATUM + R53/R55 carry).
- Long runs (TAIL-REGRIND, fullbattery, enc-battery, FUZZDEC sweeps,
  T5-EXTENDED) are parent-side or storm-safe lanes only; derivation
  clerks never launch.
- Violation/contact = STOP + report, never continue. Retire the lane on
  contact (E1/Xbuild precedent).

READS: 6/6 hit (XWALL-R2, M39-RECONCILE, DIVERGENCE-R8,
ENCODE-BATTERY-PLAN, SPECFINAL-v3 head 60 lines, MAILBOX tail
L4379-4410). 1 write (this file). No LZMESH/ contact. No commits.
