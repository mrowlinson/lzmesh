# REFRESH20-NOTES.md — OPEN-FIXES refresh20 (M35-CLOSE: T3-T6 merged + AUDIT-R19 SOUND + SANITIZER-GO + R7-STAGED + MAILBOX-#23 + Q6-absent)

Date: 2026-09-17. Folds: DECISIONS M35 T1-T6 CLOSED (enc-u32 5735 + dec-c19
1767; T4 925/8 adjudicated intended flips; T5 178/178; T6 smoke PASS) +
CLAIMS-AUDIT-R19 (M35 SOUND, TC2 PROVEN-grade, B2 LIVE + 2 minor flags, r18
weakest-2 downgrade, S5.2 narrowed, TC2/B2-replay experiment) + SANITIZER-R1
GO (M34 DUT, 0 findings, F1/F2 lane nits) + STAGE-R7 STAGED-NOT-READY (pin
60080c8a first-recorded, provisional M35-checkpoint DUT, dry-run slice 0-6,
re-stage checklist) + GAPLOG-u6x (still FLUSH6 pre-code in-file; attempt-4
code-first brief-flagged ONLY, not visible) + verdict R15 latest (R16
ABSENT) + Q6-ANSWERS ABSENT (ENOENT, no round) + MAILBOX #22 SUPERSEDED +
#23 FOLDED + prior OPEN-FIXES + REFRESH19-NOTES. No .c read. No commits.

## Source-by-source delta

- M35 CLOSED FOLDED (was T1-T2 checkpoint): T3 build zero-warning; T4 unit
  925/8 over 34 (m24-u6q-dec 14/5 + m26-shaper12b-veto 21/3; other 32 green
  incl L0cap, B1-len 19/0, Q1-gate 20/0, Q1-skip 17/0, match-wrap 12/0,
  roundtrip); T4b selftest OK; T5 178/178 ALL-PASS transient (u32 5/5
  goldens x3 lane-EXACT + SELF/o-dec-p/oracle-IDENT/p-dec-o 15/15 x4 +
  flip cell [A14,X2,B14,Y1] n31 31B IDENT x3; c19 12/12 port-accept +
  12/12 oracle-accept byte-exact; o79 79B IDENT + 3 legs; freeze run22 +
  u28n39; vetoes RAW n+6 + V-exact COMP); T6 smoke PASS e05 oracle-live.
  8 FAILs = INTENDED flips, zero reverse (5 over-long-5B refuse->accept
  M23-class + 3 trailing-short veto RAW->COMP M30-class). DUT-becomes M35
  (HEAD: enc 5735/206343B + dec 1767). Pin flips OWED test-lane (m24 5
  ->accept-exact + m26 3 ->COMP-exact). Racer re-check at close: zero u6x
  bytes (log reads-only, 0 refs, mtimes stable).
- AUDIT-R19 FOLDED (was absent-ENOENT): M35 SOUND. T1 reads match lane
  logs verbatim; T5 legs adequate per M17/M28/M31 (3-leg + byte-ident +
  frozen controls on every golden); M23/M30 precedents applied to matching
  fact patterns; P0-non-growth PROVEN over pin suite + construction
  (single-arm accept-only + u32 LAST-routing), corpus-wide close owed at
  battery (declared, not hidden). TC2 PROVEN-grade (141/141 decoder-proof
  black-box + term legs RE-MEASURED + priors sound + no Q4b collision).
  B2 LIVE + FLAG-c19a (escape-31 over-long + u=254/255 boundary lane-side-
  only, merge point unlisted) + FLAG-c19b (tag-11 explicit legs implicit-
  only, green Q1 pins mitigate). Refresh18 weakest-2: 7/9 UPHELD;
  SPECAPPEND-R6 DOWNGRADED close->intake-only (applies NOW); Q5-absent
  VACATED (satisfied by R19 Q5-fold). S5.2 NARROWED (TC2/B2 record-only
  byte-compare added) but OPEN; TC2/B2-T5-REPLAY experiment QUEUED at
  wall-lift (~24 cells x4 legs <150 execs + freeze/o79; ANY nonident/
  refuse REFUTES load-bearing M35-T5 leg; extensions: escape-31 point +
  tag-11 forges + 12-cell TC2-sweep sample). Process: M35-without-u6x
  substantively safe (c19 touches neither Q1/B1, accept-only) -> triage
  RE-WORDS u6x-first row (see P0).
