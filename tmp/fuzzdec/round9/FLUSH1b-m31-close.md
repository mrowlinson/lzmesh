# R9 FLUSH1b — M31 LANDED as REFUSE+revert, task 1 DONE

- Time: 2026-09-17 ~15:03 UTC (landed during poll 5).
- M31 = MERGE-M31 Round-19 (dec-u6v P1 Q1+Q2 REFUSED+reverted,
  enc-u29 held non-final). DECISIONS.md md5
  9150afccb97eccb10a744b032a56af1d (was 7076ca9f at M30).
- What happened (DECISIONS-tail only, no lane reads): u6v Final
  (Q1 exactly-N/L0 gate + Q2 B1 unified-length reject leg +
  B2/B3 pins, 6 add-hunks) merged wholesale -> unit REGRESSION
  (comp-roundtrip L0cap n=62880 decode=0) -> REVERTED by exact
  6-hunk reverse (1515 lines = M30 size, 0 u6v refs, M23 comment
  intact). T5 refutation: merged binary refuses its own o79-ident
  79B (zeros-62880 e00) while oracle decodes it byte-exact —
  B1's bo==fo+no-Huffman+dc==0+tok-pattern arm misfires on
  oracle-accepted u17 later-block layouts (multi-block-L0 shape;
  single-block L0 + run controls pass). Merging would flip
  M22-CLOSED o79 legs exact->refused. Re-gate green: unit 869/0
  (test lane also re-pinned M30/M23-known pins), selftest OK,
  smoke PASS. e00/ZA binary proof NOT run (blocked by refusal).
- Consequence for R9: dec reverted to M30 state + M23 comment =
  R8 (M24) dec bytes behaviorally (no dec landing M24->M30;
  u6v 0 bytes in tree). Enc M30 (u27) vs R8 M24 (u22) — enc-side,
  immaterial to this dec-only campaign (M22 precedent).
- EXPECTATION RESET: the brief's "e00-8 CLOSE + ZA-415 CLOSE"
  assumed u6v landing; NOTHING LANDED. Expected R9 = NULL-DELTA
  (423 identical set) + no-regress proof. The campaign still runs
  full (>=100k, same seeds) — a revert is exactly when a
  byte-stability proof has value (M28 precedent: gates blind,
  sweep decides).
- Per brief: BUILD NOW (M31 is the close entry; u6v-rework + u29
  are next-round lane work, explicitly remaining).
- Next: rebuild M31 + freeze + smoke + R8-423 preview (FLUSH2).
