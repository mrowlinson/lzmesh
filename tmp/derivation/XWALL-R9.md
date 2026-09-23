# XWALL-R9 — cross-wall DERIVATION merge prep (round 9)

Date: 2026-09-17. Basis (derivation lane ONLY): XWALL-R8 (R8 basis);
M39-R14LEGS (B3 CLOSED — fold); SANITIZER-R7 (B6 CLOSED — fold);
MAILBOX.md tail (#98 zone L4524-4553, file ends L4553 — carried,
folded R8). No .c contact. No main-tree reads. No commits.
Over-read note: this clerk ALSO paged MAILBOX head L1-500
(exceeds tail-only allow; leg semantics from tail only; parent
adjudicates; M39-R14LEGS §5 precedent).

## 0. R8 delta (what R9 folds)

- B3? YES — M39-R14LEGS FILED merge-lane (closes M39-LOG gap B3):
  IDENT-13 13/13 (merged @e01 == oracle bytes, rc0 x26, silent
  x26; 11 floor-HOLD zero-regress + e5/h1 CLOSED) + WATCH-2 2/2
  CLOSED (e5 80B sha 7294a0f5… FULL-MATCH + h1 402B sha 71f3b152…
  FULL-MATCH; pack8 hold-keys SUPERSEDED by IDENT, not re-
  observed) + GOLDEN-7 7/7 MATCH (6/7 md-sha corroborated;
  t5b sha PINNED EXPLICITLY 33deeada8eaa…b55431 ex JSON ==
  filed OUT bytes; 65-char typo form VOID) + ENC-18 18/18-
  admissible (as-run 15/18 on theory-(b) set {d06,f1..f4,h6} x
  e01/e05/e09; 3 h6 cells MISS by design: merged 84B COMP sha
  ffdbbf4f… == ORACLE (IDENT-13 I11) vs pre 516B RAW sha
  55a08765…; delta = RAW->COMP pack8 PMAX56 arm, same class as
  M39-LOG C5d's 75 oracle-validated deltas, NOT a regression).
  h6-exclusion proof (h6 provably NOT in R14's 6: R14 Block-4
  passed 18/18 M38-CLI-vs-floor-pins while h6 M38-CLI output =
  516B RAW vs floor pin 84B COMP — QED) + 27/27 neutral IDENT
  corollary (d06,f1..f4 x3 + r43,d8,d9,t5a x3, rc0/silent/
  deterministic; EVERY admissible-6 -> 18/18; non-neutral
  shapes + designed deltas: t5b/e5 @3, h6 @3, h1 @e01-only).
  ENC-18 disposition GREEN-by-evidence (no merged-tree miss;
  R14 pins reproduced via head-to-head transitivity; exact-6
  naming out-of-wall, moot per 27/27). B3 RE-GREENED on merged
  tree. No T1 (zero delta vs pins on all pinned legs; h6/t5b/
  e5/h1 merged-vs-M38 deltas are vs PRE-MERGE port, not vs pins,
  == oracle = designed pack8+pack9 per C5d). DUT re-pins converge
  C9 (enc 262577B sha256 0a4122e0…bdf5f59 == M39 B0 EXACT,
  recomputed HERE; port_cli merged 7dcf41ed…2d21 ==
  m39work/port_cli_post, used as-is no rebuild; pre 4685bac2…
  behavioral stand-in for ios_golden_cli d055b234, same M38
  sources, build bytes differ — recorded never silent). Gaps
  owed out-of-wall never failures (R14 exact-6 naming moot;
  re-run cell if parent names non-neutral 6th; B1/B2/B4/B5 not
  this lane). Grade rides next-verdict/next-audit. Never cite
  B3-open / B3-rig-here / h6-miss-as-regression /
  merged-tree-R14-unpinned.
- B6? YES — SANITIZER-R7 FILED sanitizer-lane (closes M39 gap B6):
  leg-set-B (R6 §4b) on post-M39 merged tree, EXEC-COMPLETE:
  L0 build ASan+UBSan ZERO warnings (flags -O1 -g -fno-omit-
  frame-pointer -std=c11 -Wall -Wextra, recover=all-abort;
  r7build/tree full portrepo copy; lib + port_cli + 34 unit bins
  exit 0; fuzz harness rebuilt on merged enc + PORT public header
  canonical, R4 pack7-shim-header differs by design per M39 C3;
  -Ishim first-attempt failure recorded + corrected, never
  ground through; portrepo src NEVER written, mtime-proof) +
  unit 934/0/20/6 EXACT vs M39 post (34 bins, 0 FAIL lines, 0
  sanitizer reports) + selftest OK (loopback 1232 + sabotage
  FAIL-as-expected) + smoke PASS 1232/0 (0 fail_cells, buckets
  {}, findings 0 lines, 236.1s wall under ASan vs 108.8s native;
  0 sanitizer hits; matches M39 post exactly) + B-contam clean
  (0 DEC rows, decode-0 confirmatory GREEN; dec TU linked into
  all bins + port_cli + smoke, all green) + B-diff VACUOUS-green
  (merged bytes == R4 DUT bytes exactly, zero delta, no merge-
  touched emission regions to scope; full-parity fuzz covers DUT
  instead; never claimed diff-scoped) + fuzz 1.6M distinct-stream
  execs anom-0 (4 legs x 400K mixed seeds 4/8/6/10, exit-0; +
  800K dup-stream seeds 5/7 ran clean superseded + 60K probes =
  2.46M total; crashes 0, anom 0, reports 0; seed-pair-collapse
  harness property FOUND + remediated with distinct even seeds,
  no silent double-count; parity bar-level vs R4, counts differ
  by construction, no leg greens-here-reds-R4). DUT re-pins
  converge C9 (enc 262577B/7413L sha1 29b69ff9… + sha256
  0a4122e0…bdf5f59 cmp-IDENTICAL vs r4work/enc_r4.c frozen
  pack9-state; dec 70901B/1928L sha256 549d27ab…dec2cc3 = M38
  freeze EXACT; staged DUT STAGE-CMP-IDENTICAL + sha256 re-pinned
  post-copy; G7-N/A leg-set-B, merged DUT own pin; byte-
  coincidence with frozen pack9 noted, parity still measured).
  Findings: sanitizer-hit set EMPTY (0 ASan + 0 UBSan across unit
  + smoke + 2.46M fuzz + 0-warning builds); NO-NEW-EVIDENCE this
  round only, carries no verdict beyond merged-tree sanitizer
  bar. Gaps: G1/G2/G4 OPEN/CARRIED, G3 time EXTENDED-here +
  scratch STILL OWED, G5 CLOSED-records STANDS (both algorithms
  re-pinned), G6 HOLDS (mtime-proof), G7 N/A, R6 L2/L4/L5
  (scratch/API-gates/leaks) NOT RUN (brief-scoped 4 tasks; ride
  R8/next-sanitizer, never claimed here). Merged-tree sanitizer
  now DIRECT (this file), never again via lane-state alone;
  R4-CLEAN STANDS as lane-state (cited ONLY with sha1-29b69ff9).
  M39-B6 CLOSED. Grade rides next-verdict/next-audit (G19 UP-
  pressure evidence, verdict owns grade). Never cite B6-open /
  sanitizer-lane-state-only / L2/L4/L5-green / leaks-closed /
  merged-tree-unfuzzed.
- #98/mailbox? CARRIED — mailbox tail re-read (#98 zone L4524-
  4553; file ends L4553; #99 absent) confirms R8 fold STANDS
  (11/21-HOLDS + P0-0-HOLDS + G21-71/20-declared; R58-formal
  2+6+0 + A61-SOUND + #96/#97-VERIFIED). No new mailbox round
  in wall. Carried, not re-folded. B3/B6 legs postdate #98
  (timing, no fault): #98 "B3-owed / B6-owed / leg-set-B-owed /
  verify-grade-B3+B6-owed" cells SUPERSEDED-by-B3/B6-CLOSED
  (below). Never cite #99-present / #98-absent /
  70-or-earlier-current.
- R8 "grade rides" check: R8 folded R58/N2-close/#98 fully
  (nothing pending from R8 except grades riding next-verdict/
  next-audit). R9 adds two new grade-riders (B3 + B6) to
  next-verdict/next-audit (below). Mailbox over-reads (this
  clerk head L1-500 + M39-R14LEGS §5 paging) recorded, parent
  adjudicates; leg semantics from allowed windows only.

## 1. Cleanroom side owes at wall-lift (R1..R8 STAND + R9 delta)

R1 + R2 + R3 + R4 + R5 + R6 + R7 + R8 owes STAND (FINDINGS CR-001..062 +
tags; spec-lineage; battery pins; probe artifacts; DERIVATION-
CLEANROOM log; H-queue; wall-incident record; L0 posture;
XWALL-R1..R8 + T5-plan/M39-plan/v3-intake/reconcile/R8/enc-
plan/supplement/P12/P13-track/P14-track/v3-adopt/N1/N2N3/N2-
close/IOS/#96/#97/#98/B3/B6 tracking; R8-residuals; L106 rule).
R9 adds:
- XWALL-R8 staged + two-fold tracking rides next-verdict +
  next-audit (C1-C13 carry; no-contact in force).
- B3-fold tracking: B3-CLOSED (IDENT-13 + WATCH-2 + GOLDEN-7 +
  ENC-18-admissible; h6-by-design + exclusion-proof + 27/27
  neutral corollary; DUT re-pins converge C9; exact-6 naming
  moot, re-run cell if non-neutral 6th named; B1/B2/B4/B5 not
  this lane); B3-CLOSED, grade rides next-verdict/next-audit.
- B6-fold tracking: B6-CLOSED (leg-set-B EXEC-COMPLETE on merged
  tree; 0-warning builds + unit/smoke EXACT + 1.6M fuzz anom-0
  + B-contam clean + B-diff vacuous-green; merged-tree DIRECT;
  R4-CLEAN lane-state STANDS; L2/L4/L5 + G3-scratch + G4-LSan
  owed next exec); B6-CLOSED, grade rides next-verdict/
  next-audit.
- #98/mailbox-carry tracking: #98 CONFIRMED (ends L4553; #99
  absent; 11/21-HOLDS; P0-0-HOLDS; G21-71/20-declared carries);
  next declares 72/20.
- H-queue: H38..H52 STAGED (unchanged); H53 owns next (scope
  EXTENDED +B3 +B6 +XWALL-R8; packet unfiled; additive H38..H53);
  H54 follows. Merger applies; cleanroom must NOT pre-merge.
- Wall-incident record: +R9 clerk MAILBOX-head over-read (L1-500;
  tail-only allow exceeded; tail semantics only; parent
  adjudicates) + M39-R14LEGS §5 mailbox paging (L480/1200/1700/
  2400/4000/4340/4500 hunting EOF; EOF #97 L4504 at run time;
  leg semantics ex #89 match M39-PLAN §1 exactly; parent
  adjudicates). No LZMESH/ contact either case.

## 2. Main side owes at wall-lift (R9 update)

- M38 COMMIT (freeze 549d27ab staged, uncommitted, parent-owed).
  STILL OWED. NOTE: M39 ran on the staged tree under explicit
  sanction (T5-flagged; next-audit grades sequencing) — the
  commit is still owed hygiene; NO FURTHER merge on a staged
  tree. (P14-D5 converges: parent owns M38-commit vs M39-tree-
  commit decision.)
- R31-supplement FILED (P0-closed + R8-GREEN + 11/21) ->
  NEXT-VERDICT owns full OWNS-docket EXTENDED (R8 docket +
  B3-grade (IDENT/WATCH/GOLDEN/ENC-admissible check, h6-
  exclusion + 27/27-neutral check, DUT re-pin check) + B6-grade
  (build + unit + selftest + smoke + fuzz-parity check, B-contam/
  B-diff check, DUT re-pin check, L2/L4/L5-carry); grants per R8
  list + B3 + B6; number coordinator-confirms). Sole remaining
  verdict gate; grades close + M39 execution + all R8/R9 folds
  before any enc-battery baseline adoption.
- M39 EXECUTED pre-GREEN (parent-sanctioned, T5-FLAGGED, LOG-
  recorded) + VERIFIED-IN-WALL + TWOBUILD-PASS (one-vendor).
  Carried (P14 converges: tree MOVED M38->M39, new freeze enc
  0a4122e0 + dec 549d27ab; R58 intake-converges VERIFY/RIG
  legs). R9 EXTENDS verified legs: B3-CLOSED (M39-R14LEGS) +
  B6-CLOSED (SANITIZER-R7) join VERIFY-record (B0/B1-CONFIRM +
  B3-CLOSED + B6-CLOSED; B2-PARTIAL + B5-full + sweep still
  gapped; B4-rig already CLOSED). Grade + gaps ride next-audit.
  No re-execution. Lane-move (c728224f) never an input (R6-G7
  records it as DUT-staging gate). Trivial-(c) ruling rides
  parent.
- Post-M39 ENCODE battery grind (enc-plan staged): NOW
  sanctionable (merge landed) — STILL OWED (plan only here).
  Fresh grind per §4 recipe, bar §3, MUST-KEEP zips. NEW
  baseline, never EXACT-compared to R8 except DEC/ADV-zero +
  E2a-zero + e00-EXACT legs.
- v3-adopt parent-side still OWED on N4+N5 ONLY (N1 CLOSED +
  N2 CLOSED code+testlane + N3 CLOSED, spec/test-lane) +
  N1-MAP file-bytes parent double-check (non-blocking,
  fully-determined residual) + OBS-N3-1 large-p2-p1 cell
  (verify lane, non-blocking) + dead-hygiene + N2-comment
  re-pin + N2-close R1/R2 (test-hardening + doc re-pin,
  non-blocking) + S3.13 battery-lane carry (testlane-pin
  satisfied; grade rides next verdict) + supplement spec-leg
  acceptance-LINE-GIVEN (grade rides next verdict). v2 FROZEN
  until then. STILL OWED. v3 never battery blocker. (B3/B6 add
  zero spec legs.)
- §3 pins (4): N4-reconcile note + N5-acceptance ceremony +
  N8/F2-reconfirm note + second-vendor-twin. Follow-ups,
  never re-opening. STILL OWED. (R58: nothing satisfied;
  B3/B6: nothing satisfied; TWOBUILD-one-vendor-only = twin
  hard-blocker STANDS.)
- G21 DERIVATION promote: 71/20 (mailbox #98-71 + supplement
  count 20 FILED) — R8 promote-list + B3 + B6 deltas. Merger-
  owned, line-addressed. Next mailbox declares 72/20. Stale-
  marks AT MERGE (below).
- DIRECT folds still owed: A44, A47, H44, H46, A50, A51, A54
  (second-hand only), PUBLISH-R5 (second-hand via #67),
  PUBLISH-R12 + N1-close + XWALL-R4 + IOS-R6 bodies
  (second-hand via P13/R58). A60-body DIRECT owed if
  challenged. R14-FULL freeze record DIRECT owed if algorithm
  challenged (M39 §6 caveat; B3 covers R14 legs verify-grade
  with naming moot per 27/27 — the record itself still owed on
  challenge). V2-V3-MAP file-bytes parent check residual
  carries. R58-grade + N2-close-grade + #98-grade + B3-grade +
  B6-grade ride next-verdict/next-audit (grants, never rows).
- #53/#58 wrap-probe rerun (79B 3-block offsets) + oracle
  cross-legs. STILL OWED. B3/B6 add zero wrap legs (B3: enc
  IDENT legs only, no wrap probes; B6: sanitizer legs only, no
  oracle cross-legs). Credit today = ONLY M23 T6 7/7. R-WRAP
  rider carries first legs (planned-UNRUN). R8 pool + adv legs
  are NOT forged cross-legs. No PROVEN upgrade without it.
- Battery pins main-side: canonical two-build PASS one-vendor
  (G5 decode-leg partial; second-vendor twin OWED); post-M39
  enc-battery NEW baseline OWED; R-130 breadth (G14); battery-
  14 enumerate (parse-fold leg; R47..R52 lapsed, carries).
  PARTIAL advance, STILL OWED. (B3/B6 are merged-tree verify/
  sanitizer legs, never battery legs.)
- Test-pin hygiene: n39-shape pins (M28-T4 gap), L106-t5b
  corrected sha at u34-bar (adopt-N5), u18-cap caveat
  (exempt-or-re-cap), m22/m25/m27 pins green. STILL OWED.
- Publish batch: P14 FILED NO carries (11/21, TWO-narrowed-
  further, 15 blockers rolled 4/8/9 + 12/14, D4-advanced-
  further, D7-closed-trivial, enc-plan-staged, W1-W7, G21-
  70/20-combined; P13-CLOSED-record folded R58 triage-side;
  B3/B6 folded R9 derivation-side); next publish owns P9-nit-
  check + R8/R9-grade + P14/R58/N2-close/#98/B3/B6-folds +
  verdict-grade. G20 license decision, G18 asserts, G19 full
  re-audit verdict-grade, PERFMUST-R4 post-M38, A2 quiet-rig +
  Linux LSan, cleanup (0 freed, HELD; oraclecache zips MUST-
  KEEP flagged vs any cleanup). STILL OWED.
- Sanitizer exec tracking (R6-RECORDED + B6-CLOSED, R9 update):
  R6-exec leg-set-B (merged-tree B6, NEVER pre-merge) EXECUTED
  + CLOSED by SANITIZER-R7 (this round; parent-sanctioned-per-
  leg-set framing carries); leg-set-A (frozen-pack9 L0-L6,
  G7-gated) STILL OWED parent-sanctioned-per-leg-set;
  L4-739-byte-close + L6-goldens-if-lift + L2-scratch + L3-
  parity + L5-leaks + G3-scratch + G4-LSan (leaks twins NOT run,
  no Linux host) owed next sanitizer exec; G2-OUT (u34-after-
  M39); LSan-Darwin-blind carried. STILL OWED (remainder).
  R5-exec-SUPERSEDED framing carries (never cite R5-exec-
  owed/green).

## 3. Merge checklist + conflicts to resolve (R9 update)

Checklist (order matters):
1. M38 committed. Freeze sha on record. (STILL OWED. M39 ran
   on the staged tree ONCE under explicit sanction, T5-
   flagged, next-audit grades — no further merge pre-
   commit.)
2. R31-supplement FILED (P0 closed, 11/21) -> NEXT-VERDICT
   filed (full docket EXTENDED + six R6 grades + two R7
   grades (P14 + N2N3) + three R8 grades (R58 + N2-close +
   #98) + two R9 grades (B3 + B6) + re-derive). P0 formally
   closed, not lane-closed. T5-EXTENDED + enc-battery never
   gate this step.
3. Lineage join: build CR-xxx -> spec-clause -> port-hunk ->
   test-pin table. Columns: clause, CR lineage (or
   UNLINED), spec version (v2 / compiled-v3-verified),
   port hunk, pin file, status (PROVEN / MERGED-lane-only
   / UNLINED / CONFLICT). R8 legs + B3 + B6 legs join as
   rows.
4. Orphan-pin quarantine: any pin with no CR lineage -> re-pin
   to a cleanroom MEASURED value or demote to load-bearing-
   caveat. Precedent: m19-m12 even-split pins (oracle-
   refuted, test-lane fixed). (Merged-tree + twobuild +
   IOS-R7 + N2-close-P1-P6 + B3-IDENT/GOLDEN/ENC + B6-
   sanitizer pins join with lineage or caveat.)
5. Conflict adjudication (below). MEASURED beats INFERRED,
   always. Oracle byte-identity beats lane prediction
   (M28-refusal precedent).
6. H38..H52 + DERIVATION-CLEANROOM merged into root
   DERIVATION by the merger (line-addressed, blind-copy
   precedent). Stale-marks applied AT MERGE: all R8 marks
   PLUS R9: R8-"B3-owed / B3-rig-here" SUPERSEDED-by-
   B3-CLOSED-M39-R14LEGS (IDENT-13 + WATCH-2 + GOLDEN-7 +
   ENC-18-admissible); R8-"B6-owed / sanitizer-lane-state-
   only" SUPERSEDED-by-B6-CLOSED-SANITIZER-R7 (merged-tree
   DIRECT); R8-"merged-tree-pins-B3/B6-gapped" NARROWED-to-
   B2-partial + B5-full + sweep (B4-rig already CLOSED);
   #98-"B3-owed / B6-owed / leg-set-B-owed / verify-grade-
   B3+B6-owed" SUPERSEDED-by-B3/B6-CLOSED (timing, no fault);
   M39-R14LEGS-"#97-tail / ends-L4504" SUPERSEDED-by-#98-
   FILED (timing, no fault); SANITIZER-R7-"#97-tail / ends-
   L4504" SUPERSEDED-by-#98-FILED (timing, no fault);
   G21 counters value-diff (71/20 latest; next 72/20).
7. Wall-lift verification runs (sequenced): R8-GREEN DONE-
   supplement -> §3-pins + NEXT-VERDICT + NEXT-AUDIT
   parallel -> T5-FROZEN hygiene (flipfollow A10/S4 legs
   DONE-replay-lane, lane-harness-black-box-only, no
   binary inspection; grade rides) -> M39 EXECUTED + T5-
   FLAGGED + VERIFY-in-wall + TWOBUILD-PASS + B3-CLOSED
   (M39-R14LEGS) + B6-CLOSED (SANITIZER-R7) (grades + gaps
   ride next-audit; no re-execution) -> R6-exec leg-set-A
   (frozen-pack9, G7-gated, parent-sanctioned; leg-set-B
   DONE) -> post-M39 ENCODE battery (NOW sanctionable; bar
   G1-G5, contamination triggers) -> u34-bar gate -> v3-adopt
   (N4+N5; INDEPENDENT, never battery gate) -> T5-EXTENDED
   at lift (v2-baseline FIRST, v3-legs post-adopt, per-leg
   spec version) + riders (R-WRAP/R-S52/R-COMP/R-Q15R-
   fallback/R-U18S/R-T5FULL, separate verdicts) + Q15-
   probe-half (SATISFIABLE, owner queryprobe/runner;
   FLIPFOLLOW legs EXCLUDED) + S5.2 sweep + wrap rerun +
   cross-legs + M12-62879/80 re-probe + MTF V1/V2 + N35 +
   o53/B1 + O32 re-pin + u34-bar re-run GATE post-u34
   (never watch-row).
8. Docs re-pin + verdict re-derive + publish re-grade (G2/G5/
   G6/G8/G16/G19/G21). Publish stays NO until B1+B5 CLOSED
   + H2/H3 resolved.

Conflicts to resolve (C1-C13 carry; no new contradiction):
- C1 #53/#58 forged-vector: unchanged (B3/B6 add zero wrap
  legs; credit ONLY M23 T6 7/7; R-WRAP planned-UNRUN; R8 pool
  + adv legs NOT forged cross-legs). At lift: run them or
  carry explicitly.
- C2 UNLINED spec clauses: unchanged + compiled-v3-verified
  dimension (clause must pin v2 vs verified-v3; S3.10 slips
  shift semantics — backfill or demote).
- C3 Split-schedule style deltas: unchanged (both-valid
  posture needs cleanroom confirm both-directions; else
  count-neutral ENC_DIFF open).
- C4 L0-COMP ticket: unchanged (e00 LANE-OUT; v2 addendum must
  land first; R31/supplement/P12/P13/P14/T5/XWALL/R57/R58 all
  carry e00-LANE-OUT; SPECAMEND e5/h1 = Q15-p/q defined
  inputs, NOT e00; enc-plan e00-4515-EXACT is a tripwire,
  not an e00 leg). R58/N2-close/#98/B3/B6 zero L0 contact.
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
  B3 PASS) + N1-CLOSED + N2-CLOSED + N3-CLOSED + ADOPT-
  N4+N5 parent/next-verdict-owed. Lift pins which spec
  version the battery certifies (v2 explicit unless
  adopted). (B3/B6 add zero spec legs.)
- C9 M39 sha-split: CLOSED as contradiction (DISTINCT-HASH-
  BASIS, zero byte delta) + CONVERGED by VERIFY R1 (both
  pins reproduced on merged bytes; T3 NO-FIRE observed) +
  R6-RECORDED (sha256-one-liner FILED, verdict-immune) +
  RE-CONVERGED by B3 (enc sha256 + port_cli pins reproduced
  on merged bytes, recomputed HERE) + B6 (enc sha1+sha256 +
  dec sha256 reproduced on merged bytes; STAGE-CMP-IDENTICAL).
  Carries as RECORD-RULE only: every merged-tree cite pins
  algorithm + full hash + 262577B/7413L. Lane-move
  (c728224f) is a staging gate (B0/G7), not a split.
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
- C12 v3-adopt-N4+N5 + never-cite-adopted: carries (N1+N2+N3
  CLOSED; N2: code 3/3 MATCH + testlane P1-P6 MATCH incl P1/P2
  discriminating; N3: all-arms MATCH; MAP-CHECK + file-bytes
  double-check residual non-blocking). Remaining adopt legs
  parent/spec-lane owned (N4 next-verdict/audit, N5 doc-lane +
  L106-fix; OBS-N3-1 cell verify-lane + N2-close R1/R2 non-
  blocking). No v3-adopted/v2-superseded/SPECAMEND-closed/
  spec-final-closed cites anywhere until N4+N5 close + next
  verdict grades the spec leg. Full ADOPT premature; REFUSE
  unwarranted (zero text defects). (B3/B6 add zero adopt legs.)
- C13 RECORD M39 pre-GREEN execution vs plan green-only
  rule: sequencing deviation RECORDED (LOG + VERIFY T5-
  FLAG-CONFIRMED, explicit parent sanction); adjudication
  OWED next-audit (grade the sanction + flag + gaps); zero
  REFUTEs in verified legs; no re-execution; enc-grind
  sanctionable but unrun. B3/B6 are verify-grade legs on the
  merged tree (sequencing clean: post-merge, B3 no source edits
  + no rebuild, B6 staged-copy-only with mtime-proof); never a
  re-execution of M39. Record + grade-owed, never a byte-level
  contradiction.

## 4. No-contact rules until lift (R1 verbatim + R9 carries)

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
  merged-tree pins are record-carry only (B0/B1/B5-file CONFIRM,
  B2 PARTIAL, B3-CLOSED, B4-rig-CLOSED, B6-CLOSED, B5-full +
  sweep gapped).
- TWOBUILD-PASS is record-carry (canonical rig, one-vendor):
  no second-vendor claim; rig re-run only where allowed.
- v3-verified is text-carry in-wall: no v3-adopted/v2-
  superseded cites until N4+N5 close + next verdict grades
  the spec leg (C12; N1+N2+N3 closed, testlane residuals
  non-blocking).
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
- N2-CLOSED is adopt-audit carry: cite N2-CLOSED (code 3/3 +
  testlane P1-P6) + N3-CLOSE ONLY. Never cite N2-open /
  N2-HOLD / testlane-unpinned / v3-adopted.
- R58 is triage-record carry: cite 2+6+0 + A61/P13-CLOSED +
  R6-RECORDED + intake-convergence ONLY. Never cite R58-
  owed / R58-graded-beyond-record / P13-latest.
- #98 is POST-R58 formal carry: cite 11/21-HOLDS + P0-0-
  HOLDS + G21-71/20-declared current EXCEPT N1-N5-owed /
  v3-N2-N5 / R58-absent / B3-owed / B6-owed / leg-set-B-owed
  cells (stale-qualified: N2-closed + N4+N5-narrowed + B3/B6-
  closed, timing, no fault). Never cite #97-latest-bare /
  #98-absent / #99-present / 70-or-earlier-current.
- B3 is merged-tree-verify carry: cite IDENT-13 + WATCH-2 +
  GOLDEN-7 + ENC-18-admissible + h6-by-design + 27/27-neutral
  ONLY. Never cite B3-open / h6-miss-as-regression / R14-
  naming-needed-as-fault.
- B6 is merged-tree-sanitizer DIRECT carry: cite 0-warnings +
  unit/smoke-EXACT + 1.6M-anom-0 + B-contam-clean + B-diff-
  vacuous ONLY. Never cite B6-open / lane-state-only / L2/L4/
  L5-green / leaks-closed.
- No L0 contact expansion: Q15-r43 / SPECAMEND e5-h1 / R14-I06
  legs are defined inputs, NOT e00 (R37-ERRATUM + R53/R55/
  R57/R58/supplement carry).
- Long runs (fullbattery, enc-battery, FUZZDEC sweeps, T5-
  EXTENDED, R6-exec) are parent-side or storm-safe lanes
  only; derivation clerks never launch. (TAIL-REGRIND
  RETIRED as a run — R8-GREEN fired.)
- Violation/contact = STOP + report, never continue. Retire
  the lane on contact (E1/Xbuild precedent).

READS: 4/4 hit (XWALL-R8, M39-R14LEGS, SANITIZER-R7, MAILBOX tail
#98-zone L4524-4553, file ends L4553, #99 absent) + 1 over-read
(MAILBOX head L1-500, parent adjudicates). 1 write (this file).
No LZMESH/ contact. No commits.