- SANITIZER-R1 FOLDED GO (M34 DUT f3b2fbd1/5158 + f1997067/1751): macOS
  ASan/UBSan build zero-warning + unit 933/0 over 34 (per-binary M34-
  identical) + strict re-run 34/34 clean; corpus 2082 cells 0 crash 0
  hits 0 mismatches (enc 320 ok; dec 860 ok / 902 refuse / 0 bad); Linux
  gcc-12 build + unit green, ASan/UBSan/LSan 33/34 (1 = F2 test-leak
  only); -pedantic zero warnings; libc-only symbols. F1 enc-lane LOW (2
  gcc-only -Wmaybe-uninitialized lenb[1..2], no runtime evidence); F2
  test-lane nit (20 leaks all tests/unit/test_roundtrip.c, zero port
  frames). Linux blockers NONE. Gaps: no MSVC/BSD/32-bit, gcc-12-only,
  no source-level Darwinism scan (wall). DUT predates u32/c19 -> re-run
  owed post-M35/M36.
- STAGE-R7 FOLDED STAGED-NOT-READY: rig cloned cmp 7/7 from R6; oracle pin
  60080c8a FIRST-RECORDED (R6 recorded none -> "new" = absence of prior,
  NOT drift; differs from FUZZDEC-R10 frozen 5bd4fef5, compare-only);
  pools/seeds SAME as R6 (77x776 = 59752 + adv 180); provisional DUT
  M35-CHECKPOINT 109720B d02535f3 (M35-T1 sizes, gates pending, u6x zero
  bytes — DRY-RUN-ONLY, not campaign DUT); dry-run slice 0-6 DONE
  5432/5432 rc=1 (ENC_DIFF 1586 vs R6 1664 = u27/u29/u30/u32 SHRINK
  visible; DEC_ZERO_ASYM 153 = pre-u6x M33-u6w over-refusal, expected
  staging signal, NOT triaged); wall 300.8s; cache-audit 112/112 held;
  harness smoke PASS. Campaign BLOCKED: M35-CLOSED now MET + u6x-merge
  OWED -> re-stage MANDATORY (rebuild + re-freeze + re-pin + re-smoke +
  rm round7/run dry-run shards + re-point probe.py PORT). Budget ~75-90
  min slice-by-slice + --resume; split 70-76 tail if storm kills.
- GAPLOG-u6x: NO NEW FLUSH in-file (still FLUSH6, 32 lines, ZERO hunks:
  reads done, repro heads probed, narrow plan drafted pre-Q5). Attempt-4
  code-first = BRIEF-FLAGGED ONLY, not visible in read lanes — Q5-
  consumption + HUNK1 state UNCONFIRMED in-file. Fold on flush.
  (MAILBOX-#23 section u6x-a4 agrees: file ends FLUSH6.)
- Verdict: REFRESH16 ABSENT (ENOENT); R15 latest carried (9/21 HOLD ~95%,
  G6/G16 down-in-red, G8 up-in-partial, §2/§3/§4 3-rounds-stale). No new
  verdict; re-grade owed after pins + R11 + R19.
- Q6-ANSWERS ABSENT (ENOENT, no round): Q6-OWED with Q5-open-1-6 + Q4b+
  scope (queryprobe lane).
- MAILBOX #22 SUPERSEDED (M35-checkpoint + refresh18 + SPECAPPEND-R7 +
  publish-R1 + perf-R4 + FLUSH6 + Q5-filed — all closed/superseded HERE by
  M35-close + audit-R19 + sanitizer + R7-stage folds) + #23 FOLDED
  (M35-closed + audit-R19 + Q5-fold + sanitizer-GO + R7-staged + triage-
  R19 + u6x-FLUSH6 intake; confirms #22-supersede chain + R19 staleness
  notes).
