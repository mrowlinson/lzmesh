# REFRESH13-NOTES.md — OPEN-FIXES refresh13 (M29-u28-CLOSED + M30-u27-LIVE + COMP-R13 + u6v-reads)

Date: 2026-09-17. Folds: DECISIONS.md M29 (u28 E2b-TERM
merged, 145/145 3-leg, E2b CLOSED oracle-identical) + M30
(u27 SHAPE-R12CD merged, 163/163, R12C/D closed) +
COMP-VERIFY-R13.md (M29 DUT, E2b CLOSED independent,
20/24 row-ident + 4 improved, 0 regress, bandext 82->42,
unit 807/3 stale-F5) + GAPLOG-u27/u28 VERDICT headers
(u27 SHAPE-R12CD LIVE 7946/0, 5/5 + 185/185 black-box;
u28 32B already folded r12) + GAPLOG-u6v FLUSH1 (reads-
only: P1-ANSWERS Q1+Q2 + R8 + dec.c 1-100, zero code) +
prior OPEN-FIXES + REFRESH12-NOTES + CLAIMS-R3-NOTES
(re-read, no change). COMP-R10 NOT folded (not in allow;
R13 adds no R10 restatement — fold still owed). No .c
read. No commits.

## Source-by-source delta

- M29 Round-17 (enc-u28 E2b SHAPE-R-TERM rework MERGED,
  oracle-32B): T1 u28 VERDICT Final read (10:16, 78/78
  incl pin-32B x3 via REAL lane decoder + R-sweep +
  freeze, C11 clean); pre-merge diff EXACTLY 5 u28 hunks
  (fwd decls, want E2b branch REPLACING u26 broad veto,
  emit route, 364-line reworked section). No dec merge
  (lane == port + 1 port-newer M23 comment; u6t/u6u
  zero-code Finals; dec stable 08:35). T2 RACER: u27
  wiring landed 10:19:13+ AFTER 10:19:09 wholesale cp +
  cmp identical (3826 lines, zero merge edits) ->
  port-vs-lane residual EXACTLY u27 code (M26-precedent
  selective state, u27 excluded non-final, 0 u27 refs
  in port). T3 build zero-warning. T4 unit 807/3 (all
  3 = m27-e2c-veto F5-E2bE1 n39: port now 32B COMP =
  the fix; pins assert M27-true 45/RAW or 35/COMP
  drift; test-lane-owned flip owed). Selftest OK,
  smoke PASS (1232 e05). T5 145/145 ALL-PASS x3 runs:
  A M28-pin family bytes BYTE-IDENTICAL to pinned
  oracle hex + legs; B n39 ABC x3 32B layout EXACT
  (ds39 bo21 fo21, lit 8B, tok 07 C0, len 16 04,
  modes 0, 2/2/8/0, END) + SELF + oracle32 + IDENT +
  cross legs + determinism; C sweep n19/27 RAW-agree,
  n39/107 32B IDENT, n307 36B IDENT + legs; D E2c
  coherence x3 (F1 RAW35 / F2 RAW38 / F3 RAW30 / F4
  RAW39 + ident + legs; F6 COMP27 kept + legs) =
  veto-removal SAFE; E freeze (n24 25B, n30 27B,
  e00 F5 RAW45, determinism). T6: E2b SHAPE-R-TERM
  CLOSED at merge as oracle-identical roundtrip
  (u25 35B -> u28 32B); U25-OVH/LENORD closed per
  M28 pin. No REFUSE. E2b-459 ident count -> battery
  rerun.
