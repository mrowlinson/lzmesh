# REFRESH7-NOTES.md — OPEN-FIXES refresh7 (M22/M23 + COMP-R7 + APPENDIX-G + u21)

Date: 2026-09-17. Folds: DECISIONS M22/M23, COMP-VERIFY-R7.md
(SHAPE-R POSITIVE 42/42 + E2a SPLIT-POSITIVE 29/36),
APPENDIX-G-EDGE.md (docket CLOSED: R-C11/R-R15/R-Q13 + C-NEW1/
C-NEW2), GAPLOG-u6r (FINAL) + u6q (FLUSH1) + u19/u20 (FINAL) +
u21 (Task-1) headers (u6s absent), CLAIMS-R2-NOTES.md. No .c
read. No commits.

## Source-by-source delta

- M22 (enc-u19 + enc-u20): u19 selective 6-edit script (u20 code
  present but not final — held per brief, watched), then u20
  FINAL mid-round (code stable since 08:03, verify-only after)
  -> wholesale cp, cmp identical (2660 lines); full delta vs R9
  = u19 + u20 hunks exactly, zero merge edits. Dec lane == port
  (u6p) so no dec merge; u6q gaplog landed 08:10 reads-only.
  Gates: build zero-warning, unit 569/4 (4 = m19-m12 stale
  even-split pins asserting oracle-REFUTED bytes), selftest OK,
  smoke PASS. SHAPE-R proof 52/52 (n24 12+12 COMP25B layout
  EXACT + byte-ident oracle; 4x8 n32 G8-superset flip while
  oracle stays RAW38 — G8-class review owed). E2a proof o53
  EXACT + o79 IDENT (U20-B1 CONFIRMED ds1=32768); slivers =
  TAIL13 policy delta, valid every leg both directions.
