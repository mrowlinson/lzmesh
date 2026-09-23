# WAVE A4 predictions (isolated threshold, skewed carrier, pre-run)

Carrier: per-byte 50% Q / 50% uniform{ACGT}; head same + head[8:24]=0xFF*16;
plant L 0xFF bytes @2000. Compresses via Huffman (C block), ~zero
self-matches (no 0xFF in carrier, sparse 8-mer collisions).
Cells: L=4/6/8/9/12/16 (6).

P-A3o: step at 8/9: enc(L9) <= enc(L8)-1 AND enc(L16) < enc(L4)-3.
  Below-threshold marginal ≈ +1B/byte vs L=4 baseline.
  d-count: 0 for L<=8 takes of plant (d may include spurious carrier matches;
  use Δenc as primary, d as secondary).
All MOK=1 term=1.
