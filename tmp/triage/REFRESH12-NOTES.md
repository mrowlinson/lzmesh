# REFRESH12-NOTES.md — OPEN-FIXES refresh12 (M28-REFUSAL + COMP-R12 + u28-rework + u27-wiring + verdict10)

Date: 2026-09-17. Folds: DECISIONS.md M28 (u25 E2b-TERM
REFUSED on T5 legs 111/9, oracle-32B T5b pin, revert
3407/127544, 810/0) + COMP-VERIFY-R12.md (M28-refused
DUT=M27, 24/24 row-ident, revert 21/0-flip, OPIN 11/11,
sweep 5/5, 810/0) + GAPLOG-u25/u28/u27 headers (u25 35B
REFUTED + u28 32B VERDICT 78/78 real-decode + u27 wiring
hunks1-3, hunk4 owed; u6v ABSENT ENOENT) + prior
OPEN-FIXES + REFRESH11-NOTES + CLAIMS-R3-NOTES (re-read,
no change) + verdict REFRESH10-NOTES (~93%). COMP-R10 NOT
folded (not in allow; R12 adds no R10 restatement — fold
still owed). No .c read. No commits.

## Source-by-source delta

- M28 Round-16 (u25 E2b SHAPE-R-TERM REFUSED, M17
  precedent, tree reverted M27-green): T1 read u25 Final
  (09:55, 4 hunks, u26 veto REMOVED); pre-merge diff
  EXACTLY the 4 u25 hunks. T2 merged wholesale (3834
  lines, zero merge edits) -> compverify REFUTED (T5) ->
  REVERTED by exact 4-hunk reverse + u26 veto restore
  (final 3407 lines / 127544 bytes = M27 size; behavior
  21/21, byte-identity to pre-merge unprovable w/o VCS).
  Dec untouched throughout. T5 REFUTATION (transient,
  111 pass / 9 fail): merged n39 x3 emits COMP35
  lane-layout-EXACT but SELF-refused x3 + ORACLE-REFUSED
  x3 + NONIDENT x3 (oracle emits 32B COMP, not u25's
  quoted R5 "35B pin"; corroborates M27 T5b COMP32).
  Sweep e05 n=19/27 both-RAW agree; n=39/107/307
  terminator-COMP refused both sides, oracle uniformly
  3B tighter (32/32/36B). E2c legs + freeze HELD under
  merged code (veto-removal safe; only terminator BYTES
  malformed). U25-OVH + U25-LENORD REFUTED at merge
  (S5.9.a; hand-replay no substitute for real decoders).
  Port decodes oracle's 32B exact -> defect enc-side
  (M17 leg logic). T5b ORACLE-32B PIN (n39 e05): tag 01
  ds39 bo21 fo21, lit R=8 ZERO overhang, tok 07 C0, len
  ONE extra 0x04, modes 0 tokc2 lenc2 litc8 distc0 +
  END, full hex pinned; oracle-self + port-dec-oracle
  byte-exact. Hypothesis: 3 len bytes emitted where 2
  consumed (trailing 0xC0 unconsumed) + 2 zero overhang
  break C18/counts; target lit=R + len=[live,0x04].
  T6 REVERT re-gate: build zero-warning; unit exit 0
  (810/0, 27 binaries, m27-e2c-veto 21/0 landed
  mid-round); selftest OK; smoke PASS; revert-check
  21/21. Merging would have baked self-refusing bytes +
  flipped E2b-459 ENC_DIFF -> ROUNDTRIP/CROSS_FAIL at
  battery rerun. Next = enc-lane rework (u28), not
  merge; M18-style override needs coordinator order. T4
  honesty: merged gates green-but-blind (789/0, no pin
  covers 9B-blocked SHAPE-R shapes) — test-lane coverage
  gap (n39-shape pins owed).