- M30 Round-18 (enc-u27 SHAPE-R12CD MERGED, wide-gap
  rep-chain): T1 u27 VERDICT Final read (10:31, 7946/0
  incl 5/5 pins + 185/185 sweep lane-decoded exact
  black-box, C11 clean); pre-merge diff EXACTLY 9 u27
  hunk headers (fwd decls, want doc+arm, seam docs+
  route, ~382-line section); zero term-region change
  (u28 intact, rework-u28 both sides). u6v NOT final
  (FLUSH1 intake only, zero code) -> no dec merge;
  dec lane == port + 1 M23 comment (stable 08:35).
  T2 wholesale cp cmp-identical (4219 lines, 15 u27
  refs). Zero merge edits. T3 build zero-warning. T4
  unit 827/3 (all 3 = m26-shaper12b-veto interior-G3-12
  n31 x3: port now COMP 30B tag 01 = the u27 fix; pins
  assert M26-true RAW37; test-lane-owned flip owed;
  T5 proves oracle byte-ident on that cell). Other 27
  green incl m29-e2b-term 20/0 (NEW suite) + m27-e2c-
  veto 21/0 (F5 repinned to 32B post-M29) = F5/n39-pin
  ask CLOSED test-lane-side. Selftest OK, smoke PASS.
  T5 163/163 ALL-PASS: pre baseline exact 7-block
  reverse (3826 lines, 0 u27 refs); 6 flip cells
  pre-RAW n+6 -> post COMP lane-EXACT (A1 n33 27B /
  B n35 30B / C n36 31B / LR n33 30B / E n315 34B /
  VETO n31 30B, tag 01 x3 sels); SELF 18/18 +
  oracle-dec-port 18/18 + port-dec-oracle 18/18 +
  byte-ident 18/18 (incl veto cell); e00 RAW all 6;
  freeze byte-identical (u19n24 / run22 / u28n39 x3
  + self legs); determinism; run22 IDENT control.
  T6: SHAPE-R12CD LIVE at merge as oracle-identical
  roundtrip (U23-R12C + U23-R12D closed; exact-end
  rep-chain fully closed except trailing-shorts +
  lit-HUF shapes). No REFUSE.
- COMP-VERIFY-R13 (M29 DUT, u28 merged; oracle 5bd4fef5
  R3-R12-identical; frozen bin, ALL probes vs freeze;
  E2b PRE=R12-frozen; no source, no commits): E2b
  CLOSED independent 3-leg confirmation. Merge 21:
  flips EXACTLY 3 = F5-n39 x3 RAW45->COMP32 (the
  fix), flipmatch 21/21, non-F5 prebytes 18/18,
  pins/legs/ident 21/21, nondet 0. PIN P32-n39 x3:
  e05 oracle 11/11 AND port 11/11 AND full-hex
  ident (01270000..0700c01604..ff); e01/e09 also
  byte-ident 32B (layout selector-independent).
  SWEEP e05 n=19/27/39/107/307: post RAW25/RAW33/
  COMP32/COMP32/COMP36 = oracle sizes EXACT, ident
  5/5. RSWEEP (32,3,R) R=3..9: 6/7 ident + R9
  fail-safe RAW50 vs oracle COMP36 (U25-HUF litc=13
  boundary, legs exact, unchanged direction).
  R2 (32,R) R=3..9: 7/7 COMP + ident + legs (u28
  Task-3 claim confirmed + byte-identity vs live
  oracle; R-3 generalizes). Full corpus: 179 cells
  ROW-IDENTICAL (COMP 130, self 130/130, legs
  175/175, ident 166) + EXP/M12 identical (no
  E2b-shape overlap). E2c witnesses diffrows
  EXACTLY 3 (F5->COMP32 oracle-ident, stale R12
  pins read 18/21); sweep 2132 UNTOUCHED
  (FLIPBAND/VETOEXACT 173/173, keptident 143/143)
  = E2c veto fully live. Bandext 116 diffrows
  EXACTLY 40, all flip->kept-COMP oracle-ident
  (flips 82->42: 39 ident + 3 HUF-boundary
  fail-safe ODDFLIP, rows UNCHANGED; kept ident
  64/64 + keptlegs 64/64 closure; "badkept=40"
  stale E2c-model label, oracle agrees byte-exact
  all 40). Cross-checks ROW-IDENTICAL: TOKREPEAT
  40, SHAPE-R 124, R12 40, R12B 45 (g2b x3
  carried), SUF 175 (p31/e01 carried), E2a 36,
  sliver-8, e00/ZA 283. F5/bandext moves are NO
  LONGER MOVES but identities. 20/24 files
  row-ident, 4 improved, ZERO regressions; 43
  drift rows ALL improvements with exact legs.
  Unit 807/3 stale-F5 (M29 state; M30 records
  test-lane repin + m29 suite -> green). E2b-459
  RESOLVED. Residual: U25-HUF (RSWEEP-R9 + 3
  ODDFLIP), j==0 fallback, g2b, U23-TOKREPEAT,
  rem<9 analogs, R12C/D (closed at M30 post-DUT),
  trailing shorts, U10-CNT, k>10/Huffman/e00-E1,
  seq/text, G4LONG, p31/e01, PMAX, G8, R-002;
  tests F5-repin + n39-pins (both LANDED per M30);
  battery re-baseline owed (E2b/bandext ident
  counts moved).
