# REFRESH17-NOTES.md — OPEN-FIXES refresh17 (R10-P0 FOLD + AUDIT-R17 + u6x/u32/c19b + verdict-r15f1 + Q4 + MAILBOX-#19)

Date: 2026-09-17. Folds: FUZZDEC-R10 (FAIL-REGRESSION P0: 423->884 = +469
-8; REV-8 8/8 CLOSED + 422 MUT + 47 VALID refused, first valids R2-R10)
+ FLUSH4-triage + added_r10.log (26 e00 51/59/75 + 21 e05/e09/e01 26-55B,
books exact) + CLAIMS-AUDIT-R17 (P0 CONFIRMED, split DOWNGRADED <=26-Q1/
>=21-B1 mechanism-unprobed, REV-8 UPHELD, Q3 LOOSE-compatible, M33-T5
CONSISTENT) + GAPLOG-u6x turn-1 (remedy IN-PROGRESS, reads pending) +
GAPLOG-u32 Task-1R (storm-resume + Q4-read + c19b-note) + GAPLOG-c19b
FLUSH5-held (DONE-but-UNVERDICTED, no new flush) + DECISIONS M33+M34
(restatement via r16: 933/0 + 20/20 o79-ident + 279/279 18/18 ident) +
verdict REFRESH15-NOTES FLUSH1 (PARTIAL: R10+AUDIT-R17+base only) +
Q4-ANSWERS (r16-carried pins, no new round) + MAILBOX tail #18/#19
(#19: R10-P0 + AUDIT-R17 + M34 + Q4 + R16 + R14 + u6x/u32/c19 + IOS-R2
GO second-hand) + prior OPEN-FIXES + REFRESH16-NOTES. No .c read.
No commits.

## Source-by-source delta

- FUZZDEC-R10 FOLDED (ran, M33 DUT port 6f40761e, oracle 5bd4fef5 pinned
  R2-R10, harness md5 628aef4e R2-R10, 107520 muts + 2240 valid =
  109760 pairs ~222k execs): FAIL-REGRESSION P0. Findings 423->884
  (+469 NEW, -8 closed). REV 8->0 CLOSED 8/8 (all e00, byte-ident R9
  vectors -> both-refused, closure 8/8 + preview 8/8 + campaign 0 REV
  triple-agree; R9R1 now o=ref/p=ref). ZA 415->884 = 837 MUT + 47
  VALID (carried 415/415 byte-stable moved 0; added 422 MUT e00 233 /
  e05 93 / e09 88 / e01 8, ops append+dup 282/422 header-preserving
  family-driven, 51 fams touched 47 incl valid base; added 47 VALID
  e00 26 / e05 10 / e09 10 / e01 1 = FIRST valid-row findings R2-R10).
  DIFF 0, crash/nondet 0. Books exact 27318+81558+884=109760
  (both-ok -469 = new refuses, both-refused +8 = REV closes). R10
  attribution: 26 e00 51Bx13/59Bx8/75Bx5 = Q1 over-fire (Q3 P1-UNSAFE
  realized); 21 e05/e09/e01 26-55B non-Q1 = B1 reject-leg over-fire.
  Legs: Q1 LIVE+closes but OVER-FIRES (26V+233M); B1 FIRES but OVER-
  FIRES (21V+~189M); B2/B3 comments-only zero delta; o79 narrow
  UNPROBED (pools lack multi-block-L0, defers M33 T5). Repros live
  o=ok/p=refused: R10R1 e05 valid 26B / R10R2 e05 mut m37 / R10R3 e00
  valid 51B. R9R2 still ZA (accept leg unlanded, c19-lane). Lane
  action: P0 rework (Q1 regime-narrow per Q3 QA L0[8]+L0[4,5,6]; B1
  re-gate on 21 valids; re-fuzz same pools/pinned oracle). Unit 933/0
  BLIND to all 469 shapes (fuzzdec is the gate that caught it).
