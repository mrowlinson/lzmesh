# REFRESH11-NOTES.md — OPEN-FIXES refresh11 (M26+M27 + COMP-R11 + u23/u24/u25/u26 VERDICTs)

Date: 2026-09-17. Folds: DECISIONS.md M26 (enc-u23
SHAPE-R12B, 21/21, ident 18/21, g2b reverse, 721/3) + M27
(enc-u24 TOKREPEAT + enc-u26 E2c veto, T5a 21/21 ident + T5b
18/18 legs, 760/4) + COMP-VERIFY-R11.md (M27 DUT, TOKREPEAT
21/21 + E2c 173/173 + 16/18 row-ident) + GAPLOG-u23/u24/u25/
u26 headers (ALL VERDICT: R12B LIVE + TOKREPEAT CLOSED +
E2b-TERM LIVE + E2c-VETO LIVE) + prior OPEN-FIXES +
REFRESH10-NOTES + CLAIMS-R3-NOTES + PARITY-BRIDGE (re-read,
no change). COMP-R10 NOT folded (not in allow; R11 refs
imply it ran — fold owed). No .c read. No commits.

## Source-by-source delta

- M26 Round-14 (enc-u23 SHAPE-R12B, U21-R12B partial close):
  8 surgical edits (u24-nonfinal EXCLUDED; post-diff == 6 u24
  hunks exactly); zero merge edits; port 3007->3369 lines; dec
  untouched. Build zero-warning; unit 721/3 (3 =
  m25-shaper12-veto adjacent-shorts pins flipped BY DESIGN,
  lead [1,1] is the u23 lead-feature; oracle emits
  byte-identical COMP per T5); selftest OK; smoke PASS. T5 7
  cells x3 = 21/21 (lane sizes EXACT, SELF+ACCEPTS+p_dec_o,
  e00 RAW 7/7, freeze run22/u21lead1/u19n24, determinism,
  124/124 probes); ident 18/21 — g2b [A9,X2,B9,C9] x3
  NONIDENT reverse delta (oracle RAW35 vs port COMP29,
  both-valid, oracle accepts port bytes). Non-first lit3 leg
  (u23 risk point) oracle-verified: every lit3 cell
  byte-identical. T6 honest note: g2b rows flip both-RAW-agree
  -> ENC_DIFF (style-delta reading, not defect).
- M27 Round-15 (enc-u24 TOKREPEAT + enc-u26 E2c veto):
  RACER timeline (09:20 M26+u24 -> 09:31 +u26 unflushed swept
  by wholesale cp, caught by unit m22-shaper 42/0->38/4,
  both E2c hunks reverted + re-greened + re-applied verbatim
  post-u26-Final); final enc cmp-identical 3407 lines; dec
  untouched; zero merge edits. Build zero-warning; unit
  direct 760/4 (4 = m22-shaper E2c pins 4x8x3->RAW38 +
  6x6->RAW42 BY DESIGN; oracle byte-identical RAW per T5b;
  test-lane-owned; test lane re-pinned mid-round m25-shaper12
  15/0 + veto 18/0 green = independent corroboration of
  u24/u23 bytes); selftest OK; smoke PASS. T5a TOKREPEAT
  21/21 ident (was 9/21; flips 12/12 EXACT incl modes-only
  solo; frozen 9/9; e00 7/7; modes 0x48/0x08; siblings
  frozen). T5b E2c 18/18 pins+legs, ident 15/18 (F5 x3 =
  lane-predicted E2b->E1 move, count-neutral, legs exact).
  T6: TOKREPEAT CLOSED at merge; E2c veto LIVE at merge. u25
  reads-only at M27 (nothing merged); u6t/u6u FINAL zero-code
  (no dec merge).
