# PUBLISH-R10 — publish-prep round 10 (NO; decisions + checklist + wall + blockers)

Date: 2026-09-17. Basis (FIRST-hand IN-WALL HERE): MAILBOX.md tail
(#92 L4221-4265 direct, file ends L4265, no #93) + REFRESH54-NOTES.md
full (R54: A57-DIRECT + SANITIZER-R4-DIRECT + SPECFINAL-v3-DRAFT-intake
+ #92-no-op; open 29) + AUDIT-R58.md full (R53 + A57 + R4 SOUND,
0 faults, 6 INFO) + OPEN-FIXES.md head/tail (R54 header L1 + R53/R52
body). Everything else (A57/R4/v3 bodies, R52/R53, PUBLISH-R9,
SPECAMEND-R1, R14-FULL, Q15, R-series, H-packets, #86-#91) carried
SECOND-HAND via R54/A58/#92 folds ONLY; DIRECT owed at R31 /
NEXT-AUDIT. No .c read. No commits.

Verdict: Publish? NO. 10 GO + wall/iOS GO; 11 NO-GO; ZERO flips vs P9.
THREE hard-blockers stand (narrowed-or-advanced). Zero tree movement
beyond M38 (freeze 549d27ab staged-uncommitted). No verdict-grade move
HERE; verdict-grade rides R31.

## 1. Decisions owed (owner/parent — nothing decided HERE)

- D1 LICENSE (G20, blocker-11 lineage): G20 memo-only. O1 license
  ruling still owed: license choice + header/attribution text +
  third-party notice review. Blocks spec-final + any public tree.
  Owner: parent. No lane action until ruled.
- D2 L0-COMP ticket (coordinator, UNBLOCKED decoder-axis, addendum
  owed): e00 stays LANE-OUT (RAW n+6) until ticket rules. Addendum
  gaps STILL OWED per R54: (i) HUF-mass-gated 32.9% (4389/13325);
  (ii) option-B run-list; (iii) option-C criteria + latest-decision
  round; + Q6 cite as second witness to non-transfer. R37-ERRATUM
  governs cites ("decoder-REFUSE vs oracle-ACCEPT" /
  "u6x residual/under-narrowed refuse gate" / "P0-R7R1 refuse-side"
  ONLY). R54 window adds zero L0 contact (A57/R4/v3 all clean).
  Never lead any emission round with e00; Q15-r43 / R14-FULL r43-leg /
  SPECAMEND e5/h1 legs are defined-inputs, NOT e00.
- D3 N5 acceptance ceremony (parent/owner): "N5 demonstrated,
  acceptance-owed" ONLY (A45-F4 chain + A57-carry + #92-carry).
  Ceremony rides TAIL-REGRIND completion. Never cite N5-accepted bare.
- D4 SPEC-v3 compile + adopt (parent/spec-lane): v3-DRAFT FILED
  (= v2 + SPECAMEND-R1 2 slips, head-only intake R54, staged
  record-never-row). Compile (Slip-1 L329, Slip-2 L327/L328,
  S3.13-reconfirm) + adopt + decoder/testlane S3.10-audit +
  non-u33/u35-arm audit all parent-owed. v2 FROZEN until compile.
- D5 M38 commit (parent): freeze 549d27ab staged, not a git repo.
  Parent commits; lanes never invent repo state.
- D6 L106-t5b-typo fix (parent/doc-lane): Q15-ANSWERS.md L106 65-char
  -> JSON-sha; u34-bar uses corrected sha. A55-F3/A56-F3/A57-carry
  CONFIRMED.
- D7 R4 hash reconcile (lane/parent): brief 0a4122e0 vs R4-measured
  29b69ff9 (size/lines match 262577B/7413L, r4work cmp-clean vs
  lane). Record-stands-until-re-measure; CLEAN pins to 29b69ff9
  bytes; verdict-grade use must pin sha explicitly. Never-a-fault.

## 2. Artifact checklist (publish tree inputs)

- spec-v3? STAGED, not shippable. v3-DRAFT-filed head-only (R54
  intake); compile+adopt owed (D4). v2 FROZEN = current bible;
  V2-V3-MAP cites valid. SPECAMEND-R1 arithmetic AUDIT-VERIFIED
  (A56 §3). Gaps: S3.13-reconfirm, decoder/testlane audit (WALLED
  bug-shape +255+u32/absolute-255-5B), non-u33/u35-arm audit.
- portrepo? FROZEN-UNCOMMITTED. M38 freeze 549d27ab (dec 1928 lines /
  70901B per R3-record; enc untouched since M34 per ENC-VERIFY-R1
  4-markers + 18/18 + 24/24). pack9-state testlane enc (7413L/
  262577B) is R14 DUT, NOT a merge record — never conflate.
  M38-commit parent-owed (D5). No tree beyond M38 anywhere in window.
- DERIVATION? STAGED through H52, merger-owned. H52 packet-15 STAGED
  intake-grade (P9/R51/A55 rows + #89/#90/#91-intake + D5-delta;
  counters R52-closed-after-merge). H53-owns-next (R52-row + A56-row
  + R31-if-filed + R8-row-when-GREEN + A54-row-remainder +
  #80/#82/#85/#88/#90/#91/#92-intake; additive H38..H52). Promote =
  merger applies H38..H53 post-merge; NO direct claim in any packet
  row HERE. R57-F5(b) H50-trim body-one-liner owed next body touch
  (notes-side ADOPTED R54).
- battery pins? BASELINED, regrind-owed. TAIL bar UNCHANGED: FULL
  59752 DEC=0 + ENC==16794 + COMP==45.2% EXACT + RAW-89 exact redrive
  + N4-reconcile + N5-ceremony + N8/F2 re-confirm + fresh unit +
  twobuild re-run. R8 6/11-partial (#87-stated via #88..#92/R52/P9,
  DEC-0-ENC-EXACT-so-far; slices 42-76 + anchors + COMP-re-measure
  OWED; NEVER graded here). ENC-untouched 4-marker + 18/18 + 24/24
  baseline stands; ANY ENC/COMP delta at regrind = contamination
  flag. Pin batches DONE: PINSET-90/90 (M38), R14-IDENT-13 GOLDEN-7
  ENC-18 (R14-FULL), IOS-R4 absolute pins (CLI-path), m24/m26 re-pins
  (R19), m29-e2b-term (M30). Pin batches OWED: u18-cap-caveat c042/
  c043 CLI-path batch (rig-compare exempt-or-re-cap), L106-t5b
  corrected pins at u34, TC1/trailing-short unit/battery pins,
  R10-shape pins, M28-T4 n39-shape pins (pin-able vs R13 32B).
- sanitizer pins? LANE-CLEAN, verdict-owed. R2 CLEAN-M36 (R44) + R3
  CLEAN-M38 (R46, A49-corroborated) + R4 CLEAN-lane-enc-pack9-state
  (R54 FIRST direct: selftest-14/14 + probe-match + carryover-6/6 +
  fuzz-1.6M-0-anom + leaks-11x0-zero-alloc + F1-NO-NEW-EVIDENCE).
  R4 = FIRST sanitizer signal on pack9 NEW code (u33/u35 arms +
  solver + emission seam); P9 premise "no-new-sanitizer-in-window"
  NOW-STALE (R58-F6). Residuals owed: scratch-pointer leg, byte-IDENT
  goldens re-run (e5/h1/r43/d8/d9/t5a/t5b substituted out-of-wall),
  L5/L9/generalization fuzz (u34 gaps), hash reconcile (D7),
  739-delta accounting (acc 391043 vs raw+comp 390304, R58-F4),
  LSan-Darwin-blind, time-bound extension.
- iOS pins? DUT-day DONE, verdict-owed. IOS-R4 179/179 DUT==M38 +
  WATCH-29 silicon-accept (H4 corroboration, bar UNCHANGED) +
  one-tree-behind-CLOSED + CAVEAT-A/B + gaps-a/b/c/d. Verdict-grade
  rides R31. iOS-DROPS-OUT of open-list lane-side (P9 THREE).
- docs? STALER. G21-65/18 latest-declared (#92); value-diff-preferred
  (65-64=1 / 65-63=2 / 65-62=3 / 65-61=4). Never cite 64/18-or-earlier
  as current. R54 adopts 65/18; next touch re-declares.

## 3. Redaction / wall-audit needs (before ANY public tree)

- W1 Full re-audit owed (G19 red): R2/R3/R4 lane-CLEAN legs +
  A49-corroboration + A50/A51-mailbox + A52..A58 uphold-carry all
  lane-side; verdict-grade DIRECT (R1/R2/R3/R4/PINSET) rides R31.
  Current wall: audit PASS standing; full-tree re-audit incl
  u19-u35/u6-series/c19/u7/pack9-state at final freeze still owed.
- W2 Oracle-byte hygiene: NO oracle-derived bytes ship. Redact/verify:
  queryprobe goldens (Q11/Q14/Q15 vectors — out-of-wall HERE, never
  re-embedded), M28 OPIN full-hex pins + R13 §2 full-hex (testlane
  only), R4 in-wall reconstructions (e5-rebuild/h1-INH — rebuilds,
  not goldens; confirm no golden paste), battery corpus cells,
  oracle-cache anchors (summary_fulltier.json cites = counts only).
- W3 Evidence separation: tmp/ evidence (decfuzz pools, fullrun.py
  outputs, r4work scratch, throwaway runners, lane gaplogs) NEVER in
  publish tree. Publish tree = portrepo freeze + compiled spec + test
  pins + DERIVATION-promoted + audit/sanitizer verdict-grades only.
- W4 Derivation-vs-claim discipline: H-packets are staged intake-grade
  (merger applies); no packet row is a direct claim. PROVEN-vs-MERGED
  labels + #53/#58 STANDS (credit ONLY M23 T6 7/7) must survive into
  published DERIVATION verbatim.
- W5 L0 hygiene: e00 vectors + L0-COMP ticket text ship ONLY the
  ruled posture (D2); until ruled, e00-LANE-OUT + R37-ERRATUM cites.
- W6 Sanitizer honesty carries: hash-mismatch record (D7), 739-delta
  note (R58-F4), LSan-Darwin-blind, substituted-goldens list, scratch-
  leg-owed — all must appear in published sanitizer section, not be
  silently dropped at verdict-grade.
- W7 P9-F3-nit CORRECTED HERE (one-line sequencing fix owed since
  A56-F3, carried R57/#92): correct form is "#89-predates-R51
  no-fault" (established supersession pattern; both fold same three
  + #89 R8-carry; no fork either direction). P9's inverted
  "R51 predates #89" is SUPERSEDED by this line. Verdict-immune.

## 4. Blockers + sequence (15; P9's 14 rolled + R4/v3/A58 deltas)

1. TAIL-REGRIND post-M38/post-R23 (parent long-run ONLY; ~4968s wall;
   R23-FLUSH4 resume recipe; M38 freeze else fresh-freeze + Blocks
   1-4). Sole P0 closer. Gates P0 + G6 + G5-decode-leg + dec98->99.
   TOP — unchanged.
2. R31 VERDICT post-GREEN (OWNS, not filed): P0-close + Q11-GRADE
   (pack6d-H1 + pack6e-H2 + Q14 + pack6f + pack7 + pack8 + R14-FLOOR/
   FULL + SPECAMEND-compile-note + v3-grade-spec-leg + R4-grade-
   sanitizer-leg + A57-grade + IOS-R4-grade + P9-grade + P10-grade) +
   R7-DIRECT + 77-pin + F3/F4 + R1/R2/R3/R4/PINSET-DIRECT + INFO-2 +
   folds + INFO dispositions (R50-F3/F4 .. R58-F1..F6) + re-derive.
3. Q11-CONSUME remainder (narrowed R51, UNCHANGED R54): e5-parse +
   h1-payload PINNED-class CLOSED; owed = u34-generalization (pack9
   gaps 1-4) + H3 + 43B-source + u18-skew + BODY-erratum + L106-fix +
   per-vector-C + nSym + overflow + ib1 + U3/PAD1 + g6 + estimator +
   remainder. Enc moves on emission bytes only.
4. SPEC-v3 compile + adopt + audits (parent; D4). Blocks spec-final,
   never battery. v3-DRAFT-filed ADVANCES SPECAMEND-v3-carry (was
   slips-filed, now draft-filed).
5. LICENSE O1 (D1). Blocks any public tree.
6. L0-COMP ticket ruling + addendum (D2). Blocks e00/E1-closure
   claims; decoder-axis UNBLOCKED meanwhile.
7. NEXT-AUDIT FRESH (A57 CLOSED R52/A56/P9-window HERE never re-open;
   A56/A55/A54/A53/A52/A50/A49/A48/A46/A45/A44 CLOSED-window): OWNS
   R45..R54/R31/R44 + Q15-grade + pack7/pack8 + IOS-R4 + P7/P8/P9/P10
   + ENC + R3 + R4 + DUT + R14-PLAN/FLOOR/FULL + SPECAMEND + v3-draft
   + estimator + H44..H53 + #67..#92 + A47..A58 + R8-partial +
   R8-grade-check-if-filed + R58-F1..F6 disposition + R4-hash check +
   739-delta check + P9-F3-nit-CORRECTED-HERE check.
8. H53 packet + DERIVATION promote (merger applies H38..H53; H50-trim
   body line rides next body touch).
9. M38-commit (D5) + portrepo freeze hygiene (no tree beyond M38;
   pack9-state enc never conflated with merge record).
10. #53/#58 forged-vector cross-legs (STANDS through R54: no wrap
   probes incl A57/R4/v3-draft; credit ONLY M23-T6-7/7; compverify-
   grade 7/7 + oracle cross-legs owed).
11. Q15-ROUND probe half AFTER-REGRIND-GREEN-preferred (gap-i + F4 +
   F3 + Q13-1B-WATCH + tc14 + skew-candidate; pack7-ask half CLOSED).
12. R4 sanitizer residuals (§2 sanitizer pins) + R3-residuals-7 +
   A49-F1-one-liner + F2-29-exact + F3-Linux/M9.
13. R1/R2/R3/R4/PINSET-DIRECT verdict-grade -> G19 REAL + G2 banked
   (R2/R3/R4 triage-folded; verdict-folds ride R31; A51-DIRECT
   triage-fold still owed; R33b + R39-F5 ride).
14. Post-R11 confirmatory (T4-zero + T5-hygiene + q1-gate + L0[6]/
   Pass0/R16 + u32-fire-ENC + u18-cap pin-batch + L106-fix + (floor,
   cap) sweep + small-cap INFO).
15. Battery two-build -> G5 + R-130 breadth -> G14 (publish
   hard-blockers; all single-host27 clauses provisional until then).

Sequence: TAIL-REGRIND (1) -> R31 (2) -> NEXT-AUDIT (7) re-verifies ->
H53/merger (8) + v3-compile/adopt (4) + license/L0 rulings (5,6) ->
wall-audit W1-W7 -> publish. Q11 (3) + Q15-probe (11) + R4-residuals
(12) + post-R11 (14) run parallel, AFTER-GREEN-preferred where noted.
M38-commit (9) anytime parent-side. G5/G14 (15) last.

## 5. Status lines (carry-forward, exact-wording)

- Publish? NO (10 GO + wall/iOS GO, 11 NO-GO, ZERO flips vs P9).
- THREE: P0-tail-substantial (regrind-gated) + emission-partial-lane-
  CLOSED (covered-shapes 13/13 IDENT + FULL-CLOSED + Q15-inputs-
  CONSUMED + P9-graded + A56/A57-upheld, u34-generalization ZERO,
  verdict-grade owed) + H2/H3-parent-side + SPECAMEND-v3-parent-carry
  (ADVANCED: slips-filed -> v3-DRAFT-filed; blocks spec-final only).
- G8 holds lane-side (13/13 full-pinned 2nd, R4 adds zero emission
  legs — sanitizer-clean corroborates hold-while-generalizing, never
  identity-proof). G19 UP-pressure within red (R4 CLEAN pack9 NEW
  code FIRST round; premise-flip recorded, verdict-grade owed).
- N5-phrase + POST-GREEN-SPLIT STAND. #53/#58 STANDS. e00 LANE-OUT.
  R37-ERRATUM governs. G21-65/18-in-window (latest #92; next touch
  re-declares; never cite 64/18-or-earlier as current).
- Supersessions HERE: P9-F3-nit CORRECTED (§3-W7); R53-R4-absent
  STALE-per-R4-filed (R58 §1, adopted); P9-premise-no-new-sanitizer
  STALE-per-R4 (R54, adopted); P9-G21-62/18-in-window STALE (65/18
  latest); R52-P9-absent-note STALE (R53, carried).
- Second-hand ledger (DIRECT owed): A57/R4-bodies + R52/R53 + P9 +
  SPECAMEND-R1 + R14-FLOOR/FULL + Q15 + R2/R3 + IOS-R4 + H52 + #86-
  #92 (via #92/R54/A58 folds ONLY). PUBLISH-R5 DIRECT fold still
  owed (second-hand via #67 only). A54-DIRECT still owed (second-hand
  via R51/#89 only). R8-6/11-partial carried (#87-stated), NEVER
  graded here; fold-if-filed.
- Gaps: R58-F1..F6 disposition rides R31/next-audit; R57-F1..F6 rides
  R31/next-triage; R54-owns-OPEN-NEXT (R53-remainder + R57-F1..F6 +
  R4-residuals + v3-adopt-tracking; R55-numbering coordinator-
  confirms); H54-owns-next TBD-next-triage.
- Never cite: publish-YES / P0-closed / TAIL-green / regrind-waived /
  R4-closes-P0 / R4-closes-G19 / A57-closes-P0 / v3-compiled /
  v3-adopted / SPECAMEND-closed / N5-accepted-bare / e00-closable /
  r43-is-e00 / 64/18-as-current / R8-graded-HERE / P9-nit-open /
  sanitizer-closes-emission / hash-mismatch-as-fault / pack9-filed /
  enc-merged / M38-committed / derivation-current-HERE.