- CLAIMS-AUDIT-R17 FOLDED (adversarial, R10+FLUSH4+added_r10.log + R9
  + Q3 + u6v/u6w + DECISIONS + REFRESH15): T1 comparability PASS +
  1 LOW blemish (pools/seeds/harness/oracle pinned; dec M33-
  corroborated; enc mtime 11:05:37 predates u30 11:18 = M34-claim
  inconsistent enc-side, dec-verdict-NEUTRAL via R9 null-delta
  enc-immateriality; aggregate TypeError = pre-existing trailing-
  DIFF artifact, verdict sections print before, triple-corroborated;
  no R10 rebuild-repro statement, minor gap). T2 counts EXACT split
  DOWNGRADED: 26 lengths exact 51/59/75, 21 none in {51,59,75},
  arithmetic exact; Q3-match LOOSE-but-compatible (Q3 measured 51B
  runs100/ab100 only, 59/75 open-caveat; R10 spans ~15 fams Q3 never
  probed = class-prediction not instance-match); no per-row arm
  evidence either side + gates selector-agnostic (Q1 = huf+dc0+len,
  B1 = bo==fo+noHuf+dc0+tok+L, fires ANY selector incl e00) ->
  split = <=26 Q1 / >=21 B1, shape-consistent, mechanism-unprobed.
  M33-T5 single-shape (zeros-100) B1-safety-pin generalization
  FALSIFIED across 51 fams (no contradiction: different shapes). T3
  REV-8 8/8 UPHELD binary-proven (triple-agree + wire + +8 book;
  sub-leg A1-N vs A2/A3-L0 unmeasured, no downgrade; closure real
  but unsafe = IS the P0 point). T4 422-mut coherent UPHELD (splits
  exact; e00 55.2% mut vs 55.3% valid cross-check = common header
  mechanism; 233-shape-membership UNVERIFIED: added_r10.txt outside
  read-allow, NOT refuted). T5: P0 CONFIRMED / REV-8 CONFIRMED /
  469+422 CONFIRMED / M33-T5-o79 CONSISTENT (R10 claims UNPROBED).
  u6x bake warning: bake Q1/B1 as-is = bake 47 refuses; MUST re-close
  REV-8 AFTER narrowing or 8/8 proof voids. Refutation experiment
  (weakest = selector-split): Pass0 parse-audit 259 e00 rows no-build
  (any B1-arm match refutes all-Q1) + Pass1 B1-SKIP-only redrive
  259+21 (any e00 flip-to-accept reassigns to B1). Cost 1 build +
  280x2 redrives. ADOPTED (replaces audit-R16 <50-decode probe, which
  R10 realization SUPERSEDES at scale).
- GAPLOG-u6x turn-1 FOLDED (P0 remedy IN-PROGRESS, storm-guard flush,
  reads pending): plan = (1) read R10 + Q3-regime + base; (2) narrow
  Q1 per Q3-QA N-regime table (ACCEPT 26 e00 valids, refuse REV-8);
  (3) re-gate B1 off 21 valids (keep proven intent); (4) lane-decoder
  proof 47/47 ACCEPT + 8/8 re-close + o79/L0cap/422-spot + freeze
  c19/u6w-priors + compile + VERDICT-or-partial. c19 FROZEN. Attempt1
  killed pre-flush per brief; this retry is turn-1+. CRITICAL PATH:
  u6x -> M35 -> R11 re-fuzz. Audit-R17 Pass0 runs BEFORE rework bakes
  split assumptions.
- GAPLOG-u32 Task-1R FOLDED (storm-resume, non-final): REUSED 100%
  hunks 1-4 + Task-5 compile (u32 section @4807+ present, seam
  intact). Q4 READ (was ENOENT at Task-1): TC2 litc<=10 stays non-HUF
  side, no shape change. c19b note: FLUSH5 FINAL present, NO ##
  VERDICT (SECONDARY owed: re-run B2 checks + VERDICT-or-defect, no
  dec edits). NEXT: Task-3 decoder-proof + Task-4 + VERDICT (M36
  candidate; packer-core re-owed after TC2 per census order).
