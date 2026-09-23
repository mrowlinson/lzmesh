# COMP-VERIFY-R3.md — COMP-byte verification round3 (2026-09-17 06:35 EDT)

Harness: `round3/harness.py` (165 cells) -> `results.jsonl`, `SUMMARY.txt`.
Binaries: port_cli sha256 2d8373c9… (58120 B, built 06:28:39, M16-final) +
oracle_probe 5bd4fef5… (black-box stdio, DECODE_SIZE for dec).
No source read (DECISIONS.md + stat metadata only). No commits.

Corpus: R2's 101 cells byte-verbatim (delta-exact) + 64 new: SHAPE-P
sweeps (p2 x e01/e05/e09 n=21..1000 threshold-focused; p7 x e05/e01/e09;
p3/p4/p5/p6/p8 e05; L0-periodic controls; G4-negative "AABA"x100) +
L0-62880/62881 boundary pair (M12).

## 1. Merge confirm (M16 closed)

Waited out live merge: enc 55K→66K 06:18 (u12), dec +390B 06:25 (u6l),
M16 close entry 06:26:39, stability re-verified 06:29:44 (zero moves).
M16 = enc-u12 SHAPE-P (p-periodic 2..8 non-run single-token new-dist
no-H COMP, L1/L5/L9) + dec-u6l ZA-fetch (fo==bo iff no-Huffman leniency;
FETCH2 superseded). `make all` nothing-to-do (all .o/.a/CLI @06:28:39
newer than newest src); `make unit` re-run 127/0/4 (M16 baseline holds).

## 2. COMP rate (port enc): 64 -> 117 (66 on R2-subset)

165 cells: COMP=117 RAW=44 END=4 fail=0. Oracle: COMP=121 RAW=40 END=4.
Per-selector port COMP: e00=18 e01=28 e05=43 e09=28 (self-pass 17/28/43/28).
R2-subset flips +2: altAB-e05 + period7-e05 RAW->COMP (E-B2 partial close).
Every SHAPE-P sweep cell matches oracle's tag at every threshold point
(p2 RAW@22/COMP@23, p7 RAW@28/COMP@29, all levels).

## 3. Self-roundtrip port dec(port enc): 64/64 -> 116/117

160/165 PASS overall; COMP 116/117 + RAW 44/44. Single COMP miss is
run62881-e00 (M12 L0-62881 ceiling: port self-rejects exit-10 AND oracle
rejects exit-10 — fail-closed both sides, zero bytes, no corruption).
R2-subset COMP 66/66. Determinism: re-encode byte-identical (0 nondet).
Zero crashes/timeouts. 4 n=0 cells exit-10 symmetric with oracle (same
empty-framing artifact as R1/R2).

## 4. Oracle cross-check

- enc byte-ident 97/101 -> 159/165 (R2-subset 99, +2 periodic flips).
  All 6 non-ident n>0 explained: seq/text (E-B2 open), g4neg + p2-n100-e00
  (port-RAW-by-design vs oracle-COMP, both legs still PASS), run62880/1
  (block-split style: port single-block 27B vs oracle multi-block 79B).
- oracle dec(port enc): 97/101 -> 160/165 (misses = 4x n=0 + M12 cell).
  Apple accepts ALL port SHAPE-P bytes incl thresholds + N35 pin.
- port dec(oracle enc): 95/101 -> 161/165 (misses = 4x n=0 ONLY).
  Port decodes every oracle byte incl all 121 oracle-COMP — the 2 R2
  Huffman refuses CLOSED (u6h/u6l), plus g4neg/L0-periodic/multiblock.
- N35 pin HOLDS both sides: altAB-35 e01/e05/e09 tok@11..12 = 7f00,
  25B byte-identical. MTF V1/V2 merge-forges untouched by this corpus
  (M16 re-verified byte-exact); rep-bearing oracle shapes all decode PASS.

## 5. Residual gaps (lane-owned, all fail-closed or legal-RAW)

- Enc E-B2 remainder: seq/text still port-RAW vs oracle-COMP (needs
  Huffman lane/bit packer + scheduler; unchanged since R1).
- Enc SHAPE-P boundary: L0-periodic (p2-n100-e00: oracle COMP 51B) +
  G4-class "AABA"x100 (oracle COMP 33B) stay port-RAW — legal output,
  both cross-decode legs PASS. L0 exclusion + G4 gate per GAPLOG-u12.
- Dec: ZERO refuses on n>0. L0-62881 cap (M12) reconfirmed on final
  binary: 62880 accept both sides / 62881 reject both sides.
- u6l ZA fuzz-rerun closure count + u6k EXP-CAP/REV still open (M16).

## Round2 -> Round3 delta

| metric | R2 | R3 (R2-subset) | R3 full (165) |
| port COMP emitted | 64 | 66 (+2 periodic) | 117 |
| COMP self-roundtrip | 64/64 | 66/66 | 116/117 (1 M12 fail-closed) |
| oracle dec(port) | 97 | 97 | 160 (rest: 4 zero-artifact + M12) |
| port dec(oracle) | 95 | 97 (+2 Huffman closed) | 161 (rest: 4 zero-artifact) |
| enc byte-ident | 97 | 99 (+2) | 159 |
| crashes/nondet | 0 | 0 | 0 |

VERDICT: SHAPE-P CONFIRMED merged + byte-identical to Apple across all
periods/levels/thresholds swept (51/51 periodic COMP cells ident, pins
hold); decoder now refuses NOTHING above n=0 (Huffman + ZA-fetch closed);
sole COMP roundtrip miss is the documented M12 ceiling, fail-closed both
sides. Remaining enc gaps (seq/text, L0-periodic, G4-class) are known
lane-owned items emitting legal RAW.
