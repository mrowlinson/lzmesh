# LANE-P9-MEMO (p9-memo, research-only; base 9661aafe; ZERO port/src)

STYLE: caveman. wall: black-box + own-source + literature only. No Air compute.
NO port/ delta (verified: staged port list empty at commit).

## 0. verdict

- Mailbox: 6/6 OPEN answered (aa-merge-1/2, z-merge10-2/3, z-duel-5, z-liftmap-2).
  All superseded-by-landed-battery; verdicts derived from LANE-AA-MERGE @
  fd9caf2b + LANE-Z-MERGE @ 9e7903ab + ship commits. Q/A diff 6->0 on known Qs.
- Memos: 3 HINT-P9 filed (MF-L9, SYMDEC, TABINIT) on the brief's hard problems.
- Web: 8 searches + 1 fetch (zstd row-MF PR#2494 table extracted).

## 1. answers (tmp/hints/answers/, beds+numbers+verdict)

- aa-merge-1: NO-INTERACTION 4/4 lane-SAME (hold 4->0 NEW 0, EVO 0). V1-vs-fallback
  precedence MOOT (no contested row).
- aa-merge-2: CONFIRM-zero (fresh 7->5 NEW 0, union-minus-base EMPTY). V1-cap
  generalizes (s23-n4097 verify-heal datum); lastL2 0 fresh contra in 3008.
- z-merge10-2: HEALED via TC0 x J4LIT1 INTERACTION (knob-proven 5-pt matrix).
  6 diagonals heal; 11 J4 reshuffles absorbed (full 10->0).
- z-merge10-3: 3 lane-SAME (s17 e01, s17/s18 e09) + 1 EVO interaction flag
  (s18-n65536 e01 gap +8->-9; later healed wave-AA fixpt).
- z-duel-5: J4LIT1+IMM0 LANDED; asks 1-3 superseded-by-ship (7 fresh same-shape
  flips = 2nd method; R748 clean-by-scoping litrun==1; IMM0 11/11 s10-n63).
- z-liftmap-2: CONSUMED; s04/split-term/margin-law closed by ship; e01 DESERT
  resolved wave-AA (fixpt takes-heal).

## 2. memos (tmp/hints/, literature + own-source shapes)

- HINT-P9-MF-L9: gap table (E09 ~25-40x, E01 ~48x, E05 ~9x Apple-vs-port).
  Bets: row-grouped writers (zstd#2494 +24..+111%), chain-cap + nice-length
  (zlib config table), skip-ahead (LZ4), 3B-first reorder. Order: B1/B2 census
  first. Expect 10-50% steps, battery-gated; no literature 35x.
- HINT-P9-SYMDEC: PIVOT — tables already direct 2^10 (P8-HUFFMAN opt2 done,
  opt1 Moffat do-not-bed at maxlen 10). T1 = bit-reader: word buffer + guard-
  hoist + x8 lane unroll (zlib hold/bits, inflate_fast, HUF-4X precedents).
  FAIL-parity bed gates every step.
- HINT-P9-TABINIT: big[] up to 8MB/encode dominates. Bets: touched-list if
  occupancy <50%, epoch if probe has headroom, sparse-set if <10-20%.
  calloc/nt DEAD (0xFF reused buffers; tables re-read immediately).

## 3. files

- tmp/hints/answers/ANSWER-{aa-merge-1,aa-merge-2,z-merge10-2,z-merge10-3,z-duel-5,z-liftmap-2}.md
- tmp/hints/HINT-P9-{MF-L9,SYMDEC,TABINIT}.md
- this file: tmp/byteexact/LANE-P9-MEMO.md
- all force-added (tmp/ ignored). port/ untouched.

## 4. APPLIED-HINTS

- none consumed (memo lane produces; literature + landed reports + own source).
