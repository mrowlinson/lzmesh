# PUBLISH-R16 — publish-prep round 16 (NO; R14LEGS + R7 + #98 folds; P15-in-flight scope)

Date: 2026-09-17. Basis (FIRST-hand IN-WALL HERE): PUBLISH-R14.md
full (P14: NO-11/21-zero-flips-vs-P13 + TWO + 15-blockers +
D1-D7 + W1-W7 + N2-code/N3-close + IOS-R7-GREEN + VERIFY +
FLIPFOLLOW-PORT-WINS + #97-folded + G21-70/20 + file-ends-
L4504-no-#98) + M39-R14LEGS.md full (B3-CLOSED-recorded:
IDENT-13/13 + WATCH-2/2 + GOLDEN-7/7 + ENC-18-admissible-
GREEN + h6-disposition + neutral-corollary) + SANITIZER-
R7.md full (B6-CLOSED-recorded: merged-tree EXEC leg-set-B +
0-hits + 0-warnings + 934-EXACT + 1232/0 + 1.6M-anom-0) +
MAILBOX.md tail (#98 L4506-4553 direct, file ends L4553,
#99 absent). SCOPE: P15 IN FLIGHT (not read, out-of-allow;
delta vs P14 ONLY; P15-DIRECT owed next; never grade-vs-
P15-HERE). Everything else carried SECOND-HAND via P14/
R14LEGS/R7/#98 folds ONLY; DIRECT owed at NEXT-VERDICT /
NEXT-AUDIT. No .c read. No commits.

Verdict: Publish? NO. 11 GO + wall/iOS GO; 10 NO-GO; ZERO
gate flips vs P14 (advances recorded HERE, graded THERE):
B3-CLOSED-recorded + B6-CLOSED-recorded + B4-rig-gap-
CLOSED-second-hand + #98-INTAKE-folded + G21-71/20. Tree
UNMOVED (M39 freeze HOLDS + RE-CONFIRMED: enc 0a4122e0 +
dec 549d27ab). TWO STANDS (zero emission legs HERE).

## 1. Delta vs P14 (fold-by-fold)

