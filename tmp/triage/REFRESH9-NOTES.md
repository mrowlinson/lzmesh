# REFRESH9-NOTES.md — OPEN-FIXES refresh9 (M25 + FUZZDEC-R8 + COMP-R8 + u21 proven + 4th-mech hunt)

Date: 2026-09-17. Folds: DECISIONS M25 (M24 carried), FUZZDEC-R8.md
(M24 DUT, 2-row delta 425->423), COMP-VERIFY-R8.md (M24 DUT, E2a
34/36 ceiling + sliver-8 8/8 + e00/ZA spots), GAPLOG-u21
(VERDICT) headers, verdict REFRESH7-NOTES (its M25-absent +
R8-absent + triage8-stale notes now SUPERSEDED — graded direct
here). u23/u6t gaplogs ABSENT (no-show). No .c read. No commits.

## Source-by-source delta

- M25 (enc-u21 SHAPE-R12): wholesale cp lane->port (3007 lines,
  cmp identical); delta = exactly 8 u21 hunks (fwd decls, want
  doc/arm u19->u21, seam docs/route u19-check+u21-else, appended
  292-line u21 section); zero merge edits; dec untouched (lane ==
  port + 1 port-newer M23 comment; u6s planning-only, u6q already
  M24 -> no dec merge). Gates: build zero-warning, unit 691/0
  GREEN (first 0-FAIL gate since M20; M24's 5 m22-e2a stale pins
  fixed test-lane-side incl new m24-e2a-tail 18/0 + m24-u6q-dec
  19/0; byte-freeze holds), selftest OK, smoke PASS (1232 e05).
  T5 SHAPE-R12 proof on port binary 21/21 (7 cells x e01/e05/e09:
  pre-RAW n+6 -> post COMP at lane-predicted sizes EXACT,
  SELF-exact + ORACLE-ACCEPTS + port-dec-oracle; e00 stays RAW
  7/7; u19 n24 + run22 FROZEN 6/6; determinism 5/5 on lit2 cell).
  Byte-ident 9/21 (lead2 3/3, litsingle 3/3, 3singleton 3/3);
  style deltas 12/21 ALL lead1-family (r0=1): oracle emits
  tok-REPEAT (modes 0x48, 1B shorter) where port emits tok-RAW
  (0x40) on all-equal tok pairs — S5.5 all-equal->REPEAT
  mode-selection delta, G8-class, both legs exact (new row
  U21-TOKREPEAT, enc-lane owned, not merge-blocking). T6
  U21-LIT2 VERDICT: CONFIRMED — oracle ACCEPTS all 6 lit2-shape
  emissions byte-exact AND byte-IDENTICAL to oracle enc on all 6
  (no REFUTED record needed). Transient probe, rm after.
- FUZZDEC-R8 (M24 DUT beef761f, NOT M25; oracle pinned R2->R8
  bit-identical): PASS-WITH-KNOWN-REMAINDER (2-row delta).
  107,520 mutants + 2,240 valid (109,760 pairs), ~221k execs.
  Findings 425->423 (added 0 rows); both-ok 27,785->27,787 (+2
  flips) + both-refused 81,550 exact standstill; 0 crash/timeout/
  nondet/valid. REV 8/8 still REV (all plen==raw, R8-port ==
  R7-port behavior) — 5B-overlong hypothesis FALSIFIED for
  carried rows; exclusion chain now cap (M20) + wrap lit/
  decode_len (M21) + wrap match (M23) + overlong-5B (M24), ALL
  silent on carried REV. ZA 417->415 (closes s06-n64-alphabet e09
  bit3 + s10-n63-sparse e01 bit1, both redrive both-ok-equal
  byte-exact; e01 50->49 + e09 35->34 exact) — slack arm
  BEHAVIORALLY CONFIRMED narrowly (refuse->accept MUST be slack
  by arm-direction elimination; oracle ok 64B/63B constant, R7
  refused, R8 ok byte-exact); remainder 415 non-slack (e00 288 /
  e01 49 / e05 44 / e09 34; 10/10 smallest ZA-CONFIRMED).
  Overlong arm SILENT (0 flips either direction; live per M24 T6
  P1 forged REFUSE, but no carried row exercises a 5B-overlong
  path). Repros R8R1==R7R1, R8R2==R7R2. TRUNC/REV-1024/lookalikes
  stay GONE; valid 2240/2240 agree; expansion GONE (DIFF 0 over
  all pairs); C11 holds.