- M23 (dec-u6r #53): wholesale cp (diff EXACTLY the 2 u6r hunks)
  + 1 merge-lane comment fix (u6r-flagged stale "match clamps"
  line — the out-of-write-allow gap from u6r Flush 3, now
  closed). u6q still reads-only -> no merge; enc == port -> no
  enc merge. #53 proof on port binary 7/7 ALL-PASS; unit 636/6
  = 4 pre-existing m12 stale + 2 m21-wrap P2/P4 accept-pins
  flipped to refuse BY DESIGN (sizer=18 dec=0 both). 16 other
  binaries green incl m22-e2a 27/0 + m22-shaper 42/0.
- COMP-VERIFY-R7 (M22-frozen DUT): pinned mid-run after 08:19
  sibling dec relink (hash dc32d2bb -> 34960235, same size;
  freeze sha256 re-verified; shaper rerun byte-identical).
  SHAPE-R 42/42 byte-identical zero style delta (both fams, 7
  patterns, 3 sels; vetoes all agree-RAW ident; e00-Huffman +
  k>10 gaps lane-predicted). E2a 29/36 ident (o53 exact, B1
  confirmed, boundaries agree); TAIL13 FALSIFIED (oracle RAW
  tiny-tail split 9..12, 41-44B/67-70B windows). 179-corpus
  162->166 (+4 E2a only, 175 frozen). Shapesuf rerun
  row-identical. HEAD-vs-freeze sweep byte-identical (decode
  change zero valid-shape effect). Wrap probes NOT rerun
  (decode-owned; 79B 3-block offsets need lane update).
  Unit 638/4 (m12 stale only; +69 = m22 suites exact).
- APPENDIX-G-EDGE (docket CLOSED): R-C11-CLOSE binds C11
  (caller-cap D-G1 NEW PROBABLE — env-when-set else walk-exact,
  never small default; cap-stop-first reaffirmed PROVEN).
  R-R15-EDGE pins ds-only-cap512 behavior (IMPL-DEVIATION
  fail-closed TOLERATED interim; normative cap-prefix, cap-stop
  PREEMPTS end-checks PROBABLE interim; §G-2 discriminating
  cell prescribed; mechanism OPEN). R-Q13-CELL keeps Q13 +
  prescribes dual-fault battery (R-116 executable; wrap shapes
  excluded until C-NEW1). C-NEW1 OPEN (interim FAIL-both
  matches u6r; CR-battery docket prescribed). C-NEW2 WATCH.
  D-G1..D-G4 coordinator-owned; SPECFINAL unedited.
- GAPLOG-u6r (FINAL): 2-line match_len arm (wrapped||mc>MAX-2
  -> FAIL), compile green, forged probes 8/8 (P1 lit-refuse
  holds, P2/P4 match now refuse, P2b/P5/P6 accepts frozen,
  C18/C21 fire). 7/7 match-row agreement by mechanism+analogue
  (wrap-class deterministic FAIL restores pre-fix refuse);
  row-level close needs verify lanes. Stale comment gap closed
  by M23 merge lane.
- GAPLOG-u6q: still FLUSH1 reads-only (zero code). u6s absent
  (no-show). P1-mech-hunt has no active lane writer visible.
- GAPLOG-u19/u20 (FINAL, merged M22): u19 SHAPE-R live
  (21/21 + 36/36, C7 caveat -> resolved by COMP-R7 ident);
  u20 E2a split landed (839/839, o53 EXACT lane-computed,
  B1/TAIL13 gaps -> B1 CONFIRMED, TAIL13 FALSIFIED by R7).
- GAPLOG-u21 (NEW, Task-1 first flush): E1-next owner; bridge
  + R4 + u19/u20 reads done; shape pick next. Non-goals pinned
  (no p33+, no short-G4 relax, no HUF emission, no L0 finding).
- CLAIMS-R2-NOTES: R2 grades PROVEN 35 / LANE-ONLY 17 / CONTRA
  9 (3 open: #39 u10-CNT, #17b C21-e00-8, #53 u6p-match).
  Refresh7 resolves #53 merge-side (M23 landed, row-level
  owed), #56 u19 (PROVEN 42/42), #57 u20 (SPLIT: schedule
  PROVEN, TAIL13 falsified); flags u19/u20 staleness from
  refresh6 now folded. R2 re-verify items 1 (match-FAIL land),
  5 (u19 merge+COMP), 6 (u20 merge+COMP) DONE merge-side.

## Counts

- Closed this refresh7: 7 (M22-merge MERGED, M23-merge MERGED,
  u19 SHAPE-R PROVEN, u20 E2a-schedule PROVEN, u6r match-FAIL
  MERGED, COMP-R7 leg ran, APPENDIX-G docket ran) + R6
  closures hold R7 (shapesuf row-ident, C11 binding confirmed).
- New this refresh7: 4 rows (E2a-remainder-7/36, u21 E1-next
  in-progress, test-pin updates, R-116 executable) + R-R15
  narrowing + C-NEW1 docket + 2 carried notes (M12-tension vs
  3-block frames, fullbattery staler).
- Open: 18 (same count, changed composition): 2 P1 (REV-e00-8
  + ZA-mut-417, no R7 fuzzdec); encoder docket 6 (E1 +
  E2a-7/36 + E2b + E-B2-general + ENC-PARITY + u21); 1
  test-pins; 0 merge-pending; 1 rerun bundle; models lump (+
  R-116, + C-NEW1 docket, R-015 narrowed); batch-7.

## Ranking rationale (P1-mech TOP; encoder mostly proven)

Decoder holds TOP by elimination: the fresh divergence is
REVERSED (u6r landed M23, merge-proof 7/7) leaving the last
decode axis — REV-e00-8 + ZA-417 (no R7 fuzzdec; u6q
reads-only, u6s absent, no active lane writer) + the #53
row-level close (wrap-probe rerun with updated offsets +
oracle cross-legs). Encoder second but shrunk: u19/u20 proven
(SHAPE-R zero-delta, E2a schedule exact), remainder is the
E2a-7/36 sliver follow-up + E1-remainder under u21 + E2b +
structural Huffman seq/text. Proof bundle third (test-pins
re-green gate first — cheapest close; then fullbattery-R5,
FUZZDEC-R7 unblocked, wrap-probe rerun, M12 re-probe, + R-R15
cell + R-116 battery newly executable). Models fourth
(C11 binding closed; R-015 narrowed; C-NEW1 docketed).
Perf/docs batch last.

