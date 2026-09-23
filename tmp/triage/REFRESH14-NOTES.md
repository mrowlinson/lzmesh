# REFRESH14-NOTES.md — OPEN-FIXES refresh14 (M31-u6v-REFUSED + COMP-R14-R12CD-PROVEN + 869/0 + u29-wiring)

Date: 2026-09-17. Folds: DECISIONS.md M31 (u6v Q1+Q2
REFUSED+reverted on o79 B1-misfire, u29 held non-final,
unit 869/0 FULLY GREEN incl m26-repin) + COMP-VERIFY-
R14.md (M30 DUT, R12CD PROVEN independent, 29/29 row-
ident, 0 drift, E2b CLOSED holds, E2c live) + GAPLOG-u6v
FINAL (FLUSH2-4: Q1 gate + B1 reject leg + B2/B3 pins,
e00-8 code-level 8/8, ZA 0/415 in-wall, compile clean) +
GAPLOG-u29 Tasks 1-2c (SHAPE-R-TRAIL plan + hunks1-4, no
Tasks 3-5, no VERDICT, non-final) + GAPLOG-u27 (no
change, VERDICT folded r13) + CLAIMS-R4-NOTES (folded:
44/18/12, #62/#64-#67 graded, #68/#69 LANE-ONLY) +
prior OPEN-FIXES + REFRESH13-NOTES. COMP-R10 NOT folded
(not in allow; R14 adds no R10 restatement — fold still
owed). No .c read. No commits.

## Source-by-source delta

- M31 Round-19 (dec-u6v P1 Q1+Q2 REFUSED+reverted, enc-
  u29 held non-final): T1 u6v VERDICT Final read (10:57,
  FLUSH4: code-level e00-8 8/8 map, ZA 0/415 in-wall,
  compile clean, no oracle run — wall); u29 NOT final
  (log ends Task 2c, code+log moving 10:58 mid-merge)
  -> enc HELD (merge code ONLY if FINAL). Pre-merge
  dec diff EXACTLY 6 u6v add-hunks + 1 port-newer M23
  comment; syntax-gated clean pre-copy. T2 wholesale
  (cp + M23 comment re-apply, 1741 lines, zero other
  edits) -> unit REGRESSION -> REVERTED by exact 6-hunk
  reverse (1515 lines = M30 size, 0 u6v refs, M23
  comment intact; size + lines + gates match). Enc
  untouched (M30 u27 state). T3 build zero-warning both
  states. T4 merged gates FAILED at comp-roundtrip
  (L0cap n=62880 decode=0; was PASS). T5: merged zeros-
  62880 e00 -> 79B rc=0; port-dec-port79 rc=10 REFUSED
  0B; SAME 79B via oracle rc=0 62880B BYTE-EXACT —
  dec-side defect (M17 leg logic): B1 arm matches
  oracle-accepted u17 later-block multi-block L0 layouts
  whose L-field model B1 does not cover (Q1 skips, no-
  Huffman). Controls pass (single-L0 1000, run22 e05).
  Merging would flip M22-CLOSED o79 legs exact->refused.
  T6 re-gate: unit 869/0 FULLY GREEN (30 binaries;
  comp-roundtrip L0cap PASS again; m26 24/0 + m21-wrap
  8/0 repinned post-M30 — M30 3 FAILs gone too);
  selftest OK; smoke PASS. e00/ZA binary proof NOT RUN
  (blocked by refusal; e00-8 code-level-only; ZA accept
  leg already oracle-GAP). No REFUSE-override without
  coordinator order (M18 precedent).
- COMP-VERIFY-R14 (M30 DUT, u27 merged; oracle 5bd4fef5
  R3-R13-identical; frozen bin, ALL probes vs freeze;
  R12CD PRE=R13-frozen; no source, no commits): R12CD
  PROVEN independent. Merge confirm: POST differs from
  R13 frozen (expected); unit 827/3 at runtime (all 3 =
  interior-G3-12 n31 stale veto pins; task-2 sweep proves
  oracle agreement 129/185 ident, rest both-valid exact
  legs). Pins 15 (5 goldens x3 sels): flips 15/15 PRE-
  RAW->POST-COMP, pinok/frameok/legs/ident 15/15, full-
  hex PHEX, PINSEL 5/5 selector-independent, modes as
  claimed. Vetoes 18: flips 0, rawok/legs 18/18; oracle
  agrees RAW 12/18 (TIER/REM9a/REM9b/TRAIL1 incl 9/10
  knife-edge) + oracle COMP on LITHUF/TRAIL2 x3 each
  (legs exact, fail-safe). E00 5: POST RAW + legs 5/5
  (E-e00 oracle COMP87 Huffman gap, legs exact). Sweep
  e05 1172: flips EXACTLY 185 (claimed-count match),
  ALL RAW->COMP, wide&&rlast>=10 185/185, BADFLIP 0,
  legs 185/185 (oracle-accepts 100%), ident 129/185
  (56 both-valid: 19 port-tighter oracle-RAW + 37 split
  COMP 11/6/20, all legs exact); NONFLIP 987 PREBYTES
  987/987 byte-frozen + 121 pre-existing style nonident;
  FAILSAFE 48/987 legs exact (known-gate TIER/lit-HUF).
  0 crash/nondet. Full corpus 29/29 row-identical (179
  + E2c witnesses/sweep + bandext + E2b-R13 + keptlegs
  64/64 + TOKREPEAT/SHAPE-R/R12/R12B/SUF/E2a/sliver8/
  e00ZA + EXP/M12): port COMP 130, self 130/130, ident
  166, legs 175/175 — zero drift. E2b stays CLOSED (u27
  disjoint from term shapes); E2c veto fully live.
  R12CD-CONFIRMED. Residual: trailing shorts, U25-HUF,
  j==0, g2b, U23-TOKREPEAT, rem<9 analogs, U10-CNT,
  k>10/Huffman/e00-E1, seq/text, G4LONG, p31/e01, PMAX,
  G8, R-002; tests G3-repin (LANDED per M31) + u27 Task-3
  pins (now pin-able); battery re-baseline owed (R12CD
  ident counts new).
- GAPLOG-u6v FINAL (FLUSH2-4): FLUSH2 read full dec.c
  (1515 lines) + added lz_u6v_q1_gate (A1 exactly-N +
  tag-11 refuse + A2-A6 L0 bytes, T from inactive-head
  bit2, fail-open SKIP non-shapes, any_huf hardening).
  FLUSH3 read SPEC S1-S4 + AMENDLOG + u6t/u6u gaplogs
  (u6t S3.3.d-skip FALSIFIED as bulk) + added B1 reject
  leg (ds-4<=L<=ALIGN32-4, shape-narrow, out-of-range
  FAIL only; in-range accept leg = replay widen/clamp
  GAP, R8R2 L=30 still refused) + B2/B3 verified
  already-compliant (pins, zero behavior delta).
  FLUSH4: e00-8 code-level 8/8 map (5x N-mismatch + 1x
  N-2 + 1x N-2 + 1x L0[8]); ZA 0/415 in-wall; no-regress
  reasoning (Q1/B1 narrow, B2/B3 comments-only; A4-A6
  s01-context-only -> battery-gate recommended); compile
  -fsyntax-only OK zero warnings. Then REFUSED at M31
  (B1 o79-misfire; Q1 never ran on binary).
- GAPLOG-u29 Tasks 1-2c (no Tasks 3-5, no VERDICT, non-
  final): Task 1 reads (R5 STALE note, triage13, M30 T6,
  v2 S5/S3/S4, precedents u28/u24/u21/u26/u27) + HOLE
  ANALYSIS (trailing-shorts all-wants-0; j==0 + R>=10
  need NO shape — TIER/HUF veto = correct RAW;
  interior+trailing combos future) + SHAPE-R-TRAIL pick
  (live prefix + R[1,9] trailing + small-R term; R==2
  safest new token; R==1 labeled U29-R1ABS). Task 2a
  plan (live takes u19-verbatim, term class by R S5.3.a
  formula, C18 identities, tok all-eq fold, comp_keep,
  gates kk>=2/nl>=1/R[1,9]/rem>=9/L1-5-9, disjointness
  both directions, inherits + U29-R1ABS/U29-CLASS,
  freeze plan, MANDATORY real-decoder verify). Task 2b
  hunks1-3 (decls, want arm u27->u29, seam else-route;
  terminator region untouched). Task 2c hunk4 (~340-line
  section: layout + want + emit, spec-pinned reuse).
  Held non-final at M31.
- GAPLOG-u27 headers: no change (VERDICT folded r13:
  7946/0 black-box). Merged M30 (see r13). PROVEN
  compverify-grade via COMP-R14 (see above).
- GAPLOG-u28 headers: no change (VERDICT folded r12).
  R14 rerun row-identical (E2b stays CLOSED).
- CLAIMS-R4-NOTES folded: PROVEN 44 / LANE-ONLY 18 /
  CONTRA 12 (8 res, 4 open: #39 #17b #53 #60) /
  no-claim 8. #62 u21-TOKREPEAT ->PROVEN (R12/R13 40
  reruns); u25 SPLIT #64 CONTRA[resolved] + #65 PROVEN
  (9B-gating + tok-0xC0 + veto-removal safe); #66/#67
  PROVEN (u28 emission + byte-identity); #68/#69
  LANE-ONLY (U25-HUF closure fail-safe-PROVEN, u27
  R12CD pre-merge/COMP). R4 audited refresh12 correct
  (4 closes + 3 landings + #53/#58 STANDS + 35B-ban);
  its 5 staleness items resolved HERE except COMP-R10
  fold (still owed). Triage input to R5: #69 PROVEN-
  ready (R14 15/15 + 185/185 + 987/987); #68 open.

## Counts

- Closed this refresh14: 7 (M31 CLOSED-REFUSED u6v-dec
  o79-misfire 1741->1515; u6v SPLIT-VERDICT B1-refuted/
  Q1-unrefuted/B2-B3-stand; COMP-R14 leg R12CD-
  CONFIRMED; u27 UPGRADED compverify-grade PROVEN;
  m26-3pin CLOSED-FIXED 24/0 + m21-wrap 8/0; G2 gate
  GREEN 869/0 fully; u29 PROGRESSED wiring) + CLAIMS-R4
  FOLDED (44/18/12, #62/#64-#67 graded, #68/#69 LANE-
  ONLY) + R14 drift-confined (29/29 row-ident, 185
  flips + 987 frozen, 0 regress, DUT=M30 frozen).
- New/updated this refresh14: u6v-rework row (dec lane,
  narrow B1 + real-decoder verify incl o79; Q1
  unrefuted; ZA accept leg oracle-GAP) + u29 TRAIL-
  wiring row (enc lane IN-PROGRESS, R[1,9] + term
  class, U29-R1ABS/U29-CLASS, VERDICT owed) + R12CD
  style-delta census (56/185 both-valid recorded) +
  R14-bundle rollover (R6 post-M30/M31 + COMP-R15 +
  COMP-R10 fold still owed + FUZZDEC-R9 + wrap-probe +
  M12 + o79-leg guard) + #53/#58 tension STANDS.
- Open: 16 (was 17: -m26-3pin CLOSED with no replacement
  row, gate fully green; u6v-rework inside P1; u29-
  wiring inside E1; R13->R14): 3 P1 (REV-e00-8 +
  ZA-mut-415 + Adv-s313-pending-reprobe, hunt code-
  refused round, rework owed); encoder docket 4 (E1-
  remainder + E2c-veto-live re-proven + E-B2-general +
  ENC-PARITY; E2a out, u21/u23/u24/u26/u27/u28 out,
  TOKREPEAT out, u25-35B out, E2b out, F5/bandext-moves
  out); 0 test-pins (869/0); 0 merge-pending; 1 rerun
  bundle (R14); models lump (R-002/R-100/Q26/U9-beyond/
  U15-G4LONG/G8/R-015-mech/R-116/dup-slot/S4.4-C-NEW1/
  U25-HUF/j==0/U27-REM9-live/g2b-reverse/rem<9-analogs/
  U23-TOKREPEAT-watch/trailing-shorts/U29-R1ABS/U29-
  CLASS); batch-7.

## Ranking rationale (hunt TOP code-refused round; encoder E1-remainder u29-wiring; COMP-R14 done; gate green)

Decoder holds TOP, downgraded from reads-active to
code-refused: u6v Final LANDED then REFUSED at M31 (B1
o79-misfire dec-side: wholesale 1741 -> comp-roundtrip
L0cap regress -> exact reverse 1515 = M30). Q1 e00-8
gate UNREFUTED (code-level 8/8 map stands, binary run
owed); B2/B3 pins stand; ZA-415 accept leg = replay
widen/clamp GAP (oracle-needed). Rework owed: narrow
B1 off oracle-accepted L0 multi-block later-block
shapes + REAL-decoder verify both sides incl o79 (M31
T5 pin = regression gate). No dec merge M26-M31 (six
rounds; e00/ZA re-frozen row-ident R11+R12+R13+R14).
REV-8 + ZA-415 persist R8; exclusions cap+wrap+overlong
silent, slack 2/417 closed. Adv-s313-4 stays cheapest
dec close (R5 M22 DUT; M23 u6r likely closes; re-probe
decides — no battery rerun R14). #53/#58 forged-vector
stays merge-proof-only (R14 also no wrap rerun —
tension STANDS).
Encoder second, docket = E1-remainder + E2c-live: u27
R12CD compverify-PROVEN (M30 163/163 + R14 15/15 pins
ident + 185/185 flips accepted + 987/987 frozen;
U23-R12C/D closed; 56/185 style deltas both-valid
recorded). E2b stays CLOSED (R14 rerun row-ident);
TOKREPEAT row-ident; E2c veto live (sweep/bandext row-
ident, VETOEXACT holds). u29 SHAPE-R-TRAIL wiring IN-
PROGRESS (Tasks 1-2c, hunks1-4; Tasks 3-5 + VERDICT
owed; held non-final M31) — first trailing-shorts
lane. E1 net unmeasured until R6 post-M30/M31 (shrinks
u23+u27, grows g2b only). E-B2 seq/text (Huffman packer
+ scheduler) stays structural remainder. Proof bundle
third (R6 re-baseline + COMP-R15 + COMP-R10 fold +
FUZZDEC-R9 + wrap-probe + M12 + o79-leg guard + R-R15/
R-116; unit 869/0 GREEN, 0 pin rows). Models fourth
(C11 closed; +U29-R1ABS/U29-CLASS, u6v-B1-refuted out).
Perf/docs batch last.
Re-rank u6v/u27/u29: u6v = SPLIT-VERDICT code-refused
(B1 refuted on o79, Q1 unrefuted code-level, rework
owed — TOP priority, ahead of structural Huffman/seq-
text); u27 = CLOSED-PROVEN compverify-grade (R12C/D
oracle-proven at merge + independent R14; strongest
encoder close alongside E2b); u29 = IN-PROGRESS wiring
(TRAIL plan + hunks1-4, VERDICT owed; next merge
candidate with u6v-rework).

## Reruns owed (verify lanes, not triage)

1. Fullbattery-R6 post-M30/M31, re-baselined (E1 drop
   incl u23+u27 + E2b-459 ident count + E2c-120 ident
   count + R12CD 129/185 ident counts + g2b E1 growth
   + Adv-s313 M23-close confirm + E2a ceiling hold;
   R5 DUT=M22 staleness; R12CD ident counts new).
2. COMP-R15 u29 census (TRAIL flips byte-ident vs LIVE
   oracle? R-class legs? 0 other rows move?) on post-
   u29 DUT (R14 DUT=M30 predates u29).
3. COMP-R10 fold (implied ran; u23 census compverify-
   grade; cite nothing beyond R11/R12/R13/R14
   restatements until folded; verdict10 graded R10
   direct — triage still owes fold for the label).
4. FUZZDEC-R9 post-next-dec-merge (no dec merge
   M26-M31; 4th-mech flips? zero new rows? same
   pools + frozen pair + pinned oracle).
5. Adv-s313 spot re-probe on post-M23 binary (cheapest
   Adv close; standalone or folded into R6).
6. Wrap-probe rerun with updated offsets (79B 3-block
   frames) + oracle cross-legs (closes #53 forged-vector
   + #58 u6r legs beyond merge-proof).
7. M12-62879/80 re-probe vs 3-block frames (CLI rc vs
   byte-exactness; enc/fuzz lanes).
8. R-R15 discriminating cell (§G-2) + R-116 dual-fault
   battery (NO wrap-adjacent shapes until C-NEW1 ruled).
9. D-B7 positive boundary probe (audit #14) + Huffman-emit
   cell + oracle cross-decode (audit #28) + Q26 collision
   cell + F §2 MTF vector + A2 quiet-rig rerun + Linux
   LSan/ASan (all still owed).
10. U23-TOKREPEAT watch (unobserved; R12B zero COMP/COMP
    non-ident, R12+R13+R14 add zero) + u21/u23 rem<9
    analogs (sibling-owned; u23 n29 golden needs re-proof
    if gated; u27 carries its own U27-REM9 live).
11. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/M6/M7
    controls as CR battery) + D-G1..D-G4 coordinator
    application to SPECFINAL-v2.
12. o79-leg guard (M31 lesson): multi-block L0 legs
    (self + oracle-cross on o79-shape bytes) mandatory
    for every dec merge; M31 T5 pin = regression gate.

## Staleness traps avoided

- R5 counts (E1 18189 / E2b 459 / E2c 120) are M22-DUT:
  HEAD has u21+u22+u6q+u23+u24+u26+u28+u27. E2b-459 is
  RESOLVED (R13 + R14 row-ident hold); never cite E2b
  as open. E1/E2c counts unmeasured.
- R12CD 129/185 ident is M30-DUT (COMP-R14): 56 non-
  ident are both-valid style deltas (legs exact), never
  defects. 48/987 failsafe = known-gate vetoes.
- "n39 35B oracle pin" stays REFUTED (live oracle 32B;
  R13+R14 port==oracle full-hex ident).
- F5/bandext "moves" are IDENTITIES post-M29 (F5 x3
  COMP32 ident + bandext kept 64/64 ident leg-closed;
  R14 row-ident holds); never cite as E2b->E1 growth.
  Only g2b reverse remains a both-valid move.
- "badkept=40" is a stale E2c-model label (oracle agrees
  byte-exact all 40). Kept-COMP leg closure 64/64 (R14
  holds).
- E2c veto live on HEAD (R14 sweep/bandext row-ident,
  VETOEXACT holds); the 120-cell battery ident count is
  NOT yet measured (R6 owed).
- u27 R12CD is compverify-PROVEN (R14 15/15 + 185/185 +
  987/987); cite as compverify-grade, not merge-grade.
- u23 Task-3 "u21 n25 26B EXACT" golden stays stale
  (25B post-u24 by design); R14 holds row-ident.
- COMP-R10 numbers must NOT be cited beyond R11/R12/
  R13/R14 restatements until the R10 fold lands.
- Unit gate: M30 827/3 stale-G3 -> test lane repinned
  G3 to COMP + m21-wrap 8/0 (M31 T6); M31 869/0 FULLY
  GREEN (30 binaries). No open pin row. Gate is green,
  not green-pending-flip.
- u6v as-landed is REFUSED (B1 o79-misfire dec-side);
  never cite landed B1 as live. Q1 e00-8 map is code-
  level-only (never ran on binary). ZA-415 accept leg
  is oracle-GAP (0/415 in-wall). Rework + o79 legs owed.
- Adv-4 still pending-reprobe (no battery rerun in
  R14; DUT M22 predates u6r). Do not cite either way.
- #53/#58 tension STANDS (R14 covers 179+EXP+M12+shaper+
  shapesuf+e2a+sliver8+e00za+shaper12+shaper12b+
  tokrepeat+e2c+bandext+e2b-R13+rsw2+keptlegs+r12cd only
  — wrap probes NOT rerun). Merge-proof T6 7/7 only.
- Dec: no dec merge M26-M31 (e00/ZA re-frozen row-ident
  R11+R12+R13+R14); u6t/u6u zero-code Finals per merge
  T1; u6v Final REFUSED+reverted (zero u6v bytes in
  tree). P1-ANSWERS unfolded by triage (not in allow;
  cite via u6v log only).
- u29 is wiring-only (Tasks 1-2c, hunks1-4); Tasks 3-5
  + VERDICT owed. Never cite TRAIL as live/proven.
  Held non-final at M31.