- COMP-VERIFY-R11 (M27 DUT 1712c060, frozen bin, ALL probes vs
  freeze; PRE=R10-frozen for E2c flips; no source read):
  M27 CONFIRMED. TOKREPEAT §2 21/21 ident (pins 21/21 incl
  corrected singleton3 32, modes 12/12, legs 21/21,
  END-exact, 0 crash/nondet; flips 12/12 sizedelta [0];
  frozen 9/9; e00 7/7 + vetoes 6/6 RAW + extras 6/6 with
  E-long UNPROMPTED generalization ident 25B). E2c §3:
  witnesses 21/21 pins, flips 18/21 (F6 x3 kept by design =
  last-run gating proof), legs 21/21, identmatch 21/21 (F5
  x3 move); sweep 2132: 316->143, flips 173 = lane EXACT,
  173/173 ident+legs, band n24..32, rlastmax 9, kept
  min-rlast 10, VETOEXACT 173/173; bandext 116: flips 82 (39
  ident thru n37 + 43 F5-class moves on long-first-run),
  kept 24/24, legs 82/82; knife-edge rlast 9/10 on 2248
  cells, 0 violations. 179 corpus ROW-IDENTICAL (ident 166,
  self 130/130, legs 175/175). Cross-checks 16/18
  row-identical (movers = exactly TOKREPEAT rows: SHAPE-R12
  rerun 12 LEAD1 + E-long -> ident, 24 R10 HEX lines
  deleted; pinok 9/21 = stale-R10-pin artifact, new pins
  21/21 in §2). R12B/SHAPE-R/SUF/E2a/sliver8/e00ZA/EXP/M12
  all row-identical. Unit 760/4 = merge T4 EXACT. Zero
  crash/nondet.
- GAPLOG-u23 headers: VERDICT SHAPE-R12B LIVE (88/88 flips +
  52/52 freeze, C11 clean, disjointness proven). STALENESS:
  Task-3 "u21 n25 26B EXACT" golden now 25B by design (u24)
  — re-pinned at M27 (m25-shaper12 green). Gaps: U23-R12C/D,
  trailing shorts, U23-TOKREPEAT, Huffman/seq-text.
- GAPLOG-u24 headers: VERDICT U21-TOKREPEAT CLOSED lane-side
  (12/12 R9 deltas match pinned oracle recoding + 9/9 ident
  frozen + vetoes/siblings frozen, 3287 checks, C11 clean).
  Decode-equivalence static-proven (counts unchanged, REPEAT
  fill == old RAW stream). Gaps: U23-TOKREPEAT
  (sibling-owned; R11 §6: unobserved, zero COMP/COMP
  non-ident in R12B corpus), shorts, Huffman, seq/text.
- GAPLOG-u25 headers: VERDICT E2b-TERM LIVE (NEW — third
  attempt, first flush; was reads-only at M27 T1). Root:
  S5.4 9B gate (trailing takes rem<9 9B-blocked: Apple
  skips, port takes; n39 takes at 1/33/36, last two
  blocked). Fix: skip blocked + S5.3.a terminator (rep0
  len-2 0xC0, lit R+2 zero-overhang, len [R-1,C0], lc=2).
  n39 COMP27->COMP35 (R5 oracle size pin, bo24); n29 E2c
  preserved (HUF veto -> RAW35); C11 clean. u26 broad veto
  REMOVED (too broad, E2b->E1); term+TIER decides. Gaps:
  U25-OVH (zeros unproven), U25-LENORD (order unproven),
  U25-HUF (litc>10 term open). Merge-pending (M28) with
  merge-watch (u26 overlap in u19_want).
- GAPLOG-u26 headers: VERDICT E2c VETO LIVE (8630/0, C11
  clean). S5.4 last-take gate (r_last<10 -> fail-safe RAW);
  witnesses at oracle sizes; sweep boundary exact (173/173
  in n24..37, min kept r_last 10). Gaps: u21/u23 rem<9
  analogs (sibling-owned; u23 n29 golden would flip), E2b
  packing (now u25-owned), Huffman/seq-text.