- COMP-VERIFY-R8 (M24 DUT beef761f, NOT M25; frozen bin, ALL
  probes vs freeze; no source read): E2a 29->34 (EXACTLY 5
  sliver rows flip at R7-oracle sizes, other 31 byte-frozen; port
  COMP 34/34 self, ORACLE-ACCEPTS 34/34, p_dec_o 36/36, 0 crash/
  nondet); sliver-8 forensics 8/8 ident/self/o_dec_p/p_dec_o/
  END-exact (incl 3 out-of-corpus windows; ds chains exact;
  tail-12 hex tag00 exact); TARGET CORRECTION 34/36 = true
  ceiling (2 U10-CNT cells 65536/100000 port-RAW vs oracle-COMP
  79B, u22 leaves n>65535 RAW by design, frozen; u22 "7 flips"
  text miscounts 5 slivers + 2 U10-CNT, code exactly right).
  e00/ZA spots Part A 37/37 valid ident (u6q valid-shape no-op)
  + Part B 246/246 mutant differential agree (fetch/slack paths).
  179-corpus ROW-IDENTICAL (166 ident, EXP/M12 identical);
  SHAPE-R 124 + SHAPE-P-SUF 175 reruns ROW-IDENTICAL. Unit 649/5
  confirms M24 T5 exact (+12 = m23-match-wrap 12/0 resolves
  triage8 trap). Verdict: M24 CONFIRMED both halves.
- GAPLOG-u21 (VERDICT): SHAPE-R12 LIVE (lead r0 in {1,2} +
  isolated interior singletons, rest long, last long; L1/5/9).
  83/83 lane checks 0 fails first-run-green (E1-trigger flips
  EXACT memcmp incl U21-LIT2-live tok 07 87 cell; vetoes
  fail-safe RAW: trailing short, interior r2, adjacent shorts,
  TIER-1 n13, TIER-2 n24, lit-HUF); disjointness PROVEN
  (u19==1/u21==0 + u19==0/u21==1); byte-freeze (u9-u20/u22 funcs
  untouched + bytes ident); C11 -Wall -Wextra clean. Gaps carried
  to u23: U21-R12B, k>10/lit-HUF + e00-E1, seq/text general,
  U19-REP1/U19-L9S/U12-L1VIS/R-002 inherited, U18-PMAX.
  Byte-identity NOT claimed in-lane (S5.9.a) — merge T5/T6 is the
  oracle verdict (21/21 + LIT2 6/6).
- u23/u6t gaplogs ABSENT (no-show, u6o/u20 pattern): u23 owns E1
  remainder after u21 (U21-R12B + TOKREPEAT + k>10/HUF + e00-E1
  + seq/text + PMAX + U10-CNT + F5); u6t owns the 4th-mechanism
  hunt (REV-8 + ZA-415, non-wrap non-cap non-overlong non-slack).
- Verdict REFRESH7-NOTES (carried, supersessions): its "NO M25",
  "FUZZDEC-R8 ABSENT", "triage8 no-new-compverify STALE" notes
  are SUPERSEDED — M25 exists (graded from DECISIONS direct),
  FUZZDEC-R8 exists (graded direct), COMP-R8 folded here (not
  owed). Adopted verbatim otherwise: 7-vs-8 reconciled (5+2 /
  5+3), ceiling 34/36 HIT, +12 resolved (m23-match-wrap),
  #53 tension STANDS (COMP-R8 also no wrap rerun), G2 pin-churn
  (now CLOSED-FIXED at M25 691/0).

## Counts

- Closed this refresh9: 7 (M25-merge MERGED, u21 SHAPE-R12 PROVEN
  incl LIT2 CONFIRMED, FUZZDEC-R8 leg ran 425->423, COMP-R8 leg
  ran 34/36 ceiling, E2a-remainder PROVEN except U10-CNT, u6q
  SPLIT-verdict, m22-e2a 5-pin FIXED 691/0 green) + 7-vs-8
  RECONCILED + R7 closures hold R8 (TRUNC/REV-1024 gone, valid
  2240/2240, expansion GONE, C11 holds).
- New this refresh9: u6t 4th-mech hunt row (TOP, no-show) +
  E2a-ceiling-note (recorded 34/36) + U21-TOKREPEAT row (12/21
  lead1) + u23 no-show row + R9-bundle rollover (FUZZDEC-R9 +
  COMP-R9 newly owed on post-M25; fullbattery-R5 staler;
  wrap-probe rerun + M12 re-probe carried) + #53 tension STANDS.
- Open: 17 (was 17, composition churn): 2 P1 (REV-e00-8 +
  ZA-mut-415, R8-confirmed, 4th-mech hunt, u6t no-show); encoder
  docket 6 (E1 + E2b + E-B2-general + ENC-PARITY + u23 + TOKREPEAT;
  E2a out, u21 out); 0 test-pins (ALL green); 0 merge-pending
  (all finals merged M25); 1 rerun bundle (R9); models lump
  (+TOKREPEAT/R12B, -LIT2, C11 closed); batch-7.

## Ranking rationale (4th-mech TOP; encoder shrunk again; pins green)