- R14LEGS (merge-lane, DIRECT HERE): B3 CLOSED-recorded
  (P14-VERIFY B3-NOT-VERIFIED SUPERSEDED-by-close-record;
  grade rides next-verdict/next-audit). DUT: enc 262577B
  sha256-0a4122e0-EXACT recomputed-HERE (B0 re-confirmed
  read-only, zero delta vs M39-LOG FREEZE); port_cli merged
  7dcf41ed == m39work/post used as-is no rebuild; pre
  4685bac2 = M38-sources behavioral stand-in for R14
  ios_golden_cli d055b234 (same sources, build bytes
  differ — recorded never silent). IDENT-13 13/13 (merged
  @e01 == oracle bytes, rc0 x26 silent x26; 11 floor-HOLD
  zero-regress + e5/h1 CLOSED; all-13 sha12 == oracle pins
  incl d06-23B/f1-29/f2-32/f3-49/f4-25/r43-30/d8-36/d9-42/
  t5a-57/t5b-84/h6-84/e5-80/h1-402). WATCH-2 2/2 CLOSED
  (e5-80 FULL-MATCH u33-2-token + h1-402 FULL-MATCH u35-
  L1-HUF; pack8 hold-keys SUPERSEDED-by-IDENT). GOLDEN-7
  7/7 MATCH (6/7 md-sha corroborated; t5b JSON-sha
  33deeada... pinned EXPLICITLY per L106 erratum, asserted
  == sha256 filed OUT bytes; 65-char typo VOID never
  cited). ENC-18 18/18-admissible GREEN-by-evidence: as-
  run theory-(b) 15/18 + 3 h6 MISS-by-design (merged 84B
  sha-ffdbbf4f == ORACLE vs pre 516B RAW sha-55a08765;
  pack8 PMAX56 arm, pre-merge port PMAX32-era; same class
  as M39-LOG C5d 75 deltas; NOT regression); h6-exclusion
  proof (R14 Block-4 passed 18/18; h6 floor 84B COMP vs
  M38-CLI 516B RAW → h6 ∉ R14's 6, QED); neutral-set
  corollary 27/27 IDENT (d06,f1-f4 15 cells + r43,d8,d9,
  t5a INFO 12 cells × e01/e05/e09, rc0/silent/
  deterministic; ANY admissible-6 → 18/18); non-neutral
  deltas designed+oracle-validated (t5b/e5 pack8/9, h6
  pack8, h1-e01-only u35-e01-gated). No T1 (zero delta vs
  pins; merged-vs-pre deltas == oracle = designed pack8+
  pack9 per C5d). No other bar touched (B3 legs only).
  Gaps: R14 exact-6 naming out-of-wall (covered 27/27
  neutral; re-run cell if parent names non-neutral 6th);
  ios_golden_cli stand-in nuance; B1/B2/B4/B5/B6 not this
  lane; pack8/floor keys superseded/recorded never re-
  observed; MAILBOX over-read (runner paged L480/1200/
  1700/2400/4000/4340/4500 hunting EOF; leg semantics ex
  #89 match M39-PLAN §1 exactly; no LZMESH contact;
  parent adjudicates).
- R7 (sanitizer-lane, DIRECT HERE): B6 CLOSED-recorded
  (P14-VERIFY B6-NOT-RUN SUPERSEDED-by-close-record;
  grade rides next-verdict; G19 UP-pressure evidence,
  verdict owns grade). EXEC-COMPLETE leg-set-B on merged
  tree. R4-CLEAN lane-state STANDS; merged-tree sanitizer
  now DIRECT (never via lane-state alone). DUT re-pin OWN:
  enc 262577B/7413L sha1-29b69ff9 + sha256-0a4122e0 EXACT
  + cmp-IDENTICAL vs r4work/enc_r4.c (B0 reproduced);
  dec 70901B/1928L 549d27ab EXACT; staged DUT STAGE-CMP-
  IDENTICAL; G7-N/A leg-set-B (merged DUT own pin; byte-
  coincidence frozen-pack9 noted, parity measured-not-
  assumed); clang 21.0.0 arm64-darwin27. L0 build exit-0
  ZERO warnings (ASan+UBSan, R3/R4 method; portrepo src
  NEVER written, mtime-proof; fuzz harness rebuilt on
  merged enc, port header by design per M39 C3; -Ishim
  first-attempt failure recorded+corrected). Suites: unit
  934/0/20/6 EXACT vs M39 post (34 bins, 0 FAIL, 0
  sanitizer reports); selftest OK 1232 + sabotage FAIL-
  as-expected; smoke PASS 1232/0 236.1s wall, 0 hits
  (matches M39 post 1232/0 exactly); B-contam 0 DEC rows
  GREEN; B-diff VACUOUS-green (zero delta, full-parity
  fuzz covers instead, never claimed diff-scoped). Fuzz:
  seed-low-bit-IGNORED property FOUND+remediated (dup
  legs REDONE distinct evens; dup runs kept-in-total
  excluded-from-distinct, never silent double-count);
  final 4×400K seeds-4/8/6/10 exit-0 anom-0; totals 1.6M
  distinct + 800K dup-superseded + 60K probes = 2.46M
  execs, crashes-0 anom-0 reports-0; parity vs R4 bar-
  level never count-identical. Findings: sanitizer-hit
  set EMPTY; NO-NEW-EVIDENCE (this round only). Gaps:
  G1 OPEN/CARRIED (no golden leg, wall not lifted); G2
  OPEN OUT-OF-SCOPE; G3 time-EXTENDED-here + scratch
  STILL OWED; G4 OPEN/CARRIED (no Linux; leaks twins NOT
  run); G5 CLOSED-records STANDS (both-algorithms re-
  pinned); G6 HOLDS; R6-L2/L4/L5 NOT RUN (brief-scoped 4
  tasks; ride R8/next-sanitizer).
- #98 (mailbox, DIRECT HERE, NEW vs P14 #97-latest):
  R58-FORMAL 2+6+0 (A61+P13 DIRECT-FIRST + R6/VERIFY/
  TWOBUILD/FLIPFOLLOW/#96/#97 intake; open 28→28; P0
  0→0; G21-70/20-in-wall; R58-owns-OPEN-NEXT) + A61-
  SOUND-FILED (R56 + A60 + supplement-basis upheld; 0
  faults; F1-F6 INFO; R57-observed-only-never-graded;
  A61-CLOSED) + P13-CLOSED (NO-11/21-zero-flips + TWO-
  NARROWED + 15-blockers + D1-D7 + W1-W7 + N1-second-
  hand + XWALL-R4-second-hand + IOS-R6-second-hand;
  P13-body DIRECT-held-via-P14, grade rides NEXT-
  verdict) + R6-intake (PLAN-ONLY + SPLIT-CLOSED-records
  + one-liner-FILED + R5-G5-CLOSED + byte-reconcile-
  RETIRED + G7-NEW + exec-SCOPED-A/B + zero-execs-NO-
  CLAIM; R6-RECORDED; R5-exec-SUPERSEDED) + VERIFY-
  intake (B0-CONFIRM + B1-CONFIRM* + B2-PARTIAL + B3/B4-
  NOT-VERIFIED + B5-file-CONFIRM + B6-NOT-RUN + T1-T4-
  NO-FIRE + T5-FLAG-CONFIRMED; RECORDED; B3/B6-NOT
  positions SUPERSEDED-by-R14LEGS/R7-HERE, timing-no-
  fault) + TWOBUILD-intake second-hand (rig-PASS-a/b +
  934/0/20/6-IDENTICAL + pins-194/194 + 0-warnings +
  B4-proxy-CONFIRMED + one-vendor-ceiling; RECORDED;
  B4-rig-gap-CLOSED-second-hand; second-vendor-§3-pin-4;
  body-DIRECT owed if challenged) + FLIPFOLLOW-intake
  (A10/S4-PORT-WINS + corrected + controls + drift;
  RECORDED; NOT Q15 legs) + #96/#97-FOLDED (value-
  verify DONE both EXACT: 69-mailbox + 70/20; counts-
  stale timing-no-fault; never re-fold). 11/21 HOLDS
  (P13 NO-11/21 zero-flips); P0-0 HOLDS; publish stays
  NO; no full-GREEN. G21-71/20-DECLARED (#98 +1 mailbox;
  #97-70/20-VERIFIED-R58-EXACT; P14-"#98-declares-71/20"
  SATISFIED-EXACT; R58-predict SATISFIED-EXACT; diffs
  71-70=1/71-69=2/71-68=3/71-67=4 exact; value-diff-
  preferred). UP-pressure within 11/21-HOLD (G8 + G19 +
  G5-NARROWED + iOS + spec-axis; verdict owns). Next-
  round list 1-12 (TAIL-RETIRED; §3-pins TOP; full-
  docket next-verdict; R59-triage; v3-N2-N5; R1-R5-
  DIRECT; iOS-residue; Q15-satisfiable; A62-next-audit;
  H53; publish-NO; carries). #99 absent (file ends
  L4553); next mailbox owns #99 (declares 72/20).