- TESTLANE-GREEN: NOT CLOSED. Brief asserted "testlane 8-pin re-pin green
  933/0 verified" in DECISIONS — NOT FOUND: M35 T4 record is 925/8 with
  flips OWED, no re-pin entry anywhere in file. Standing = RED-ON-PINS,
  cheapest close. Flagged, not folded.

## P0 update (mechanism-probed stands; u6x-code + R11 remain; M35 lands first)

- P0-Q1/B1/exclusion/REV-8: R19 mechanism-PROBED standing HOLDS (Q5(a)-(e)
  + FLUSH6 heads; 26 e00 ctx tables, 21 multitok-misfire, B2/B3 excluded,
  keyed predicate). No new P0 evidence this round; M35 c19 accept-only
  cannot grow P0 (proven over pins + construction per audit-R19).
- u6x-code: FILE state = FLUSH6 pre-code (reads done, narrow plan drafted
  pre-Q5, ZERO hunks). Attempt-4 code-first UNCONFIRMED in-file. Q5-
  consumption (59/75 ctx-keyed fill from (a), B1 tc==1+tok-pattern+L-form
  from (b) SUPERSEDING modes-first, keyed-conjunction predicate from (e),
  A5-trap) OWED-before-HUNK1 if not already done. Pass0 confirmatory +
  R16-probe still BEFORE first hunk (urgency RISING if a4 cut code
  without them).
- u6x-first row RE-WORDED per audit-R19: "Q1/B1-affecting dec merges need
  u6x first" (M35-without-u6x substantively safe: c19 verified intact-
  neither + accept-only; order rationale = don't bake un-narrowed Q1/B1).
  M36 (dec-u6x) still gated on u6x VERDICT. Never cite the old blanket
  order to flag M35.
- R11 still CRITICAL PATH post-M36 (0-new-rows gate + R10R1/R10R3
  regression + REV-8 8/8 re-close; same pools/seeds/pinned oracle; R10
  DUT=M33; M35 lands u32+c19 first). R19 census NOW UNBLOCKED post-M35
  (runnable; was waiting M35-close). R7 campaign waits M36 (re-stage
  mandatory; M35-close precondition MET).
- Bake warning STANDS + A5-trap (never bake L0[6] one-hot; merge un-
  narrowed gates = bake 47 refuses).

## Counts

- Closed this refresh20: 7 (M35 T3-T6 CLOSED merge-grade; AUDIT-R19 SOUND
  folded; SANITIZER-R1 GO folded; STAGE-R7 staged-not-ready folded;
  MAILBOX-#22 superseded + #23 folded; Q6-absent confirmed no-round;
  REFRESH16-absent confirmed R15-latest) + R19-bundle ROLLED to R20-bundle.
- New/updated this refresh20: P0 row UPDATED (file-FLUSH6 vs brief-a4 gap
  flagged; Q5-consumption owed-if-not-done; u6x-first re-worded; R11
  critical path; R19 unblocked) + M35 row CLOSED (was checkpoint T3-T6
  owed) + M36 row UPDATED (sole merge-pending; T5 mandatories + c19a/c19b
  extension legs) + testlane 8-pin row NEW (m24-5 + m26-3 flips owed; G2
  red-on-pins; cheapest close) + R19 UPDATED (runnable post-M35) + R11
  UPDATED (post-M36, critical path stands) + R7 UPDATED (staged-not-ready,
  pin filed, re-stage checklist, campaign owed post-M36) + Q6-owed NEW
  (Q5-open-1-6 + Q4b+ scope) + u33-Huffman QUEUED (packer-core -> u33
  lit-only n52..64 per census attack order; after R19) + TC2/B2-T5-replay
  extension + sanitizer F1/F2 follow-up + R20-bundle rollover.