- GAPLOG-c19b HELD (no new flush since FLUSH5): B2-leg DONE ALL-OK
  (6757/4461 checks, 255x3 flips out-exact, no-new-refuse holds,
  compile clean) but UNVERDICTED (no ## VERDICT line; M34 T1 HELD
  M31-precedent). Cheapest dec close has MOVED: M35 now BLOCKED on
  u6x-verdict (dec merge order = u6x first, c19 VERDICT-line folds
  into M35; o79-guard + tag-11 legs mandatory at T5).
- DECISIONS M33+M34 RESTATED via r16 (tail beyond M30 not re-read,
  storm budget; r16 read direct): M33 CLOSED dec-u6w 1751/62622B
  (933/0 exact-baseline, L0cap PASS, 20/20 o79-ident, smoke 1232/0;
  first dec merge in 7 rounds; T5 s01-only per audit-R16; Q1-as-is
  live hazard now REALIZED by R10). M34 CLOSED enc-u30 TC1 5158/
  186981B (933/0 exact, 279/279 18/18 ident, R1/R2 RE-MEASURED
  transfer-flag CLEARED, smoke 1232/0; c19 HELD-no-verdict).
- Verdict REFRESH15-NOTES FLUSH1 FOLDED (PARTIAL, storm guard): R10
  P0 + AUDIT-R17 + REFRESH14-base (9/21, ~96%, §2/§3/§4 3-rounds-
  stale) read direct; PENDING M34-tail/Q4/iOS-R2/refresh16/u6x/
  mailbox + re-grade + percent + closes + gates. Triage does NOT
  pre-empt verdict re-grade (G16/G6 pressure noted, numbers owned
  by verdict lane).
- Q4-ANSWERS CARRIED (no new round; r16 pins stand): Q4a minimal-HUF
  table + 43B MINIMAL + single-symbol NEVER-HUF + k=11 REFUTED; Q4b
  R=k+1 flips + litc14 onset + texture-dependence; Q4c H2 STRICTER
  + litc EXACT-gate; Q4d L4 {10,01} REFUTES Q3 pin-10; Q4e text-HUF
  L5==L9 + seq-RAW-x4. Followups owed (higher-u, texture mechanism,
  L4 basis, H1/H2 confound, outpos-shift, abc-pin, 59B/75B).
- MAILBOX #18/#19 SUPERSEDED HERE (#18: M34-CLOSED + Q4 + AUDIT-R16
  + u32-inflight + c19-HELD + R14/R15 fold — all closed/superseded
  by M34-close + Q4/audit-R16 + u32-1R + c19-held HERE; #19: R10-P0
  + AUDIT-R17 + M34 + Q4 + R16 + R14 + u6x/u32/c19 + IOS-R2 —
  folded HERE except IOS-R2 which is second-hand below).
- IOS-R2 GO FOLDED second-hand via #19 (NOT direct: no file in read-
  allow): M34 DUT 558/558 sim + 558/558 host, zero drift/warnings,
  minos/imports frozen, +6 syms = u29/u30. Blind spot: u29/u30/u6w
  new shapes no absolute pins (agree-cells only) — pins owed next
  round. Grade: GO-reported, direct-fold owed when file lands.

## Counts