- P15 SCOPE NOTE: P15 in flight, out-of-allow, NOT folded.
  Delta vs P14 ONLY. P15-DIRECT owed next round (plus
  any IOS-R8 / verdict / audit legs it carries — never
  assumed HERE).

## 2. Decisions owed (owner/parent — nothing decided HERE)

- D1 LICENSE (G20, blocker-11 lineage): UNCHANGED. O1 ruling
  still owed (choice + header/attribution + third-party
  notices). Blocks spec-final + any public tree.
- D2 L0-COMP ticket (coordinator, UNBLOCKED decoder-axis,
  addendum owed): UNCHANGED + corroborated. e00 LANE-OUT
  (RAW n+6) until ruled; addendum gaps (i)-(iii) + Q6 still
  owed (P10-D2 verbatim via P11/P12/P13/P14). R14LEGS/R7/
  #98 zero L0 contact (posture-CORRECT). Enc-plan e00-E1-
  4515-EXACT-expected tripwire carries.
- D3 N5 acceptance ceremony (parent/owner): UNCHANGED, pins
  sharpened. "N5 demonstrated, acceptance-owed" ONLY;
  ceremony scorer-side. §3-pins ride post-close follow-ups,
  never re-opening.
- D4 SPEC-v3 compile + adopt (parent/spec-lane): UNCHANGED
  (P14-ADVANCED stands: N1+N3-CLOSED + N2-CODE-DONE).
  Adopt owed on N2-GAP1-testlane + N4 + N5 ONLY. Zero
  spec legs HERE (R14LEGS = re-green, R7 = sanitizer,
  #98 N1-second-hand converges with P14-DIRECT-N1). v2
  FROZEN until close. Never cite v3-adopted / v2-
  superseded / SPECAMEND-closed / spec-final-closed.
- D5 M38 commit (parent): UNCHANGED + RE-CORROBORATED.
  M39 freeze HOLDS (R14LEGS B0 recomputed EXACT + R7 DUT
  re-pin BOTH-algorithms EXACT). Parent owns commit/carry
  (M38-commit vs M39-tree-commit); lanes never invent
  repo. XWALL-R4 checklist-1 carries (T5-FLAG recorded).
- D6 L106-t5b-typo fix (parent/doc-lane): UNCHANGED +
  corroborated. R14LEGS GOLDEN-7 pins t5b JSON-sha
  EXPLICITLY per erratum (65-char VOID never cited).
  Adopt-N5 carries.
- D7 R4/R5 hash reconcile (lane/parent): CLOSED-carried +
  REPRODUCED-x2 (R14LEGS B0 + R7 §0 BOTH-algorithms EXACT
  on merged bytes; T3 cannot fire). BOTH pins on ONE byte
  string (sha1-29b69ff9 + sha256-0a4122e0, 262577B/7413L);
  DISTINCT-HASH-BASIS. Cite rule: algorithm-NAMED ONLY.
  R5-exec re-pins OWN DUT still (now R6-scoped second-
  hand). Verdict-immune, merge-bar-immune, never-a-fault.

## 3. Artifact checklist (publish tree inputs)

- spec-v3? UNCHANGED from P14 (COMPILED+ADOPT-AUDITED+N1+
  N3-CLOSED+N2-CODE-DONE, not shippable; adopt owed N2-
  GAP1+N4+N5; v2 FROZEN bible). Gaps unchanged.
- portrepo? M39-MERGED+VERIFIED + RE-CONFIRMED (tree
  UNMOVED). Enc 262577B/7413L BOTH-pins-EXACT (R14LEGS
  B0 recompute + R7 §0 re-pin); dec 70901B/1928L
  549d27ab-EXACT intact; unit 934/0/20/6 (R7 re-greened
  under sanitizers, counts EXACT); smoke 1232/0 (R7
  under-sanitizer corroboration; native-fresh still
  verify-lane-owned). Pack9-state testlane enc is R14
  DUT, NOT merge record — never conflate. M38/M39-commit
  parent-owed (D5).
- DERIVATION? STAGED through H52, merger-owned. H53-owns-
  next ADVANCED (+R58 +R14LEGS +R7 +#98 rows queue; P14
  queue + R58-folds + B3/B6-close + TWOBUILD-second-hand
  + A61/P13/R6 + #98-intake; additive H38..H53; packet
  unfiled). H54-owns-next TBD-after-H53-files. Promote =
  merger applies H38..H53 post-merge; NO direct claim in
  any packet row HERE. H50-trim body-one-liner owed next
  body touch. Stale-marks AT MERGE filed (XWALL-R4 §3.6
  + P14/P16 supersessions §6).
- battery pins? TAIL-GREEN + §3-pins-owed + B3/B6-CLOSED-
  recorded. TAIL bar CLOSED-campaign-pool (P14-carried;
  TAIL-RETIRED + POST-GREEN-SPLIT-FIRED). B3 legs join
  pin chain (IDENT-13/13 + WATCH-2/2 + GOLDEN-7/7 +
  ENC-18-admissible; t5b JSON-sha pinned; h6-disposition
  + neutral-corollary; grade rides next-verdict). B4-rig-
  gap-CLOSED-second-hand (TWOBUILD via #98: rig-PASS +
  194/194; DIRECT owed; second-vendor-§3-pin-4). B5 still
  file-level (full TAIL pins NOT re-run). B2-PARTIAL
  (smoke-fresh owed; R7 smoke is sanitizer-lane not B2-
  fresh). ENC-untouched baseline stands (M38-era); post-
  M39 ENC-baseline RE-CENSUS owed; contamination-
  NEGATIVE holds (R14LEGS T1-NO-FIRE + R7 B-contam).
  ENC-PLAN STAGED post-M39 (unchanged). Pin batches OWED:
  P14 list + R6-exec pins + R7-fuzz-shape pins (if
  verdict wants) + named-6th-cell re-run (only-if parent
  names non-neutral 6th).
- T5-PLAN? STAGED plan-only + FLIPS-PORT-WINS-recorded
  (P14-carried) + #98-corroborated (flips NOT Q15 legs;
  decode-0-stays-closed). Unchanged plan; grade rides
  next-verdict/next-audit.