- Open: 26 (R19 24 -1 M35-closed +1 testlane-pins +1 Q6-owed +1 u33-queued):
  1 P0 (mechanism-probed / u6x-code / R11-owed) + 1 P1 (ZA-415 remainder;
  REV-8 predicate-answered re-close-owed-post-narrow inside P0); split-
  deciders 2 (Pass0 confirmatory + R16-probe narrowed); intake 1 (IOS-R2
  PENDING-direct); audit-owed 2 (S5.2-gap/T5-replay-EXTENDED + G4-stale);
  encoder docket 5 (E1-remainder + E2c-floor + E-B2-general + ENC-PARITY +
  u33-Huffman-queued; TC2 merged); test-pins 1 (8-pin flips owed, red-on-
  pins); merges-pending 1 (M36 dec-u6x post-VERDICT); rerun bundle R20;
  models lump (R-002/R-100/Q26/U9-beyond/U15-G4LONG/G8/R-015-mech/R-116/
  dup-slot/S4.4-C-NEW1/U25-HUF/j==0/U27-REM9-live/g2b-reverse/rem<9-
  analogs/U23-TOKREPEAT-watch/wider-trail+NARROWED/QE-modes+wording-fixed/
  tag-11-REFUTED/N-regime-Q5-corrected+L4-basis/Q4b+-followups/S5.7c-L1-
  DENIED-M34/U32-TC2-MERGED/c19-MERGED/u6x-FLUSH6-file-a4-unconfirmed/Q5-
  ANSWERED-abcdef/R-081-partial/audit-R17-split-PROBED/Pass0-confirmatory/
  R10-books/R18-books/audit-R18-split+label/S5.2-gap/T5-replay-EXTENDED/
  publish-B1-B10/R19-runnable/perf-R4-MUSTs/Q5-open-1-6/Q6-owed/u33-queued/
  testlane-8pin-owed/audit-R19-SOUND/sanitizer-R1-GO/R7-staged-60080c8a/
  SPECAPPEND-R6-intake-only/Q5-absent-vacated/R-081-partial; R12C/D closed,
  F5-moves reclassified, OVH/LENORD refuted, TOKREPEAT done, E2c-floor
  live, U29-labels CLOSED-out, U30-TC1 CLOSED-out, u6v-B1 refuted out,
  QB-closed-untestable out, Cand-A-DEAD out, k11-REFUTED out, s313-CLOSED
  out, REV-8-closed-leg out, R16-probe narrowed-IN, IOS-R2-GO out-to-
  intake, A5-one-hot REFUTED out); batch-7 (+publish-R2 feeder).

## Ranking rationale (P0 u6x-code TOP; testlane pins cheapest; M36+R11 critical path; R19 runnable; R7 staged)
Decoder is P0: mechanism PROBED (R19 standing holds, no new P0 evidence);
M35 c19 provably cannot grow P0 (accept-only + intact-neither). u6x file
state is FLUSH6 pre-code with brief-flagged a4 unconfirmed — first
confirmed flush decides whether Q5-consumption + Pass0/R16 pre-gates ran
before HUNK1. M36 (dec-u6x post-VERDICT) + R11 re-fuzz (47/47 + 8/8 re-
close + 0-new-rows) decide the P0. REV-8 8/8 closure stays binary-proven-
but-UNSAFE (re-close owed AFTER narrowing). ZA-415 persists P1. #53/#58
forged-vector stays merge-proof-only. Testlane 8-pin flips are the
cheapest close overall (925/8 -> green, zero code risk); G2 stands RED-ON-
PINS until then, and 933/0-green talk is stale (M34-baseline).
Encoder second, TC2 merged: M35 T5 ran stronger-than-expected (15/15
IDENT incl R1/R2); R19 census is NOW RUNNABLE post-M35 (flips? R-class? 0
other rows vs R18 M34-frozen?). Packer-core re-owed after TC2 per census
order, then u33 lit-only n52..64 queued. E1 net unmeasured until R7 post-
clean-dec.
Proof bundle third (testlane pins + M36 + R11 critical-path + R19 runnable
+ R7 staged + COMP-R10 fold + Pass0 + R16-probe + T5-replay-extended +
wrap + M12 + o79-guard + pins + C-NEW1 + primes-defs; sanitizer-R1 GO filed
M34-DUT, re-run owed post-M35/M36). Models fourth. Perf/docs batch last
(+publish-R2 feeder: promote only after B1-license + B5-GO-verdict;
perf-R4 enc-2x PASS filed, oracle MUSTs unverified).
Re-rank u6x/u32/c19b/Q1: u6x = P0-REMEDY coding (file FLUSH6 pre-code,
brief-a4 unconfirmed, Q5-consumption owed-if-not-done; M36 depends on its
VERDICT); u32 = CLOSED-PROVEN merge-grade (PROVEN-grade lane + 178/178
merge, ident stronger than expected); c19b = CLOSED-PROVEN merge-grade
(B2 LIVE + 2 minor flags c19a/c19b; o79 true-bytes closed at merge);
Q1 = MECHANISM-PROBED (ctx tables live, code narrow owed, bake bakes 47
refuses).