- COMP-VERIFY-R12 (M28-refused DUT=M27, oracle 5bd4fef5
  R3-R11-identical; frozen bin, ALL probes vs freeze;
  E2b PRE=R11-frozen; no source, no commits, no make
  clean): M28-REFUSAL CONFIRMED. POST binary
  cmp-IDENTICAL to R11 frozen binary (revert byte-exact,
  stronger than M28 size+lines+behavior). `make all` =
  nothing to do; `make unit` exit 0, 810/0 over 27
  binaries (XFAIL 14, XPASS 6 gate-neutral) = M28 T6
  EXACT (m22 38/4->42/0 repinned, +m27-e2c-veto 21/0
  +m27-tokrepeat 25/0, other 23 identical). E2b §2:
  REVERT 21 cells 0 flips, prebytes 21/21, pins 21/21,
  SELF 21/21, ORACLE-ACCEPTS 21/21, p_dec_o 21/21,
  o_self 21/21, nondet 0, ident 18 identmatch 21/21 (F5
  x3 COMP32 move carried); M28-T6 21/21 reproduced (+
  prebytes + o_self). OPIN O32-n39-e05: 11/11 M28-T5b
  checks + full-hex byte-match on remapped run bytes
  (lit CONTENT remapped, STRUCTURE R=8 ZERO overhang
  exact) -> 32B layout GENERALIZES; 4 legs ALL PASS;
  u25 "35B pin" REFUTED on live oracle. SWEEP e05
  n=19/27/39/107/307: post RAW 5/5, oracle
  25/33/32/32/36 = merge record EXACT; flips 0, legs
  5/5. Full corpus ZERO drift: 24/24 files row-identical
  (179 COMP=130 self 130/130 ident 166 legs 175/175;
  TOKREPEAT 40; E2c 21 + 2132 VETOEXACT 173/173 + 116
  bandext 82 = 39 ident + 43 moves; SHAPE-R 124 / R12
  40 / R12B 45 incl g2b x3 TAGDELTA / SUF 175 incl
  p31/e01 / E2a 36 / sliver-8 / e00-ZA 283; EXP + M12
  identical). New bytes = 27-cell E2b-R12 corpus + this
  report only. Verdict: DUT=M27 baseline frozen for u28
  re-proof; E2b-TERM OPEN-PENDING-U28-REWORK (now LANDED
  u28, see below); E2b-459 stays ENC_DIFF (fail-safe
  RAW vs tighter COMP, legs exact).
- GAPLOG-u25 headers: VERDICT SUPERSEDED-REFUTED (was
  E2b-TERM LIVE lane-side). 35B design (lit R+2 zeros,
  len [R-1,C0]) REFUTED at M28 T5 (both-decoders-refuse
  + live-oracle 32B). Lane==port 35B behavior confirmed
  (layout exact) but bytes malformed. U25-OVH zeros +
  U25-LENORD order both REFUTED (S5.9.a: merge decides).
  35B bytes untestable post-revert (zero files kept);
  legs rest on merge-T5 record, corroborated by R12
  OPIN + revert. Superseded by u28 (not merge-pending
  in 35B form).
- GAPLOG-u28 headers: VERDICT E2b SHAPE-R-TERM REWORKED
  to oracle-32B layout (NEW — rework landed). 8 edits,
  u25 section only: lit ZERO overhang (litc=j+R), tok
  0xC0 kept, len ONE term extra R-3 (lenC=live+1);
  gating untouched (9B j/sj/R, j==0->0, u19 TIER
  sibling). U25-OVH + U25-LENORD closed per M28 pin.
  78/78 ALL-PASS via REAL lane decoder (M28 lesson, no
  hand-replay): n39 T5b x3 emit 32B BYTE-IDENTICAL to
  oracle pin hex + SELF-DECODE byte-exact (walk ds==39,
  memcmp clean) + determinism + cap31->0; PIN32 bytes
  themselves lane-decode exact (oracle-shape x-check);
  R-sweep R=3..9 term len == R-3 + self-exact all 7
  (0x04 = R-3 confirmed across range); M28 sweep
  n39->32B n107->32B n307->36B = oracle sizes EXACT +
  self-exact; E2c preserved (n29 HUF veto -> RAW35 x3,
  F6 COMP27 kept + self-exact); freeze (n24 25B EXACT
  + n30 27B + siblings, term 0). C11 clean. Gaps:
  U25-HUF (litc>10 term HUF open, fail-safe RAW),
  j==0 blocked-first fallback, R-3 5B unreachable
  (R<=9). Merge-pending (M29) with REAL-decoder proof.
  Byte-ident vs LIVE oracle UNPROVEN until merge
  COMP-VERIFY (lane proves self-leg + pin-hex match).