- XWALL? STAGED merge-prep round-4 (P14-carried) +
  #98-carries (C10-RESOLVED-record + C12-NEW framing).
  Merge owns wall-lift. Grade rides next-verdict/audit.
- sanitizer pins? B6-CLOSED-recorded-HERE (R7 DIRECT:
  merged-tree bar GREEN-recorded: 0 hits + 0 warnings +
  934-EXACT + 1232/0 + 1.6M-anom-0 + B-contam-clean +
  B-diff-vacuous; R4-CLEAN lane-state STANDS with sha1-
  cite-rule; merged-tree never via lane-state alone) +
  R5-exec-SUPERSEDED-by-R6-scoped (second-hand via #98;
  R6 PLAN-ONLY + SPLIT-CLOSED + one-liner-FILED + G7 +
  exec-SCOPED-A/B) + R6-exec-OWED (leg-set-A/B, parent-
  sanction-per-leg-set; DIRECT owed). M39-one-liner
  SATISFIED-record (R7 §0 BOTH-algorithms; next-touch
  still one-liner). Residuals owed: R6-exec + scratch +
  API-gates + leaks + goldens-if-lift + byte-739 (R6-L4)
  + G2-OUT (u34) + LSan-Darwin-blind + R3-residuals-7 +
  A49-F1-one-liner + F2-29-exact + F3-Linux/M9.
- iOS pins? UNCHANGED (IOS-R7-GREEN stands: post-M39 3-
  slice-0warn + verify-PASS + 27/27 + 27/27; verdict-
  grade DIRECT owed; u32-fire-ENC + u18-cap owed;
  CAVEAT-A/B OPEN; sim-only). P15-may-carry-IOS-R8
  unknown (P15 in flight, never assumed). iOS-DROPS-OUT
  STANDS.