## Reruns owed (verify lanes, not triage)

1. Testlane 8-pin flips (CHEAPEST, test lane): m24-u6q-dec 5 -> accept-
   exact over-long-5B pins + m26-shaper12b-veto 3 -> COMP-exact D1-family
   pins -> G2 re-green 925/8 -> green. DUT=M35. Zero code risk (M23/M30
   adjudicated).
2. COMP-R19 u32 TC2 census post-M35 — NOW RUNNABLE (was waiting M35-close):
   TC1-style flips? R-class legs? 0 other rows move vs R18 DUT=M34
   baseline? R18 132-flip + TRAIL/R12CD pins are the frozen compare.
   DUT=M35.
3. M36 dec-u6x merge (after u6x VERDICT; sole merge-pending): Q1 ctx-narrow
   per Q5(a)+(d) + B1 tc==1 re-gate per Q5(b) + predicate per Q5(e); o79-
   guard + tag-11 + REV-8 re-close MANDATORY at T5 (M31 lesson); q1-gate
   pin review; c19a/c19b extension legs cheap-queue (escape-31 point +
   explicit tag-11 forges). DUT-becomes M36.
4. FUZZDEC-R11 post-M36(u6x) — CRITICAL PATH (0-new-rows gate + R10R1/R10R3
   regression + REV-8 8/8 re-close + 422-mut triage + R9R1/R9R2 lineage;
   same pools/seeds/pinned oracle; R10 DUT=M33; M35 lands u32+c19 first;
   doubles as P0-close proof).
5. Fullbattery-R7 post-clean-dec — STAGED, campaign owed post-M36 (E1 drop
   incl u27+u29+u30+u32 + TC1/TC2 flips + E2b-640/E2c-108 HEAD counts +
   TRAIL 96 + g2b E1 growth + E2a ceiling hold; decode-0 MUST hold = Q1/B1
   safety re-gate; s313 already closed Adv-0; R6 DUT=M28c stale). RE-STAGE
   MANDATORY per checklist (M35-close precondition MET, u6x-merge owed;
   dry-run shards pre-u6x must NOT mix into campaign; re-point probe.py
   PORT). R7-on-M35 = enc-census-only, dec still P0 — FLAG, not campaign.
6. Audit-R17 Pass0 parse-audit, CONFIRMATORY (verify lane, no build): parse
   259 e00 added rows + 21-valid tc census (multitok tc>1? 26-ctx census
   vs Q5 tables?). Q5 prediction CONFIRMED-or-refined. Runs BEFORE u6x
   first hunk (urgency RISING if a4 cut code without it). Pass1 (1 build,
   only if Pass0 inconclusive): B1-SKIP-only redrive 259+21.
7. Audit-R16 Q1-misfire probe, NARROWED complementary (run with Pass0): QA
   frozen oracle-accept tag-11 blobs + R8R1/s01 control to M33 port
   decoder (<50 decodes, no oracle). Misfire-existence already proven on
   R10 heads + Q5 equivalents; R16 still decides QA-blob legs + round-2
   multi-block/Huffman.
8. COMP-R10 fold (implied ran; u23 census compverify-grade; cite nothing
   beyond R11/R12/R13/R14/R17/R18 restatements until folded; verdict10
   graded R10 direct — triage still owes fold).
9. T5-REPLAY at wall-lift, EXTENDED (audit-R18 + audit-R19 experiments):
   TC1-replay (6 goldens x4 legs ~72 execs + freeze) + TC2/B2-replay (5
   TC2 goldens + flip cell + 5 c19 forges, ~24 cells x4 legs <150 execs +
   freeze/o79). Predict 18/18 TC1-ident + 18/18 TC2-ident at pinned sizes
   + 12/12 both-accept + cross-legs exact. ANY nonident/refuse REFUTES
   the load-bearing M34-T5 / M35-T5 legs. Extensions: escape-31 over-long
   + u=254/255 point (c19a) + explicit tag-11 forges (c19b) + 12-cell
   sweep-flip oracle-accepts samples (TC1 + TC2).