- GAPLOG-u27 headers: VERDICT SHAPE-R12CD LIVE (was
  wiring hunks1-3). Hunk4 landed (~360-line section:
  layout wide-gap feat + esc3/255-chain + tok fold +
  U27-REM9 rlast>=10 native + want + emit). Compile
  PASS zero-warning. 7946 checks 0 fails (round-1
  158 fails = probe-side assertion bug, zero code
  touched between runs): 5/5 golden pins (A1 n33
  27B tc1-REPEAT 0x08 / B n35 30B R12C / C n36 31B
  / LR n33 30B len-REPEAT 0x40 rlast-10 / E n315
  34B 5B-len-esc) x e01/e05/e09 identical +
  framing/C-gates/TIER/footer/bo/walk + lane-decode
  exact + determinism + caps; vetoes (TIER /
  lit-HUF / REM9 8+9 vs 10 knife-edge / trailing
  shorts); sweep 1172 cells (185 flips ALL
  has_wide+rlast>=10+legs+lane-exact, 987 vetoes
  feat/REM9 hold). Byte-freeze: all priors EXACT
  (u19n24 25B / u21n25 25B 0x48 / u23n30 29B /
  u23n28 27B / run22 23B / altAB / AABA / p9n100 /
  o53/o79/sliver / enc0/enc1 / bare+e02) +
  u27_want==0 every prior cell. Term-region cells
  excluded (sibling-owned, structural disjointness
  both directions). Merged M30 (see above).
- GAPLOG-u28 headers: no change (VERDICT folded r12:
  78/78 REAL-decode). Merged M29 (see above).
- GAPLOG-u6v FLUSH1: EXISTS (was ABSENT ENOENT). Reads:
  P1-ANSWERS fully (223 lines: Q1 = A1 lane-head
  exactly-N + A2/A3 L0[4]/L0[8] T-gated + A4-A6 51B
  L0 bytes, 8/8 REV explained; Q2 = B1 UNIFIED
  LENGTH ds-4..ALIGN32-4 + B2 ranges + B3 index,
  S3.3.d-skip FALSIFIED as bulk) + R8 (179 lines:
  REV-8 e00 plen==raw, ZA-415 non-slack, R8R1/R8R2)
  + dec.c lines 1-100 started. Target: Q1 e00 REV-8
  gate + Q2 ZA-415 bulk, prove e00-8 flip + ZA-415
  accept + no regress + compile. ZERO code edits.
  Hunt: lane-less third round ENDS (reads-only lane
  active); code owed. P1-ANSWERS not in triage
  allow (unfolded; cite via u6v log only).
- CLAIMS-R3-NOTES re-read: no change (R3 counts stand;
  u27/u28/M29/M30/R13 postdate R3; no R4 auditor;
  triage grades direct).

## Counts

- Closed this refresh13: 5 (M29 CLOSED-MERGED E2b-TERM
  oracle-identical 145/145; M30 CLOSED-MERGED R12CD
  oracle-identical 163/163; COMP-R13 leg E2b-CLOSURE-
  CONFIRMED; F5/n39-pins CLOSED-FIXED test-lane-side
  incl NEW m29-e2b-term 20/0; E2b-459 RESOLVED) + u28
  UPGRADED compverify-grade PROVEN (lane 78/78 + M29
  145/145 + R13 independent 3-leg) + u27 CLOSED-PROVEN
  merge-grade (lane 7946/0 + M30 163/163 18/18 ident;
  compverify-grade pending COMP-R14) + E2c re-proof
  CLOSED (M29-T5-D coherence + R13 sweep untouched
  VETOEXACT 173/173; battery 120-count still owed) +
  u6v EXISTS reads-only (lane-less round ENDS; code
  owed) + R13 drift-confined (20/24 row-ident, 4
  improved, 43 rows ALL improvements, 0 regress).
