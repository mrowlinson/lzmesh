# XWALL-R2 — cross-wall DERIVATION merge prep (round 2)

Date: 2026-09-17. Basis (derivation lane ONLY): XWALL-R1 (R1 basis);
T5-REPLAY-R1 (T5 plan, fold); M39-PLAN (M39 plan, fold);
SPECFINAL-v3-INTAKE (v3 intake, fold); VERDICT-R31 (R31 context);
MAILBOX.md tail #93/#94/#95 (R55 formal 2+5+0, A59 SOUND, 10/21 HOLD,
~98%, open 29, G21-68/19, publish NO). No .c contact. No main-tree
reads. No commits.

## 0. R1 delta (what R2 folds)

- T5-plan? YES — T5-REPLAY-R1 STAGED (plan only, zero execs), triage-filed
  R55 record-never-row. T5-EXTENDED = fixed-vector battery redrive on
  post-regrind M38 freeze vs live oracle at wall-lift (core closes G2
  single-source caveat; G2 already GO, caveat-close only). Core + 6 riders
  (R-T5FULL / R-WRAP first-wrap-probes-planned-UNRUN / R-S52 / R-COMP /
  R-Q15R fallback-only-if-unrun / R-U18S), GREEN-bar-G1-G6, staging
  checklist §2 (compverify/queryprobe/testlane/packer-NOTHING/spec/
  triage/audit), sequencing regrind→R31→FROZEN→merge→v3→EXTENDED.
  T5-EXTENDED never gates R31/supplement. C7 lift-closer now PLANNED.
- M39-plan? YES — M39-PLAN STAGED (PLAN ONLY, nothing merged). Enc-merge
  NO-CLAIM STANDS (R31-§2 adopted). Pins SPLIT: R14-FULL 0a4122e0 vs R4
  bytes-as-read 29b69ff9 (VERDICT-PINNED R31-§4/R58-F3) — PRE-BAR-0
  reconcile owed BEFORE any merge. Bar B0-B6 (freeze-pin/unit/battery-
  fresh/R14-re-green/twobuild/decode-frozen/sanitizer-re-round), refusal
  T1-T5 (contamination/unit-red/sha-split/scope-creep/freeze-break).
  Sequencing: R8-GREEN → R31-supplement (P0-close) → M39 → v3-independent.
  M39 NEVER lands pre-GREEN (T5). Never cite enc-merged/M39-landed.
- v3-intake? YES — SPECFINAL-v3-INTAKE STAGED (intake-grade, DIRECT verify
  owed). v3-DRAFT = v2 + SPECAMEND-R1 2 slips (S3.10 lit_run + rest-255/
  u32), v2 FROZEN. Compile blockers B1-B7 parent-owed (slip-verify x2 +
  S3.13-reconfirm + decoder/testlane-audit + non-u33/u35-arm-audit +
  L106-fix + V2-V3-MAP-check). Adopt gates G-a..G-d. v3 = spec-final
  blocker, NEVER battery blocker. v3-STAGED (draft-record-never-row).
  R31/P10/R54 "#93 absent" now STALE (#93 filed L4267-4318, no fault).
- R31? YES — VERDICT-R31 FILED intake-grade PRE-GREEN: R53/A57/A58/R4-
  lane-state/#92 verdict-graded + R54-claim-table-tail + 5 gates (0 GO /
  4 HOLD: R8-tail + P0 + u34 + v3 / 1 NO-CLAIM: enc-merge) + 10/21 HOLD
  0 flips + R57/R58-F1..F6 DISPOSED + count-19. R4-CLEAN verdict-graded
  lane-state (sha-29b69ff9; never merged-tree sanitizer). G19 UP-in-red.
  POST-GREEN-SPLIT: close-grade + full docket + P10/T5/XWALL-grades ride
  supplement/next-verdict. R31-INTAKE-RECORDED R55 (never re-grade).