- CLAIMS-R3-NOTES + PARITY-BRIDGE re-read: no change (R3
  counts stand; bridge periodic-DONE + E1 runs/general map
  unaffected by R11).

## Counts

- Closed this refresh11: 8 (M26 merge; u23 merge-PROVEN;
  M27 merge; u24 TOKREPEAT compverify-PROVEN; u26 E2c veto
  LIVE+proven; U21-TOKREPEAT row; COMP-R11 leg
  M27-CONFIRMED; m25 pin re-green corroboration) + u25
  LANDED (E2b-term VERDICT, merge-pending) + u6t/u6u
  zero-code FINAL (hunt now lane-less) + R11 drift-confined
  (16/18 row-ident, movers = TOKREPEAT rows only).
- New/updated this refresh11: E2b->E1 moves row (F5 x3 + 43
  bandext, S5.9.a both-valid, legs-exact, u25-owned) + g2b
  reverse delta (u23 both-valid, style-delta reading) + u25
  merge-watch (u26 veto removal -> M28 E2c re-proof) +
  m22-shaper 4 E2c pins red by-design (test-lane owned) +
  R11-bundle rollover (R6 post-M27 + COMP-R12 u25 + COMP-R10
  fold owed + FUZZDEC-R9 + wrap-probe + M12 carried) +
  #53/#58 tension STANDS.
- Open: 18 (was 19: -u23 -TOKREPEAT +pins): 3 P1 (REV-e00-8
  + ZA-mut-415 + Adv-s313-pending-reprobe, hunt now
  lane-less); encoder docket 5 (E1 + E2b-term-pending + E2c-
  veto-live + E-B2-general + ENC-PARITY; E2a out, u21 out,
  u23 out, TOKREPEAT out); 1 test-pins (4 E2c RAW-pins);
  1 merge-pending (u25, in docket, not double); 1 rerun
  bundle (R11); models lump (+E2b-term/U25-gaps,
  +E2b->E1-moves, +g2b-reverse, +rem<9-analogs,
  +U23-TOKREPEAT-watch, -TOKREPEAT-done, E2c-floor live);
  batch-7.

## Ranking rationale (hunt TOP lane-less + Adv-reprobe; encoder term-pending; COMP-R11 done)

Decoder holds TOP, now lane-less: u6t FINAL zero-code
(SPEC-QUERY SQ-u6t-1/2 outcome per M26 T1) + u6u FINAL
zero-code (R5 Class A closed by landed u6r arm per M26/M27
T1) — no dec bytes M26/M27 (e00/ZA re-frozen row-ident
R11), no active hunt lane. REV-8 + ZA-415 persist R8;
exclusions cap+wrap+overlong silent, slack 2/417 closed.
Adv-s313-4 stays cheapest dec close (R5 M22 DUT; M23 u6r
likely closes; re-probe decides — no battery rerun R11).
#53/#58 forged-vector stays merge-proof-only (R11 also no
wrap rerun — tension STANDS). Encoder second with a live
closer: u25 E2b-term VERDICT (n39-class 35B pin) pending
M28 merge (merge-watch: u26 veto removal needs E2c
re-proof); E2c veto live+proven on HEAD (battery 120-cell
ident count owed); E1 re-ranked: shrinks by u23
conversions, grows by F5-class + g2b moves — net
unmeasured until R6 post-M27. E-B2 seq/text (Huffman
packer + scheduler) stays structural remainder. Proof
bundle third (R6 post-M27 + u25 COMP-R12 + COMP-R10 fold +
FUZZDEC-R9 + wrap-probe + M12 + R-R15/R-116). Models
fourth (C11 closed; +term/moves/analogs, -TOKREPEAT).
Perf/docs batch last.

## Reruns owed (verify lanes, not triage)

