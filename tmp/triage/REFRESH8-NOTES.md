# REFRESH8-NOTES.md — OPEN-FIXES refresh8 (M24 + FUZZDEC-R7 + u6q/u22 merged + u21 wiring)

Date: 2026-09-17. Folds: DECISIONS M24 (M23 carried), FUZZDEC-R7.md
(M23 DUT, null-delta), COMP-VERIFY-R7.md (STANDS, M22 DUT, already
folded refresh7 — no new compverify round), GAPLOG-u6q (FINAL
FLUSH5) + u22 (VERDICT) + u21 (Tasks 1+2a+2b) headers,
CLAIMS-R2-NOTES.md (carried). No .c read. No commits.

## Source-by-source delta

- M24 (dec-u6q + enc-u22): BOTH finals merged. Dec: 2 surgical
  hunks onto port file (fetch off!=br_len -> off>br_len slack-ACCEPT
  + decode_len 5B-overlong u<=254 FAIL); residual 1 comment line
  where PORT is newer (M23 "both callers reject" kept, lane still
  u6p-stale "match clamps", code identical) -> no wholesale cp.
  Enc: 11 edits (SPLITMIN 9/RAWMAX 12, sched floors, u22_tail_raw +
  want/validate/write RAW-tail branches, comments); port-vs-lane
  diff EMPTY post-merge. u6s racer planning-only + u21 planning-only
  at T1 -> both ignored (u21 hunks1-3 wiring NOT merged, lane-side
  only). Gates: build zero-warning, unit 649/5 (5 = m22-e2a sliver
  pins flipped to NEW oracle shapes BY DESIGN: 16394-16397 ->
  41/42/43/44B, 49165 -> 70B, all R7-oracle sizes; all other 18
  binaries green incl m21-wrap 8/0 + m19-m12 9/0 — BOTH M23-stale
  sets now FIXED lane-side), selftest OK, smoke PASS (1232 e05).
  T6 proof on port binary: u6q 5/5 (P1 overlong REFUSE / P2 minimal
  259xA / P3 slack 20xA / P4 exact 20xA / P5 underlong REFUSE) +
  u22 9/9 (16394-16397 2-block + 49162-49165 3-block + 16393 27B
  freeze, all roundtrip-ok). Transient probes, rm after.
- FUZZDEC-R7 (M23 DUT, NOT M24): PASS-WITH-KNOWN-REMAINDER
  null-delta. 107,520 mutants + 2,240 valid (109,760 pairs),
  ~221k execs. Findings 425->425 IDENTICAL SET (R6-only 0, R7-only
  0); both-ok 27,785 + both-refused 81,550 exact standstill;
  rechecks 425, 0 crash/timeout/nondet/valid. REV 8/8 still REV
  (all plen==raw, R6-port also rc=0 on all 8) — M23 FALSIFIES
  match-wrap for this class; with M21 (lit/decode_len) the wrap
  family is FULLY EXCLUDED as REV-8 cause. ZA 417/417 still ZA
  (e00 288/e01 50/e05 44/e09 35; byte1 108/bit3 97/bit1 88/byte4
  83/swap2 41; 10/10 smallest ZA-CONFIRMED). Repros R7R1==R6R1,
  R7R2==R6R2 bytes. #53 fuzz leg CLOSED (0 flips + 0 new rows =
  triage R2-item-3 expectation MET EXACTLY; arm behaviorally
  silent here — no match-wrap-adjacent mutant in family).
  Forged-vector leg NOT owned here (merge-time M23 T6 7/7 covers;
  COMP-R7 §5 did NOT rerun wrap probes — see trap below).
- COMP-VERIFY-R7: NO new round. File is the M22-DUT report already
  folded refresh7 (SHAPE-R 42/42 + E2a 29/36 + TAIL13 falsified).
  Stands unchanged. u22 sliver fix + u6q need COMP-R8 (encode) /
  FUZZDEC-R8 (decode) — both owed.
- GAPLOG-u6q (FINAL FLUSH5): 2 hunks (fetch slack + overlong FAIL),
  compile green, forged probes 5/5 + reverted-copy discriminator
  (P1 20->0 REV signature, P3 0->20 ZA signature, P2/P4/P5
  identical). R6-row proof NOT claimed in-lane (bins+oracle
  outside wall). Merged M24. R8 decides row flips.