Decoder holds TOP by elimination, now one mechanism deeper: u6q
is SPLIT-verdict (slack PROVEN 2/417 narrow, overlong SILENT/
falsified on carried rows, no-op confirmed 37/37+246/246) and
R8 ran on the M24 DUT, so the persists are POST-fix verdicts —
REV-8 + ZA-415 need a 4th mechanism (non-wrap non-cap
non-overlong non-slack). u6t gaplog absent (no-show). #53 fuzz
leg closed R7; forged-vector leg stays merge-proof-only (COMP-R8
also no wrap rerun — tension STANDS). Encoder second and
smaller: E2a CLOSED-except-U10-CNT (ceiling HIT, 7-vs-8
reconciled), u21 PROVEN (LIT2 confirmed, TOKREPEAT 12/21 open),
E1-remainder under no-show u23 + structural Huffman seq/text.
Proof bundle third (test-pin item GONE — unit 691/0 green, first
0-FAIL since M20; cheapest closes now COMP-R9 u21 census +
FUZZDEC-R9 4th-mech + fullbattery-R5 re-census, then wrap-probe
rerun, M12 re-probe, R-R15 cell, R-116 battery). Models fourth
(C11 closed; R-015 narrowed; C-NEW1 docketed; +TOKREPEAT/R12B,
-LIT2; no change otherwise). Perf/docs batch last.

## Reruns owed (verify lanes, not triage)

1. FUZZDEC-R9 post-next-dec-merge (4th-mech flips? zero new rows?
   same pools + frozen pair + pinned oracle).
2. COMP-R9 post-M25 (u21 SHAPE-R12 census: byte-ident rate? E1
   drop? TOKREPEAT cells? 0 other rows move? self +
   oracle-accepts + p_dec_o legs).
3. Fullbattery-R5 post-M25 (E1/E2a re-census; expect E1 drop incl
   u21 + E2a ceiling 34/36 confirm; 7-vs-8 already reconciled,
   no action there).
4. Wrap-probe rerun with updated offsets (79B 3-block frames) +
   oracle cross-legs (closes #53 forged-vector leg beyond
   merge-proof; decode/compverify round).
5. M12-62879/80 re-probe vs 3-block frames (CLI rc vs
   byte-exactness; enc/fuzz lanes).
6. R-R15 discriminating cell (§G-2) + R-116 dual-fault battery (NO
   wrap-adjacent shapes until C-NEW1 ruled).
7. D-B7 positive boundary probe (audit #14) + Huffman-emit cell +
   oracle cross-decode (audit #28) + Q26 collision cell + F §2 MTF
   vector + A2 quiet-rig rerun + Linux LSan/ASan (all still owed).
8. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/M6/M7 controls
   as CR battery) + D-G1..D-G4 coordinator application to
   SPECFINAL-v2.

## Staleness traps avoided

- FUZZDEC-R8 DUT = M24 (beef761f), NOT M25: u21 bytes are UNTESTED
  on the fuzz axis. Immaterial to the dec verdict (u21 is
  enc-side; campaign exercises dec only) but no fuzz claim may
  cite u21 bytes as fuzz-tested. R9 decides post-next-dec-merge.
- COMP-VERIFY-R8 DUT = M24, NOT M25: u21 SHAPE-R12 is unverified
  there. The u21 oracle evidence is M25 T5/T6 merge-proof only
  (21/21 + LIT2 6/6) until COMP-R9 runs the census. No COMP claim
  may cite R8 shapes as M25 state.
- Verdict7 + triage8 staleness SUPERSEDED: "NO M25" / "FUZZDEC-R8
  ABSENT" / "no new compverify, COMP-R8 owed" are all stale as of
  this refresh — M25 + FUZZDEC-R8 + COMP-R8 all exist and are
  graded direct above. Do not cite the older notes for these.
- #53 forged-vector tension STANDS, not resolved: COMP-R8 covers
  179+E2a+shaper+shapesuf+sliver8+e00za only — wrap probes NOT
  rerun (same as COMP-R7 §5). Triage credits ONLY the M23 T6
  merge-time 7/7 as merge-proof; compverify-grade 7/7 + oracle
  cross-legs still owed (item 4 above). No upgrade to PROVEN.
- Unit totals: M24 649+5=654, M25 691+0=691 (+37 = m24-e2a-tail
  18/0 + m24-u6q-dec 19/0, exact; 654+37=691). No hidden
  green-red swap: byte-freeze holds everywhere, all 21 binaries
  green. First 0-FAIL gate since M20.
- E2a ceiling 34/36, NOT 36/36: corrects triage8 + u22-lane text
  ("29/36->36/36", "7 flips"). Code exactly right (5/5+3/3
  ident); only the prediction count text miscounted (corpus 7 =
  5 slivers + 2 U10-CNT). Cite 34/36 HIT + U10-CNT carried.
- DIVERGENCE-R4 DUT = M16: E1/E2a battery counts are ceilings, now
  staler (u21 proven narrowing unmeasured). No battery claim may
  cite R4 counts as HEAD state.
- Smoke 1232 PASS across M22/M23/M24/M25: valid-shape no-op for
  all four merges on the smoke corpus (not a substitute for
  R9 row-level verdicts).