- GAPLOG-u27 headers: SHAPE-R12CD = U23-R12C (interior
  G>=3) + U23-R12D (lead L>=3), one mechanism (lit esc3
  + 255-chain rest). Tasks 1+2a+2b FLUSHED (reads +
  shape plan + hunks1-3: decls, want arm u23->u27, seam
  else route; terminator region untouched, u28-owned).
  Hunk4 (u27 section) OWED; compile pending (undefined
  until hunk4); VERDICT owed, then merge. U27-REM9
  native (last-long r<10->0) inside layout only;
  u21/u23 analogs stay sibling-owned. Disjointness by
  construction (feat = >=1 wide gap; u19/u21/u23 all 0
  on wide). Verify plan MANDATORY real-decoder (M28
  lesson). After u27, exact-end rep-chain closed except
  trailing-shorts (u28) + k>10/lit-HUF + e00 + seq/text.
  NOT merged. E1-next row: IN-PROGRESS wiring-only.
- GAPLOG-u6v: ABSENT (ENOENT, no-show). No new dec
  lane. Hunt stays LANE-LESS third round (u6t/u6u
  zero-code Finals M26/M27, no dec merge M26/M27/M28,
  e00/ZA re-frozen row-ident R11+R12). P1s need
  spec-answers + FUZZDEC-R9 + s313-reprobe.
- CLAIMS-R3-NOTES re-read: no change (R3 counts stand;
  u23/u24/u25-refuted/u26/u28/u27 postdate R3; no R4
  auditor; triage grades direct).
- REFRESH10-NOTES (verdict ~93%): gates HOLD 8/21
  hard-GREEN at verdict time with G2 RED-ON-PINS (M27
  760/4 + R11 §3 proof) — now GREEN post-M28 (810/0,
  see closed). Basis adopted (R11 21/21 + 173/173 +
  16/18 + E-long + 46 moves, R5 18,768 re-read direct,
  u25 VERDICT lane-side now REFUTED, R8 SPLIT, u6t/u6u
  lane-less, CLAIMS-R3 40-PROVEN). Triage does NOT
  re-derive percent (verdict lane owns). Net movement:
  G2->green, R12 baseline frozen (24/24), u28 landed
  with real-decoder proof, u27 wiring started, u25-35B
  out. M28 was ABSENT (ENOENT) at verdict read — folded
  HERE.

## Counts

- Closed this refresh12: 4 (M28 refusal CLOSED-REFUSED;
  u25-35B REFUTED-CLOSED; COMP-R12 leg M28-REFUSAL-
  CONFIRMED; m22 4-pin CLOSED-FIXED, unit 810/0 FULLY
  GREEN) + u28 LANDED (E2b-term 32B VERDICT,
  merge-pending M29) + u27 PROGRESSED (R12CD wiring
  hunks1-3, hunk4 owed) + u6v ABSENT confirmed (hunt
  lane-less third round) + R12 drift-confined (24/24
  row-ident, zero drift, movers = none).