- Closed this refresh17: 9 (FUZZDEC-R10 leg FOLDED ran FAIL-
  REGRESSION P0 423->884 +469/-8; REV-8 8/8 CLOSED-binary triple-
  agree re-close-owed-post-narrow; CLAIMS-AUDIT-R17 FOLDED P0-
  confirmed split-downgraded REV-8-upheld; audit-R16 Q1-misfire
  probe SUPERSEDED by R10-realization + audit-R17 Pass0/1; u6x
  turn-1 intake FOLDED remedy-in-progress; u32 Task-1R FOLDED
  resume+Q4-read+c19b-note; verdict-r15-FLUSH1 FOLDED partial;
  IOS-R2 GO FOLDED second-hand via #19; G2 note HOLDS 933/0 but
  PROVEN-BLIND to R10 shapes) + MAILBOX-#18/#19 SUPERSEDED +
  R16-bundle ROLLED to R17-bundle.
- New/updated this refresh17: P0 row (R10 47-valids over-fire TOP:
  <=26-Q1/>=21-B1 mechanism-unprobed + u6x-remedy pending + R11
  re-fuzz owed critical-path + M35 blocked on u6x-verdict + REV-8
  re-close owed post-narrow + bake warning) + Pass0/1 split-
  experiment row (replaces R16 probe: Pass0 parse-audit 259 e00
  no-build BEFORE rework + Pass1 B1-SKIP redrive 280x2 if needed)
  + Q1-gating row UPGRADED into P0 (was P1 TOP live-hazard; hazard
  REALIZED) + REV/ZA pair row SPLIT (REV-8 closed-binary leg out,
  ZA-415 persists P1) + M35 row UPDATED (was c19-cheapest-close;
  now u6x-first c19-folds-in) + u32 row UPDATED (1R: Q4-read clean
  + c19b-secondary note) + G2 row UPDATED (green-but-proven-blind;
  R10-shape pins NEW test-lane item) + R17-bundle rollover (R11
  post-M35 critical path; R7 waits clean dec; R18 running; COMP-
  R10 fold still owed; wrap; M12; o79-guard; pins; C-NEW1; primes;
  M36-owed) + #53/#58 tension STANDS (R10 also no wrap rerun).
- Open: 20 (was 19: +1 P0 R10-over-fire TOP +1 Pass0/1 experiment
  -1 R16-probe superseded; Q1-gating P1 absorbed into P0 net-0;
  REV-8 closed leg inside pair row net-0): 1 P0 (R10-over-fire /
  u6x-remedy / R11-owed / M35-blocked) + 1 P1 (ZA-415 remainder;
  REV-8 closed-binary re-close-owed-post-narrow); encoder docket 4
  (E1-remainder + E2c-floor + E-B2-general + ENC-PARITY; E2a out,
  u21/u23/u24/u26/u27/u28/u29/u30 out, TOKREPEAT out, u25-35B out,
  E2b out, F5/bandext out, R1/R2 out, TC1 out); 0 test-pins red
  (933/0 green-but-proven-blind; TC1/trailing/R10-shape pins +
  q1-gate review owed, not red); 1 merge-pending (M35 u6x-first,
  c19-folds-in after VERDICT); 1 rerun bundle (R17); models lump
  (R-002/R-100/Q26/U9-beyond/U15-G4LONG/G8/R-015-mech/R-116/dup-
  slot/S4.4-C-NEW1/U25-HUF/j==0/U27-REM9-live/g2b-reverse/rem<9-
  analogs/U23-TOKREPEAT-watch/wider-trail+NARROWED/QE-modes+
  wording-fixed/tag-11-REFUTED/N-regime-key+L4-basis/Q4b+-
  followups/S5.7c-L1/U32-TC2-gaps+1R/Q4e-classes/R-081-partial/
  audit-R17-split/Pass0-1-experiment/R10-books; R12C/D closed,
  F5-moves reclassified, OVH/LENORD refuted, TOKREPEAT done, E2c-
  floor live, U29-labels CLOSED-out, U30-TC1 CLOSED-out, u6v-B1
  refuted out, QB-closed-untestable out, Cand-A-DEAD out, k11-
  REFUTED out, s313-CLOSED out, R16-probe SUPERSEDED out, REV-8-
  closed-leg out); batch-7.