- docs? STALER. G21-71/20 adopted (#98-declared; P14-70 +
  #98-71 COMBINED-HERE = 71/20 EXACT; mailbox-leg diffs
  71-70=1/71-69=2/71-68=3/71-67=4 exact; value-diff-
  preferred; P14-prediction SATISFIED-EXACT; R58-predict
  SATISFIED-EXACT). #97-70/20 stale-by-one HERE (timing,
  no fault). Next-mailbox-#99 declares 72/20. Never cite
  70-or-earlier as current mailbox / /19-or-earlier as
  current verdict-count.

## 4. Redaction / wall-audit needs (before ANY public tree)

- W1 Full re-audit owed (G19 red): P14 list + R14LEGS +
  R7 + #98/R58/A61/P13/R6/TWOBUILD all lane-side; full-
  tree re-audit at final freeze still owed. Current
  wall: audit PASS standing.
- W2 Oracle-byte hygiene: UNCHANGED (P14-W2 carried). NO
  oracle-derived bytes ship (R14LEGS queryprobe goldens
  read-only-vectors, R7 fuzz seeds, FLIPFOLLOW legs,
  counts-only anchors). Enc-plan oracle zips = grind
  inputs, NEVER publish bytes.
- W3 Evidence separation: UNCHANGED (P14-W3 carried) +
  R14LEGS/R7/#98 lane gaplogs NEVER in publish tree.
  Publish tree = M39 freeze + compiled spec + test pins
  + DERIVATION-promoted + audit/sanitizer/iOS verdict-
  grades only.
- W4 Derivation-vs-claim discipline: UNCHANGED (P14-W4
  carried) + H53-owns-ADVANCED incl R14LEGS + R7 + #98/
  R58 (merger applies H38..H53; PROVEN-vs-MERGED +
  #53/#58 STANDS verbatim; R14LEGS re-green legs NOT new
  emission legs; R7 sanitizer legs NOT emission legs;
  TWOBUILD-second-hand NOT forged cross-legs).
- W5 L0 hygiene: UNCHANGED (P14-W5 carried). R14LEGS/R7/
  #98 zero L0 contact. e00-LANE-OUT + R37-ERRATUM + D2
  tripwire carry.
- W6 Sanitizer honesty carries: P14-W6 carried + B6-
  CLOSED-recorded-WITH-grade-owed-qualifier (R7 DIRECT:
  algorithm + full hash + sizes on every merged-tree
  cite; seed-remediation + vacuous-B-diff + dup-stream
  honesty + -Ishim-correction all appear in published
  sanitizer section, never silently dropped) + R5-
  SUPERSEDED-by-R6-scoped + R6-exec-owed + scratch/gates/
  leaks/goldens/739-list + M39-one-liner-satisfied-record
  (next-touch still one-liner).
- W7 P9-F3-nit CLOSED + R58-F5(a) CORRECTED (P14-W7
  carried) + R59-F5(a)(b)(c) CLOSED-supplement + R60-F1..
  F6 DISPOSED-supplement + R61-F1..F6 INFO-RECORDED-R58
  (disposition-check rides next-audit/next-verdict; all
  verdict-immune; R61-F2-next SUPERSEDED timing-no-fault;
  R61-F4-pin FILED-R58; R61-F5-grants owed-next-verdict)
  + R57-F4 brief-nit owed + H50-trim body-one-liner owed
  + R59-remainder/R55/R56-F CARRIED + 13/13-pin STILL
  UNPINNED + R56-§-absent-backfill next-body-touch. All
  verdict-immune except carried remainders.

## 5. Blockers + sequence (15 rolled; 0 RETIRED, 0 FILED, 5 ADVANCED, 0 NEW-GREEN)

1. TAIL-REGRIND post-M38/post-R23: RETIRED-carried (P14-
   carried; §3-4-pins ride follow-ups, never re-opening).
2. R31-SUPPLEMENT / NEXT-VERDICT: SUPPLEMENT FILED (P14-
   carried) -> NEXT full verdict OWNS full docket EXTENDED
   (+R14LEGS-grade +R7-grade +#98 +R58 +A61 +P13 +R6 +
   TWOBUILD-second-hand +R61-F; number coordinator-
   confirms): P14-docket + B3-close-check (legs + h6-
   disposition + neutral-corollary + stand-in-nuance) +
   B6-close-check (R7 legs + seed-remediation + vacuous-
   diff + gaps) + B4-second-hand-check + #98-fold +
   R58-folds/F2-verify + A61/P13/R6-grades. GRANTS per
   supplement §6-item-2 (+P14 +R14LEGS +R7 +#98 +R58 +
   A61 +P13 +R6 +TWOBUILD +P15-when-filed).