- New/updated this refresh12: u28 merge-watch (veto-
  removal kept -> M29 E2c re-proof) + n39-shape pins
  (test-lane owned, M28-T4 blind-gate) + u27 R12CD
  wiring row (IN-PROGRESS, hunk4 owed) + u25-35B
  staleness ban (do not cite 35B as oracle) + R12-bundle
  rollover (R6 post-M27/M28-revert + u28/COMP-R13 +
  COMP-R10 fold still owed + FUZZDEC-R9 + wrap-probe +
  M12 carried) + #53/#58 tension STANDS + verdict10
  folded (~93% basis, G2 now green).
- Open: 18 (was 18: -u25-35B-pending +u28-32B-pending,
  -m22-4pin +n39-pins, +u27-wiring inside E1, R11->R12):
  3 P1 (REV-e00-8 + ZA-mut-415 + Adv-s313-pending-
  reprobe, hunt lane-less third round); encoder docket
  5 (E1 now with u27-wiring + E2b-u28-pending + E2c-
  veto-live re-proven + E-B2-general + ENC-PARITY; E2a
  out, u21 out, u23 out, TOKREPEAT out, u25-35B out);
  1 test-pins (n39-shape); 1 merge-pending (u28, in
  docket, not double); 1 rerun bundle (R12); models
  lump (+u28-gaps/U25-HUF+j==0, +U27-REM9-native,
  +n39-pin-gap, +E2b->E1-moves, +g2b-reverse,
  +rem<9-analogs, +U23-TOKREPEAT-watch, -U25-OVH/LENORD
  refuted, -TOKREPEAT-done, E2c-floor live); batch-7.

## Ranking rationale (hunt TOP lane-less third round + Adv-reprobe; encoder u28-pending + u27-wiring; COMP-R12 done)

Decoder holds TOP, lane-less third round running: u6v
ABSENT (ENOENT, no-show) + u6t/u6u zero-code Finals +
no dec bytes M26/M27/M28 (e00/ZA re-frozen row-ident
R11+R12). REV-8 + ZA-415 persist R8; exclusions
cap+wrap+overlong silent, slack 2/417 closed. Adv-s313-4
stays cheapest dec close (R5 M22 DUT; M23 u6r likely
closes; re-probe decides — no battery rerun R12).
#53/#58 forged-vector stays merge-proof-only (R12 also
no wrap rerun — tension STANDS). Encoder second with a
stronger closer: u28 E2b-term 32B VERDICT (78/78 +
REAL-decoder proof on n39 x3 + R-sweep 7 + sweep sizes
3, pin-hex byte-ident, E2c preserved) pending M29 merge
(merge-watch: veto-removal kept needs E2c re-proof;
n39-shape pins must land first so the re-merge gates on
something). E2c veto live + re-proven on HEAD (R12
row-ident: 21/21 + 173/173 + 82; battery 120-cell ident
count owed). E1 re-ranked: u27 R12CD wiring hunks1-3
landed (hunk4 + VERDICT + merge owed); shrinks by u23
conversions + future u27, grows by F5-class + g2b moves
— net unmeasured until R6 post-M27. E-B2 seq/text
(Huffman packer + scheduler) stays structural remainder.
Proof bundle third (R6 post-M27/M28-revert + u28
M29/COMP-R13 + COMP-R10 fold + FUZZDEC-R9 + wrap-probe
+ M12 + R-R15/R-116). Models fourth (C11 closed;
+u28-gaps/+U27-REM9/+moves/+analogs, -OVH/LENORD
refuted, -TOKREPEAT). Perf/docs batch last.
Re-rank E2b/u27/u6v: E2b = u25-35B DEAD (refuted both-
decoders-refuse + live-oracle 32B) -> u28-32B LIVE
(pinned target + real-decoder proof, merge-pending
M29, strongest encoder closer); u27 = NEW E1-next
wiring-only (R12C/D, hunk4 owed, behind u28, ahead of
structural Huffman/seq-text); u6v = ABSENT (no dec
lane, hunt lane-less TOP holds, spec-side + R9 +
reprobe only).

## Reruns owed (verify lanes, not triage)