## Ranking rationale (P0 TOP u6x-remedy; R11 critical path; R7 waits clean dec; R18 running; gate green-but-blind)
Decoder is P0: R10 proves M33 merged gates over-refuse 47 oracle-
accepted valids (first in R2-R10) + 422 muts across 51 families;
audit-R17 confirms counts and closure but downgrades the split to
<=26 Q1 / >=21 B1 mechanism-unprobed (gates selector-agnostic, no
per-row arm evidence) with Q3-match loose-compatible. Q1-live-hazard
is REALIZED (not hypothetical). Cheapest split-decider = audit-R17
Pass0 parse-audit (259 e00 rows, no build) BEFORE u6x rework bakes
split assumptions; Pass1 B1-SKIP redrive only if Pass0 inconclusive.
u6x remedy (Q1 regime-narrow per Q3 QA + B1 re-gate + 47/47 ACCEPT +
8/8 re-close proof) is THE critical path: M35 dec merge BLOCKED on
u6x-verdict (c19 VERDICT-line folds into M35, no longer standalone
cheapest); R11 re-fuzz post-M35 (0-new-rows gate + R10R1/R10R3
regression + REV-8 re-close) decides the P0. REV-8 8/8 closure is
binary-proven but UNSAFE (same gates over-fire); re-close owed AFTER
narrowing or the proof voids. ZA-415 persists P1 (carried byte-
stable; accept leg = c19-lane). M33-T5 o79 20/20 stands (R10 claims
UNPROBED, consistent) but its single-shape B1-safety generalization
is FALSIFIED — the narrow holds o79, the gate misfires elsewhere.
#53/#58 forged-vector stays merge-proof-only (R10 also no wrap
rerun — tension STANDS). G2 933/0 GREEN but PROVEN-BLIND to all 469
R10 shapes (pins owed, incl new R10-shape pins).
Encoder second, docket = E1-remainder + E2c-floor (unchanged): u30
TC1 merge-PROVEN (M34 279/279 18/18 ident, R1/R2 re-measured);
u32 TC2 Tasks 1/2/5 + 1R wired + compile green + Q4-read clean
(Tasks 3/4 + VERDICT owed; M36 candidate; packer-core re-owed
after). Huffman re-scope stands (Cand-A DEAD, k=11 REFUTED, Q4a
pins, u33 n=52..64, R-081 PARTIAL). E1 net unmeasured until R7
post-clean-dec (drains u27+u29+u30, grows g2b only). E-B2 seq/text
structural remainder (Q4e classes measured).
Proof bundle third (R11 critical-path + R7 waits-clean-dec + R18
running + COMP-R10 fold + Pass0/1 + wrap + M12 + o79-guard + pins
+ C-NEW1 + primes-defs; unit 933/0 GREEN-but-blind). Models fourth
(+audit-R17-split/Pass0-1/R10-books/u32-1R, R16-probe/REV-8-leg
out). Perf/docs batch last.
Re-rank u6x/u30/u32/c19b/Q1: u6x = P0-REMEDY in-progress (turn-1,
reads pending; next dec merge M35 depends on its VERDICT); u30 =
CLOSED-PROVEN merge-grade (strongest TC1 close); u32 = IN-PROGRESS
Tasks-1/2/5+1R (TC2 wired, Tasks-3/4 + VERDICT owed; M36 candidate);
c19b = DONE-BUT-UNVERDICTED (B2-leg ALL-OK, VERDICT line folds into
M35); Q1 = REALIZED-HAZARD (merged as-is, R10 over-fire measured,
narrow-per-regime owed).

## Reruns owed (verify lanes, not triage)

1. FUZZDEC-R11 post-M35(u6x) — CRITICAL PATH (0-new-rows gate +
   R10R1/R10R3 regression + REV-8 8/8 re-close; same pools/seeds/
   pinned oracle; R10 DUT=M33; doubles as P0-close proof).