3. Q11-CONSUME remainder (narrowed, UNCHANGED): P14-owed
   list carries. R14LEGS (re-green, zero new emission) +
   R7 (sanitizer, zero emission) + #98 corroborate hold-
   while-generalizing. Enc moves on emission bytes only.
4. SPEC-v3 adopt + audits (parent; D4; UNCHANGED): N1-
   CLOSED + N3-CLOSED + N2-CODE-DONE (P14). Adopt owed on
   N2-GAP1-testlane + N4 + N5. Residuals non-blocking
   (P14 list). Blocks spec-final, never battery. v2-
   FROZEN STANDS.
5. LICENSE O1 (D1). Blocks any public tree. UNCHANGED.
6. L0-COMP ticket ruling + addendum (D2). Blocks e00/E1-
   closure claims; decoder-axis UNBLOCKED meanwhile.
   UNCHANGED.
7. NEXT-AUDIT FRESH (scope EXTENDED; A61-CLOSED never re-
   open; R57/R58-CLOSED never re-open): OWNS P14-docket +
   R14LEGS-check (legs + h6-disposition + neutral-
   corollary + stand-in-nuance + over-read-note) + R7-
   check (build/suites/fuzz + seed-remediation + vacuous-
   B-diff + L2/L4/L5-carry + gaps) + #98-check + R58/
   A61/P13/R6/TWOBUILD-checks (incl B4-second-hand +
   R61-F + C10-resolved + C12 + T5-flag-sequencing).
8. H53 packet + DERIVATION promote (merger applies H38..H53;
   R31-row + R8-row BOTH satisfiable-post-supplement;
   add R14LEGS + R7 + #98/R58/A61/P13/R6/TWOBUILD rows;
   H50-trim rides next body touch; H54-owns-next TBD-
   after-H53-files; stale-marks AT MERGE filed XWALL-R4-
   §3.6 + §6; XWALL checklist 1-8 + C1-C12 at lift, no-
   contact in force). ADVANCED.
9. M38-commit (D5) + portrepo freeze hygiene (M39 freeze
   HOLDS + RE-CONFIRMED: R14LEGS-B0 + R7-DUT-re-pin;
   M38-commit question parent-owed; pack9-state enc never
   conflated with merge record). ADVANCED (re-confirm
   x2, tree unmoved).
10. #53/#58 forged-vector cross-legs (STANDS through
    R14LEGS/R7/#98: zero wrap probes anywhere; pool + adv
    legs NOT forged cross-legs; T5 R-WRAP planned-UNRUN;
    R14LEGS/R7 legs are re-green/sanitizer NOT forged
    legs; credit ONLY M23-T6-7/7; compverify-grade 7/7 +
    oracle cross-legs owed). UNCHANGED.
11. Q15-ROUND probe half AFTER-GREEN (SATISFIABLE NOW —
    GREEN landed; still OWED): P14 list carries (#98
    corroborates flips-excluded). UNCHANGED.