1. Fullbattery-R6 post-M27 (E1 drop incl u21+u23 + E2b
   census + E2c-120 ident count + E1 growth from F5/g2b
   moves + Adv-s313 M23-close confirm + E2a ceiling hold;
   R5 DUT=M22 staleness).
2. u25 merge (M28; E2c re-proof: R11 witness/sweep/bandext
   pins must still flip post-veto-removal) + COMP-R12 u25
   census (n39-class byte-ident? OVH/LENORD legs? 0 other
   rows move?).
3. COMP-R10 fold (implied ran; u23 census compverify-grade;
   cite nothing beyond R11 restatements until folded).
4. FUZZDEC-R9 post-next-dec-merge (no dec merge M26/M27;
   4th-mech flips? zero new rows? same pools + frozen pair
   + pinned oracle).
5. Adv-s313 spot re-probe on post-M23 binary (cheapest Adv
   close; standalone or folded into R6).
6. Wrap-probe rerun with updated offsets (79B 3-block
   frames) + oracle cross-legs (closes #53 forged-vector +
   #58 u6r legs beyond merge-proof).
7. M12-62879/80 re-probe vs 3-block frames (CLI rc vs
   byte-exactness; enc/fuzz lanes).
8. R-R15 discriminating cell (§G-2) + R-116 dual-fault
   battery (NO wrap-adjacent shapes until C-NEW1 ruled).
9. D-B7 positive boundary probe (audit #14) + Huffman-emit
   cell + oracle cross-decode (audit #28) + Q26 collision
   cell + F §2 MTF vector + A2 quiet-rig rerun + Linux
   LSan/ASan (all still owed).
10. U23-TOKREPEAT watch (unobserved; R12B zero COMP/COMP
    non-ident) + u21/u23 rem<9 analogs (sibling-owned; u23
    n29 golden needs re-proof if gated).
11. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/M6/M7
    controls as CR battery) + D-G1..D-G4 coordinator
    application to SPECFINAL-v2.

## Staleness traps avoided

- R5 counts (E1 18189 / E2b 459 / E2c 120) are M22-DUT:
  HEAD has u21+u22+u6q+u23+u24+u26. No battery claim may
  cite R5 counts as HEAD state.
- E2b 459 -> u25 term targets n39-class; F5/bandext moves
  are E2b->E1 count-neutral (still ENC_DIFF). R6 + COMP-R12
  decide counts, not the lane pin.
- E2c veto live on HEAD but the 120-cell battery ident
  count is NOT yet measured (R6 owed); mechanism proven
  on 2248 sweep cells + 21 witnesses.
- TOKREPEAT 21/21 is M27-measured (merge T5a + COMP-R11 §2
  double-confirmed); cite as CLOSED.
- u23 Task-3 "u21 n25 26B EXACT" golden is stale (25B
  post-u24 by design); re-pinned at M27 (m25-shaper12
  15/0 green).
- COMP-R10 numbers must NOT be cited beyond R11's
  restatements until the R10 fold lands.
- u25 REMOVES the u26 veto: E2c-on-post-M28 is a re-proof
  item (R11 pins must still flip), not a hold.
- Unit 760/4: the 4 red assert oracle-REFUTED COMP bytes
  (R11 §3 proves oracle RAW byte-identical); flip to
  RAW-pins test-lane-side. `make unit` exits 2 at
  m22-shaper under set -e; direct runs 760/4.
- Adv-4 still pending-reprobe (no battery rerun in R11;
  DUT M22 predates u6r). Do not cite either way.
- #53/#58 tension STANDS (R11 covers 179+E2a+shaper+
  shapesuf+sliver8+e00za+shaper12+shaper12b+tokrepeat+e2c
  only — wrap probes NOT rerun). Merge-proof T6 7/7 only.
- Dec: no dec merge M26/M27 (e00/ZA re-frozen row-ident
  R11); u6t/u6u zero-code Finals per merge T1 (gaplogs not
  re-read this refresh — cite as T1-reported).
