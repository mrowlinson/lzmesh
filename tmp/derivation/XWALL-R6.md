# XWALL-R6 — cross-wall DERIVATION merge prep (round 6)

Date: 2026-09-17. Basis (derivation lane ONLY): XWALL-R5 (R5 basis);
PUBLISH-R13 (P13 — fold); M39-VERIFY (VERIFY — fold); M39-TWOBUILD
(TWOBUILD — fold); T5-FROZEN-FLIPFOLLOW (FLIPFOLLOW — fold);
IOS-RESMOKE14 (IOS-R7 — fold); MAILBOX.md tail (#97 FILED,
file ends L4504, #98 absent — fold). No .c contact. No main-tree
reads. No commits.

## 0. R5 delta (what R6 folds)

- P13? YES — PUBLISH-R13 FILED publish-side (NO; 11 GO + wall/iOS
  GO, 10 NO-GO, ZERO gate flips vs P12; advances recorded HERE,
  graded THERE). Folds R57 + N1-close + XWALL-R4 + IOS-R6 + #96
  DIRECT-there — every one already folded R5 derivation-side
  (carried, not re-folded); CONVERGES every checkable cell
  (3+3+0/open-28/P0-0, 58/58 + line-map + residual, C10-
  RESOLVED + C12 + checklist, record-only HOLD, filed-but-
  stale); no fork. NEW for XWALL: P13-NO publish carry (P12
  SUPERSEDED as latest); TWO STANDS (v3-carry NARROWED N2-
  N5); D4-ADVANCED (N1→N2-N5); 15-blocker roll (3 ADVANCED:
  4/8/14); G21-69/20-COMBINED publish-side (STALE-per-#97-
  70/20, timing, no fault); "#97-absent/file-ends-L4410...
  L4456" notes STALE (filed since). Never cite P12-latest /
  P13-YES / gate-flip.
- VERIFY? YES — M39-VERIFY FILED merge-lane: VERIFIED-IN-WALL.
  Fresh re-runs: R1 BOTH pins on merged bytes EXACT (262577B/
  7413L, sha1-29b69ff9 + sha256-0a4122e0) + R2 dec 549d27ab
  EXACT (1928L/70901B, M38 intact) + R3 markers + R4 rebuild
  exit-0 0warn + R5 unit 934/0/20/6 bodies IDENTICAL to
  merger post + R6 exactly-1-line pre→verify flip (E-B2
  xfail CLOSED by pack9 arms, improvement, fail=0) + R7
  selftest OK (1232 cells). Per-bar: B0 CONFIRM (both-hash
  crypto-identity; T3 cannot fire) + B1 CONFIRM* (934/0/20/
  6; * = recorded improvement) + B2 PARTIAL (selftest re-
  greened; smoke-fresh NOT re-run, merger log filed-not-
  verified) + B3 NOT-VERIFIED (gap) + B4 NOT-VERIFIED-here
  (merger proxy filed; see TWOBUILD-fold) + B5 CONFIRM
  file-level (dec sha; full tail-pins gap; decode posture
  owned by supplement/next-verdict per #97) + B6 NOT-RUN
  (gap) + T1-T4 NO-FIRE + T5 FLAG-CONFIRMED (merge ran
  PRE-R8-GREEN per explicit parent sanction, LOG-recorded;
  sequencing graded next-audit; #97 does not retro-change
  exec-time flag). Zero REFUTEs. NEW for XWALL (BIG): M39
  EXECUTED, not future — R5 "WHEN green+closed / lands-on-
  GREEN-only" SUPERSEDED-by-EXECUTED-pre-GREEN-T5-FLAGGED
  (sanctioned deviation, grade rides next-audit); enc-
  battery grind NOW sanctionable-post-merge (still OWED,
  plan only); C9-record converged (both-pins reproduced);
  gaps (smoke-fresh/B3/B4-rig/B5-full/B6/sweep) ride next-
  audit. Never cite M39-green-only-future / T5-clear /
  B3/B5-full/B6-verified.
- TWOBUILD? YES — M39-TWOBUILD FILED: canonical rig.sh run-
  as-is on M39 tree, VERDICT a=PASS b=PASS. SRC freeze
  intact (enc 0a4122e0 + dec 549d27ab EXACT). Unit 934/0/
  20/6 IDENTICAL A==B (-O2 vs -O0, 34 bins each, 0 warnings
  both) — confirms M39-LOG manual proxy EXACT. Pins 194/194
  enc+dec+self, 0 fails (CLI bytes identical both legs).
  Hashes 141 lines record-only. One-vendor only (Apple
  clang 21.0.0). NEW for XWALL: M39-LOG "rig-not-run
  (manual proxy)" gap CLOSED-by-canonical-PASS; B4-rig leg
  green-where-allowed (converges VERIFY-B4-carry); second-
  vendor twin still OWED (§3-pin-4, G5 hard-blocker
  STANDS); G5 carries one-vendor-PASS (never G5-closed /
  two-vendor-done). Never cite twobuild-failed /
  second-vendor-done.
- FLIPFOLLOW? YES — T5-FROZEN-FLIPFOLLOW FILED replay-lane
  (port + oracle legs, 21 rows det 21/21 crash 0, lane
  oracle_probe black-box only, no binary inspection): A10
  PORT-WINS (literal RETRY-OWED closed: port REF + oracle
  REF both readings @DS999/1063; filed ACCEPT corrected-
  never-cited) + S4 PORT-WINS (port REF + oracle REF
  @DS1000/1064; filed ACCEPT corrected-never-cited) +
  controls (A10b oracle-REF per C17 RECORD-ONLY; S5a/A1/R1
  IDENT byte-exact port==oracle, shas match). Caveat:
  port_cli relinked post-enc-land (md5 drift; dec source
  1928L/70901B/549d27ab EXACT + all 7 port legs reproduce
  frozen rows — benign for these legs, strictly relinked
  bytes). Carried: text-comp 7 + sandwich 1 unrebuilt,
  period3 TRUE bytes absent, S3 ANALOG-only. NEW for XWALL:
  T5-FROZEN A10/S4 filed-ACCEPT rows CORRECTED (never cite
  as accept); FROZEN-hygiene legs advance replay-lane
  (grade rides next-verdict/next-audit); EXTENDED still at-
  lift; decode-0 stays closed. Never cite A10/S4-filed-
  accept / T5-GREEN / T5-run-complete.
- IOS-R7? YES — IOS-RESMOKE14 FILED (BIG IOS-R7, post-M39
  rebuild + RESMOKE — NOT record-only). M39 pins confirmed
  pre+post (enc 0a4122e0 / dec 549d27ab EXACT). Build 3
  slices exit-0 0 warnings (sizes up post-M39 enc 5735L→
  7413L; stamps identical incl sim-arm64 14.0 ld-floor).
  Verify PASS (libSystem-only ×3, 5/5 API, no-forbidden-
  symbols; +memcpy/−bzero deltas floor-unaffected). Smoke
  27/27 ROUNDTRIP-OK + 27/27 SIM-HOST-IDENT (set A 21 +
  set B 6 new-arm shapes; COMP tag observed on-device;
  arm census NOT this lane's claim). NEW for XWALL: IOS-
  R6 merge-notice trigger FIRED (M39 executed → R7 ran);
  iOS GO HOLDS + RESMOKED-post-M39 (R5 "R6-record-only
  latest" SUPERSEDED); verdict-grade DIRECT + pin-batch +
  CAVEAT-A/B still OWED (carried UNCHANGED); sim-only
  posture persists (device leg absent; sim-arm64-only
  exec); per40n69@e05-RAW vs sweep-arms = pattern-shape
  difference, no contradiction. Never cite IOS-verdict-
  graded / IOS-R7-record-only / arm-census-from-R7.
- #97? YES — FILED (file ends L4504, #98 absent). POST-
  supplement formal: G6-GO-11/21 PARTIAL-GO (supplement
  verdict-grade; R8-GREEN carried via campaign-pool, not
  re-verified there) + R57-FORMAL + A60-SOUND + #95-
  VERIFIED-R57 68/19 (all converge R5 folds — carried, not
  re-folded) + ownership-shift record (SUPPLEMENT-CLOSED
  owns close-grade; A60/P11-CLOSED; V3-ADOPT-RECORDED;
  XWALL-R3-STAGED; NEXT-VERDICT owns full-docket) + UP-
  pressure (G8/G19/G5-narrowed/iOS/spec-axis, verdict
  owns) + G21-70/20 (mailbox-70 + count-20; #96-69 stale-
  by-one, /19 stale-per-20) + next-round list 1-12.
  Stale-per-R5-folds (timing, no fault): item-5 "N1-MAP
  owed" STALE-per-N1-CLOSED (N2-N5 only); item-5 "v3-
  DRAFT-head-only" STALE-per-compiled-verified; item-12
  "C10-tension coordinator-confirms" STALE-per-C10-
  RESOLVED-record; item-12 "M39-sanction parent-post-
  supplement" SUPERSEDED-by-EXECUTED-T5-FLAGGED; item-9
  NEXT-AUDIT scope EXTEND (+P12/P13 +VERIFY +TWOBUILD +
  FLIPFOLLOW +IOS-R6/R7 +#97 +XWALL-R4/R5 +N1-close);
  item-2 grants EXTEND (+#97 +P13 +VERIFY +TWOBUILD +
  FLIPFOLLOW +IOS-R7). R5 "next declares 70/20"
  SATISFIED-as-declared; next mailbox declares 71/20.
  Never cite #97-absent / 69-or-earlier-current / N1-
  owed / C10-open.
- R5 "grade rides" check: R5 folded R57/N1/IOS-R6/#96 fully;
  nothing pending from R5. R6 adds six new grade-riders
  (P13 + VERIFY + TWOBUILD + FLIPFOLLOW + IOS-R7 + #97)
  to next-verdict/next-audit (below).

## 1. Cleanroom side owes at wall-lift (R1..R5 STAND + R6 delta)

R1 + R2 + R3 + R4 + R5 owes STAND (FINDINGS CR-001..062 + tags;
spec-lineage; battery pins; probe artifacts; DERIVATION-
CLEANROOM log; H-queue; wall-incident record; L0 posture;
XWALL-R1..R5 + T5-plan/M39-plan/v3-intake/reconcile/R8/enc-
plan/supplement/P12/P13-track/v3-adopt/N1/IOS/#96 tracking;
R5-residuals; L106 rule). R6 adds:
- XWALL-R5 staged + six-fold tracking rides next-verdict +
  next-audit (C1-C12 carry + C13 NEW below; no-contact in
  force).
- P13-fold tracking: P13-NO carry (zero flips, TWO, D4-
  advanced, 15-blocker roll); P12-latest SUPERSEDED.
- VERIFY-fold tracking: M39-EXECUTED-T5-FLAGGED record
  (plan-green-only SUPERSEDED); B0/B1/B5-CONFIRM +
  B2-PARTIAL + T1-T4-NO-FIRE carries; B3/B4-rig/B5-full/
  B6/smoke-fresh gaps ride next-audit; zero-REFUTE record.
- TWOBUILD-fold tracking: canonical-PASS record (934/0/20/6
  A==B, 194/194 pins); rig-not-run CLOSED; one-vendor-only
  + second-vendor-owed carries.
- FLIPFOLLOW-fold tracking: A10/S4 PORT-WINS corrected-rows
  record (never cite as accept); relink-caveat benign
  record; FROZEN-legs-advance carry.
- IOS-R7-fold tracking: RESMOKED-post-M39 carry (GO holds;
  merge-trigger FIRED); verdict-owed + pin-batch + CAVEAT
  + sim-only carries.
- #97-fold tracking: POST-supplement formal cite rule (70/20
  current; N1-owed/head-only/C10-tension/sanction-pending
  stale-qualified); next declares 71/20.
- H-queue: H38..H52 STAGED (unchanged); H53 owns next (scope
  EXTENDED +P13 +VERIFY +TWOBUILD +FLIPFOLLOW +IOS-R7 +
  #97 +XWALL-R5; packet unfiled; additive H38..H53); H54
  follows. Merger applies; cleanroom must NOT pre-merge.

## 2. Main side owes at wall-lift (R6 update)

- M38 COMMIT (freeze 549d27ab staged, uncommitted, parent-owed).
  STILL OWED. NOTE: M39 ran on the staged tree under explicit
  sanction (T5-flagged; next-audit grades sequencing) — the
  commit is still owed hygiene; NO FURTHER merge on a staged
  tree.
- R31-supplement FILED (P0-closed + R8-GREEN + 11/21) →
  NEXT-VERDICT owns full OWNS-docket EXTENDED (supplement §0
  + P10/T5/XWALL-body grades + v3-adopt-grade + M39-grade +
  enc-plan-grade + R59-remainder + R55/R56-F + R57-grade +
  N1-close-grade + IOS-R6-grade + #96-fold + P13-grade +
  VERIFY-grade (exec + T5-sequencing) + TWOBUILD-grade +
  FLIPFOLLOW-grade + IOS-R7-grade + #97-fold + re-derive;
  grants per supplement §6-item-2 + P11 + P12 + P13 + v3-
  adopt + N1-close + M39 + VERIFY + enc-plan + R57 + XWALL-
  R4/R5 + IOS-R6/R7 + #96 + #97; number coordinator-
  confirms). Sole remaining verdict gate; grades close +
  M39 execution + all R6 folds before any enc-battery
  baseline adoption.
- M39 EXECUTED pre-GREEN (parent-sanctioned, T5-FLAGGED, LOG-
  recorded) + VERIFIED-IN-WALL (B0/B1/B5 CONFIRM, B2
  PARTIAL, T1-T4 NO-FIRE, zero REFUTEs) + TWOBUILD-PASS
  (B4-rig green one-vendor). Grade + gaps (B3/B5-full/B6/
  smoke-fresh/sweep-rerun) ride next-audit. R5 plan-record
  (WHEN-green / GREEN-only) SUPERSEDED. No re-execution.
  Lane-move (c728224f) never an input (held: VERIFY R1/R2
  pins on merged bytes). Trivial-(c) ruling rides parent.
- Post-M39 ENCODE battery grind (enc-plan staged): NOW
  sanctionable (merge landed) — STILL OWED (plan only
  here). Fresh grind per §4 recipe, bar §3, MUST-KEEP zips.
  NEW baseline, never EXACT-compared to R8 except DEC/ADV-
  zero + E2a-zero + e00-EXACT legs.
- v3-adopt parent-side still OWED on N2-N5 (N1 CLOSED-spec-
  lane) + V2-V3-MAP.md file-bytes parent double-check
  (non-blocking, fully-determined residual) + supplement
  spec-leg acceptance-LINE-GIVEN (grade rides next
  verdict). v2 FROZEN until then. STILL OWED. v3 never
  battery blocker. (#97 item-5 N1-owed/head-only STALE.)
- §3 pins (4): N4-reconcile note + N5-acceptance ceremony +
  N8/F2-reconfirm note + second-vendor-twin. Follow-ups,
  never re-opening. STILL OWED. (#97 item-1 TOP carry
  converges.)
- G21 DERIVATION promote: 70/20 (mailbox #97-70 + supplement
  count 20 FILED) — §2/§3/§4 rewrite + root DERIVATION
  absorbs H38..H52 + DERIVATION-CLEANROOM log + R31-intake
  + T5/XWALL-staged + R4 + R5 + R6 + v3-compiled-verified
  + N1-close + M39-reconcile + VERIFY + TWOBUILD +
  FLIPFOLLOW + R8-GREEN + enc-plan + supplement + R57 +
  P13 + IOS-R6/R7 + #97 deltas. Merger-owned, line-
  addressed. Next mailbox declares 71/20. Stale-marks AT
  MERGE (below).
- DIRECT folds still owed: A44, A47, H44, H46, A50, A51, A54
  (second-hand only), PUBLISH-R5 (second-hand via #67).
  A60-body DIRECT owed if challenged. R14-FULL freeze
  record DIRECT owed if algorithm challenged (M39 §6
  caveat). V2-V3-MAP file-bytes parent check residual
  carries. P13-grade + VERIFY-grade + TWOBUILD-grade +
  FLIPFOLLOW-grade + IOS-R7-grade + #97-fold ride next-
  verdict/next-audit (grants, never rows).
- #53/#58 wrap-probe rerun (79B 3-block offsets) + oracle
  cross-legs. STILL OWED. FLIPFOLLOW adds zero wrap legs
  (T5-FROZEN A10/S4 only); VERIFY/TWOBUILD add zero oracle
  cross-legs. Credit today = ONLY M23 T6 7/7. R-WRAP rider
  carries first legs (planned-UNRUN). R8 pool + adv legs
  are NOT forged cross-legs. No PROVEN upgrade without it.
- Battery pins main-side: canonical two-build PASS one-vendor
  (G5 decode-leg partial; second-vendor twin OWED); post-
  M39 enc-battery NEW baseline OWED; R-130 breadth (G14);
  battery-14 enumerate (parse-fold leg; R47..R52 lapsed,
  carries). PARTIAL advance, STILL OWED.
- Test-pin hygiene: n39-shape pins (M28-T4 gap), L106-t5b
  corrected sha at u34-bar (adopt-N5), u18-cap caveat
  (exempt-or-re-cap), m22/m25/m27 pins green. STILL OWED.
  (Merged-tree unit 934/0/20/6 + 194-cell twobuild pins
  green per VERIFY/TWOBUILD — record.)
- Publish batch: P13 FILED NO carries (11/21, TWO, 15
  blockers rolled 3-advanced, D4-advanced, D7-closed-
  trivial, enc-plan-staged, W1-W7, G21-69/20-combined-
  stale-per-#97); next publish owns P9-nit-check + R5/R6-
  grade + P13/VERIFY/TWOBUILD/FLIPFOLLOW/IOS-R7/#97-folds
  + verdict-grade. G20 license decision, G18 asserts, G19
  full re-audit verdict-grade, PERFMUST-R4 post-M38, A2
  quiet-rig + Linux LSan, cleanup (0 freed, HELD;
  oraclecache zips MUST-KEEP flagged vs any cleanup).
  STILL OWED.

## 3. Merge checklist + conflicts to resolve (R6 update)

Checklist (order matters):
1. M38 committed. Freeze sha on record. (STILL OWED. M39 ran
   on the staged tree ONCE under explicit sanction, T5-
   flagged, next-audit grades — no further merge pre-
   commit.)
2. R31-supplement FILED (P0 closed, 11/21) → NEXT-VERDICT
   filed (full docket EXTENDED + six R6 grades + re-
   derive). P0 formally closed, not lane-closed. T5-
   EXTENDED + enc-battery never gate this step.
3. Lineage join: build CR-xxx → spec-clause → port-hunk →
   test-pin table. Columns: clause, CR lineage (or
   UNLINED), spec version (v2 / compiled-v3-verified),
   port hunk, pin file, status (PROVEN / MERGED-lane-only
   / UNLINED / CONFLICT). T5-plan + M39 + VERIFY +
   TWOBUILD + FLIPFOLLOW + IOS-R7 + P13 + #97 + reconcile
   + R8-GREEN + enc-plan + supplement + v3-adopt + N1-
   close legs join as rows.
4. Orphan-pin quarantine: any pin with no CR lineage → re-pin
   to a cleanroom MEASURED value or demote to load-bearing-
   caveat. Precedent: m19-m12 even-split pins (oracle-
   refuted, test-lane fixed). (934/0/20/6 merged-tree pins
   + 194-cell twobuild pins + IOS-R7 smoke pins join with
   lineage or caveat.)
5. Conflict adjudication (below). MEASURED beats INFERRED,
   always. Oracle byte-identity beats lane prediction
   (M28-refusal precedent).
6. H38..H52 + DERIVATION-CLEANROOM merged into root
   DERIVATION by the merger (line-addressed, blind-copy
   precedent). Stale-marks applied AT MERGE: all R5 marks
   (packet-15 "A56/R52-absent"; #94-gap MOOT; R58-F5(a) +
   P9-F3 CORRECTED; R59-F5(a)(b)(c) CLOSED-supplement;
   R60-F1..F6 DISPOSED-supplement; R2-C9 SPLIT-note STALE;
   R2/R3 R8-tail CLOSED-supplement; R3-C10 RESOLVED; R2
   v3-draft SUPERSEDED; #95-carried STALE-per-supplement;
   R57-#96-ABSENT STALE; #96-carried STALE-per-supplement;
   R4-never-cite-#96 SUPERSEDED; THREE STALE; H50-trim +
   R57-F4 + R60-F5-pin owed; G21 value-diff) PLUS R6: P12-
   latest SUPERSEDED-by-P13; P13-#97-absent/ends-L4456
   STALE (#97 filed, ends L4504); P13-G21-69/20 STALE-per-
   #97-70/20; M39-plan-green-only SUPERSEDED-by-EXECUTED-
   pre-GREEN-T5-FLAGGED (sanctioned deviation; next-audit
   grades); M39-LOG-rig-not-run CLOSED-by-TWOBUILD-PASS;
   T5-A10/S4-filed-ACCEPT CORRECTED (never cite as accept);
   IOS-R6-record-only-latest SUPERSEDED (R7-resmoked-post-
   M39); #96-69/19-latest SUPERSEDED (70/20 latest); #97-
   N1-owed/v3-head-only/C10-tension/M39-sanction-pending
   STALE (timing, no fault); R5-never-cite-#97 SUPERSEDED
   (filed); checklist-1-no-merge-on-staged OVERRIDDEN-
   once-by-sanction (T5-flagged; no further pre-commit);
   G21 counters value-diff (70/20 latest; next 71/20).
7. Wall-lift verification runs (sequenced): R8-GREEN DONE-
   supplement → §3-pins + NEXT-VERDICT + NEXT-AUDIT
   parallel → T5-FROZEN hygiene (flipfollow A10/S4 legs
   DONE-replay-lane, lane-harness-black-box-only, no
   binary inspection; grade rides) → M39 EXECUTED + T5-
   FLAGGED + VERIFY-in-wall + TWOBUILD-PASS (grade + gaps
   ride next-audit; no re-execution) → post-M39 ENCODE
   battery (NOW sanctionable; bar G1-G5, contamination
   triggers) → u34-bar gate → v3-adopt (N2-N5;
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

Conflicts to resolve (C1-C8 carry, C9 CLOSED-record, C10
RESOLVED-record, C11 carries, C12 NARROWED, C13 NEW-record;
no other new contradiction — #97-stale handled as stale-marks
per #95/#96 precedent):
- C1 #53/#58 forged-vector: unchanged (FLIPFOLLOW adds zero
  wrap legs; VERIFY/TWOBUILD add zero oracle cross-legs;
  credit ONLY M23 T6 7/7; R-WRAP planned-UNRUN; R8 pool +
  adv legs NOT forged cross-legs). At lift: run them or
  carry explicitly.
- C2 UNLINED spec clauses: unchanged + compiled-v3-verified
  dimension (clause must pin v2 vs verified-v3; S3.10 slips
  shift semantics — backfill or demote).
- C3 Split-schedule style deltas: unchanged (both-valid
  posture needs cleanroom confirm both-directions; else
  count-neutral ENC_DIFF open).
- C4 L0-COMP ticket: unchanged (e00 LANE-OUT; v2 addendum must
  land first; R31/supplement/P12/P13/T5/XWALL/R57 all carry
  e00-LANE-OUT; SPECAMEND e5/h1 = Q15-p/q defined inputs,
  NOT e00; enc-plan e00-4515-EXACT is a tripwire, not an
  e00 leg).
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
  B3 PASS) + N1-CLOSED + ADOPT-N2-N5 parent/next-verdict-
  owed. Lift pins which spec version the battery certifies
  (v2 explicit unless adopted).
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
- C12 NARROWED v3-adopt-N2-N5 + never-cite-adopted: N1
  CLOSED-spec-lane (MAP-CHECK; parent file-bytes double-
  check residual non-blocking; #97-N1-owed STALE).
  Remaining adopt legs parent/spec-lane owned (N2/N3 walled
  audits, N4 next-verdict/audit, N5 doc-lane). No v3-
  adopted/v2-superseded/SPECAMEND-closed/spec-final-closed
  cites anywhere until N2-N5 close + next verdict grades
  the spec leg. Full ADOPT premature; REFUSE unwarranted
  (zero text defects).
- C13 NEW-RECORD M39 pre-GREEN execution vs plan green-only
  rule: sequencing deviation RECORDED (LOG + VERIFY T5-
  FLAG-CONFIRMED, explicit parent sanction); adjudication
  OWED next-audit (grade the sanction + flag + gaps); zero
  REFUTEs in verified legs; no re-execution; enc-grind
  sanctionable but unrun. Record + grade-owed, never a
  byte-level contradiction.

## 4. No-contact rules until lift (R1 verbatim + R6 carries)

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
  superseded cites until N2-N5 close + next verdict grades
  the spec leg (C12 narrowed; N1 closed spec-lane, parent
  byte-check residual).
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
- P13 is latest-publish carry: cite NO + zero-flips + TWO +
  D4-advanced ONLY. Never cite P13-YES / gate-flip / P12-
  latest.
- #97 is POST-supplement formal carry: cite formal cells
  current EXCEPT N1-owed / v3-head-only / C10-tension /
  M39-sanction-pending (stale-qualified, timing, no fault).
  Never cite #96 69/19 bare as latest / 69-or-earlier as
  current / #97-absent.
- No L0 contact expansion: Q15-r43 / SPECAMEND e5-h1 / R14-I06
  legs are defined inputs, NOT e00 (R37-ERRATUM + R53/R55/
  R57/supplement carry).
- Long runs (fullbattery, enc-battery, FUZZDEC sweeps, T5-
  EXTENDED) are parent-side or storm-safe lanes only;
  derivation clerks never launch. (TAIL-REGRIND RETIRED as
  a run — R8-GREEN fired.)
- Violation/contact = STOP + report, never continue. Retire
  the lane on contact (E1/Xbuild precedent).

READS: 7/7 hit (XWALL-R5, PUBLISH-R13, M39-VERIFY, M39-
TWOBUILD, T5-FROZEN-FLIPFOLLOW, IOS-RESMOKE14, MAILBOX tail
L4474-4504 #97-zone). 1 write (this file). No LZMESH/
contact. No commits.