10. S5.2 battery at wall-lift: sweep-132 (TC1) + sweep-126 (TC2) oracle-
    confirm (E1 re-baseline) + TRAIL/R12CD oracle re-compare on M35+ DUT +
    R12CD lane-exact inputs (GAPLOG-u27 out-of-wall). Nothing sweep-level
    citable as S5.2 until then (gap NARROWED by TC2/B2 record-only, still
    OPEN).
11. Wrap-probe rerun with updated offsets (79B 3-block frames) + oracle
    cross-legs (closes #53 forged-vector + #58 u6r legs beyond merge-proof;
    R18 also no wrap coverage).
12. M12-62879/80 re-probe vs 3-block frames (CLI rc vs byte-exactness;
    enc/fuzz lanes).
13. R-R15 discriminating cell (§G-2) + R-116 dual-fault battery (NO wrap-
    adjacent shapes until C-NEW1 ruled).
14. D-B7 positive boundary probe (audit #14) + Huffman-emit cell + oracle
    cross-decode (audit #28) + Q26 collision cell + F §2 MTF vector + A2
    quiet-rig rerun + Linux LSan/ASan + HUF-bearing dec rate (perf-R4 GAP)
    + sanitizer F1 (enc-lane -Wmaybe-uninit triage) + F2 (test-lane
    roundtrip-leak fix) + sanitizer re-run post-M35/M36 (all still owed).
15. U23-TOKREPEAT watch (unobserved; R12B zero COMP/COMP non-ident,
    R12+R13+R14+R17+R18 add zero; R17 discovery gap/lead/xyz families
    silent) + u21/u23 rem<9 analogs (sibling-owned; u23 n29 golden needs
    re-proof if gated; u27 carries its own U27-REM9 live).
16. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/M6/M7 controls as CR
    battery) + D-G1..D-G4 coordinator application to SPECFINAL-v2 + Q1
    family-gating rule (QA P1-UNSAFE: (i)/(ii) s01-scoped or dropped;
    coordinator-owned; P0-urgent, Q5 tables are the evidence base) + S5.7c
    L1-ticket (e01 take-point lane ticket; DENIED for M34 per R18, stays
    lane-owned, oracle-side arbitration) + S5.2 conformance-battery spec
    (audit-R18 T4).
17. o79-leg guard (M31 lesson): multi-block L0 legs (self + oracle-cross on
    TRUE o79 79B/62880B) + tag-11-shape legs (QA) mandatory for every dec
    merge; M36 must run both + REV-8 re-close legs.
18. Test lane: 8-pin flips NOW (item 1) + trailing-short + TC1 unit/battery
    pins (pin-able NOW vs M32 202/202 + R17 96/96 + M34 279/279) + R10-shape
    pins (469 shapes unit-blind; pin vs R10R1/R10R3 + added_r10.log valid
    list) + TC2-shape pins post-M35 (pin-able vs M35-T5 + u32 1721-probe
    record) + m31-q1-gate 20/0 REVIEW (s01-scope, must not bake the refuted
    universal; A5 adds: must not bake L0[6] one-hot) + idx-8B rule check
    for N-rule consumers + n39-shape pins (M28 green-but-blind note
    carried).
19. Primes definitions (coordinator): r0l/r3c/x8vo shape bytes or claim-set
    pointer + "R12EF+R13 legs per c19" definitions (R18 re-check BLOCKED;
    proxy is NOT confirmation).
20. Q6 round (queryprobe lane; Q5 answers P0-mech, NOT these): Q5-open-1-6
    (T=0-outside, S7-L0[8]-FULL, 09-led-59B, 01-led-N7, true-R10-bytes via
    Pass0-lane, L0[6]-boundary) + higher-u onset formula (u>26) + C2-vs-C4
    HUF texture mechanism (S5.5 bits>=8n per-substream) + Q4d L4-vs-context
    basis + H1/H2 confound split (dc=0 vs dc=1) + outpos-shift + abc-pin +
    59B/75B multi-context + R-081 bisection + tag-11 round-2.
21. u33-Huffman queue (enc lane, after R19 census): packer-core round first
    (census attack order), then u33 lit-only n52..64 e01/e05/e09 (NOT
    e00-n43 lane-out) per Q4a/R-081 pins.
22. IOS-R2 direct fold (when file lands in read-allow; intake-only until
    then; agree-cells-only blind spot needs absolute pins next round).
23. G4 GO-STALE qualifier (verdict lane, with next re-grade; audit-R18 T2
    flag: smoke corpus PROVEN blind like G2).
24. Publish-R2 (after B1-license + B5-GO-verdict; refresh on R11+R19+R7
    verdicts + M35 tail; feeds B8/B9).

## Traps (do NOT regress)

- M35 CLOSED: enc 5735/206343B + dec 1767. T4 925/8 = INTENDED flips (5
  M23-class + 3 M30-class), zero reverse. T5 178/178 transient record-
  only (zero files kept); never cite beyond record-only (TC2/B2-replay
  owed). S5.9.a: u32 byte-identity NOT claimed lane-side (merge measured
  stronger: 15/15 IDENT).
- G2 RED-ON-PINS (925/8); never cite 933/0-green (M34-baseline stale).
  Testlane re-pin is NOT in DECISIONS (brief claim unfounded); flips owed.
- u6x file = FLUSH6 pre-code (ZERO hunks); a4 code-first brief-only,
  unconfirmed. Never cite u6x code cut / Q5-consumed until a flush lands
  in-file.
- M35-without-u6x SAFE (c19 accept-only, Q1/B1 verified intact); u6x-first
  row = "Q1/B1-affecting dec merges need u6x first". Never cite the old
  blanket order to flag M35. M36 = dec-u6x post-VERDICT (sole pending).
- R11 DUT currency: R10 DUT=M33; M35 (u32+c19) lands FIRST; R11 runs post-
  M36(u6x) same pools/seeds/pinned oracle. Never cite R11 as post-M35.
- R19 = u32 TC2 census post-M35 (NOW RUNNABLE). R7 campaign post-clean-dec
  (M36), not post-M35 — R7-on-M35 is enc-census-only, FLAG it.
- SPECAPPEND-R6 = intake-only PENDING-direct (audit-R19 downgrade); Q5-
  absent VACATED (satisfied R19). Never cite R6-appendix as closed-proof.
- R7 oracle pin 60080c8a FIRST-RECORDED (no drift baseline exists); it
  differs from FUZZDEC-R10 5bd4fef5 (different artifact, compare-only).
  Dry-run DUT (M35-checkpoint 109720B) is NOT campaign DUT; dry-run shards
  must NOT mix into campaign results.
- Sanitizer-R1 DUT=M34 (pre-u32/c19); GO does not cover M35 bytes — re-run
  owed post-M35/M36. F1/F2 lane-owned follow-up, not port defects.
- S5.2 NARROWED (TC2/B2 record-only byte-compare added) but OPEN; sweeps
  (TC1-132 + TC2-126) + TRAIL/R12CD re-compare still owed. Never cite
  sweep-level as S5.2.
- Split is mechanism-PROBED (Q5 tables + FLUSH6 heads); NEVER cite
  "mechanism-unprobed" (stale) or bare "26 Q1 / 21 B1" without the Q5-
  table basis. Pass0 confirmatory + R16-probe narrowed; both still owed
  pre-hunk.
- Q5 answers P0-mechanism ONLY; never cite Q5 for Q4b+/Q6 (higher-u/
  texture/L4/H1-H2/outpos/abc-pin still owed) or for true-R10-bytes
  (oracle-native equivalents, every base RT-verified; true bytes need
  Pass0 lane).
- Never bake L0[6] one-hot (A5 REFUTED: NONZERO in s01ctx); never bake
  Q1-as-is or B1-as-is (bakes 47 valid-refusals). Q1-59/75 plan is
  FILLABLE from Q5(a) — never cite "59/75 OPEN" as blocking u6x.
- REV-8 8/8 closure is binary-proven but UNSAFE; re-close owed AFTER
  narrowing or the proof voids. Never cite closure as safety. Keyed
  predicate (e) is the gate spec, not a proof.
- Never cite R18 "TC1-CONFIRMED" unqualified; use audit-R18 T1 label
  (TC1-PROVEN port-side, goldens oracle-recorded, sweep oracle-owed).
- Never cite "0 refutes" without port-side-only qualifier.
- Never cite M34-T5 / M35-T5 oracle legs beyond record-only (zero files
  kept; systemic M32-T5 same practice, load-bearing for the labels, not
  merge-specific fault).
- Never cite R18 as S5.2 conformance (gap CONFIRMED T4, narrowed R19).
- Never cite IOS-R2 GO as direct-measured (intake-only until direct fold).
- c19 PRE-side is FLUSH4-carried, not re-measured at FLUSH6 (white-box +
  V-zaout carried); FLUSH6 adds G_OVL flip leg + 1721/0 no-regress corpus.
  Never cite FLUSH6 as full PRE/POST re-proof. c19a/c19b minor flags open.
- G2 925/8 + G4 1232/0 GREEN-but-PROVEN-BLIND to R10 shapes (469/469
  unpinned until R10-shape pins land); never cite unit/smoke-green as
  over-fire evidence. G4 needs GO-STALE tag.
- R6 DUT=M28c (M27-green + u24/u26): enc ceilings only, dec says nothing re
  merged Q1/B1; never cite R6 counts as HEAD state.
- E2b +181 RESOLVED as style-delta exhaust (audit-R16); never cite as
  defect or regression (S5.7c ticket is arbitration, not a bug; DENIED for
  M34 per R18).
- 129/185 R14 style deltas + 56 both-valid: S5.9.a both-valid, count-
  neutral; never cite as defects.
- 35B u25 pin BANNED (oracle-refuted; oracle emits 32B); cite M28 T5b 32B
  pin only.
- F5/bandext moves = IDENTITIES post-R13 (never cite as E2b->E1 growth);
  only g2b reverse remains a both-valid move.
- R10-numbers ban: COMP-R10 fold owed; cite nothing beyond R11-R14/R17/R18
  restatements until fold runs (FUZZDEC-R10 IS folded; COMP-R10 is a
  different round).
- u6v-B1 REFUTED (M31 o79 misfire); B1-narrow HOLDS o79 (M33 20/20) but its
  single-shape safety generalization is FALSIFIED (R10 51 fams); Q1-carry
  REALIZED-HAZARD (R10 over-fire measured).
- Q1 s01-only scoping rule (QA P1-UNSAFE); tag-11 universal + N=1-gate
  REFUTED outside s01.
- s313 CLOSED on battery (R6 Adv-0 via M23 u6r); no spot re-probe owed; QC
  boundary + QD confirm stand oracle-side.
- R17 IS the TRAIL census (R15/R16 numbers skipped/absent); R18 is the TC1
  port-side census; R6/R7 are fullbattery rounds (R7 staged post-clean-
  dec); R19 is the TC2 census (runnable post-M35).
- QB closed-untestable (capped, LOW-VALUE); Cand-A DEAD (spec-illegal +
  measurement-dead); k=11 REFUTED as minimal (true minima Q4a).
- QE "emit-0x40-freely" ALWAYS carries ACCEPTED-not-byte qualifier.
- Primes + R12EF/R13-legs UNDEFINED in-wall (BLOCKED; proxy clean is NOT
  confirmation; R18 re-confirms).
- #53/#58 STANDS through R6/R17/R10/R18 (merge-proof-only credit;
  compverify-grade + cross-legs owed).
- M34-T5 279/279 + R18 336/336 are DIFFERENT proofs (merge oracle-recorded
  vs compverify port-side); never conflate counts across them. M35-T5
  178/178 is a third proof (merge oracle-recorded, record-only).
- SPECAPPEND-R6 is second-hand via MAILBOX-#20 + intake-only per audit-R19
  (no file in allow); direct fold owed when the file lands. SPECAPPEND-R7
  folded DIRECT at R19.