- New/updated this refresh13: m26-shaper12b-veto 3-pin
  row (test-lane owned, interior-G3-12 n31 RAW37 ->
  COMP30 oracle-ident; must flip) + u27-R12CD-closed
  row (exact-end rep-chain closed except trailing-
  shorts + lit-HUF; COMP-R14 census queued) + R13-
  bundle rollover (R6 post-M29/M30 re-baseline: E1
  drop incl u23+u27 + E2b-459 ident count + E2c-120
  ident count + g2b E1 growth + Adv confirm + E2a
  hold + COMP-R14 + COMP-R10 fold still owed +
  FUZZDEC-R9 + wrap-probe + M12 carried) + F5/bandext
  moves RECLASSIFIED identities (no longer moves) +
  #53/#58 tension STANDS.
- Open: 17 (was 18: -E2b-pending CLOSED, -F5/n39-pins
  +m26-3pin net same test row, u27-wiring CLOSED
  inside E1, R12->R13, u6v reads-active inside P1):
  3 P1 (REV-e00-8 + ZA-mut-415 + Adv-s313-pending-
  reprobe, hunt reads-active fourth round); encoder
  docket 4 (E1-remainder + E2c-veto-live re-proven +
  E-B2-general + ENC-PARITY; E2a out, u21/u23/u24/
  u26/u27/u28 out, TOKREPEAT out, u25-35B out,
  F5/bandext-moves out); 1 test-pins (m26-3pin);
  0 merge-pending; 1 rerun bundle (R13); models
  lump (R-002/R-100/Q26/U9-beyond/U15-G4LONG/G8/
  R-015-mech/R-116/dup-slot/S4.4-C-NEW1/U25-HUF/
  j==0/U27-REM9-live/g2b-reverse/rem<9-analogs/
  U23-TOKREPEAT-watch/trailing-shorts); batch-7.

## Ranking rationale (hunt TOP reads-active fourth round; encoder E1-remainder only; COMP-R13 done)

Decoder holds TOP, upgraded from lane-less to
reads-active: u6v EXISTS (FLUSH1: P1-ANSWERS Q1+Q2 +
R8 + dec.c intake, zero code) — fourth round has an
active reads lane with spec-answers in hand (Q1 e00
REV-8 gate, Q2 ZA-415 bulk) but no bytes yet; no dec
merge M26-M30 (e00/ZA re-frozen row-ident R11+R12+
R13). REV-8 + ZA-415 persist R8; exclusions
cap+wrap+overlong silent, slack 2/417 closed.
Adv-s313-4 stays cheapest dec close (R5 M22 DUT; M23
u6r likely closes; re-probe decides — no battery
rerun R13). #53/#58 forged-vector stays merge-proof-
only (R13 also no wrap rerun — tension STANDS).
Encoder second, docket shrunk to E1-remainder: E2b
CLOSED at merge (M29 145/145 oracle-identical) +
independently confirmed (R13 3-leg: merge21 3 flips
+ pin 11/11 + sweep 5/5 + R-sweeps 13/14, 1 miss =
U25-HUF fail-safe); E2b-459 RESOLVED; F5/bandext
moves RECLASSIFIED identities (82->42, kept 64/64
leg-closed). u27 R12CD LIVE at merge (M30 163/163,
18/18 ident) — exact-end rep-chain closed except
trailing-shorts + lit-HUF; compverify-grade pending
COMP-R14. E2c veto live + re-proven on HEAD (R13
sweep untouched; battery 120-count owed). E1 net
unmeasured until R6 post-M29/M30 (shrinks u23+u27,
grows g2b only — F5 growth GONE, now ident).
E-B2 seq/text (Huffman packer + scheduler) stays
structural remainder. Proof bundle third (R6
re-baseline + COMP-R14 + COMP-R10 fold + FUZZDEC-R9
+ wrap-probe + M12 + R-R15/R-116). Models fourth
(C11 closed; +U27-REM9-live, -F5-moves,
-R12C/D-closed, -OVH/LENORD refuted, -TOKREPEAT).
Perf/docs batch last.
Re-rank E2b/u27/u6v: E2b = CLOSED compverify-grade
(u28 32B: lane + merge + R13 independent; strongest
encoder close this round); u27 = CLOSED-PROVEN
merge-grade (R12C/D oracle-identical at merge,
COMP-R14 owed for the compverify label, ahead of
structural Huffman/seq-text); u6v = EXISTS
reads-only (Q1+Q2 rules + R8 read, zero code;
hunt reads-active TOP holds, spec-side + R9 +
reprobe until code lands).