- Mailbox #93/#94/#95: #93 filed (R53-FORMAL 2+4+0 + A57-SOUND + R4-lane-
  side; #94 gap-language MOOT); #94 (R54-FORMAL 2+1+1 + A58-SOUND);
  #95 (R55-FORMAL 2+5+0: A58+P10 DIRECT-FIRST, R31-intake-recorded,
  T5-PLAN + XWALL-R1 staged, #93/#94 folded; A59 SOUND R54+A58+R31-
  basis, 6 INFO; G21-68/19; R58-F5(a) + P9-F3 CORRECTED, carries CLOSED).
  Open 29 HOLDS. R55 CLOSED; R56 owns next.

## 1. Cleanroom side owes at wall-lift (R1 + R2 delta)

R1 owes STAND (FINDINGS CR-001..062 + tags; spec-lineage table; battery
pins; probe artifacts; DERIVATION-CLEANROOM log; H-queue; wall-incident
record; L0 posture). R2 adds:
- XWALL-R1 staged + triage-filed R55 (record-never-row); XWALL-tracking
  rides R56 + supplement (C1-C8 map-to-existing; no-contact in force).
- T5-plan tracking: staging at wall-lift per T5 §2 checklist; FROZEN-
  hygiene pre-lift (ZERO oracle, may share freeze); EXTENDED at lift
  (baseline legs pinned v2 FIRST, S3.10-legs re-run post-compile v3,
  spec version per leg, mixed-version INVALID). R-WRAP = first wrap
  probes (planned-UNRUN; rider verdict only, never re-opens core).
- M39-plan tracking: sha-split reconcile is merge-entry evidence
  (PRE-BAR-0); cleanroom cites R4-CLEAN ONLY with sha-29b69ff9, never
  0a4122e0-as-R4-bytes. Merge bar B0-B6 + refusal T1-T5 recorded.
- v3-intake tracking: draft head-only carry (Slip-1 L329 / Slip-2
  L327/L328; L330/L331/L332 UNCHANGED; S3.13 STANDS-reconfirm-owed);
  clause lineage must pin spec version (v2 vs compiled-v3) at lift.