12. R4/R5/R6 sanitizer residuals (ADVANCED-HERE): B6-
    CLOSED-recorded (R7 DIRECT) + R5-exec-SUPERSEDED-by-
    R6-scoped (second-hand via #98). Owed: R6-exec L0-L6
    (leg-set-A/B, parent-sanction-per-leg-set) + scratch
    + API-gates + leaks + goldens-if-lift + byte-739
    (R6-L4) + G2-OUT + LSan + time + M39-one-liner (next-
    touch; satisfied-record R7-§0) + R3-residuals-7 +
    A49-F1-one-liner + F2-29-exact + F3-Linux/M9. Hash
    leg CLOSED (D7) + REPRODUCED-x2.
13. R1/R2/R3/R4/PINSET-DIRECT verdict-grade -> G19 REAL + G2
    banked (P14-carried + R14LEGS-pins join chain + R7
    corroboration-pins join chain; grades ride next-
    verdict; A51-DIRECT triage-fold still owed; R33b +
    R39-F5 ride). ADVANCED (chain extended, grade owed).
14. Post-R11 confirmatory + §3-pins (ADVANCED-HERE: B3 +
    B6 CLOSED-recorded + B4-rig-gap-CLOSED-second-hand;
    remainder OWED): T4-zero + T5-FROZEN-hygiene-pre-lift
    + q1-gate + L0[6]/Pass0/R16 + u32-fire-ENC + u18-cap
    pin-batch + L106-fix + (floor,cap) sweep + small-cap
    INFO + N4-note + N8/F2-note + N5-ceremony +
    second-vendor-twin + N1-MAP-bytes double-check +
    N2-GAP1-testlane + OBS-N3-1 cell + S3.13 re-proof +
    VERIFY remainder (smoke-fresh + B5-full + sweep re-
    run; B3/B6 closed-recorded; B4 DIRECT owed) + R6-exec
    + R7-carries (scratch/gates/leaks) + named-6th-cell
    (only-if non-neutral); IOS-R7 re-smoke triggers filed
    (P14-carried); T5-EXTENDED stages at lift, never gates
    supplement/battery.
15. Battery two-build -> G5 + R-130 breadth -> G14 (publish
    hard-blockers; G5 NARROWED decode-leg-DONE + §3-pin-4
    second-vendor-twin; TWOBUILD-one-vendor-ceiling
    corroborates G5-STANDS second-hand; all single-host27
    clauses provisional until then). UNCHANGED.

Sequence: §3-PINS + NEXT-VERDICT (2) + NEXT-AUDIT (7) in
parallel post-GREEN (dockets now incl R14LEGS + R7 + #98/
R58/A61/P13/R6/TWOBUILD) -> H53/merger+XWALL-lift (8)
-> ENC-BATTERY grind (coordinator confirms, plan §0-§4;
M39 ALREADY merged pre-GREEN per sanction, T5-FLAG) ->
u34-bar -> v3-adopt (4, N2-GAP1+N4+N5) + license/L0
rulings (5,6) -> wall-audit W1-W7 -> publish. Q11 (3) +
Q15-probe (11, satisfiable) + R6-exec/sanitizer-residuals
(12) + post-R11 (14) run parallel. M38/M39-commit (9)
anytime parent-side. G5/G14 (15) last. T5-EXTENDED stages
at lift, never gates supplement/battery.

## 6. Status lines (carry-forward, exact-wording)

- Publish? NO (11 GO + wall/iOS GO, 10 NO-GO, zero gate
  flips vs P14; advances: B3-closed-recorded + B6-closed-
  recorded + B4-second-hand + #98-folded + G21-71/20 —
  verdict-grade rides supplement/next-verdict, recorded
  HERE).
- TWO: emission-partial-lane-CLOSED (covered-shapes 13/13
  IDENT + FULL-CLOSED + Q15-inputs-CONSUMED + P9/P10/P11/
  P12/P13/P14-graded + A56/A57/A58/A59/A60/A61-upheld +
  R57/R58-carried, u34-generalization ZERO, verdict-grade
  owed; P0-blocker CLEARED-supplement) + H2/H3-parent-
  side + SPECAMEND-v3-parent-carry (COMPILED + ADOPT-
  WITH-NITS-N1+N3-CLOSED-N2-CODE-DONE-N2-GAP1+N4+N5-owed;
  adopt on N2-GAP1+N4+N5; blocks spec-final only).
- G8 holds lane-side (13/13 IDENT lane-CLOSED + R14LEGS
  re-greened-on-merged-tree, verdict-grade owed; ordinal
  NOT re-asserted HERE per R59-F4(c) fold-count-basis
  wobble — R60-F5/R61-F5 STILL UNPINNED, pin-basis owed
  next full-verdict touch; R7/#98 add zero emission
  legs). G19 UP-pressure within red (R4 CLEAN verdict-
  graded-R31-lane-state + BOTH-hashes-pinned + VERIFY-
  reproduced + R6-records + R7-DIRECT-merged-tree-0-hits
  + one-liners FILED records-level; R6-exec + scratch/
  gates/leaks + byte-739 owed).
- N5-phrase + POST-GREEN-SPLIT STAND (R31-INTAKE-FILED-PRE-
  GREEN; close-grade FIRED-supplement; §3-pins ride post-
  close follow-ups). #53/#58 STANDS. e00 LANE-OUT. R37-
  ERRATUM governs. G21-71/20-in-window (next touch re-
  declares; never cite 70-or-earlier as current mailbox /
  /19-or-earlier as current verdict-count).
- Supersessions HERE: P14-"B3-NOT-VERIFIED" SUPERSEDED-by-
  R14LEGS-CLOSED-recorded (legs + h6-disposition +
  neutral-corollary; grade owed); P14-"B6-NOT-RUN/owed"
  SUPERSEDED-by-R7-CLOSED-recorded (merged-tree DIRECT;
  grade owed); P14-"#98-absent/file-ends-L4504" SUPERSEDED-
  by-#98-FILED (file ends L4553, #99 absent); P14-G21-70/
  20-in-window STALE (71/20 latest); P14-"#98-declares-
  71/20-prediction" SATISFIED-EXACT; R58-"#98-71/20-
  predicts" SATISFIED-EXACT (timing, no fault); #98-
  VERIFY-intake-"B3/B4-NOT-VERIFIED+B6-NOT-RUN"
  SUPERSEDED-by-R14LEGS/R7/TWOBUILD-recorded (intake
  predates closes, no fault); P14-never-cite-"#98-cited"
  SUPERSEDED-by-#98-filed (new never-cite #99); P14-never-
  cite-"B6-green" NARROWED-to-qualified (B6-CLOSED-
  recorded WITH grade-owed qualifier; bare-green still
  never); P14-"R5-exec-owed" SUPERSEDED-by-R6-scoped
  (second-hand via #98; R6-exec owed); R61-F2-next-69/20
  SUPERSEDED-carried (timing, no fault); P11-67/19 +
  #95-68/19 + #96-69/19 + P13-69/20 + P14-70/20 STALE
  (71/20 latest).
- Second-hand ledger (DIRECT owed): P15-body (in flight,
  delta-vs-P15 owed next) + TWOBUILD-body (via #98 only)
  + R6-body (via #98 only) + A61-body (via #98 only) +
  R58-body (via #98 only) + R14-FULL exact-6 record (via
  R14LEGS-neutral-corollary only; named-6th re-run only-
  if non-neutral) + R8-bodies + R55-bodies + A59/R59-
  bodies + R31-body + T5/XWALL-R1-R3-bodies + R52/R53/
  R54/R56/R57 + P9/P10/P11 + SPECAMEND-R1 + R14-FLOOR +
  Q15 + R2/R3 + IOS-R4 + H52/H53 + #86-#97 (via P14/
  R14LEGS/R7/#98 folds ONLY). PUBLISH-R5 DIRECT fold
  still owed (second-hand via #67 only). A54-DIRECT still
  owed (second-hand via R51/#89 only). A51-DIRECT triage-
  fold still owed. A60/A61 bodies DIRECT owed if
  challenged (verdict/mailbox-folded, second-hand HERE).
  V2-V3-MAP.md file bytes DIRECT owed (N1 residual parent
  double-check; content fully determined). M39-LOG/PLAN/
  RECONCILE bodies DIRECT owed if challenged (VERIFY-
  folded, second-hand HERE).
- Gaps: R59-F-remainder + R55/R56/R61-F dispositions ride
  next-verdict/next-audit; 13/13-pin basis rides next
  full-verdict; R6-exec + scratch/gates/leaks + byte-739
  + M39-one-liner-next-touch rides parent/lane; N2-GAP1+
  N4+N5 adopt legs ride parent/spec-lane/test-lane; N1-
  MAP-bytes double-check rides parent (non-blocking);
  OBS-N3-1 cell rides verify lane; S3.13 behavioral re-
  proof rides battery lane; VERIFY remainder (smoke-
  fresh + B5-full + sweep) rides verify lane; B4-DIRECT
  rides next-verdict/next-audit; named-6th-cell rides
  parent-naming (only-if non-neutral); R14LEGS over-read
  adjudication rides parent; trivial-(c) ruling rides
  parent; ENC-grind rides parent sanction (coordinator
  confirms first); H54-owns-next TBD-after-H53-files;
  next-mailbox-#99 declares 72/20; #99 absent (file ends
  L4553, never cite #99).
- Never cite: publish-YES / P0-closed-bare (cite WITH
  campaign-pool + §3-pins qualifier) / TAIL-green-bare /
  regrind-waived / R8-pins-waived / N5-accepted-bare /
  second-vendor-done / G5-closed / 99%-bare / R4-closes-P0
  / R4-closes-G19 / R5-closes-P0 / R5-exec-green / R6-
  exec-green / B6-green-bare (cite WITH record+grade-owed
  qualifier) / B3-graded-HERE (recorded-HERE, grade owed)
  / A58-closes-P0 / A59-closes-P0 / A60-closes-P0 / A61-
  closes-P0 / R31-closes-P0 / next-verdict-filed / v3-
  adopted / v2-superseded / SPECAMEND-closed / spec-
  final-closed / v3-graded-HERE / N1/N3-close-adopt / N2-
  closed-bare (HOLD on GAP1-testlane) / e00-closable /
  r43-is-e00 / 70-or-earlier-as-current / /19-or-earlier-
  as-current-count / R8-graded-HERE-beyond-pool / P9-nit-
  open / sanitizer-closes-emission / hash-mismatch-as-
  fault / bare-8-hex-hash (algorithm-NAMED ONLY) / pack9-
  filed / enc-merged-bare (M39-executed+verified-record
  WITH grade-owed qualifier) / u34-closed / M38-committed
  / H53-filed / derivation-current-HERE / enc-battery-run
  / ENC-closed / contamination-waived / pre-GREEN-grind-
  unflagged (T5-FLAG-CONFIRMED always) / IOS-R7-re-smoke-
  waived-bare / IOS-verdict-graded / T5-run / T5-GREEN /
  A10/S4-filed-ACCEPT (PORT-WINS-corrected) / wall-lifted
  / merged-HERE / G8-ordinal-asserted-HERE / #99-cited /
  wrap-proven / inverted-P0-direction.