2. Fullbattery-R7 post-clean-dec, re-baselined — WAITS FOR u6x/M35
   (E1 drop incl u27+u29+u30 + TC1 flips + E2b-640/E2c-108 HEAD
   counts + TRAIL 96 + g2b E1 growth + E2a ceiling hold; decode-0
   MUST hold = Q1/B1 safety re-gate; s313 already closed Adv-0;
   R6 DUT=M28c 6x-stale enc + pre-u6w dec).
3. COMP-R18 u30 census on M34 DUT — RUNNING/OWED (TC1 flips byte-
   ident vs LIVE oracle? R-class legs? Q1-gated dec legs? 0 other
   rows move vs R17 DUT=M32 frozen?).
4. COMP-R10 fold (implied ran; u23 census compverify-grade; cite
   nothing beyond R11/R12/R13/R14/R17 restatements until folded;
   verdict10 graded R10 direct — triage still owes fold).
5. Audit-R17 Pass0 parse-audit (verify lane, no build): parse 259
   e00 added rows (Huffman? dc0? len? bo==fo? tok? L-range?).
   ANY B1-arm match -> split REFUTED, row reassigns to B1. Runs
   BEFORE u6x rework. Pass1 (1 build, only if Pass0 inconclusive):
   B1-SKIP-only redrive 259+21, any e00 flip-to-accept reassigns.
   Cheapest split-decider; supersedes audit-R16 probe.
6. Q4b+ followups (queryprobe lane): higher-u onset formula (u>26)
   + C2-vs-C4 HUF texture mechanism (S5.5 bits>=8n per-substream)
   + Q4d L4-vs-context basis + H1/H2 confound split (dc=0 vs dc=1)
   + outpos-shift + abc-pin + 59B/75B multi-context.
7. Wrap-probe rerun with updated offsets (79B 3-block frames) +
   oracle cross-legs (closes #53 forged-vector + #58 u6r legs
   beyond merge-proof; R10 also no wrap coverage).
8. M12-62879/80 re-probe vs 3-block frames (CLI rc vs byte-
   exactness; enc/fuzz lanes).
9. R-R15 discriminating cell (§G-2) + R-116 dual-fault battery (NO
   wrap-adjacent shapes until C-NEW1 ruled).