## Reruns owed (verify lanes, not triage)

1. Test-pin updates (test lane): m19-m12 x4 to 53/79B schedule
   + m21-wrap P2/P4 to refuse-pins; re-green unit gate.
2. Fullbattery-R5 post-M23 (E1/E2a re-census; expect drop from
   20,607; decides u15/u17/u18/u19/u20 narrowing + E2a-7/36
   census; reconcile 7-vs-8 sliver count note).
3. FUZZDEC-R7 post-match-FAIL (0 wrap-class flips? zero new
   rows? same pools + frozen pair + pinned oracle). UNBLOCKED
   (M23 landed).
4. Wrap-probe rerun with updated offsets (79B 3-block frames)
   + oracle cross-legs (closes #53 row-level; decode round).
5. M12-62879/80 re-probe vs 3-block frames (CLI rc vs
   byte-exactness; enc/fuzz lanes).
6. R-R15 discriminating cell (§G-2: ds-only cap ladder +
   full-cap control, byte-compare vs Apple).
7. R-116 dual-fault battery (fault pairs x full-cap +
   cap-ladder, dst-prefix observables, exact-fill controls,
   single-fault controls; NO wrap-adjacent shapes).
8. D-B7 positive boundary probe (audit #14, still owed).
9. Huffman-emit end-to-end cell + oracle cross-decode (audit
   #28).
10. A2 quiet-rig rerun + Linux LSan/ASan (still owed).
11. Q26 collision cell + F §2 MTF confirmatory vector (owed).
12. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/M6/M7
    controls as CR battery; rule PROVEN/PROBABLE) + D-G1..D-G4
    coordinator application to SPECFINAL-v2.

## Staleness traps avoided

- COMP-R7 DUT = M22 frozen, NOT M23: encode verdicts are
  M22-final; the 08:19 decode change is certified zero
  valid-shape effect (HEAD-vs-freeze byte-identical) but its
  WRAP behavior is unverified — #53 PROVEN still needs the
  decode-round rerun, not assumed from R7.
- 179-corpus +4 ident is EXACTLY the 4 E2a rows (plen+ident
  flip, other 175 byte-identical) — no other movement; the
  7/36 E2a non-ident live in the additive corpus, not the 179.
- E2a 7/36 non-ident vs 8 described window cells (r1/r2 9..12
  = 16394-16397 + 49162-49165): count to reconcile in
  fullbattery-R5; triage does not guess which cell differs.
- Shapesuf txt 69-vs-72 is a committed-filter artifact
  (id[1:3] drops p9; R6's own jsonl yields 69 under it) —
  row-level files are byte-identical, R6's 144/144 + 143/144
  claims hold. No action.
- e2a.py blocks() mis-fire does not weaken the E2a verdict
  (rests on byte-identity + ds0 headers + frame hex).
- Unit totals cohere across reporters: M22-gates 569+4=573,
  R7 638+4=642 (+69 = m22-e2a 27 + m22-shaper 42 exact), M23
  636+6=642 (+2 = P2/P4 by-design flips). No hidden suite
  delta.
- DIVERGENCE-R4 DUT = M16: E1/E2a battery counts are ceilings,
  now staler (u19/u20 proven narrowing unmeasured). No
  battery claim may cite R4 counts as HEAD state.
- APPENDIX-G rulings are second-hand where noted (R-R15
  PROBABLE interim from one measured class + forbidden-report
  shape; C-NEW1 declined for lack of CR-observable vectors) —
  triage records confidence levels verbatim, does not upgrade.
- M12 "62880 accept" tension now sits on moved frames (79B
  3-block at 62879/62880); the owed re-probe must target the
  M22 schedule, not the old 27B single.
