# PUBLISH-R11 — publish-prep round 11 (NO; decisions + checklist + wall + blockers)

Date: 2026-09-17. Basis (FIRST-hand IN-WALL HERE): PUBLISH-R10.md
full (P10: NO-10/21-zero-flips + THREE + 15-blockers + D1-D7 +
W1-W7 + P9-F3-nit-CORRECTED) + REFRESH55-NOTES.md full (R55:
A58-DIRECT + R31-intake + P10-DIRECT + T5-PLAN-staged +
XWALL-staged + #93/#94-folded; open 29; G21-67/19) +
AUDIT-R59.md full (A59: R54 + A58 + R31-basis SOUND, 0 faults,
6 INFO) + SANITIZER-R5.md full (R5 PLAN-ONLY: R4-CLOSED +
hash/739 one-liners FILED + R14/R4-SPLIT RECORDED + R5-exec
SCOPED L0-L6, zero execs) + IOS-RESMOKE12.md full (IOS-R5
record-only: R31-intake HOLD, no re-smoke, pin-batch/CAVEAT
carried) + MAILBOX.md tail (#94 L4320-4363 direct, file ends
L4363, no #95). Everything else (A58/R31/T5/XWALL bodies,
R54/R52/R53, P9, SPECAMEND-R1, R14-FULL, Q15, R-series,
H-packets, #86-#93) carried SECOND-HAND via R55/A59/R5/IOS-
R5/#94 folds ONLY; DIRECT owed at R32 / NEXT-AUDIT. No .c
read. No commits.

Verdict: Publish? NO. 10 GO + wall/iOS GO; 11 NO-GO; ZERO
flips vs P10. THREE hard-blockers stand (narrowed-or-
advanced). Zero tree movement beyond M38 (freeze 549d27ab
staged-uncommitted; IOS-R5 confirms no new merge notice).
R31-INTAKE FILED+recorded (close-grade rides supplement);
R5 one-liners FILED records-level (bytes owed); IOS-R5
record-only (no re-smoke). No verdict-grade move HERE;
verdict-grade rides R32/supplement.

## 1. Decisions owed (owner/parent — nothing decided HERE)

- D1 LICENSE (G20, blocker-11 lineage): G20 memo-only. O1 license
  ruling still owed: license choice + header/attribution text +
  third-party notice review. Blocks spec-final + any public tree.
  Owner: parent. No lane action until ruled. UNCHANGED.
- D2 L0-COMP ticket (coordinator, UNBLOCKED decoder-axis, addendum
  owed): e00 stays LANE-OUT (RAW n+6) until ticket rules. Addendum
  gaps STILL OWED per R55 (P10-D2 carried verbatim): (i) HUF-mass-
  gated 32.9% (4389/13325); (ii) option-B run-list; (iii) option-C
  criteria + latest-decision round; + Q6 cite as second witness to
  non-transfer. R37-ERRATUM governs cites ("decoder-REFUSE vs
  oracle-ACCEPT" / "u6x residual/under-narrowed refuse gate" /
  "P0-R7R1 refuse-side" ONLY). R55 window adds zero L0 contact
  (A58/R31/P10/T5/XWALL/#93/#94 all clean); A59 posture-CORRECT;
  R5 OUT e00 LANE-OUT; IOS-R5 adds no L0 legs. Never lead any
  emission round with e00; Q15-r43 / R14-FULL r43-leg /
  SPECAMEND e5/h1 legs are defined-inputs, NOT e00.
- D3 N5 acceptance ceremony (parent/owner): "N5 demonstrated,
  acceptance-owed" ONLY (A45-F4 chain + A58/R31/P10/#93/#94/
  A59/R5/IOS-R5-carry). Ceremony rides TAIL-REGRIND completion.
  Never cite N5-accepted bare. UNCHANGED.
- D4 SPEC-v3 compile + adopt (parent/spec-lane): v3-DRAFT FILED
  (= v2 + SPECAMEND-R1 2 slips, head-only intake R54, staged
  record-never-row). Compile (Slip-1 L329, Slip-2 L327/L328,
  S3.13-reconfirm) + adopt + decoder/testlane S3.10-audit +
  non-u33/u35-arm audit all parent-owed. v2 FROZEN until compile.
  DEEPENED: R59-F5(a) notes R31 §5.2 lacks explicit v3-grade-
  spec-leg acceptance line (grant PRESENT, line owed next
  verdict touch); R59-F5(b) R31-G21-merger trail-incomplete
  (R4 + v3-draft deltas omitted, count-19 unaffected, add next
  touch). v3 HOLD STAGED correct meanwhile.
- D5 M38 commit (parent): freeze 549d27ab staged, not a git repo.
  Parent commits; lanes never invent repo state. UNCHANGED.
- D6 L106-t5b-typo fix (parent/doc-lane): Q15-ANSWERS.md L106 65-char
  -> JSON-sha; u34-bar uses corrected sha. A55-F3/A56-F3/A57-carry
  CONFIRMED. UNCHANGED.
- D7 R4/R5 hash reconcile (lane/parent, ADVANCED records-level):
  R5 §2 SPLIT-RECORDED + one-liner FILED: R14-FULL freeze
  262577B/7413L sha-0a4122e0 vs R4-bytes-as-read 7413L/262577B
  sha1-29b69ff9 (r4work cmp-copy IDENTICAL vs lane); size/lines
  match, hash-basis delta unknown (lane-move vs distinct basis —
  never reconciled by fiat). Cite rule (M39-PLAN §1 adopted):
  R4-CLEAN ONLY with sha-29b69ff9; never cite 0a4122e0-as-R4-
  bytes; any merged cite re-pins explicitly. Byte-reconcile OWED
  PRE-BAR-0: (a) lane re-measures sha1 of current lane bytes;
  (b) basis of 0a4122e0 declared; (c) parent ruling; M39 pins ONE
  sha (B0) or T3 refuses. R5-exec re-pins its OWN DUT. Records-
  DONE, bytes-OWED; merge-bar-immune; verdict-immune. Never-a-
  fault. (P10-D7 "record-stands-until-re-measure" SUPERSEDED by
  SPLIT-record + cite-rule + PRE-BAR-0 needs.)

## 2. Artifact checklist (publish tree inputs)

- spec-v3? STAGED, not shippable. v3-DRAFT-filed head-only (R54
  intake, R55-carried); compile+adopt owed (D4). v2 FROZEN =
  current bible; V2-V3-MAP cites valid. SPECAMEND-R1 arithmetic
  AUDIT-VERIFIED (A56 §3). Gaps: S3.13-reconfirm, decoder/
  testlane audit (WALLED bug-shape +255+u32/absolute-255-5B),
  non-u33/u35-arm audit, v3-grade-spec-leg acceptance line
  (R59-F5(a)).
- portrepo? FROZEN-UNCOMMITTED. M38 freeze 549d27ab (dec 1928 lines /
  70901B per R3-record; enc untouched since M34 per ENC-VERIFY-R1
  4-markers + 18/18 + 24/24). pack9-state testlane enc (7413L/
  262577B) is R14 DUT, NOT a merge record — never conflate.
  M38-commit parent-owed (D5). No tree beyond M38 anywhere in
  window (IOS-R5 §4 confirms no new merge notice).
- DERIVATION? STAGED through H52, merger-owned. H52 packet-15 STAGED
  intake-grade (P9/R51/A55 rows + #89/#90/#91-intake + D5-delta;
  counters R52-closed-after-merge). H53-owns-next ADVANCED (R52-row
  + A56-row + R31-FILED-row-now-satisfiable per R55 + R8-row-when-
  GREEN + A54-row-remainder + #80/#82/#85/#88/#90/#91/#92-intake;
  additive H38..H52; packet itself unfiled). H54-owns-next TBD-
  after-H53-files. Promote = merger applies H38..H53 post-merge;
  NO direct claim in any packet row HERE. R57-F5(b) H50-trim
  body-one-liner owed next body touch (notes-side ADOPTED R54;
  R59-F4(b) carries).
- battery pins? BASELINED, regrind-owed. TAIL bar UNCHANGED: FULL
  59752 DEC=0 + ENC==16794 + COMP==45.2% EXACT + RAW-89 exact redrive
  + N4-reconcile + N5-ceremony + N8/F2 re-confirm + fresh unit +
  twobuild re-run. R8 6/11-partial (#87-stated via #88..#94/R52-R55/
  P9/P10, DEC-0-ENC-EXACT-so-far; slices 42-76 + anchors + COMP-
  re-measure OWED; A59 scope-note NOT-graded-HERE, rides next-
  audit; NEVER graded here). ENC-untouched 4-marker + 18/18 + 24/24
  baseline stands; ANY ENC/COMP delta at regrind = contamination
  flag. Pin batches DONE: PINSET-90/90 (M38), R14-IDENT-13 GOLDEN-7
  ENC-18 (R14-FULL), IOS-R4 absolute pins (CLI-path), m24/m26 re-pins
  (R19), m29-e2b-term (M30). Pin batches OWED: u18-cap-caveat c042/
  c043 CLI-path batch (rig-compare exempt-or-re-cap), L106-t5b
  corrected pins at u34, TC1/trailing-short unit/battery pins,
  R10-shape pins, M28-T4 n39-shape pins (pin-able vs R13 32B).
- T5-PLAN? STAGED plan-only (zero execs). T5-REPLAY-R1 wall-lift
  battery-replay PLAN: core TC1/TC2/freeze/o79/escape-31/tag-11/
  12-cell + guards REV-8/PINSET-90/90/unit-933/0 + riders R-T5FULL/
  R-WRAP(first-wrap-legs planned-UNRUN)/R-S52/R-COMP/R-Q15R/R-U18S
  + GREEN-bar G1-G6 + sequencing regrind->R31->FROZEN->merge->v3->
  EXTENDED. T5-FROZEN distinct pre-lift hygiene. T5 NEVER gates
  R31/P0. Grade rides supplement/next-audit. Publish input =
  plan-record only until staged+run at lift.
- XWALL? STAGED merge-prep (record-never-row). XWALL-R1: cleanroom-
  owes + main-owes + merge-checklist-1-8 + conflicts-C1-C8-mapped-
  to-existing (C1->#53/#58; C2->spec; C3->ENC; C4->L0; C5->battery-
  14; C6->u18-cap; C7->T5; C8->v3) + no-contact-rules in force.
  Merge owns wall-lift. Grade rides supplement/next-audit.
- sanitizer pins? LANE-CLEAN + R5-PLAN-FILED, verdict/exec-owed.
  R2 CLEAN-M36 (R44) + R3 CLEAN-M38 (R46, A49-corroborated) + R4
  CLEAN-lane-enc-pack9-state (R54 FIRST direct: selftest-14/14 +
  probe-match + carryover-6/6 + fuzz-1.6M-0-anom + leaks-11x0-zero-
  alloc + F1-NO-NEW-EVIDENCE; R31-verdict-graded-lane-state sha-
  pinned-29b69ff9). R4 = FIRST sanitizer signal on pack9 NEW code
  (u33/u35 arms + solver + emission seam). R5 (THIS window, PLAN-
  ONLY zero-execs): R4-CLOSED STANDS; R58-F3/F4 one-liners FILED
  records-level (hash §2 + 739 §1.1: 391043-(271593+118711)=739
  ~0.19%, per-leg 194/189/194/162 systematic unclassified, NOT
  oracle misses, conclusion unaffected); SPLIT RECORDED (D7);
  R5-exec SCOPED L0-L6 lane-enc (L2 scratch-NEW + L3 parity+ 1.6M
  min + L4 labeled-counters byte-close-739 + L6 goldens-if-lift).
  Residuals owed: R5-exec parent-sanctioned run (L0-L6) + byte-
  reconcile PRE-BAR-0 (D7) + byte-level 739 close (L4) + byte-IDENT
  goldens re-run if-lift (else substituted+carried) + G2-OUT
  (L5/L9/generalization u34-owned, u34-bar AFTER M39 per M39-PLAN)
  + LSan-Darwin-blind + time-bound extension.
- iOS pins? DUT-day DONE + IOS-R5-record-only, verdict-owed.
  IOS-R4 179/179 DUT==M38 + WATCH-29 silicon-accept (H4
  corroboration, bar UNCHANGED) + one-tree-behind-CLOSED + CAVEAT-
  A/B + gaps-a/b/c/d. IOS-R5 (RESMOKE12): R31-intake HOLD for iOS
  line (IOS-R4 verdict-grade DIRECT still owed, file out-of-wall);
  RECORD-ONLY no re-smoke (no change signal + no new verdict-grade
  demand + nothing new to pin + artifact-confirm wall-barred);
  last sim proof RESMOKE11 M30 558/558 sim+host, 51/51 mutant,
  446 frozen pins zero drift. Next re-smoke triggers (any one):
  new merge notice in allow / IOS-R4-verdict-grade intake needing
  fresh legs / u32-u18 pin-batch filing / coordinator order.
  u32-fire-ENC + u18-cap pin-batch + CAVEAT-A/B text owed/carried
  (IOS-R4 out-of-wall). iOS-DROPS-OUT of open-list lane-side
  (P9 THREE) STANDS.
- docs? STALER. G21-67/19 adopted (R55 combined: mailbox-latest #94-
  67 + verdict-count R31-filed-19; chain 65->66->67 EXACT; diffs
  67-66=1 / 67-65=2 / 67-64=3 / 67-63=4 / 67-62=5 / 67-61=6;
  value-diff-preferred). A59-adopts-67/18-latest correct-in-wall
  (count-18 pre-R31-timing, no fault); R31-"next-66/19" value-
  CONVERGES (#93 declares 66; count-19 rides R31-filing).
  Next-mailbox-#95 declares 68/19. Never cite 66-or-earlier as
  current mailbox / /18 as current verdict-count.

## 3. Redaction / wall-audit needs (before ANY public tree)

- W1 Full re-audit owed (G19 red): R2/R3/R4 lane-CLEAN legs +
  A49-corroboration + A50/A51-mailbox + A52..A59 uphold-carry +
  R5-plan + IOS-R5-record + T5/XWALL-staged all lane-side;
  verdict-grade DIRECT (R1/R2/R3/R4/PINSET) rides R32/supplement.
  Current wall: audit PASS standing; full-tree re-audit incl
  u19-u35/u6-series/c19/u7/pack9-state at final freeze still owed.
- W2 Oracle-byte hygiene: NO oracle-derived bytes ship. Redact/verify:
  queryprobe goldens (Q11/Q14/Q15 vectors — out-of-wall HERE, never
  re-embedded), M28 OPIN full-hex pins + R13 §2 full-hex (testlane
  only), R4 in-wall reconstructions (e5-rebuild/h1-INH — rebuilds,
  not goldens; confirm no golden paste), battery corpus cells,
  oracle-cache anchors (summary_fulltier.json cites = counts only).
- W3 Evidence separation: tmp/ evidence (decfuzz pools, fullrun.py
  outputs, r4work/r5work scratch, throwaway runners, lane gaplogs)
  NEVER in publish tree. Publish tree = portrepo freeze + compiled
  spec + test pins + DERIVATION-promoted + audit/sanitizer/iOS
  verdict-grades only.
- W4 Derivation-vs-claim discipline: H-packets are staged intake-grade
  (merger applies); no packet row is a direct claim. PROVEN-vs-MERGED
  labels + #53/#58 STANDS (credit ONLY M23 T6 7/7) must survive into
  published DERIVATION verbatim. T5 R-WRAP planned-unrun legs +
  XWALL-C1 carry are NOT forged-vector cross-legs.
- W5 L0 hygiene: e00 vectors + L0-COMP ticket text ship ONLY the
  ruled posture (D2); until ruled, e00-LANE-OUT + R37-ERRATUM cites.
- W6 Sanitizer honesty carries: SPLIT record + cite-rule (D7), 739
  records-note + byte-close-owed, LSan-Darwin-blind, substituted-
  goldens list, scratch-leg-owed (until R5-exec greens), G2-OUT
  (u34) scope line — all must appear in published sanitizer section,
  not be silently dropped at verdict-grade.
- W7 P9-F3-nit CLOSED (corrected P10 §3-W7: "#89-predates-R51
  no-fault" governs; never cite P9-nit-open). R58-F5(a) CORRECTED-
  R55-notes-side ("PUBLISH-R9-DIRECT DONE-R53" governs; body touch
  rides next full-grant). Both verdict-immune; next touch only
  checks the carries.

## 4. Blockers + sequence (15; P10's 15 rolled + R55/A59/R5/IOS-R5 deltas)

1. TAIL-REGRIND post-M38/post-R23 (parent long-run ONLY; ~4968s wall;
   R23-FLUSH4 resume recipe; M38 freeze else fresh-freeze + Blocks
   1-4). Sole P0 closer. Gates P0 + G6 + G5-decode-leg + dec98->99.
   TOP — unchanged.
2. R31-SUPPLEMENT / NEXT-VERDICT post-GREEN (R31-INTAKE FILED +
   recorded-R55; supplement OWNS, not filed): P0-close + Q11-GRADE
   (pack6d-H1 + pack6e-H2 + Q14 + pack6f + pack7 + pack8 + R14-FLOOR/
   FULL + SPECAMEND-compile-note + v3-grade-spec-leg incl R59-F5(a)
   acceptance line + R4-grade-sanitizer-leg-RECORDED + R5-plan-leg +
   A57/A58/A59-grades + P10/P11-grades + T5-plan-grade + XWALL-grade
   + IOS-R4-grade + IOS-R5-record-grade) + R7-DIRECT + 77-pin +
   F3/F4 + R1/R2/R3/R4/PINSET-DIRECT + INFO-2 + #67..#94 folds +
   REFRESH54/55-NOTES + INFO dispositions (R50-F3/F4 .. R59-F1..F6;
   R57/R58-F DISPOSED-R31-§4-ADOPTED-R55 carried) + R5-one-liner
   checks + SPLIT-record check + re-derive. (P10-blocker-2 R31-
   OWNS SUPERSEDED-by-supplement: intake filed.)
3. Q11-CONSUME remainder (narrowed R51, UNCHANGED R55/A59): e5-parse +
   h1-payload PINNED-class CLOSED; owed = u34-generalization (pack9
   gaps 1-4) + H3 + 43B-source + u18-skew + BODY-erratum + L106-fix +
   per-vector-C + nSym + overflow + ib1 + U3/PAD1 + g6 + estimator +
   remainder. Enc moves on emission bytes only. A58-F6 + R31 +
   P10 + A59-F6 corroborate hold-while-generalizing.
4. SPEC-v3 compile + adopt + audits (parent; D4; +R59-F5(a)(b) lines).
   Blocks spec-final, never battery. v3-DRAFT-filed STANDS.
5. LICENSE O1 (D1). Blocks any public tree.
6. L0-COMP ticket ruling + addendum (D2). Blocks e00/E1-closure
   claims; decoder-axis UNBLOCKED meanwhile.
7. NEXT-AUDIT FRESH (A59 CLOSED R54/A58/R31-basis-window HERE never
   re-open; A58 CLOSED R53/A57/R4-window; A57 CLOSED R52/A56/P9-
   window; earlier CLOSED-windows never re-open): OWNS R45..R55/
   R31-intake/R44 + Q15-grade + pack7/pack8 + IOS-R4 + IOS-R5-record
   + P7/P8/P9/P10/P11 + ENC + R3 + R4 + R5-plan + DUT + R14-PLAN/
   FLOOR/FULL + SPECAMEND + v3-draft + T5-plan + XWALL + estimator
   + H44..H53 + #67..#94 + A47..A59 + R8-partial + R8-grade-check-
   if-filed + R59-F1..F6 disposition + R5-one-liner/SPLIT checks +
   R4-hash-byte/739-byte checks + P9-F3-nit-CLOSED check + R58-F5(a)-
   CORRECTED check.
8. H53 packet + DERIVATION promote (merger applies H38..H53; R31-row
   now satisfiable per R55; H50-trim body line rides next body
   touch; H54-owns-next TBD-after-H53-files; XWALL merge-checklist
   1-8 + C1-C8 at lift, no-contact in force).
9. M38-commit (D5) + portrepo freeze hygiene (no tree beyond M38;
   pack9-state enc never conflated with merge record).
10. #53/#58 forged-vector cross-legs (STANDS through R55/A59/R5/IOS-
   R5: no wrap probes incl T5-plan/XWALL/#93/#94; T5 R-WRAP legs
   planned-UNRUN; XWALL-C1 carries tension; R5 framing-oracle +
   API-gates are NOT forged-oracle legs; credit ONLY M23-T6-7/7;
   compverify-grade 7/7 + oracle cross-legs owed).
11. Q15-ROUND probe half AFTER-REGRIND-GREEN-preferred (gap-i + F4 +
   F3 + Q13-1B-WATCH + tc14 + skew-candidate; pack7-ask half CLOSED;
   T5 R-Q15R rider carries as wall-lift fallback ONLY-if-still-unrun).
12. R4/R5 sanitizer residuals (§2 sanitizer pins: R5-exec L0-L6 +
   byte-reconcile PRE-BAR-0 + byte-level 739 + goldens-if-lift +
   G2-OUT + LSan + time) + R3-residuals-7 + A49-F1-one-liner +
   F2-29-exact + F3-Linux/M9.
13. R1/R2/R3/R4/PINSET-DIRECT verdict-grade -> G19 REAL + G2 banked
   (R2/R3/R4 triage-folded; R4 verdict-graded-R31-lane-state; R5-plan
   fold rides supplement; verdict-folds ride R32/supplement; A51-
   DIRECT triage-fold still owed; R33b + R39-F5 ride).
14. Post-R11 confirmatory (T4-zero + T5-FROZEN-hygiene-pre-lift + q1-
   gate + L0[6]/Pass0/R16 + u32-fire-ENC + u18-cap pin-batch +
   L106-fix + (floor, cap) sweep + small-cap INFO; T5-EXTENDED
   staging at wall-lift per T5-§2/§4).
15. Battery two-build -> G5 + R-130 breadth -> G14 (publish
   hard-blockers; all single-host27 clauses provisional until then).

Sequence: TAIL-REGRIND (1) -> R31-SUPPLEMENT (2) -> NEXT-AUDIT (7)
re-verifies -> H53/merger+XWALL-lift (8) + v3-compile/adopt (4) +
license/L0 rulings (5,6) -> wall-audit W1-W7 -> publish. Q11 (3) +
Q15-probe (11) + R5-exec (12) + post-R11 (14) run parallel, AFTER-
GREEN-preferred where noted. M38-commit (9) anytime parent-side.
G5/G14 (15) last. T5-EXTENDED stages at lift, never gates R31/P0.

## 5. Status lines (carry-forward, exact-wording)

- Publish? NO (10 GO + wall/iOS GO, 11 NO-GO, ZERO flips vs P10).
- THREE: P0-tail-substantial (regrind-gated) + emission-partial-lane-
  CLOSED (covered-shapes 13/13 IDENT + FULL-CLOSED + Q15-inputs-
  CONSUMED + P9/P10-graded + A56/A57/A58-upheld, u34-generalization
  ZERO, verdict-grade owed) + H2/H3-parent-side + SPECAMEND-v3-
  parent-carry (DRAFT-filed; blocks spec-final only).
- G8 holds lane-side (13/13 IDENT lane-CLOSED, verdict-grade owed;
  ordinal NOT re-asserted HERE per R59-F4(c) fold-count-basis wobble
  — x3-vs-x2 substance-converges, basis pinned next touch; A59/R5/
  IOS-R5 add zero emission legs). G19 UP-pressure within red (R4
  CLEAN verdict-graded-R31-lane-state + R5 one-liners FILED records-
  level; exec + byte-reconcile owed).
- N5-phrase + POST-GREEN-SPLIT STAND (R31-INTAKE-FILED-PRE-GREEN;
  close-grade rides supplement). #53/#58 STANDS. e00 LANE-OUT.
  R37-ERRATUM governs. G21-67/19-in-window (next touch re-declares;
  never cite 66-or-earlier as current mailbox / /18 as current
  verdict-count).
- Supersessions HERE: P10-D7-record-stands SUPERSEDED-by-R5-SPLIT +
  cite-rule + PRE-BAR-0 (D7); R54/R55-"sanitizer-r5? no such filing"
  SUPERSEDED-by-R5-PLAN-filed (residuals still ride until R5-exec
  greens); P10-G21-65/18-in-window STALE (67/19 latest); R31-OWNS
  SUPERSEDED-by-supplement (intake filed); P10-"R31 not filed"
  STALE-per-R31-filed; R59-F5(a)-CORRECTED-carry CLOSED-notes-side
  (body touch rides next full-grant); #94-"#93-gap" MOOT-stale-per-
  #93-filed (R59-F3, no fault).
- Second-hand ledger (DIRECT owed): A58/R31/T5/XWALL-bodies + R52/R53/
  R54 + P9 + SPECAMEND-R1 + R14-FLOOR/FULL + Q15 + R2/R3 + IOS-R4 +
  H52 + #86-#93 (via #94/R55/A59/R5/IOS-R5 folds ONLY). PUBLISH-R5
  DIRECT fold still owed (second-hand via #67 only). A54-DIRECT
  still owed (second-hand via R51/#89 only). A51-DIRECT triage-fold
  still owed. R8-6/11-partial carried (#87-stated), NEVER graded
  here; fold-if-filed.
- Gaps: R59-F1..F6 disposition rides supplement/next-audit; R5-exec +
  byte-reconcile + byte-739 rides parent/lane; R55-owns-OPEN-NEXT
  (R53-remainder + R56-F1..F5 + #86/#87-DIRECT-intake + R4-residuals
  + v3-adopt-tracking + P10/T5/XWALL-tracking; rides R56/R32);
  H54-owns-next TBD-after-H53-files; next-mailbox-#95 declares 68/19.
- Never cite: publish-YES / P0-closed / TAIL-green / regrind-waived /
  R4-closes-P0 / R4-closes-G19 / R5-closes-P0 / R5-exec-green /
  R5-reconciles-bytes / A58-closes-P0 / A59-closes-P0 / R31-closes-
  P0 / supplement-filed / v3-compiled / v3-adopted / SPECAMEND-
  closed / N5-accepted-bare / e00-closable / r43-is-e00 / 66-or-
  earlier-as-current / /18-as-current-count / R8-graded-HERE /
  P9-nit-open / sanitizer-closes-emission / SPLIT-as-reconciled /
  hash-mismatch-as-fault / 0a4122e0-as-R4-bytes / pack9-filed /
  enc-merged / M38-committed / H53-filed / derivation-current-HERE /
  IOS-R5-re-smoked / IOS-verdict-graded / T5-run / T5-GREEN /
  wall-lifted / merged-HERE / G8-ordinal-asserted-HERE.