10. D-B7 positive boundary probe (audit #14) + Huffman-emit cell +
    oracle cross-decode (audit #28) + Q26 collision cell + F §2 MTF
    vector + A2 quiet-rig rerun + Linux LSan/ASan (all still owed).
11. U23-TOKREPEAT watch (unobserved; R12B zero COMP/COMP non-ident,
    R12+R13+R14+R17 add zero; R17 discovery gap/lead/xyz families
    silent) + u21/u23 rem<9 analogs (sibling-owned; u23 n29 golden
    needs re-proof if gated; u27 carries its own U27-REM9 live).
12. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/M6/M7 controls
    as CR battery) + D-G1..D-G4 coordinator application to
    SPECFINAL-v2 + Q1 family-gating rule (QA P1-UNSAFE: (i)/(ii)
    s01-scoped or dropped; coordinator-owned; now P0-urgent) + S5.7c
    L1-ticket (e01 take-point lane ticket, audit-R16).
13. o79-leg guard (M31 lesson): multi-block L0 legs (self + oracle-
    cross on TRUE o79 79B/62880B) + tag-11-shape legs (QA) mandatory
    for every dec merge; M35 must run both + REV-8 re-close legs.
14. Test lane: trailing-short + TC1 unit/battery pins (pin-able NOW
    vs M32 202/202 + R17 96/96 + M34 279/279 — cheapest close
    overall) + R10-shape pins NEW (469 shapes unit-blind; pin vs
    R10R1/R10R3 + added_r10.log valid list) + m31-q1-gate 20/0
    REVIEW (s01-scope, must not bake the refuted universal) +
    idx-8B rule check for N-rule consumers.
15. Primes definitions (coordinator): r0l/r3c/x8vo shape bytes or
    claim-set pointer + "R12EF+R13 legs per c19" definitions (R17
    re-check BLOCKED; proxy is NOT confirmation).
16. Merges owed: M35 dec-u6x FIRST (after u6x VERDICT; c19 VERDICT-
    line folds in; B2-leg DONE, no-new-refuse holds; o79-guard +
    tag-11 + REV-8 re-close mandatory at T5) + M36 enc-u32 (after
    Tasks 3/4 + VERDICT; TC2 wired, compile green).

## Traps (do NOT regress)

- R10 DUT=M33 dec-u6w (enc M34 immaterial dec-only; enc-mtime blemish
  dec-verdict-neutral); R10 says NOTHING re u30-emission or c19.
- Split is <=26 Q1 / >=21 B1 mechanism-unprobed (audit-R17); NEVER
  cite "26 Q1 / 21 B1" as measured (selector-split vs selector-
  agnostic gates; no per-row arm evidence). Q3-match is LOOSE-
  compatible (class-prediction, not instance-match).
- REV-8 8/8 closure is binary-proven but UNSAFE; re-close owed AFTER
  narrowing or the proof voids. Never cite closure as safety.
- Baking Q1-as-is or B1-as-is bakes 47 valid-refusals (audit-R17
  warning); M35 must NOT merge un-narrowed gates.
- G2 933/0 GREEN but PROVEN-BLIND to R10 shapes (469/469 unpinned);
  never cite unit-green as over-fire evidence.
- R6 DUT=M28c (M27-green + u24/u26): enc ceilings only, dec says
  nothing re merged Q1/B1; never cite R6 counts as HEAD state.
- E2b +181 RESOLVED as style-delta exhaust (audit-R16); never cite
  as defect or regression (S5.7c ticket is arbitration, not a bug).
- 129/185 R14 style deltas + 56 both-valid: S5.9.a both-valid,
  count-neutral; never cite as defects.
- 35B u25 pin BANNED (oracle-refuted; oracle emits 32B); cite M28
  T5b 32B pin only.
- F5/bandext moves = IDENTITIES post-R13 (never cite as E2b->E1
  growth); only g2b reverse remains a both-valid move.
- R10-numbers ban: COMP-R10 fold owed; cite nothing beyond R11-R14/
  R17 restatements until fold runs (FUZZDEC-R10 IS folded here;
  COMP-R10 is a different round).
- u6v-B1 REFUTED (M31 o79 misfire); B1-narrow HOLDS o79 (M33 20/20)
  but its single-shape safety generalization is FALSIFIED (R10 51
  fams); Q1-carry REALIZED-HAZARD (R10 over-fire measured).
- Q1 s01-only scoping rule (QA P1-UNSAFE); tag-11 universal + N=1-
  gate REFUTED outside s01.
- s313 CLOSED on battery (R6 Adv-0 via M23 u6r); no spot re-probe
  owed; QC boundary + QD confirm stand oracle-side.
- R17 IS the TRAIL census (R15/R16 numbers skipped/absent); R18 is
  next; R6/R7 are fullbattery rounds (R7 owed post-clean-dec).
- QB closed-untestable (capped, LOW-VALUE); Cand-A DEAD (spec-illegal
  + measurement-dead); k=11 REFUTED as minimal (true minima Q4a).
- QE "emit-0x40-freely" ALWAYS carries ACCEPTED-not-byte qualifier.
- Primes + R12EF/R13-legs UNDEFINED in-wall (BLOCKED; proxy clean is
  NOT confirmation).
- #53/#58 STANDS through R6/R17/R10 (merge-proof-only credit;
  compverify-grade + cross-legs owed).
- IOS-R2 GO is second-hand via MAILBOX-#19 (no file in allow); direct
  fold owed when the file lands. Never cite as direct-measured.
