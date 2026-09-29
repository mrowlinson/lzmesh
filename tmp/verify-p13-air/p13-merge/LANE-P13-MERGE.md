# LANE-P13-MERGE (Tue Sep 29 2026) — STYLE caveman

## Verdicts (numbers first)

- MERGE = 3 conflict-free git merges onto 0199f229 (pack1, spanfuse,
  memo). Non-tmp delta vs base: 2 files (lzmesh_enc.c rank msort +
  test_p13_rank_msort.c). port/ byte-IDENTICAL to pack1 ship
  3fd0046c (diff -r clean). Spanfuse tree=base, memo docs-only ->
  all pairwise combos collapse to rank-only; no interaction terms.
- SHIP rank-only (from pack1): merged-tree first-hand (Air,
  oracle-gated): FULL 57904 base=91/new=91 NEW=0 FIXED=0. Holdout
  3008 3=3 NEW=0. Fresh 2000-2003 3008 9=9 NEW=0. Unit 1075/0 base
  + 1076/0 new default, 1075/0 + 1076/0 scalar (== pack1 exact).
- COMBINED A/B merged vs base n=35 (Air slot 3, 0 refusals,
  load1 1.28-1.34): 3 SEP(opt faster) / 21 OVERLAP / 0 slower.
  mixed-enc L0 +7.1% L1 +1.6% L5 +1.5% SEP. Rest OVERLAP.
  Same wins as pack1 n70 (sign + cells match); tighter box run
  separates L0/L1 already at n35.
- HOLD all else: full batch (L9 SEP slower both n), micro
  (24/24 OVERLAP x2 = NOISE), V1 (-10.6% L9), V2 (-3.9% L9),
  H1/H2/H3-base (0 calls post-W8), F1 (disjoint, cofire 0),
  F3 (single live heq, moot). None in ship tree. (V2 mixed-L9
  -3.9%/-3.7% both n; V1 -10.6%/-10.3%.)
- TSV CMP REPROS 11/11 byte-EXACT: merge 1/1 (Air rerun
  deterministic + local EXACT), pack1 6/6, spanfuse 4/4.
- WAVE VERDICT vs criterion: PASS on leg 1 (>=1 SEP win landed
  + FULL 0 NEW: 3 SEP + NEW=0). Leg 2 also true (>=2 backlog
  items closed-with-proof: rank SHIP + full/micro/V1/V2/F1/F3/
  H1/H2/H3 resolved, 10 items).

## Merges (pairwise, conflict-free)

- e72610b5 merge p13-memo <- f46425b9 merge p13-spanfuse <-
  336f7e4e/3fd0046c (pack1) onto 0199f229. 0 conflicts (tmp
  paths disjoint, only pack1 touches port/).
- Combo re-verify: base+pack1 = rank tree (FULL/hold/fresh/unit
  + A/B first-hand here). +spanfuse = same bytes (spanfuse
  non-tmp diff empty, verified). +memo = same bytes (3 docs
  under tmp/, verified). Ship subset == whole code delta.

## Ship / hold per item

| item | src | verdict | proof |
|---|---|---|---|
| rank msort + test | pack1 3fd0046c | SHIP | NEW=0 all batts, units +1/0, 3 SEP 0 slower |
| full batch (+micro) | pack1 fe50ef56 | HOLD | L9 -1.0% SEP slower both n (layout interaction) |
| micro S2+S1 | pack1 | HOLD | 24/24 OVERLAP n35+n70 NOISE |
| V1 direct-fuse | spanfuse | HOLD | L9 -10.6% SEP slower both n, falsified |
| V2 span-fuse | spanfuse | HOLD | mixed-L9 -3.9% SEP slower both n, falsified |
| H1/H2/H3-base | pack1 census | KILLED | 0 solves 9/9 cells, 220/220 s3-skip |
| F1 co-store | spanfuse | KILLED | span/win2 disjoint, cofire 0/918032+ |
| F3 heq-CSE | spanfuse | KILLED | 3/4 heq sites default-off, moot |
| HINT-P13-PACK2/SPANFUSE2 | memo da9f3386 | MERGED | docs-only, 0 open mailbox |

## Timing (Air slot 3, merged tree, cmp.py verdicts only)

- Claim CLAIM-p13-merge.md 19:50, released after cmp. 0 gate
  refusals. bzfilelist absent/idle, airportd calm, 0 batt procs.
- n35: mixed-enc L0 +7.1% L1 +1.6% L5 +1.5% SEP; text/zeros/dec
  all OVERLAP; mixed-L9 +0.5% OVERLAP (suspect-opt run1, same
  shape as pack1 n35 run1 noise, opposite tail).
- vs pack1 rank n35 (1 SEP L5): same sign/cells, this run
  tighter (opt L0 range 76.92-77.81 vs their noisy 39.43 min).
  vs pack1 n70 (3 SEP L0/L1/L5): cells match exactly.

## Air protocol

- Oracle gate: fresh clang build, oraclegate 24/24 pinned IDENT
  sha 1e627ce5 (== P11/P12/p13-sibling gates). Batteries valid.
- Base 0199f229 + merge e72610b5 via git-archive tarballs into
  /tmp/p13merge/{base,new} (+ubase/unew unit-only). Air checkout
  ed9443a8 verified clean BEFORE and AFTER, never switched.
- Races fixed first-hand: (1) v1 units `make clean` wiped
  port_cli mid-battery -> all 20 shards NOSUMMARY; reran with
  split trees. (2) default units 1066 vs 1075: m19-cli-cap needs
  ./port_cli (9 skips); rebuilt port_cli-first -> 1075/1076.
  (3) `make unit` also RUNS tests (set -e loop) -> logs hold 2
  runs; counts quoted per single run, both runs identical.
- /tmp/p13merge + tarballs removed at end. No Air residue.
- Nothing benched locally. Local cmp.py re-runs only.

## Provenance

- Base 0199f229; merge = lanes/p13-merge @ e72610b5 + this ev.
- This dir: ab-n35/ (GATE.log + bbase/bnew TSVs) + cmp-n35.txt
  (+ Air rerun + local EXACT), ev/ (20 shards summary+findings
  + stdout logs; vectors excluded, repro via --seed-offset),
  cmp-batt.log (+ local repro), batt.log, unit-*.log x4,
  units2.log, build-*.log x4, oracle-air.{pinned,fresh} (cmp
  identical), oraclegate.py, cmp-batt.py, batt-merge.sh,
  unit-merge.sh, p13-merge.diff.