- GAPLOG-u22 (VERDICT): E2a remainder CLOSED lane-side. 13 split-
  region edits, 1787/1787 checks 0 fails (slivers both textures +
  pins), oracle-shape match (blk0 o53-identical, blk1 B1 middle
  `01 00800000` re-pinned, RAW tail canonical), byte-freeze
  (changed bytes ONLY 16394-16397 + 49162-49165), C11 -Wall
  -Wextra clean. Predicts E2a 29/36 -> 36/36 (7 in-corpus flips,
  0 other rows move). Merged M24. Covers FULL 8-window class
  (corpus samples 7 of 8; e2a.jsonl unread, forbidden).
- GAPLOG-u21 (Tasks 1+2a+2b): E1-next SHAPE-R12 (k-run chain, lead
  r0 in {1,2} + isolated interior singletons, last>=3; disjoint
  from u19). Hunks1-3 wiring FLUSHED (fwd decls, want arm
  ...->u19->u21, seam ...u19_emit:u21_emit). Hunk4 (u21 section,
  ~parse/pins per 2a) OWED — compile pending (want/emit decl-only
  until hunk4). NOT merged (M24 T1 saw planning-only). Non-goals
  hold (no p33+, no short-G4 relax, no HUF emission, no L0
  finding). Open from u19/u20 carried (U19-R12B trailing/adjacent
  shorts, k>10 + e00-Huffman, seq/text, U18-PMAX, U10-CNT, F5).
- CLAIMS-R2-NOTES (carried, auditor to re-grade R3): refresh8
  inputs — #53 fuzz-leg CLOSED (R7 0-flip), forged-vector leg
  still merge-proof-only (M23 T6 7/7); #57 remainder MERGED (u22,
  proof owed COMP-R8); #17b/#19b still OPEN (R7 persists 8+417);
  new fila #58 u6q (MERGED, R8 decides) + #59 u22 (MERGED, R8
  decides). #39 u10-CNT untouched (n>65535 RAW frozen).

## Counts

- Closed this refresh8: 5 (M24-merge MERGED, u6q P1-mech MERGED,
  u22 E2a-remainder MERGED, FUZZDEC-R7 leg ran, old test-pins
  FIXED: m19-m12 9/0 + m21-wrap 8/0) + #53 fuzz-leg CLOSED
  inside R7 + R6 closures hold R7 (TRUNC/REV-1024/lookalikes
  DIFF 0, valid 2240/2240 agree, C11 holds).
- New this refresh8: 1 row (m22-e2a 5-pin flip, test lane) +
  u21 wiring progress (hunks1-3, hunk4 owed) + R8-bundle rollover
  (FUZZDEC-R8 + COMP-R8 newly owed on M24 DUT; fullbattery-R5
  staler; wrap-probe rerun + M12 re-probe carried).
- Open: 17 (was 18): 2 P1 (REV-e00-8 + ZA-mut-417, R7-confirmed,
  u6q merged-but-unverified); encoder docket 5 (E1 + E2b +
  E-B2-general + ENC-PARITY + u21; E2a-7/36 MERGED out);
  1 test-pins (new 5-pin); 0 merge-pending (u21 not final);
  1 rerun bundle (R8); models lump (unchanged + C-NEW1 docket);
  batch-7.

## Ranking rationale (P1-mech still TOP; encoder shrunk again)

Decoder holds TOP by the same elimination, now one step closer:
u6q is MERGED (5/5 merge-proof) but UNVERIFIED on rows — R7 ran on
the M23 DUT (pre-u6q), so FUZZDEC-R8 on M24 decides whether REV-8
(overlong) + ZA-417 (slack) flip as predicted or the hunt
continues. #53 fuzz-leg closed (0 flips); forged-vector leg stays
merge-proof-only until a compverify/decode round reruns wrap
probes with 79B-frame offsets + oracle cross-legs. Encoder second
and smaller: E2a remainder MERGED (9/9 merge-proof, COMP-R8 decides
29/36->36/36), E1-remainder under u21 SHAPE-R12 wiring (hunk4
owed) + structural Huffman seq/text. Proof bundle third (5-pin
re-green cheapest close; then FUZZDEC-R8, COMP-R8, fullbattery-R5
re-census, wrap-probe rerun, M12 re-probe, R-R15 cell, R-116
battery). Models fourth (C11 closed; R-015 narrowed; C-NEW1
docketed; no change this round). Perf/docs batch last.

