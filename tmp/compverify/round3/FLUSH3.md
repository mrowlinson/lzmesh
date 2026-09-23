# ROUND3-FLUSH3 — roundtrip + cross-check counts (06:35 EDT)

165 cells (101 R2-verbatim + 64 new). port_COMP=117, nondet=0, 0 crashes.
- Self-roundtrip COMP: 116/117 (only miss run62881-e00 = M12 L0 ceiling,
  fail-closed exit-10 on BOTH self + oracle legs — no corruption).
  RAW 44/44. R2-subset: 66/66 (was 64/64).
- oracle_dec(port): 160/165 (misses = 4x n=0 framing artifact + M12 cell).
- port_dec(oracle): 161/165 (misses = 4x n=0 ONLY — port decodes every
  oracle byte incl all 121 oracle-COMP: Huffman, multiblock, periodic).
- byte_ident: 159/165; R2-subset 99 (was 97, +2 periodic flips).
- SHAPE-P: all p2..p8 sweeps byte-identical incl thresholds (p2 22R/23C,
  p7 28R/29C) + N35 pin 7f00 all of e01/e05/e09. L0-periodic + g4neg
  stay port-RAW (lane-owned enc gaps); port still decodes oracle's.
- L0BIG: 62880 accept both sides (27B vs 79B block-split style diff);
  62881 reject both sides (M12 bisect reconfirmed on final binary).

Next: COMP-VERIFY-R3.md.