- H-queue ADVANCED: H38..H52 STAGED (merger applies); H53 owns next
  (R31-row now satisfiable; R52-row + A56-row + R8-when-GREEN +
  A54-remainder + intake). H54 follows (per #95-item-10). Cleanroom
  must NOT pre-merge; stage only.
- R4-residuals carried (next sanitizer touch): scratch-leg + byte-IDENT-
  goldens + L5/L9-fuzz + hash-reconcile + 739-accounting + time-extension.
- L106-t5b-typo fix parent/doc-lane (u34-bar uses corrected sha
  33deeada8eaac3f…); L106-as-printed never cited as sha256.

## 2. Main side owes at wall-lift (R1 + R2 delta)

- M38 COMMIT (freeze 549d27ab staged, uncommitted, parent-owed). STILL
  OWED. Nothing merges before the freeze is a commit.
- R8 TAIL-GREEN regrind (slices 42-76, same freeze): FULL 59752 DEC=0 +
  ENC==16794 + COMP==45.2% EXACT + RAW-89 + N4 + N5-ceremony + N8/F2 +
  fresh unit + twobuild. Sole P0 closer. 6/11-partial #87-stated carried
  (NOT re-verified, NOT graded A56/A57/A58/R31). Storm-runners cannot
  satisfy. STILL OWED.
- R31-SUPPLEMENT/full post-GREEN (R31-INTAKE FILED-PRE-GREEN; supplement
  OWNS, not filed): P0-close → G6/G5/dec98→99 + Q11-GRADE DIRECT +
  pack7/8-grade + Q15-grade + R14-FLOOR/FULL-grade + SPECAMEND-grade +
  v3-grade-spec-leg (acceptance-line owed) + T5-plan-grade + XWALL-grade
  + R4-sanitizer-leg-RECORDED + A57/A58-grade-RECORDED + P10-grade +
  IOS-R4-grade + PUBLISH-R7..R10-folds + R7-DIRECT + 77-pin + F3/F4 +
  R1/R2/R3/R4/PINSET-DIRECT → G19 REAL + INFO-2 + R39-F5 + R42..R55 +
  A48..A59 folds + F2-verify + F-dispositions + re-derive.
- SPECAMEND v3-compile + v3-adopt parent-side: B1-B7 (slip-verify,
  S3.13-reconfirm, decoder/testlane + non-u33/u35-arm audits, L106-fix,
  MAP-check) + adopt gates G-a..G-d. STILL OWED. v2 FROZEN until then.
- M39 enc-merge parent-sanctioned WHEN green+closed (plan staged, NO-CLAIM
  stands): PRE-BAR-0 sha reconcile FIRST, then §1 pins + §2 bar + §3
  triggers. Merge lands on GREEN verdict-closed decode baseline only.
- G21 DERIVATION promote: 68/19 STALER (R31 count 19 FILED) — §2/§3/§4
  rewrite + root DERIVATION absorbs H38..H52 + DERIVATION-CLEANROOM log
  + R31-intake + T5/XWALL-staged + R4 + v3-draft deltas. Merger-owned,
  line-addressed. Stale-marks AT MERGE (below).
- DIRECT folds still owed: A44, A47, H44, H46, A50, A51, A54 (second-hand
  only), PUBLISH-R5 (second-hand via #67). A55/A56/A57/A58-grade folds
  ride supplement (A57/A58 RECORDED at R31-intake). R31-supplement or
  NEXT-AUDIT grants.
- #53/#58 wrap-probe rerun (79B 3-block offsets) + oracle cross-legs.
  Credit today = ONLY M23 T6 7/7. R-WRAP rider carries first legs
  (planned-UNRUN). No PROVEN upgrade without it. STILL OWED.
- Battery pins main-side: DIVERGENCE two-build PASS (G5), fullbattery
  post-M38, R-130 breadth (G14), battery-14 enumerate (parse-fold leg;
  R47..R52 lapsed, carries). STILL OWED.
- Test-pin hygiene: n39-shape pins (M28-T4 gap), L106-t5b corrected sha
  at u34-bar, u18-cap caveat (exempt-or-re-cap), m22/m25/m27 pins green.
  STILL OWED.
- Publish batch: P10 FILED NO (10/21 zero-flips, 15 blockers, THREE,
  P9-F3-CLOSED, W1-W7); next publish owns P9-nit-check + R4-grade +
  verdict-grade. G20 license decision, G18 asserts, G19 full re-audit
  verdict-grade, PERFMUST-R4 post-M38, A2 quiet-rig + Linux LSan,
  cleanup (0 freed, HELD). STILL OWED.

## 3. Merge checklist + conflicts to resolve (R2 update)

Checklist (order matters):
1. M38 committed. Freeze sha on record. No merge on a staged tree.
   (STILL OWED.)
2. R8 GREEN filed + R31-supplement filed (INTAKE filed; close-grade owed).
   P0 formally closed, not lane-closed. T5-EXTENDED never gates this step.
3. Lineage join: build CR-xxx → spec-clause → port-hunk → test-pin table.
   Columns: clause, CR lineage (or UNLINED), spec version (v2 / v3-draft-
   head / compiled-v3), port hunk, pin file, status (PROVEN / MERGED-
   lane-only / UNLINED / CONFLICT). T5-plan legs + M39 pins join as rows.
4. Orphan-pin quarantine: any pin with no CR lineage → re-pin to a
   cleanroom MEASURED value or demote to load-bearing-caveat. Precedent:
   m19-m12 even-split pins (oracle-refuted, test-lane fixed).
5. Conflict adjudication (below). MEASURED beats INFERRED, always. Oracle
   byte-identity beats lane prediction (M28-refusal precedent).
6. H38..H52 + DERIVATION-CLEANROOM merged into root DERIVATION by the
   merger (line-addressed, blind-copy precedent). Stale-marks applied AT
   MERGE: packet-15 "A56/R52-absent"; #94-gap-language MOOT-per-#93-filed;
   R58-F5(a) + P9-F3 CORRECTED (carries closed); H50-trim body-one-liner
   still owed; R57-F4 brief-nit owed; R59-F4(c) 13/13-count-basis pin
   owed; R59-F5(a)(b)(c) verdict one-liners owed; G21 counters value-diff.
7. Wall-lift verification runs (sequenced): TAIL-REGRIND GREEN →
   R31-supplement (P0-close) → T5-FROZEN hygiene (ZERO oracle) → M39
   enc-merge (bar B0-B6, refusal T1-T5) → v3-compile/adopt (INDEPENDENT,
   never battery gate) → T5-EXTENDED at lift (v2-baseline FIRST, v3-legs
   post-compile, per-leg spec version) + riders (R-WRAP/R-S52/R-COMP/
   R-Q15R-fallback/R-U18S/R-T5FULL, separate verdicts) + S5.2 sweep +
   wrap rerun + cross-legs + M12-62879/80 re-probe + MTF V1/V2 + N35 +
   o53/B1 + O32 re-pin + u34-bar re-run GATE post-u34 (never watch-row).
8. Docs re-pin + verdict re-derive + publish re-grade (G2/G5/G6/G8/G16/
   G19/G21). Publish stays NO until B1+B5 CLOSED + H2/H3 resolved.

Conflicts to resolve (C1-C8 carry + C9 NEW):
- C1 #53/#58 forged-vector: unchanged (zero wrap probes; R-WRAP planned-
  UNRUN; credit ONLY M23 T6 7/7). At lift: run them or carry explicitly.
- C2 UNLINED spec clauses: unchanged + v3 dimension (clause must pin v2
  vs compiled-v3; S3.10 slips shift semantics — backfill or demote).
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
- C8 SPECAMEND v2-FROZEN vs v3-compile: v3-DRAFT filed head-only (=
  v2 + 2 slips); compile B1-B7 + adopt G-a..G-d parent-owed. Lift pins
  which spec version the battery certifies (v2 explicit unless compiled).
- C9 NEW M39 sha-split: lane enc cited under TWO shas (R14-FULL
  0a4122e0 vs R4-bytes 29b69ff9, size/lines match). PRE-BAR-0 reconcile
  (lane-move vs distinct-hash-basis) MUST close before any merge input
  is staged (T3 refuses into ambiguity). M39 record pins ONE sha; every
  merged-tree cite re-pins. Never cite R4-CLEAN without 29b69ff9.

## 4. No-contact rules until lift (R1 verbatim + R2 carries)

- R1 §4 wall statement stays in force verbatim (READ-ALLOW/READ-FORBID,
  no search on docs/02+docs/10, single pinned docs/10 window, tags on
  every finding, merger blind line-numbered, mailbox sole channel).
- T5-plan legs are wall-lift-window only: no oracle contact before lift
  except AFTER-GREEN-preferred probe-half (oracle-probes-independent).
  FROZEN (no oracle) vs EXTENDED (oracle) never conflated.
- M39-plan is paper only: no merge execution, no code edits, no tree
  contact from derivation lanes. Parent sanctions + merger executes.
- v3-draft is head-only in-wall: no v3-compile/v3-adopted/v2-superseded
  cites until parent compile lands + supplement grades the spec leg.
- No L0 contact expansion: Q15-r43 / SPECAMEND e5-h1 / R14-I06 legs are
  defined inputs, NOT e00 (R37-ERRATUM + R53/R55 carry).
- Long runs (TAIL-REGRIND, fullbattery, FUZZDEC sweeps, T5-EXTENDED) are
  parent-side or storm-safe lanes only; derivation clerks never launch.
- Violation/contact = STOP + report, never continue. Retire the lane on
  contact (E1/Xbuild precedent).

READS: 6/6 hit (XWALL-R1, T5-REPLAY-R1, M39-PLAN, SPECFINAL-v3-INTAKE,
VERDICT-R31, MAILBOX tail #93/#94/#95 L4267-4410). 1 write (this file).
No LZMESH/ contact. No commits.