## Reruns owed (verify lanes, not triage)

1. Test-pin flip (test lane): m22-e2a 5 sliver pins to split shapes
   (41/42/43/44B 2-block + 67/68/69/70B 3-block, R7-oracle sizes);
   re-green unit gate (649/5 -> green). Old m19-m12 + m21-wrap DONE.
2. FUZZDEC-R8 post-u6q on M24/frozen HEAD (e00-REV flips? ZA-slab
   flips? zero new rows? same pools + frozen pair + pinned oracle).
3. COMP-R8 post-u22 on M24 (E2a 29/36 -> 36/36? 0 other rows move?
   self + oracle-accepts + p_dec_o legs on slivers).
4. Wrap-probe rerun with updated offsets (79B 3-block frames) +
   oracle cross-legs (closes #53 forged-vector leg beyond
   merge-proof; decode/compverify round).
5. Fullbattery-R5 post-M24 (E1/E2a re-census; expect E1 drop from
   20,372 + E2a 7 -> 0; decides u15/u17/u18/u19/u20/u22 narrowing;
   reconcile 7-vs-8 sliver count note).
6. M12-62879/80 re-probe vs 3-block frames (CLI rc vs
   byte-exactness; enc/fuzz lanes).
7. R-R15 discriminating cell (§G-2) + R-116 dual-fault battery (NO
   wrap-adjacent shapes until C-NEW1 ruled).
8. D-B7 positive boundary probe (audit #14) + Huffman-emit cell +
   oracle cross-decode (audit #28) + Q26 collision cell + F §2 MTF
   vector + A2 quiet-rig rerun + Linux LSan/ASan (all still owed).
9. Spec: C-NEW1 docket (COMP-R6 7-probe vectors + M5/M6/M7 controls
   as CR battery) + D-G1..D-G4 coordinator application to
   SPECFINAL-v2.

## Staleness traps avoided

- FUZZDEC-R7 DUT = M23 (34960235), NOT M24: u6q/u22 bytes are
  UNTESTED on the fuzz axis. R7's persist verdict does NOT falsify
  u6q (pre-fix DUT by construction). R8 decides.
- COMP-VERIFY-R7 DUT = M22 frozen (dc32d2bb), NOT M23/M24: encode
  verdicts are M22-final; u22 slivers + M23/M24 decode changes are
  unverified there. No COMP claim may cite R7 shapes as M24 state.
- #53 forged-vector tension RECORDED, not resolved: FUZZDEC-R7 §#53
  cites "COMP-R6 0/7 -> COMP-R7 7/7" but COMP-VERIFY-R7 §5 says wrap
  probes NOT rerun (decode-owned, offsets stale). Triage credits
  ONLY the M23 T6 merge-time 7/7 (P1/P2/P4/P3 refuse, P2b/P6
  accept, P5 roundtrip) as merge-proof; compverify-grade 7/7 still
  owed (item 4 above). No upgrade to PROVEN.
- Unit totals: M23 636+6=642, R7 638+4=642 (coherent), M24
  649+5=654 (+12 tests vs M23 — merge note names no new suite;
  test-lane owned; the 5 FAILs are exactly the u22-intended sliver
  flips, all R7-oracle sizes). No hidden green-red swap: m19-m12
  9/0 + m21-wrap 8/0 + roundtrip 127/0 all green.
- E2a 7-vs-8: corpus non-ident 7/36, described windows 8 (r1/r2
  9..12). u22 fixes the FULL 8-window class (superset, harmless —
  every window matches R7 oracle sizes); fullbattery-R5 reconciles
  which window sits outside the 36. Triage does not guess.
- u21 NOT merged: M24 T1 saw planning-only; hunks1-3 wiring landed
  after (or unseen at) merge. Lane file now has decl-only
  u21_want/emit + seam route — merge must re-diff before next
  round; no claim that port carries u21 bytes.
- DIVERGENCE-R4 DUT = M16: E1/E2a battery counts are ceilings, now
  staler (u19/u20 proven + u22 merged narrowing unmeasured). No
  battery claim may cite R4 counts as HEAD state.
- Smoke 1232 PASS across M22/M23/M24: valid-shape no-op for all
  three merges on the smoke corpus (not a substitute for R8
  row-level verdicts).
