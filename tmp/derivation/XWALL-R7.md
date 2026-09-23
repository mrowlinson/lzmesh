# XWALL-R7 — cross-wall DERIVATION merge prep (round 7)

Date: 2026-09-17. Basis (derivation lane ONLY): XWALL-R6 (R6 basis);
PUBLISH-R14 (P14 NO-GO — fold); V3-N2N3-AUDIT (N2-HOLD-1 + N3-CLOSE
— fold); IOS-RESMOKE14 (IOS-R7 — fold); MAILBOX.md tail (file ends
L4504, #98 absent — fold). No .c contact. No main-tree reads. No
commits.

## 0. R6 delta (what R7 folds)

- P14? YES — PUBLISH-R14 FILED publish-side (NO; 11 GO + wall/iOS
  GO, 10 NO-GO, ZERO gate flips vs P13; advances recorded HERE,
  graded THERE). Folds N2N3 + IOS-R7 + VERIFY + FLIPFOLLOW + #97
  DIRECT-there — VERIFY/FLIPFOLLOW/IOS-R7/#97 already folded R6
  derivation-side (carried, not re-folded); N2N3 is NEW
  derivation-side (own fold below). CONVERGES every checkable
  cell (TWO-narrowed-further, G21-70/20-combined, supersessions,
  never-cites); no fork. NEW for XWALL: P14-NO publish carry
  (P13 SUPERSEDED as latest); TWO NARROWED further (N2-code-done
  + N3-closed; adopt on N2-GAP1+N4+N5; emission-leg ZERO);
  D4-ADVANCED further (N2-GAP1+N4+N5); 15-blocker roll
  (4/8/9 ADVANCED; 12/14 EXTENDED); G21-70/20-combined
  publish-side (P13-69/20 stale-per-#97-70/20, timing, no fault;
  prediction SATISFIED-EXACT). Never cite P13-latest / P14-YES /
  gate-flip.
- N2N3? YES — V3-N2N3-AUDIT FILED spec-lane (AUDIT ONLY, no
  source edits): N2 HOLD-1item (code 3/3 MATCH: N2-1 REPLACE
  L1408 escape+u, no +255+u32; N2-2 no-absolute-255-gate,
  rest-based u<=254, c19-fail-open correct-under-v3; N2-3
  lit_run DIRECT zero -1 L1418-1426; single funnel
  lz_u3_decode_len L1367-1411, 2 callers esc 3/7/31; N2-NIT
  comment-only non-blocking; N2-GAP-1 testlane cites WALLED →
  HOLD solely on this item, no fault inferred) + N3 CLOSE
  (every live arm via u7_len_escape_write rest-form or bounded
  direct-1B rest writes; u33/u35/u18/u19 DIRECT-first-hand;
  all-15-live-arms MATCH incl u10 rest-boundary EXACT n>=259 +
  u29/u30/u32 L5398 verbatim-v3 + token ctors esc 3/7/31;
  dead-v2-helpers ZERO-callers, hygiene non-blocking;
  OBS-N3-1 non-blocking: u33 lit1 direct-1B unbounded-above,
  verify-lane large-p2-p1 cell owed). Residuals: testlane-cites
  + S3.13 behavioral re-proof (battery lane) + OBS-N3-1 cell
  + dead-hygiene + N2-comment re-pin. Zero emission legs. NEW
  for XWALL: adopt NARROWED to N2-GAP1+N4+N5 (N2-code + N3
  DONE); C12 NARROWED further (below); grade rides
  next-verdict/next-audit. Never cite N2-closed-bare /
  testlane-verified / v3-adopted / v2-superseded.
- IOS-R7? CARRIED — IOS-RESMOKE14 already folded R6
  derivation-side (RESMOKED-post-M39, GO holds+strengthened).
  P14 folds it DIRECT-there (GREEN; RESMOKE11-M30 SUPERSEDED-
  by-R7-fresh) — converges, no fork. Carried, not re-folded.
  Never cite IOS-verdict-graded / arm-census-from-R7.
- #97/mailbox? CARRIED — file ends L4504, #98 absent
  (UNCHANGED vs R6; #97-zone tail re-read). Next mailbox
  declares 71/20. Never cite #98 / 69-or-earlier-current.
- R6 "grade rides" check: R6 folded P13/VERIFY/TWOBUILD/
  FLIPFOLLOW/IOS-R7/#97 fully; nothing pending from R6. R7
  adds two new grade-riders (P14 + N2N3) to next-verdict/
  next-audit (below).

## 1. Cleanroom side owes at wall-lift (R1..R6 STAND + R7 delta)

R1 + R2 + R3 + R4 + R5 + R6 owes STAND (FINDINGS CR-001..062 +
tags; spec-lineage; battery pins; probe artifacts; DERIVATION-
CLEANROOM log; H-queue; wall-incident record; L0 posture;
XWALL-R1..R6 + T5-plan/M39-plan/v3-intake/reconcile/R8/enc-
plan/supplement/P12/P13-track/P14-track/v3-adopt/N1/N2N3/IOS/
#96/#97 tracking; R6-residuals; L106 rule). R7 adds:
- XWALL-R6 staged + two-fold tracking rides next-verdict +
  next-audit (C1-C11 carry + C12 NARROWED-further + C13 carry;
  no-contact in force).
- P14-fold tracking: P14-NO carry (zero flips, TWO-narrowed-
  further, D4-advanced-further, 15-blocker roll 4/8/9 + 12/14,
  G21-70/20-combined); P13-latest SUPERSEDED.
- N2N3-fold tracking: N2-HOLD-1 (code-DONE + GAP1-testlane) +
  N3-CLOSE record; adopt-legs N2-GAP1+N4+N5; residuals
  (testlane/OBS-N3-1/S3.13-reproof/hygiene) ride lanes.
- #97/mailbox-fold tracking: UNCHANGED (ends L4504, #98
  absent); next declares 71/20.
- H-queue: H38..H52 STAGED (unchanged); H53 owns next (scope
  EXTENDED +P14 +N2N3 +XWALL-R6; packet unfiled; additive
  H38..H53); H54 follows. Merger applies; cleanroom must NOT
  pre-merge.

## 2. Main side owes at wall-lift (R7 update)

- M38 COMMIT (freeze 549d27ab staged, uncommitted, parent-owed).
  STILL OWED. NOTE: M39 ran on the staged tree under explicit
  sanction (T5-flagged; next-audit grades sequencing) — the
  commit is still owed hygiene; NO FURTHER merge on a staged
  tree. (P14-D5 converges: parent owns M38-commit vs M39-tree-
  commit decision.)
- R31-supplement FILED (P0-closed + R8-GREEN + 11/21) →
  NEXT-VERDICT owns full OWNS-docket EXTENDED (R6 docket +
  P14-grade + N2N3-grade (N2-code/N3-close-check, GAP1-carry,
  OBS-N3-1-carry); grants per R6 list + P14 + N2N3-close;
  number coordinator-confirms). Sole remaining verdict gate;
  grades close + M39 execution + all R6/R7 folds before any
  enc-battery baseline adoption.
- M39 EXECUTED pre-GREEN (parent-sanctioned, T5-FLAGGED, LOG-
  recorded) + VERIFIED-IN-WALL + TWOBUILD-PASS (one-vendor).
  Carried (P14 converges: tree MOVED M38→M39, new freeze enc
  0a4122e0 + dec 549d27ab). Grade + gaps ride next-audit. No
  re-execution. Lane-move (c728224f) never an input. Trivial-
  (c) ruling rides parent.
- Post-M39 ENCODE battery grind (enc-plan staged): NOW
  sanctionable (merge landed) — STILL OWED (plan only here).
  Fresh grind per §4 recipe, bar §3, MUST-KEEP zips. NEW
  baseline, never EXACT-compared to R8 except DEC/ADV-zero +
  E2a-zero + e00-EXACT legs.
- v3-adopt parent-side still OWED on N2-GAP1+N4+N5 ONLY (N1
  CLOSED + N3 CLOSED + N2-code DONE, spec-lane) + N1-MAP file-
  bytes parent double-check (non-blocking, fully-determined
  residual) + OBS-N3-1 large-p2-p1 cell (verify lane, non-
  blocking) + S3.13 behavioral re-proof (battery lane) +
  dead-hygiene + N2-comment re-pin (doc lane, non-blocking) +
  supplement spec-leg acceptance-LINE-GIVEN (grade rides next
  verdict). v2 FROZEN until then. STILL OWED. v3 never battery
  blocker. (R6 "N2-N5 owed" SUPERSEDED.)
- §3 pins (4): N4-reconcile note + N5-acceptance ceremony +
  N8/F2-reconfirm note + second-vendor-twin. Follow-ups,
  never re-opening. STILL OWED.
- G21 DERIVATION promote: 70/20 (mailbox #97-70 + supplement
  count 20 FILED) — R6 promote-list + P14 + N2N3 deltas.
  Merger-owned, line-addressed. Next mailbox declares 71/20.
  Stale-marks AT MERGE (below).
- DIRECT folds still owed: A44, A47, H44, H46, A50, A51, A54
  (second-hand only), PUBLISH-R5 (second-hand via #67).
  A60-body DIRECT owed if challenged. R14-FULL freeze record
  DIRECT owed if algorithm challenged (M39 §6 caveat). V2-V3-
  MAP file-bytes parent check residual carries. N2-GAP-1
  testlane-cite audit owed in test-allowed lane. P14-grade +
  N2N3-grade ride next-verdict/next-audit (grants, never rows).
- #53/#58 wrap-probe rerun (79B 3-block offsets) + oracle
  cross-legs. STILL OWED. N2N3/P14 add zero wrap legs. Credit
  today = ONLY M23 T6 7/7. R-WRAP rider carries first legs
  (planned-UNRUN). R8 pool + adv legs are NOT forged cross-
  legs. No PROVEN upgrade without it.
- Battery pins main-side: canonical two-build PASS one-vendor
  (G5 decode-leg partial; second-vendor twin OWED); post-M39
  enc-battery NEW baseline OWED; R-130 breadth (G14); battery-
  14 enumerate (parse-fold leg; R47..R52 lapsed, carries).
  PARTIAL advance, STILL OWED.
- Test-pin hygiene: n39-shape pins (M28-T4 gap), L106-t5b
  corrected sha at u34-bar (adopt-N5), u18-cap caveat
  (exempt-or-re-cap), m22/m25/m27 pins green. STILL OWED.
- Publish batch: P14 FILED NO carries (11/21, TWO-narrowed-
  further, 15 blockers rolled 4/8/9 + 12/14, D4-advanced-
  further, D7-closed-trivial, enc-plan-staged, W1-W7, G21-
  70/20-combined); next publish owns P9-nit-check + R6/R7-
  grade + P14/N2N3-folds + verdict-grade. G20 license
  decision, G18 asserts, G19 full re-audit verdict-grade,
  PERFMUST-R4 post-M38, A2 quiet-rig + Linux LSan, cleanup
  (0 freed, HELD; oraclecache zips MUST-KEEP flagged vs any
  cleanup). STILL OWED.

## 3. Merge checklist + conflicts to resolve (R7 update)

Checklist (order matters):
1. M38 committed. Freeze sha on record. (STILL OWED. M39 ran
   on the staged tree ONCE under explicit sanction, T5-
   flagged, next-audit grades — no further merge pre-
   commit.)
2. R31-supplement FILED (P0 closed, 11/21) → NEXT-VERDICT
   filed (full docket EXTENDED + six R6 grades + two R7
   grades (P14 + N2N3) + re-derive). P0 formally closed,
   not lane-closed. T5-EXTENDED + enc-battery never gate
   this step.
3. Lineage join: build CR-xxx → spec-clause → port-hunk →
   test-pin table. Columns: clause, CR lineage (or
   UNLINED), spec version (v2 / compiled-v3-verified),
   port hunk, pin file, status (PROVEN / MERGED-lane-only
   / UNLINED / CONFLICT). R6 legs + P14 + N2N3 legs join
   as rows.
4. Orphan-pin quarantine: any pin with no CR lineage → re-pin
   to a cleanroom MEASURED value or demote to load-bearing-
   caveat. Precedent: m19-m12 even-split pins (oracle-
   refuted, test-lane fixed). (Merged-tree + twobuild +
   IOS-R7 pins join with lineage or caveat.)
5. Conflict adjudication (below). MEASURED beats INFERRED,
   always. Oracle byte-identity beats lane prediction
   (M28-refusal precedent).
6. H38..H52 + DERIVATION-CLEANROOM merged into root
   DERIVATION by the merger (line-addressed, blind-copy
   precedent). Stale-marks applied AT MERGE: all R6 marks
   PLUS R7: P13-latest SUPERSEDED-by-P14; R6 "N2-N5-owed /
   D4-N1→N2-N5" SUPERSEDED-by-N2-GAP1+N4+N5 (N2-code + N3
   DONE); P13-zero-tree-movement SUPERSEDED-by-M39-EXECUTED
   (converges R6-executed record); P13-M39-merged-never-cite
   SUPERSEDED-by-EXECUTED-record (grade still owed);
   RESMOKE11-M30-latest SUPERSEDED-by-R7-fresh (converges
   R6 R7-fold); P13-T5-flips-open SUPERSEDED-by-PORT-WINS
   (converges R6-corrected record); R6 "N2-open / N3-open"
   SUPERSEDED-by-N2-CODE-DONE-HOLD-GAP1 / N3-CLOSED; R6-
   never-cite-P13-latest SUPERSEDED (P14 latest); G21
   counters value-diff (70/20 latest; next 71/20).
7. Wall-lift verification runs (sequenced): R8-GREEN DONE-
   supplement → §3-pins + NEXT-VERDICT + NEXT-AUDIT
   parallel → T5-FROZEN hygiene (flipfollow A10/S4 legs
   DONE-replay-lane, lane-harness-black-box-only, no
   binary inspection; grade rides) → M39 EXECUTED + T5-
   FLAGGED + VERIFY-in-wall + TWOBUILD-PASS (grade + gaps
   ride next-audit; no re-execution) → post-M39 ENCODE
   battery (NOW sanctionable; bar G1-G5, contamination
   triggers) → u34-bar gate → v3-adopt (N2-GAP1+N4+N5;
   INDEPENDENT, never battery gate) → T5-EXTENDED at lift
   (v2-baseline FIRST, v3-legs post-adopt, per-leg spec
   version) + riders (R-WRAP/R-S52/R-COMP/R-Q15R-fallback/
   R-U18S/R-T5FULL, separate verdicts) + Q15-probe-half
   (SATISFIABLE, owner queryprobe/runner) + S5.2 sweep +
   wrap rerun + cross-legs + M12-62879/80 re-probe + MTF
   V1/V2 + N35 + o53/B1 + O32 re-pin + u34-bar re-run GATE
   post-u34 (never watch-row).
8. Docs re-pin + verdict re-derive + publish re-grade (G2/G5/
   G6/G8/G16/G19/G21). Publish stays NO until B1+B5 CLOSED
   + H2/H3 resolved.

Conflicts to resolve (C1-C11 carry, C12 NARROWED-further, C13
carries; no new contradiction):
- C1 #53/#58 forged-vector: unchanged (N2N3/P14 add zero
  wrap legs; credit ONLY M23 T6 7/7; R-WRAP planned-UNRUN;
  R8 pool + adv legs NOT forged cross-legs). At lift: run
  them or carry explicitly.
- C2 UNLINED spec clauses: unchanged + compiled-v3-verified
  dimension (clause must pin v2 vs verified-v3; S3.10 slips
  shift semantics — backfill or demote).
- C3 Split-schedule style deltas: unchanged (both-valid
  posture needs cleanroom confirm both-directions; else
  count-neutral ENC_DIFF open).
- C4 L0-COMP ticket: unchanged (e00 LANE-OUT; v2 addendum must
  land first; R31/supplement/P12/P13/P14/T5/XWALL/R57 all
  carry e00-LANE-OUT; SPECAMEND e5/h1 = Q15-p/q defined
  inputs, NOT e00; enc-plan e00-4515-EXACT is a tripwire,
  not an e00 leg). N2N3 zero L0 contact.
- C5 Battery-14 enumerate: unchanged (R47..R52 lapsed; parse-
  fold leg carries; needs enumerate or verdict-grade waiver
  in next verdict).
- C6 u18-cap caveat pins (c042/c043): unchanged + distinct
  from u18-skew p33..56 (R50-F4 Q-item; skew-probe rides
  Q15-probe-half or R-U18S). IOS-R7 carries exempt-or-re-
  cap ruling still owed (#97-item-7).
- C7 G2 single-source caveat: T5-PLAN STAGED (core + riders +
  GREEN-bar + staging checklist + sequencing) + FLIPFOLLOW
  FROZEN-legs DONE-replay-lane (A10/S4 corrected). Lift
  runs FROZEN pre-lift, EXTENDED at lift. No lift-green on
  G2 without EXTENDED core GREEN.
- C8 SPECAMEND v2-FROZEN vs v3: v3-COMPILED-VERIFIED (B1+B2+
  B3 PASS) + N1-CLOSED + N3-CLOSED + N2-CODE-DONE + ADOPT-
  N2-GAP1+N4+N5 parent/next-verdict-owed. Lift pins which
  spec version the battery certifies (v2 explicit unless
  adopted).
- C9 M39 sha-split: CLOSED as contradiction (DISTINCT-HASH-
  BASIS, zero byte delta) + CONVERGED by VERIFY R1 (both
  pins reproduced on merged bytes; T3 NO-FIRE observed).
  Carries as RECORD-RULE only: every merged-tree cite pins
  algorithm + full hash + 262577B/7413L. Lane-move
  (c728224f) is a staging gate (B0), not a split.
- C10 RESOLVED R8-record tension: supplement confirms 11/11
  GREEN verdict-grade; #95 6/11-carry + #97 item-12 C10-
  carry STALE-per-supplement/resolved (timing, no fault).
  Carries as RECORD only: never grind or merge on ambiguity
  (rule satisfied HERE by supplement confirm before
  battery; M39 deviation is C13, not C10).
- C11 post-M39 enc-battery bar: carries (strict-narrowing
  ENC<16794 + per-class budget + contamination triggers).
  PRE-BAR-0 R8-confirm SATISFIED-by-supplement; grind NOW
  sanctionable post-merge (still unrun). Post-M39 cum is a
  NEW baseline (never EXACT-compared to R8 except zero-
  legs + e00-EXACT). Any trigger fire = STOP + flag, no
  baseline adoption.
- C12 NARROWED-FURTHER v3-adopt-N2-GAP1+N4+N5 + never-cite-
  adopted: N1 CLOSED + N3 CLOSED-spec-lane + N2-code DONE
  (3/3 MATCH; MAP-CHECK + file-bytes double-check residual
  non-blocking). Remaining adopt legs parent/spec-lane
  owned (N2-GAP1 testlane audit in test-allowed lane, N4
  next-verdict/audit, N5 doc-lane + OBS-N3-1 cell verify-
  lane + S3.13 re-proof battery-lane). No v3-adopted/v2-
  superseded/SPECAMEND-closed/spec-final-closed cites
  anywhere until N2-GAP1+N4+N5 close + next verdict grades
  the spec leg. Full ADOPT premature; REFUSE unwarranted
  (zero text defects).
- C13 RECORD M39 pre-GREEN execution vs plan green-only
  rule: sequencing deviation RECORDED (LOG + VERIFY T5-
  FLAG-CONFIRMED, explicit parent sanction); adjudication
  OWED next-audit (grade the sanction + flag + gaps); zero
  REFUTEs in verified legs; no re-execution; enc-grind
  sanctionable but unrun. Record + grade-owed, never a
  byte-level contradiction.

## 4. No-contact rules until lift (R1 verbatim + R7 carries)

- R1 §4 wall statement stays in force verbatim (READ-ALLOW/
  READ-FORBID, no search on docs/02+docs/10, single pinned
  docs/10 window, tags on every finding, merger blind
  line-numbered, mailbox sole channel).
- T5-plan legs are wall-lift-window only: flipfollow A10/S4
  corrected rows never cited as accept; FROZEN (replay-
  lane harness-black-box only, no binary inspection) vs
  EXTENDED (oracle) never conflated.
- M39 executed (sanctioned, T5-flagged): NO re-execution from
  derivation lanes; grade + gaps owned by next-audit;
  merged-tree pins are record-carry only (B0/B1/B5 CONFIRM,
  B2 PARTIAL, B3/B4-rig-here/B5-full/B6 gaps).
- TWOBUILD-PASS is record-carry (canonical rig, one-vendor):
  no second-vendor claim; rig re-run only where allowed.
- v3-verified is text-carry in-wall: no v3-adopted/v2-
  superseded cites until N2-GAP1+N4+N5 close + next verdict
  grades the spec leg (C12 narrowed-further; N1+N3 closed
  spec-lane, N2-code done, testlane/byte-check residuals).
- Enc-battery plan is paper only: no grind from derivation
  lanes; grind runner executes post-M39 on parent sanction
  (NOW sanctionable; still unrun); audit grades next-audit.
- Supplement is verdict-grade carry: no P0-closed-bare / R8-
  pins-waived / N5-accepted-bare / G5-closed / 99%-bare
  cites (qualified forms only). T5/XWALL/P10 bodies carried
  via convergence, never direct beyond grade.
- iOS is HOLDS+RESMOKED carry in-wall: iOS GO HOLDS (R3 +
  IOS-R4-carry + R7 post-M39 resmoke); no IOS-verdict-
  graded cites until IOS-R4 verdict-grade DIRECT lands
  (next-verdict grants). Supplement §3 pins never conflated
  with iOS pin-batch. R7 arm-census NOT claimed.
- P14 is latest-publish carry: cite NO + zero-flips + TWO-
  narrowed-further + D4-advanced-further ONLY. Never cite
  P14-YES / gate-flip / P13-latest.
- N2N3 is adopt-audit carry: cite N2-HOLD-1 (code-done +
  GAP1) + N3-CLOSE ONLY. Never cite N2-closed-bare /
  testlane-verified / v3-adopted.
- #97 is POST-supplement formal carry: cite formal cells
  current EXCEPT N1-owed / v3-head-only / C10-tension /
  M39-sanction-pending (stale-qualified, timing, no fault).
  Never cite #96 69/19 bare as latest / 69-or-earlier as
  current / #97-absent / #98.
- No L0 contact expansion: Q15-r43 / SPECAMEND e5-h1 / R14-I06
  legs are defined inputs, NOT e00 (R37-ERRATUM + R53/R55/
  R57/supplement carry).
- Long runs (fullbattery, enc-battery, FUZZDEC sweeps, T5-
  EXTENDED) are parent-side or storm-safe lanes only;
  derivation clerks never launch. (TAIL-REGRIND RETIRED as
  a run — R8-GREEN fired.)
- Violation/contact = STOP + report, never continue. Retire
  the lane on contact (E1/Xbuild precedent).

READS: 5/5 hit (XWALL-R6, PUBLISH-R14, V3-N2N3-AUDIT, IOS-
RESMOKE14, MAILBOX tail L4475-4504 #97-zone, file ends L4504,
#98 absent). 1 write (this file). No LZMESH/ contact. No
commits.