## Reruns owed (verify lanes, not triage)

1. Fullbattery-R6 post-M29/M30, re-baselined (E1 drop
   incl u23+u27 + E2b-459 ident count + E2c-120 ident
   count + g2b E1 growth + Adv-s313 M23-close confirm
   + E2a ceiling hold; R5 DUT=M22 staleness; E2b/
   bandext ident counts moved this round).
2. COMP-R14 u27 census (R12CD flips byte-ident vs LIVE
   oracle? TIER/HUF legs? 0 other rows move?) on M30
   DUT (R13 DUT=M29 predates u27).
3. COMP-R10 fold (implied ran; u23 census compverify-
   grade; cite nothing beyond R11/R12/R13 restatements
   until folded; verdict10 graded R10 direct — triage
   still owes fold for the label).
4. FUZZDEC-R9 post-next-dec-merge (no dec merge
   M26-M30; 4th-mech flips? zero new rows? same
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
    non-ident, R12+R13 add zero) + u21/u23 rem<9 analogs
    (sibling-owned; u23 n29 golden needs re-proof if
    gated; u27 carries its own U27-REM9 live).
11. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/M6/M7
    controls as CR battery) + D-G1..D-G4 coordinator
    application to SPECFINAL-v2.

## Staleness traps avoided

- R5 counts (E1 18189 / E2b 459 / E2c 120) are M22-DUT:
  HEAD has u21+u22+u6q+u23+u24+u26+u28+u27. E2b-459 is
  now RESOLVED (R13: merge21 3 flips + ident 21/21);
  never cite E2b as open. E1/E2c counts unmeasured.
- "n39 35B oracle pin" stays REFUTED (live oracle 32B;
  R13 port==oracle full-hex ident x3 selectors).
- F5/bandext "moves" are IDENTITIES post-M29 (F5 x3
  COMP32 ident + bandext kept 64/64 ident leg-closed);
  never cite as E2b->E1 growth. Only g2b reverse
  remains a both-valid move.
- "badkept=40" is a stale E2c-model label (rlast<10
  must-flip predates E2b-term COMP; oracle agrees
  byte-exact all 40). Kept-COMP leg closure 64/64.
- E2c veto live on HEAD (M29 T5-D coherence + R13
  sweep untouched VETOEXACT 173/173); the 120-cell
  battery ident count is NOT yet measured (R6 owed).
- u27 R12CD is M30-measured (merge T5 163/163, 18/18
  ident); compverify-grade label needs COMP-R14 (R13
  DUT=M29 predates u27). Cite as merge-grade PROVEN.
- u23 Task-3 "u21 n25 26B EXACT" golden stays stale
  (25B post-u24 by design); R13 holds row-ident.
- COMP-R10 numbers must NOT be cited beyond R11/R12/
  R13 restatements until the R10 fold lands.
- Unit gate: M29 807/3 stale-F5 -> test lane repinned
  F5 to 32B + landed m29-e2b-term 20/0 (M30 T4);
  M30 827/3 = NEW m26-shaper12b-veto interior-G3-12
  pins (port COMP30 = oracle-ident fix). Gate is
  green-pending-pin-flip, not red-on-breakage.
- Adv-4 still pending-reprobe (no battery rerun in
  R13; DUT M22 predates u6r). Do not cite either way.
- #53/#58 tension STANDS (R13 covers 179+EXP+M12+shaper+
  shapesuf+e2a+sliver8+e00za+shaper12+shaper12b+
  tokrepeat+e2c+bandext+e2b-R13+rsw2+keptlegs only —
  wrap probes NOT rerun). Merge-proof T6 7/7 only.
- Dec: no dec merge M26-M30 (e00/ZA re-frozen
  row-ident R11+R12+R13); u6t/u6u zero-code Finals
  per merge T1; u6v EXISTS reads-only (FLUSH1, zero
  code). P1-ANSWERS unfolded by triage (not in
  allow; cite via u6v log only).