1. Fullbattery-R6 post-M27/M28-revert, same bytes (E1
   drop incl u21+u23 + E2b census + E2c-120 ident count
   + E1 growth from F5/g2b moves + Adv-s313 M23-close
   confirm + E2a ceiling hold; R5 DUT=M22 staleness).
2. u28 merge (M29; E2c re-proof: R11/R12 witness/sweep/
   bandext pins must still flip post-veto-removal;
   n39-shape pins must land FIRST) + COMP-R13 u28
   census (n39-class byte-ident vs LIVE oracle? HUF
   legs? 0 other rows move?).
3. COMP-R10 fold (implied ran; u23 census compverify-
   grade; cite nothing beyond R11/R12 restatements
   until folded; verdict10 graded R10 direct — triage
   still owes fold for the label).
4. FUZZDEC-R9 post-next-dec-merge (no dec merge
   M26/M27/M28; 4th-mech flips? zero new rows? same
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
    non-ident, R12 adds zero) + u21/u23 rem<9 analogs
    (sibling-owned; u23 n29 golden needs re-proof if
    gated; u27 carries its own U27-REM9 native).
11. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/M6/M7
    controls as CR battery) + D-G1..D-G4 coordinator
    application to SPECFINAL-v2.

## Staleness traps avoided

- R5 counts (E1 18189 / E2b 459 / E2c 120) are M22-DUT:
  HEAD has u21+u22+u6q+u23+u24+u26. No battery claim may
  cite R5 counts as HEAD state.
- "n39 35B oracle pin" is REFUTED (live oracle 32B at
  every structural field except tok; R12 OPIN 11/11 +
  generalizes run bytes). Never cite 35B as oracle
  size. u25 lane==port 35B behavior confirmed but bytes
  malformed (both-decoders-refuse).
- E2b 459 -> u28 term targets n39-class at 32B;
  F5/bandext moves are E2b->E1 count-neutral (still
  ENC_DIFF). R6 + COMP-R13 decide counts, not the lane
  pin. Lane proves self-leg + pin-hex match, NOT live
  oracle-accepts.
- E2c veto live on HEAD (restored by M28 revert) and
  re-proven R12 row-ident; the 120-cell battery ident
  count is NOT yet measured (R6 owed); mechanism proven
  on 2248 sweep cells + 21 witnesses + revert 21.
- TOKREPEAT 21/21 is M27-measured (merge T5a + COMP-R11
  §2 double-confirmed, R12 row-identical); cite as
  CLOSED.
- u23 Task-3 "u21 n25 26B EXACT" golden is stale (25B
  post-u24 by design); re-pinned at M27 (m25-shaper12
  15/0 green, R12 holds).
- COMP-R10 numbers must NOT be cited beyond R11/R12
  restatements until the R10 fold lands.
- u28 KEEPS the u26 veto-removal direction (E2c via
  HUF/TIER): E2c-on-post-M29 is a re-proof item (R11/R12
  pins must still flip), not a hold.
- Unit 810/0 FULLY GREEN (m22 repinned + m27-e2c-veto
  21/0 + m27-tokrepeat 25/0 = M28 T6 EXACT). The open
  test-lane ask is now n39-shape pins (M28-T4 blind
  gate), not E2c pins.
- Adv-4 still pending-reprobe (no battery rerun in R12;
  DUT M22 predates u6r). Do not cite either way.
- #53/#58 tension STANDS (R12 covers 179+EXP+M12+shaper+
  shapesuf+e2a+sliver8+e00za+shaper12+shaper12b+
  tokrepeat+e2c+bandext+e2b-R12 only — wrap probes NOT
  rerun). Merge-proof T6 7/7 only.
- Dec: no dec merge M26/M27/M28 (e00/ZA re-frozen
  row-ident R11+R12); u6t/u6u zero-code Finals per
  merge T1; u6v ABSENT (ENOENT, no-show).
