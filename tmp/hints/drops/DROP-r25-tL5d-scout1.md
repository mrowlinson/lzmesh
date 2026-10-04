# DROP-r25-tL5d-scout1 (backup-cell scout tL1d/mL9d: same engine, no distinct prize, no pivot)

lane: r25-tL5d | base 7b4e78291 + B1P2 | rig: NVME scout/census_cli (dec copy +
15 counters, fnv MATCH base 8a73d30d; EXACT-concurs R24: tok 32523, litf
27119/5260/100/44, rep/new 257/32266, builds 32, subs 16).

## per-decode shape (own-enc comps, 9 cells)

- tL1d: tok 34627 (+6% vs L5), litf0 88.9% (30793), rep 0.3% (103), mainsym
  79184 (+12%), builds 40 (+25%). ALL streams Huffman (5/5 blocks x tok/lit/dist).
- tL5d: tok 32523, litf0 83.4%, rep 0.8%, mainsym 70543, builds 32. all-H2.
- tL9d: tok 32084, litf0 82.5%, rep 0.8%, mainsym 69889, builds 32. all-H2.
- mL1d: tok 5179, litf0 68.9%, rep 0.8%, mainsym 32400, builds 22.
  lit/tok = 4.2 (21546/5179). lit: 1 RAW + 2 H2 blocks.
- mL5d: tok 5953, litf0 79.3%, rep 1.5%, mainsym 18514, builds 18.
  lit/tok = 3.0. lit: 2 RAW + 1 H2.
- mL9d: tok 5824, litf0 76.9%, rep 1.4%, mainsym 29573, builds 20.
  lit/tok = 3.1. lit: 1 RAW + 2 H2.
- zeros (all levels): 1 token, REPEAT modes, 0 syms/builds. floor, no prize.

## verdict: NO PIVOT (shared engine, texture-only deltas)

- tL1d = tL5d shape (+6% toks, +6pp P4-skip, -0.5pp rep, +25% builds from 5
  blocks... same 5 blocks, 40 builds = 8 more? blocks 5 both, builds 40 vs 32:
  extra substreams 20 vs 16 — len stream all-H2 at L1 (5) vs mixed at L5).
  every leg shared; a tL5d win carries 1:1. no distinct cell prize.
- mL9d = lit-heavy (3-4 lits/token vs 0.2 text) + fewer toks + occasional RAW
  lit streams: COPY legs (memcpy/inline) relatively bigger, sym relatively
  smaller. same code, different weights; copy legs already libc-optimal.
  mL9d-specific prize: none visible (would need take-hist backup).
- R26 seed: shared-engine hunt stands; per-cell work = weights, not legs.

## consumes

- DROP-r24-tL5d-census1 (EXACT-concurred) | ANSWER-r24-tL5d-1-FORMAL (shared
  verdict, extended to L1 + mixed) | own scout/ (dec-census.c + census_cli).
