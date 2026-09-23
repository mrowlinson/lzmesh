# PUBLISH-R14 — publish-prep round 14 (NO; N2N3 + IOS-R7 + VERIFY + FLIPFOLLOW + #97 folds)

Date: 2026-09-17. Basis (FIRST-hand IN-WALL HERE): PUBLISH-R13.md
full (P13: NO-11/21-zero-gate-flips-vs-P12-verdict-grade +
TWO + 15-blockers + D1-D7 + W1-W7 + #96-latest + file-ends-
L4456-no-#97) + V3-N2N3-AUDIT.md full (N2-HOLD-1item: code-
3/3-MATCH + N2-GAP-1-testlane-WALLED; N3-CLOSE: all-arms-
MATCH + OBS-N3-1 + dead-hygiene) + IOS-RESMOKE14.md full
(IOS-R7-GREEN: post-M39-rebuild + 3-slice-0warn + verify-
PASS + 27/27-roundtrip + 27/27-sim-host-ident + M39-pins-
pre/post) + M39-VERIFY.md full (VERIFY: VERIFIED-IN-WALL +
both-pins-reproduced + unit-934/0/20/6-IDENTICAL + 1-line-
flip-CONFIRMED + selftest-OK + B0/B1/B5-CONFIRM + B2-
PARTIAL + B3/B4/B6-owed + T5-FLAG) + T5-FROZEN-
FLIPFOLLOW.md full (PORT-WINS: A10 + S4 filed-ACCEPT-
corrected + controls + benign-relink) + MAILBOX.md tail
(#97 L4458-4504 direct, file ends L4504, #98 absent).
Everything else carried SECOND-HAND via P13/N2N3/IOS-R7/
VERIFY/FLIPFOLLOW/#97 folds ONLY; DIRECT owed at NEXT-
VERDICT / NEXT-AUDIT. No .c read. No commits.

Verdict: Publish? NO. 11 GO + wall/iOS GO; 10 NO-GO; ZERO
gate flips vs P13 (advances recorded HERE, graded THERE):
N2-code-DONE + N3-CLOSED-recorded + IOS-R7-GREEN-folded +
M39-EXECUTED+VERIFIED-recorded + T5-FLIPS-PORT-WINS-
recorded + #97-INTAKE-folded + G21-70/20-combined. Tree
MOVED M38->M39 (enc 0a4122e0 merged+verified; dec
549d27ab intact). TWO STANDS (v3-carry NARROWED by N3-
close + N2-code-done, emission-leg ZERO).

## 1. Delta vs P13 (fold-by-fold)

- N2N3 (spec-lane, DIRECT HERE): N2 CODE-DONE + HOLD-1item.
  Single-funnel verified: ALL len parsing through
  lz_u3_decode_len (dec L1367-1411), 2 callers only
  (esc 3/7/31 exact), ss[1] nowhere else. N2-1 REPLACE
  (L1408 escape+u, no +255+u32) MATCH Slip-2. N2-2 no-
  absolute-255-gate (u6q rest-based, c19-fail-open =
  correct-under-v3) MATCH Slip-2. N2-3 lit_run DIRECT
  zero -1 (L1418-1426, comment explicit) + replay totals
  MATCH Slip-1. S3.13 vector code-side corroborated
  (behavioral re-proof owed battery lane). N2-NIT
  comment-only (stale v2 cites L1347/1363/1414, re-pin
  at adoption, non-blocking). N2-GAP-1 testlane cites
  WALLED (unit-test files out-of-allow; decoder .c
  CLOSED direct; test-allowed lane owed; no fault
  inferred). N2 verdict HOLD solely on N2-GAP-1. N3
  CLOSE: every live arm via u7_len_escape_write rest-
  form (or bounded direct-1B rest writes) + u33/u35/u18/
  u19 DIRECT-first-hand (second-hand->first-hand: e5
  goldens t0/t1, h1 n=510 5B, u18 SPECAMEND-analog, u19
  lit0/1) + all-15-live-arms MATCH (u10 rest-boundary
  EXACT n>=259, u29/u30/u32 L5398 verbatim-v3, token
  ctors esc 3/7/31) + dead-v2-helpers ZERO-callers
  (u4_len_is_long ABSOLUTE-255 + u4_lit_run lit-1 + 5
  more; hygiene non-blocking). OBS-N3-1 non-blocking:
  u33 lit1 direct-1B unbounded-above (p2<=2048, >254
  truncates; pre-existing v2/v3-identical; byte-identity
  covers small cells; large-p2-p1 cell owed verify
  lane). Residuals: testlane-cites + behavioral-re-proof
  + OBS-N3-1-cell + dead-hygiene. Never-cites honored
  (no adopted/superseded/closed/GREEN/P0-closed). Guards
  UNCHANGED (v2 FROZEN until close; v3 spec-final
  blocker never battery). Adopt nits N2-N5 -> N2-
  GAP1+N4+N5 (D4-ADVANCED HERE; N2-code + N3 DONE).
  Zero emission legs (spec-text-only + audit-only).
- IOS-R7 (iOS-lane, DIRECT HERE): RESMOKE14 = round14 R7,
  post-M39 REBUILD + RESMOKE, GREEN. M39 pins confirmed
  PRE+POST (enc 262577B/7413L 0a4122e0-EXACT; dec
  70901B/1928L 549d27ab-EXACT; build writes ios/build/
  only). Toolchain Xcode 27.0/SDK 27.0/clang 21.0.0.
  Build 3 slices exit-0 ZERO warnings (-O2 -std=c11
  -Wall -Wextra; sizes up vs IOS-BUILD post-M39 enc;
  sim-arm64 14.0 = linker floor not defect). Verify
  PASS exit-0 (libSystem-only all slices; 5/5 API;
  forbidden-grep PASS; +_memcpy all slices iOS-2-era
  floor-unaffected, -_bzero sim-x86_64-only). Smoke
  27/27 ROUNDTRIP-OK + 27/27 SIM-HOST-IDENT (Set A 21
  + Set B 6 new-arm shapes; ad-hoc p-sim staged in-
  allow; host cross-check same sources/flags; ascii60
  +6 RAW overhead; COMP tag on-device; RAW tags
  observed-not-census). iOS GO HOLDS + STRENGTHENED
  (fresh sim proof ON M39 tree; RESMOKE11-M30 proof
  SUPERSEDED-by-R7-fresh). iOS-DROPS-OUT STANDS. Gaps
  carried: RESMOKE13 §6.1-3 verbatim (IOS-R4 verdict-
  grade DIRECT + u32/u18-cap batch + CAVEAT-A/B text/
  closure, all out-of-wall) + physical-device absent
  (sim-only) + sim-arm64-only exec + per40n69@e05-RAW-
  vs-sweep pattern-shape note (no action). RESMOKE13
  §1-4/§6 verdict/pin/CAVEAT items CARRIED unchanged
  never re-graded. No IOS-verdict-graded claim (never-
  cite honored). u32-fire-ENC + u18-cap owed UNCHANGED.
- VERIFY (merge-lane, DIRECT HERE): M39-VERIFY = indep
  merge verification, VERIFIED-IN-WALL (all re-runnable
  legs green; out-of-wall carried gaps never claimed).
  Fresh re-runs: R1 BOTH pins EXACT on merged bytes
  (sha1-29b69ff9 + sha256-0a4122e0 + 262577B/7413L);
  R2 dec 70901B/1928L 549d27ab-EXACT (M38 intact); R3 5
  pack9 markers + U18_PMAX; R4 clean-rebuild exit-0 0
  warnings; R5 unit exit-0 934/0/20/6 bodies byte-
  IDENTICAL to merger post (only build-echo differs);
  R6 exactly-1-line pre-delta (Le01-text-n2048 XFAIL->
  PASS) flip CONFIRMED; R7 selftest exit-0 cells=1232
  + selftest-2 FAIL-as-expected. Per-bar: B0-CONFIRM
  (dual-full-hash = cryptographic byte-identity; T3
  cannot fire; cmp-vs-r4work out-of-allow noted); B1-
  CONFIRM* (933->934 = recorded E-B2-xfail CLOSED by
  pack9 arms, improvement fail=0 never silent); B2-
  PARTIAL (selftest re-greened HERE; merger smoke
  1232/0 filed-not-reverified); B3-NOT-VERIFIED
  (queryprobe out-of-wall; fresh re-run owed granted
  lane); B4-NOT-VERIFIED (O0==O2 proxy filed-not-rerun;
  canonical rig owed); B5-CONFIRM-file-level (dec sha
  EXACT; full TAIL pins NOT re-run — gap; posture now
  supplement/next-verdict owned per #97); B6-NOT-RUN
  (post-merge sanitizer re-round owed); T1/T2/T3/T4-
  NO-FIRE (T4 full-diff not re-audited, diff filed
  next-audit); T5-FLAG-CONFIRMED (pre-R8-GREEN exec per
  explicit parent sanction, LOG-recorded; #97 does not
  retro-change exec-time flag). Gaps: smoke-fresh +
  B3 + B4-rig + B5-full + B6 + sweep re-run (sweep.py +
  JSONs filed m39work/). M39-EXECUTED+VERIFIED recorded
  HERE (grade rides next-verdict/next-audit). Tree
  MOVED beyond M38 (P13 "zero tree movement" SUPERSEDED;
  new freeze = M39: enc 0a4122e0 + dec 549d27ab).
  P13-never-cite "M39-merged" SUPERSEDED-by-EXECUTED-
  record (execution is now filed+verified fact; grade
  still owed).
- FLIPFOLLOW (replay-lane, DIRECT HERE): T5-FROZEN flip
  close-out, PORT-WINS x2 (truth). 21 rows det 21/21
  crash-0 (7 port legs + 14 oracle legs exact+exact+64;
  vectors rebuilt verbatim; off17 01-vs-00 sole
  literal/intent delta; b16 no-op confirmed). A10:
  literal-leg port REF (RETRY-OWED closed; sub-case-a
  ELIMINATED) + oracle REF both readings @DS999/DS1063
  = agrees-with-port BOTH -> PORT-WINS per asymmetry
  rule; filed "ret=999 A*999" corrected never-cited.
  S4: port REF re-confirmed + oracle REF @DS1000/DS1064
  -> PORT-WINS at EXTENDED-equivalent; filed "ret=1000
  B*1000" corrected never-cited. Controls: A10b port+
  oracle REF (RECORD-ONLY stands); S5a/A1/R1 IDENT ACC
  byte-exact port==oracle (cfbe7d2d/153b445d/d82c6aa1;
  harness healthy; REF legs genuine). Caveats: port_cli
  relinked post-enc-land (md5 drift; dec SOURCE
  identity UNCHANGED 549d27ab-EXACT; all 7 port legs
  reproduce frozen rows = drift benign but strict);
  oracle contract (e05 + DECODE_SIZE mandatory + trunc-
  at-rc0 handled via exact+64); carried: text-comp-7 +
  sandwich-1 unrebuilt + period3-bytes + S3-ANALOG.
  T5-PLAN row ADVANCED (flips §1/§2 closed PORT-WINS;
  grade rides next-verdict/next-audit). Zero new wrap
  probes (#53/#58 STANDS; credit ONLY M23-T6-7/7).
- #97 (mailbox, DIRECT HERE, NEW vs P13 #96-latest): R57-
  FORMAL 3+3+0 (A60+SUPPLEMENT+P11 DIRECT-FIRST + V3-
  ADOPT/XWALL-R3/#95 intake; open-29->28; P0-1->0-
  CLOSED-campaign-pool; G21-68/20-in-wall; R57-owns-
  OPEN-NEXT; #96-absent-in-R57-wall) + A60-SOUND-FILED
  (R55 + A59 + R31/P10-recording upheld; 0 faults; F1-
  F6 INFO; A61-in-flight) + #95-VERIFIED-R57 (68/19
  EXACT: A59-predicted CONVERGES; /19-count stale-per-
  supplement-20). 11/21 PARTIAL-GO (supplement verdict-
  grade; R8-GREEN carried via campaign-pool not re-
  verified; publish stays NO; no full-GREEN). P0-CLOSED
  campaign-pool (§3-4-pins follow-ups, cite-WITH-
  qualifier-ALWAYS). POST-GREEN-SPLIT-FIRED. TAIL-
  RETIRED. Q15-NOW-SATISFIABLE. Q11 UNCHANGED-NARROWED.
  THREE->TWO-narrowed (P0-blocker CLEARED). G21-70/20-
  DECLARED (#97 +1 mailbox; #96-69/19-VERIFIED-HERE:
  mailbox-69 EXACT, /19-count stale-per-supplement;
  COMBINED-HERE with P13-69/20 = 70/20 EXACT; P13-
  predicted "next mailbox declares 70/20" SATISFIED-
  EXACT). UP-pressure within PARTIAL-GO (G8 + G19-chain
  + G5-NARROWED + iOS + spec-axis; verdict owns).
  Next-round list 1-12 (TAIL-RETIRED item-1; §3-pins TOP;
  full-docket next-verdict; R58-triage; v3-N1-N5 (N1-
  CLOSED-HERE per P13; N2-code+N3-CLOSED-HERE per §1-
  N2N3); R1-R5-DIRECT; iOS-residue; Q15-satisfiable;
  A61-next-audit; H53; publish-NO; carries). #98 absent
  (file ends L4504); next mailbox owns #98 (declares
  71/20).

## 2. Decisions owed (owner/parent — nothing decided HERE)

- D1 LICENSE (G20, blocker-11 lineage): UNCHANGED. O1 ruling
  still owed (choice + header/attribution + third-party
  notices). Blocks spec-final + any public tree.
- D2 L0-COMP ticket (coordinator, UNBLOCKED decoder-axis,
  addendum owed): UNCHANGED + corroborated. e00 LANE-OUT
  (RAW n+6) until ruled; addendum gaps (i)-(iii) + Q6 still
  owed (P10-D2 verbatim via P11/P12/P13). N2N3/IOS-R7/
  VERIFY/FLIPFOLLOW/#97 zero L0 contact (N2N3 never-cites
  honored; posture-CORRECT). Enc-plan e00-E1-4515-EXACT-
  expected tripwire carries (any e00 move = contamination).
- D3 N5 acceptance ceremony (parent/owner): UNCHANGED, pins
  sharpened. "N5 demonstrated, acceptance-owed" ONLY;
  ceremony scorer-side. §3-pins (N4-reconcile + N5 + N8/F2
  + second-vendor-twin) ride post-close follow-ups, never
  re-opening. VERIFY-B5 note converges (decode posture
  supplement/next-verdict owned).
- D4 SPEC-v3 compile + adopt (parent/spec-lane): ADVANCED
  (N3-CLOSED + N2-CODE-DONE-HERE; N1 closed P13). COMPILE
  leg DONE + MAP leg DONE (N1) + N2-code-3/3-MATCH +
  N3-all-arms-MATCH. Adopt owed on N2-GAP1-testlane +
  N4 + N5 ONLY (testlane-cite audit in test-allowed lane
  + R31-leg/next-audit + L106-fix). Residuals: N1-MAP-
  bytes parent double-check (non-blocking, fully
  determined) + OBS-N3-1 large-p2-p1 cell (verify lane,
  non-blocking) + dead-v2-helper hygiene + N2-comment
  re-pin (doc lane, non-blocking) + S3.13 behavioral
  re-proof (battery lane). v2 FROZEN until close. Never
  cite v3-adopted / v2-superseded / SPECAMEND-closed /
  spec-final-closed (XWALL-R4-C12). (P13-D4 "N2-N5 owed"
  SUPERSEDED-by-N2-GAP1+N4+N5.)
- D5 M38 commit (parent): UNCHANGED + M39-EXECUTED note.
  Freeze 549d27ab (dec) staged, not a git repo; M39
  executed enc-merge onto it (enc 0a4122e0) + VERIFIED.
  Parent owns commit/carry decision (M38-commit vs M39-
  tree-commit); lanes never invent repo. XWALL-R4
  checklist-1: no merge on a staged tree (M39 ran pre-
  R8-GREEN per explicit sanction; T5-FLAG recorded).
- D6 L106-t5b-typo fix (parent/doc-lane): UNCHANGED. 65-char
  -> JSON-sha; u34-bar uses corrected sha. Adopt-N5
  carries; N2N3 does not touch L106.
- D7 R4/R5 hash reconcile (lane/parent): CLOSED byte+records
  level (P13-carried) + VERIFY-REPRODUCED (BOTH pins on
  merged bytes R1; T3 cannot fire). BOTH pins on ONE byte
  string (sha1-29b69ff9 + sha256-0a4122e0-prefix,
  262577B/7413L); DISTINCT-HASH-BASIS, zero byte delta.
  PRE-BAR-0 (a)+(b) DONE/DECLARED; (c) parent ruling
  OWED-but-trivial (record both). Cite rule: algorithm-
  NAMED ONLY, never bare-8-hex. M39 record pins BOTH +
  sizes + cmp-IDENTICAL; T3 cannot fire on this split
  again. R5-exec re-pins OWN DUT still. Verdict-immune,
  merge-bar-immune, never-a-fault.

## 3. Artifact checklist (publish tree inputs)

- spec-v3? COMPILED+ADOPT-AUDITED+N1+N3-CLOSED+N2-CODE-DONE,
  not shippable. Adopt owed on N2-GAP1-testlane + N4 + N5
  (D4). v2 FROZEN = current bible; V2-V3-MAP cites
  VERIFIED (N1), file-bytes double-check residual parent-
  side non-blocking. Gaps: N2 testlane-cite audit (test-
  allowed lane), N4 R31-leg-grade (line-GIVEN) + next-
  audit, N5 L106-fix + OBS-N3-1 cell (verify lane) +
  S3.13 behavioral re-proof (battery lane).
- portrepo? M39-MERGED+VERIFIED (new freeze). Enc 262577B/
  7413L sha1-29b69ff9 + sha256-0a4122e0-EXACT (VERIFY-R1
  reproduced on merged bytes); dec 70901B/1928L 549d27ab-
  EXACT intact (VERIFY-R2); clean rebuild 0 warnings
  (R4); unit 934/0/20/6 exit-0 bodies-IDENTICAL (R5);
  exactly-1-line improvement flip CONFIRMED (R6);
  selftest OK cells=1232 (R7). pack9-state testlane enc
  is R14 DUT, NOT merge record — never conflate; M39
  stages FROZEN bytes (B0-CONFIRM). M38-commit question
  parent-owed (D5). #97 gate-delta confirms pre-#97
  tree; VERIFY+IOS-R7 confirm M39 tree post-#97-window.
- DERIVATION? STAGED through H52, merger-owned. H53-owns-
  next ADVANCED (XWALL-R4 + #97: R31-row + R8-row BOTH
  satisfiable post-supplement; add R57 + A60 + P11 +
  SUPPLEMENT + N1/N2N3-close + IOS-R6/R7 + T5-FLIPFOLLOW
  + XWALL-R4 + #96/#97-intake + VERIFY + R4-delta + v3-
  draft/adopt-deltas; additive H38..H53; packet itself
  unfiled). H54-owns-next TBD-after-H53-files. Promote =
  merger applies H38..H53 post-merge; NO direct claim in
  any packet row HERE. H50-trim body-one-liner owed next
  body touch. Stale-marks AT MERGE filed (XWALL-R4 §3.6
  + P13/P14 supersessions §6).
- battery pins? TAIL-GREEN, §3-pins-owed. TAIL bar CLOSED-
  campaign-pool (P13-carried FULL 59752 DEC=0 + ENC==
  16794 + COMP==45.2% EXACT + RAW-89 + fresh-unit + one-
  vendor-re-run, supplement-verdict-graded; TAIL-RETIRED
  framing + POST-GREEN-SPLIT-FIRED). §3-pins owed (N4 +
  N5-ceremony + N8/F2 + second-vendor-twin). ENC-untouched
  4-marker + 18/18 + 24/24 baseline stands (M38-era);
  post-M39 ENC-baseline RE-CENSUS owed (new bytes;
  contamination-NEGATIVE holds per VERIFY T1-NO-FIRE).
  ENC-PLAN STAGED post-M39 (plan-only; PRE-BAR-0 R8-
  confirm SATISFIED-record; coordinator confirms; bar
  G1-G5; new-baseline post-merge, never EXACT-compare).
  Pin batches DONE: PINSET-90/90 (M38), R14-IDENT-13
  GOLDEN-7 ENC-18 (R14-FULL), IOS-R4 absolute pins (CLI-
  path), m24/m26 re-pins (R19), m29-e2b-term (M30),
  M39-R14-legs (B3 owed re-run; LOG-claimed). Pin
  batches OWED: §3 pins + u18-cap-caveat c042/c043 CLI-
  path batch + u32-fire-ENC + L106-t5b corrected pins at
  u34 + TC1/trailing-short unit/battery pins + R10-shape
  pins + M28-T4 n39-shape pins + post-M39 ENC-baseline
  (G2/G3/G4 re-census at grind) + OBS-N3-1 large-p2-p1
  cell + S3.13 behavioral re-proof.
- T5-PLAN? STAGED plan-only (zero execs) + FLIPS-PORT-WINS-
  recorded. Unchanged plan (P13 §3 carried): wall-lift
  battery-replay PLAN + riders + GREEN-bar + sequencing;
  T5-FROZEN hygiene pre-lift; T5 NEVER gates R31/P0/
  supplement; grade rides next-verdict/next-audit. NEW:
  A10 + S4 filed-ACCEPT rows CORRECTED (PORT-WINS truth;
  never cited as accept); A10b RECORD-ONLY; S5a/A1/R1
  IDENT-controls; relink-caveat + unrebuilt-carries
  filed. Publish input = plan-record + flip-records only.
- XWALL? STAGED merge-prep round-4 (record-never-row).
  XWALL-R4 FILED+folded-P13 (C10-RESOLVED + C12-NEW +
  checklist-1-8 + stale-marks + H53-both-satisfiable +
  no-contact). C10-coordinator-confirm + C12-adopt-guard
  carry. Merge owns wall-lift. Grade rides next-verdict/
  next-audit. M39-executed note: M39 ran WITHOUT XWALL
  lift (enc-merge pre-R8-GREEN per sanction, T5-FLAG);
  wall-lift still merger-owned post-verdict.
- sanitizer pins? LANE-CLEAN + SPLIT-CLOSED + R5-PLAN-FILED +
  VERIFY-B6-OWED, exec-owed. R2 CLEAN-M36 (R44) + R3
  CLEAN-M38 (R46, A49-corroborated) + R4 CLEAN-lane-enc-
  pack9-state (R54 FIRST direct; verdict-graded-R31-lane-
  state sha-pinned; BOTH-hashes-now-pinned M39 + VERIFY-
  reproduced). R5 PLAN-ONLY (R4-CLOSED + hash/739 one-
  liners FILED + SPLIT RECORDED + R5-exec SCOPED L0-L6).
  M39 CLOSES the hash leg byte-level (D7; zero re-runs
  FOR THE SPLIT; next-touch one-liner: sha256-full +
  algorithm-rule). Residuals owed: B6 merged-tree re-
  round (post-M39 sanitizer lane) + R5-exec parent-
  sanctioned run (L0-L6, re-pins OWN DUT) + byte-level
  739 close (L4) + byte-IDENT goldens re-run if-lift
  (else substituted+carried) + G2-OUT (u34-bar AFTER
  M39) + LSan-Darwin-blind + time-bound extension + R3-
  residuals-7 + A49-F1-one-liner + F2-29-exact + F3-
  Linux/M9.
- iOS pins? IOS-R7-GREEN + verdict-owed. IOS-R4 179/179 +
  WATCH-29 + one-tree-behind-CLOSED + CAVEAT-A/B-OPEN +
  gaps (P13-carried). IOS-R5/R6 record-only carried.
  IOS-R7 GREEN FILED+folded-DIRECT-HERE (post-M39 rebuild
  + resmoke: 3-slice-0warn + verify-PASS + 27/27-
  roundtrip + 27/27-sim-host-ident; M39-pins-pre/post;
  iOS GO HOLDS+STRENGTHENED; verdict-grade DIRECT still
  owed; M35-delta CONDITIONAL; u32-fire-ENC + u18-cap
  owed; CAVEAT-A/B OPEN; sim-only; re-smoke triggers
  filed P13-carried). iOS-DROPS-OUT STANDS.
- docs? STALER. G21-70/20 adopted (COMBINED-HERE: P13-69 +
  #97-70/20-declared; mailbox-leg diffs 70-69=1 /
  70-68=2 / 70-67=3 / 70-66=4 exact; value-diff-
  preferred; P13-prediction SATISFIED-EXACT). #96-69/19-
  declared count-stale-per-supplement (timing, no fault).
  R57-wall-68/20 stale-by-two (timing, no fault).
  Next-mailbox-#98 declares 71/20. Never cite 69-or-
  earlier as current mailbox / /19-or-earlier as current
  verdict-count.

## 4. Redaction / wall-audit needs (before ANY public tree)

- W1 Full re-audit owed (G19 red): R2/R3/R4 lane-CLEAN legs +
  A49-corroboration + A50/A51-mailbox + A52..A60 uphold-carry
  + supplement-verdict-grade + R5-plan + v3-adopt + N1/N2N3-
  close + M39-merge + VERIFY + enc-plan + IOS-R5/R6/R7 +
  R57 + T5/XWALL-R1..R4-staged + FLIPFOLLOW all lane-side;
  full-tree re-audit incl u19-u35/u6-series/c19/u7/M39-tree
  at final freeze still owed. Current wall: audit PASS
  standing.
- W2 Oracle-byte hygiene: UNCHANGED (P13-W2 carried). NO
  oracle-derived bytes ship (queryprobe goldens, M28 OPIN +
  R13 hex, R4 rebuilds-not-goldens, battery corpus cells,
  FLIPFOLLOW oracle REF/ACC legs, oracle-cache anchors
  counts-only). Enc-plan oracle zips = grind inputs, NEVER
  publish bytes.
- W3 Evidence separation: UNCHANGED (P13-W3 carried) +
  N2N3/VERIFY/IOS-R7/FLIPFOLLOW/#97 lane gaplogs NEVER in
  publish tree. Publish tree = M39 freeze + compiled spec +
  test pins + DERIVATION-promoted + audit/sanitizer/iOS
  verdict-grades only.
- W4 Derivation-vs-claim discipline: UNCHANGED (P13-W4
  carried) + N2N3/VERIFY/FLIPFOLLOW carries (H53-owns-
  ADVANCED incl VERIFY + N2-code/N3-close + PORT-WINS;
  merger applies H38..H53; PROVEN-vs-MERGED + #53/#58
  STANDS verbatim; T5-R-WRAP-planned-unrun + XWALL-C1 NOT
  forged cross-legs; R8 pool legs NOT forged cross-legs;
  U34-G4-explicit NOT oracle cross-legs; FLIPFOLLOW oracle
  legs = replay-decider legs NOT forged cross-legs).
- W5 L0 hygiene: UNCHANGED (P13-W5 carried). e00 + L0-COMP
  ticket text ship ONLY ruled posture (D2); until ruled,
  e00-LANE-OUT + R37-ERRATUM cites. Enc-plan e00-4515-
  EXACT expectation is a tripwire, not an e00 leg.
  N2N3/VERIFY/IOS-R7/FLIPFOLLOW/#97 zero L0 contact.
- W6 Sanitizer honesty carries: UNCHANGED (P13-W6 carried) +
  VERIFY-B6-owed (merged-tree re-round) + algorithm + full
  hash + sizes on every merged-tree cite + VERIFY-R1 dual-
  pin reproduction. SPLIT-CLOSED + 739 records-note +
  byte-close-owed + LSan-Darwin-blind + substituted-
  goldens list + scratch-leg-owed (until R5-exec/B6 green)
  + G2-OUT (u34) + M39 next-touch one-liner — all must
  appear in published sanitizer section, never silently
  dropped at verdict-grade.
- W7 P9-F3-nit CLOSED + R58-F5(a) CORRECTED (P13-W7 carried)
  + R59-F5(a)(b)(c) CLOSED-supplement + R60-F1..F6
  DISPOSED-supplement + R57-F5(b)-H50-trim body-one-liner
  owed + R57-F4 brief-nit owed + R59-remainder/R55/R56-F
  CARRIED + R60-F5-count-basis-pin UNPINNED. All verdict-
  immune except carried remainders; next touch checks
  carries only.

## 5. Blockers + sequence (15 rolled; 0 RETIRED, 0 FILED, 4 ADVANCED, 0 NEW-GREEN)

1. TAIL-REGRIND post-M38/post-R23: RETIRED-carried (R8-GREEN
   FIRED-supplement; P0 CLOSED; rerun-1 BECOMES §3-PINS,
   NEVER re-owed as grind). §3-4-pins (N4 + N5-ceremony +
   N8/F2 + second-vendor-twin) ride follow-ups, never
   re-opening. VERIFY-B5 converges (full TAIL pins NOT
   re-run there; posture supplement/next-verdict owned).
2. R31-SUPPLEMENT / NEXT-VERDICT: SUPPLEMENT FILED (P13-
   carried) -> NEXT full verdict OWNS full docket EXTENDED
   (+R57 +N1/N2N3-close-grade +XWALL-R4-grade +IOS-R6/R7-
   grade +VERIFY-grade +FLIPFOLLOW-grade +#96/#97 +P13;
   number coordinator-confirms): full OWNS-docket (P13-
   docket + N2-code/N3-close-check + VERIFY-B0/B1/B5-
   confirm-check + IOS-R7-green-check + FLIPFOLLOW-PORT-
   WINS-check + #97-fold + R57-folds/F2-verify/R59-F-
   remainder/R55/R56-F/re-derive) + P10/T5/XWALL-body
   grades + A60-grade-recorded + v3-adopt-grade + M39-
   grade + enc-plan-grade. GRANTS per supplement §6-item-2
   (+P11 +P12 +P13 +v3-adopt +N1/N2N3-close +M39-merge +
   VERIFY +enc-plan +R57 +XWALL-R4 +IOS-R6 +IOS-R7 +
   FLIPFOLLOW +#96 +#97).
3. Q11-CONSUME remainder (narrowed, UNCHANGED): e5-parse +
   h1-payload PINNED-class CLOSED; owed = u34-generalization
   (pack9 gaps 1-4) + H3 + 43B-source + u18-skew + BODY-
   erratum + L106-fix + per-vector-C + nSym + overflow +
   ib1 + U3/PAD1 + g6 + estimator + remainder. Enc moves on
   emission bytes only. N2N3 (audit-only, zero emission) +
   VERIFY (merge-verify, zero emission legs claimed) +
   IOS-R7 (roundtrip+parity, never arm census) +
   FLIPFOLLOW (decode-side replay) + #97 corroborate hold-
   while-generalizing.
4. SPEC-v3 adopt + audits (parent; D4; ADVANCED-HERE): N1-
   CLOSED (P13) + N3-CLOSED + N2-CODE-DONE (audit: 3/3
   bug-shapes MATCH + all-live-arms MATCH + 4-DIRECT-
   arms first-hand). Adopt owed on N2-GAP1-testlane +
   N4 + N5 (testlane-cite audit + R31-leg/next-audit +
   L106-fix). Residuals non-blocking: N1-MAP-bytes double-
   check + OBS-N3-1 cell + dead-hygiene + N2-comment re-
   pin + S3.13 behavioral re-proof. Blocks spec-final,
   never battery. v2-FROZEN STANDS. (P13-blocker-4 "N2-N5
   owed" NARROWED-to-N2-GAP1+N4+N5.)
5. LICENSE O1 (D1). Blocks any public tree. UNCHANGED.
6. L0-COMP ticket ruling + addendum (D2). Blocks e00/E1-
   closure claims; decoder-axis UNBLOCKED meanwhile.
   UNCHANGED.
7. NEXT-AUDIT FRESH (scope EXTENDED; A60 CLOSED never re-
   open; R57-CLOSED never re-open): OWNS P13-docket +
   N2N3-close-check (B4-code + B5-arms + GAP1-carry +
   OBS-N3-1-carry) + VERIFY-check (R1-R7 + B0/B1/B5 +
   B2-partial + T5-flag + gaps) + IOS-R7-green-check +
   FLIPFOLLOW-check (A10/S4 PORT-WINS + controls +
   relink-caveat) + #97-check + §3-pins-check + R60-F-
   disposed-check + R59-F5(a/b/c)-closed-check + M39-
   merge-DIRECT-check + enc-plan-check + R5/IOS-R5-
   DIRECT-check + hash-CLOSED/739 checks + C10-resolved-
   record-check + s313/hygiene notes.
8. H53 packet + DERIVATION promote (merger applies H38..H53;
   R31-row + R8-row BOTH satisfiable-post-supplement;
   add N2N3 + VERIFY + IOS-R7 + FLIPFOLLOW + #97 rows;
   H50-trim body line rides next body touch; H54-owns-
   next TBD-after-H53-files; stale-marks AT MERGE filed
   XWALL-R4-§3.6 + §6; XWALL checklist 1-8 + C1-C12 at
   lift, no-contact in force). ADVANCED.
9. M38-commit (D5) + portrepo freeze hygiene (M39 EXECUTED+
   VERIFIED: new freeze enc-0a4122e0 + dec-549d27ab; M38-
   commit question parent-owed; pack9-state enc never
   conflated with merge record; VERIFY confirms FROZEN
   bytes merged). ADVANCED (freeze moved M38->M39).
10. #53/#58 forged-vector cross-legs (STANDS through N2N3/
    VERIFY/IOS-R7/FLIPFOLLOW/#97: zero wrap probes
    anywhere; pool + adv legs NOT forged cross-legs; T5
    R-WRAP planned-UNRUN; FLIPFOLLOW oracle legs are
    replay-decider legs NOT forged legs; XWALL-C1 carries
    tension; R5 framing-oracle + API-gates NOT forged
    legs; U34-G4-explicit NOT oracle cross-legs; credit
    ONLY M23-T6-7/7; compverify-grade 7/7 + oracle
    cross-legs owed). UNCHANGED.
11. Q15-ROUND probe half AFTER-GREEN (SATISFIABLE NOW —
    GREEN landed; still OWED): gap-i + F4 + F3 + Q13-1B-
    WATCH + tc14 + skew-candidate; pack7-ask half CLOSED;
    T5 R-Q15R rider carries as wall-lift fallback ONLY-if-
    still-unrun. UNCHANGED.
12. R4/R5 sanitizer residuals (§3 sanitizer pins: B6 merged-
    tree re-round + R5-exec L0-L6 + byte-level 739 +
    goldens-if-lift + G2-OUT + LSan + time + M39 one-
    liner) + R3-residuals-7 + A49-F1-one-liner + F2-29-
    exact + F3-Linux/M9. Hash leg CLOSED (D7) + VERIFY-
    reproduced. EXTENDED (B6 now owed post-M39).
13. R1/R2/R3/R4/PINSET-DIRECT verdict-grade -> G19 REAL + G2
    banked (R2/R3/R4 triage-folded; R4 verdict-graded-R31-
    lane-state + BOTH-hashes-pinned + VERIFY-reproduced
    joins chain; R5-plan + M39 + VERIFY folds ride next-
    verdict; A51-DIRECT triage-fold still owed; R33b +
    R39-F5 ride). UNCHANGED.
14. Post-R11 confirmatory + §3-pins (T4-zero + T5-FROZEN-
    hygiene-pre-lift + q1-gate + L0[6]/Pass0/R16 + u32-fire-
    ENC + u18-cap pin-batch + L106-fix + (floor,cap) sweep
    + small-cap INFO + N4-note + N8/F2-note + N5-ceremony +
    second-vendor-twin + N1-MAP-bytes parent double-check
    (non-blocking) + N2-GAP1-testlane-cites (test-allowed
    lane) + OBS-N3-1 large-p2-p1 cell (verify lane) +
    S3.13 behavioral re-proof (battery lane) + VERIFY gaps
    (smoke-fresh + B3-R14 + B4-rig + B5-full + B6 + sweep
    re-run); IOS-R7 re-smoke triggers filed (merge notice /
    verdict-grade-intake / pin-batch-filing / coordinator-
    order; R7-fresh = latest proof); T5-EXTENDED staging
    at wall-lift per T5-§2/§4). EXTENDED.
15. Battery two-build -> G5 + R-130 breadth -> G14 (publish
    hard-blockers; G5 NARROWED decode-leg-DONE + §3-pin-4
    second-vendor-twin; all single-host27 clauses
    provisional until then). UNCHANGED.

Sequence: §3-PINS + NEXT-VERDICT (2) + NEXT-AUDIT (7) in
parallel post-GREEN (dockets now incl N2N3 + VERIFY +
IOS-R7 + FLIPFOLLOW + #97) -> H53/merger+XWALL-lift (8)
-> ENC-BATTERY grind (coordinator confirms, plan §0-§4;
M39 ALREADY merged pre-GREEN per sanction, T5-FLAG) ->
u34-bar -> v3-adopt (4, N2-GAP1+N4+N5) + license/L0
rulings (5,6) -> wall-audit W1-W7 -> publish. Q11 (3) +
Q15-probe (11, satisfiable) + R5-exec/B6 (12) + post-R11
(14) run parallel. M38/M39-commit (9) anytime parent-
side. G5/G14 (15) last. T5-EXTENDED stages at lift, never
gates supplement/battery.

## 6. Status lines (carry-forward, exact-wording)

- Publish? NO (11 GO + wall/iOS GO, 10 NO-GO, zero gate
  flips vs P13; advances: N2-code-done + N3-closed +
  IOS-R7-green + M39-executed+verified + FLIPFOLLOW-
  port-wins + #97-folded + G21-70/20 — verdict-grade
  rides supplement/next-verdict, recorded HERE).
- TWO: emission-partial-lane-CLOSED (covered-shapes 13/13
  IDENT + FULL-CLOSED + Q15-inputs-CONSUMED + P9/P10/P11/
  P12/P13-graded + A56/A57/A58/A59/A60-upheld + R57-
  carried, u34-generalization ZERO, verdict-grade owed;
  P0-blocker CLEARED-supplement) + H2/H3-parent-side +
  SPECAMEND-v3-parent-carry (COMPILED + ADOPT-WITH-NITS-
  N1+N3-CLOSED-N2-CODE-DONE-N2-GAP1+N4+N5-owed; adopt on
  N2-GAP1+N4+N5; blocks spec-final only).
- G8 holds lane-side (13/13 IDENT lane-CLOSED, verdict-grade
  owed; ordinal NOT re-asserted HERE per R59-F4(c) fold-
  count-basis wobble — R60-F5 STILL UNPINNED, pin-basis
  owed next full-verdict touch; N2N3/VERIFY/IOS-R7/
  FLIPFOLLOW/#97 add zero emission legs). G19 UP-pressure
  within red (R4 CLEAN verdict-graded-R31-lane-state +
  BOTH-hashes-pinned + VERIFY-reproduced + R5 one-liners
  FILED records-level; R5-exec + B6 + byte-739 owed).
- N5-phrase + POST-GREEN-SPLIT STAND (R31-INTAKE-FILED-PRE-
  GREEN; close-grade FIRED-supplement; §3-pins ride post-
  close follow-ups). #53/#58 STANDS. e00 LANE-OUT. R37-
  ERRATUM governs. G21-70/20-in-window (next touch re-
  declares; never cite 69-or-earlier as current mailbox /
  /19-or-earlier as current verdict-count).
- Supersessions HERE: P13-"N2-N5-owed" SUPERSEDED-by-N2-
  GAP1+N4+N5 (D4/blocker-4/checklist-spec; N2-code + N3
  DONE); P13-"zero-tree-movement-beyond-M38" SUPERSEDED-
  by-M39-EXECUTED+VERIFIED (new freeze enc-0a4122e0 +
  dec-549d27ab; blocker-9/checklist-portrepo); P13-never-
  cite-"M39-merged" SUPERSEDED-by-EXECUTED-record (filed+
  verified fact; grade still owed); P13-"RESMOKE11-M30-
  latest-iOS-proof" SUPERSEDED-by-IOS-R7-fresh (27/27 +
  27/27 on M39 tree); P13-"IOS-R6-latest" SUPERSEDED-by-
  IOS-R7-green; P13-"T5-flips-open" SUPERSEDED-by-
  FLIPFOLLOW-PORT-WINS (A10/S4 filed-ACCEPT corrected);
  P13-"#96-latest/file-ends-L4456/no-#97" SUPERSEDED-by-
  #97-FILED (file ends L4504, #98 absent); P13-G21-69/20-
  in-window STALE (70/20 latest); P13-"#97-declares-70/20-
  prediction" SATISFIED-EXACT; R57-"#96-ABSENT" MOOT-per-
  #96/#97-filed (timing, no fault); #96-"10/21"/"/19-
  count" STALE-per-supplement-FILED (timing, no fault);
  R12-OPIN/"u28-hedge" N/A (enc-lane history, no publish
  leg); R59-F5(a)(b)(c) CLOSED-carried; R60-F1..F6
  DISPOSED-carried; P11-67/19 + #95-68/19 + #96-69/19 +
  P13-69/20 STALE (70/20 latest).
- Second-hand ledger (DIRECT owed): R8-bodies + R55/A60-
  bodies + A59/R59-bodies + R31-body + T5/XWALL-R1-R3-
  bodies + R52/R53/R54/R56/R57 + P9/P10/P11 + SPECAMEND-
  R1 + R14-FLOOR/FULL + Q15 + R2/R3 + IOS-R4 + H52/H53 +
  #86-#96 (via P13/N2N3/VERIFY/IOS-R7/FLIPFOLLOW/#97
  folds ONLY). PUBLISH-R5 DIRECT fold still owed
  (second-hand via #67 only). A54-DIRECT still owed
  (second-hand via R51/#89 only). A51-DIRECT triage-fold
  still owed. A60 body DIRECT owed if challenged
  (verdict-folded-supplement, second-hand HERE). R14-
  FULL freeze record DIRECT owed if algorithm challenged
  (M39 §6 caveat; B3 re-run owed granted lane). V2-V3-
  MAP.md file bytes DIRECT owed (N1 residual parent
  double-check; content fully determined). M39-LOG/PLAN/
  RECONCILE bodies DIRECT owed if challenged (VERIFY-
  folded, second-hand HERE).
- Gaps: R59-F-remainder + R55/R56-F dispositions ride next-
  verdict/next-audit; R60-F5 count-basis pin rides next
  full-verdict; R5-exec + B6 + byte-739 + M39-one-liner
  rides parent/lane; N2-GAP1+N4+N5 adopt legs ride parent/
  spec-lane/test-lane; N1-MAP-bytes double-check rides
  parent (non-blocking); OBS-N3-1 cell rides verify lane;
  S3.13 behavioral re-proof rides battery lane; trivial-
  (c) ruling rides parent; ENC-grind rides parent sanction
  (coordinator confirms first); H54-owns-next TBD-after-
  H53-files; next-mailbox-#98 declares 71/20; #98 absent
  (file ends L4504, never cite #98).
- Never cite: publish-YES / P0-closed-bare (cite WITH
  campaign-pool + §3-pins qualifier) / TAIL-green-bare /
  regrind-waived / R8-pins-waived / N5-accepted-bare /
  second-vendor-done / G5-closed / 99%-bare / R4-closes-P0
  / R4-closes-G19 / R5-closes-P0 / R5-exec-green / B6-
  green / A58-closes-P0 / A59-closes-P0 / A60-closes-P0 /
  R31-closes-P0 / next-verdict-filed / v3-adopted / v2-
  superseded / SPECAMEND-closed / spec-final-closed /
  v3-graded-HERE / N1/N3-close-adopt / N2-closed-bare
  (HOLD on GAP1-testlane) / e00-closable / r43-is-e00 /
  69-or-earlier-as-current / /19-or-earlier-as-current-
  count / R8-graded-HERE-beyond-pool / P9-nit-open /
  sanitizer-closes-emission / hash-mismatch-as-fault /
  bare-8-hex-hash (algorithm-NAMED ONLY) / pack9-filed /
  enc-merged-bare (M39-executed+verified-record WITH
  grade-owed qualifier) / u34-closed / M38-committed /
  H53-filed / derivation-current-HERE / enc-battery-run /
  ENC-closed / contamination-waived / pre-GREEN-grind-
  unflagged (T5-FLAG-CONFIRMED always) / IOS-R7-re-smoke-
  waived-bare / IOS-verdict-graded / T5-run / T5-GREEN /
  A10/S4-filed-ACCEPT (PORT-WINS-corrected) / wall-lifted
  / merged-HERE / G8-ordinal-asserted-HERE / #98-cited /
  wrap-proven / inverted-P0-direction.
