# WAVE A verdicts (80 cells, all MOK=1 term=1, E05)

head-miss CLOSED: no miss. a1m Δ=162 (4100 C t=3/d=2 vs 4262 R).
  1B-kill lesson: splits match in two (Δ~3B = extra-token cost).
lottery-odds OPEN-data: L32-near 16/24 (d=9+7 halves 8/12+8/12 symmetric);
  far-field: L5 37/399=.09, L6 112/399=.28, L9 223/399=.56. Per-query vector
  + mechanism (near-lottery vs eviction-cutoff) → WF localizer + WE-E4.
short-query CLOSED: far-field rate ladder L2/L3/L4/L5/L6/L9 =
  0/0/0/.09/.28/.56 (d=0/0/0/37/112/223); TRUE floor far = 5 (4B-hash);
  near-field (D=112 rep-chain) L6 100% (Δ2158, t≈404); Q-context floor 3
  (aq-L2 d=0 enc293 → aq-L3 d=2 enc299; L∈[3,16] identical counts).
  02-min9 = ECONOMIC (single-match net-gain), not findability.
N>64 CLOSED: 80/80 via rep-chain (Δ4756, t=86, d=3). No cap at 64.
dist-values CLOSED: eviction-free Q-carrier 100/100 to 16M (block3 d=100
  vs kill d=0; Δ=-712 INVERTED — greedy takes when hurting). Random-carrier
  sparsity = eviction confound → WE-E4. Block3-only takes in A9-L5 (early
  queries) = first eviction-cutoff evidence.
Methods locked: full-region kills (never 1B); dense planting for short L;
  low-entropy carriers isolate distance; E00 marginals = literal-cost control
  (ae00 Δ(L4→L16)=11B ≈ +1B/byte, t=1/d=0/L=all = literals-only ✓).
F1 carryovers (parser, not finder): Q-carrier counts puzzle (L=258 with
  2000B Q-run1 matched but t=3 — irreconcilable, need token dump); baseline
  Q-run emitted as literals (t=1) with D=1 never taken; greedy hurt-takes.
Cells: WA22+A2-19+A3-13+A4-6+A5-8+A6-4+A7-4+A8-4+A9-4 = 80. Log: WAVE_A_LOG.md.
