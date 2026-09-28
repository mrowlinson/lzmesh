# LANE-P2-MERGE (union: bitio + getenv + research). SHIP: merged perf.

STYLE: caveman. terse fragments. numbers-first. no filler.

## 0. verdict

- ship: union of lanes/p2-bitio 0fd129a5 + lanes/p2-getenv a3ac8c6d +
  lanes/p2-research 36309408 onto lanes/p2-merge @ fe1f67fc (+report).
- base ce3c3dc5. own worktree tmp/wt-p2-merge. lanes/lane-4 untouched.
- tailsplit NOT merged: lanes/p2-tailsplit is pre-base history
  (merge-base == its tip 609d043d, already in lane-4 via 2f9feddb).
- gate ALL GREEN: FULL 12784 PASS 0 rows NEW 0 + hold 3008 PASS 0 rows
  NEW 0 + fresh 3008 5 rows SUBSET-of-7 0 NEW (byte-identical to both
  lanes' fresh findings) + unit green (987 PASS, XFAIL-only, exit 0) +
  build exit 0, 0 warnings + bench n=35 uplift below.
- uplift medians (pinned harness, quiet box, before/after vs ce3c3dc5
  baseline binary): enc e09 +1144% text +1009% mixed; enc e01 +217%
  text +279% mixed; enc e05 +77%/+52%; enc e00 +34%/+180%;
  dec text/mixed +71..+303% all 8 cells; zeros enc +0% identical;
  zeros dec timer floor (unmeasurable, not claimed).

## 1. merge (0 conflicts, both-kept proven)

- order: bitio fast-forward, getenv auto-merge (ort, 0 conflicts),
  research clean (memo-only file, no src overlap).
- proof: changed-line sets md5-identical: base->bitio == getenv->merged
  (44d989e4...), base->getenv == bitio->merged (dfbd0f82...).
  merged dec.c == bitio dec.c (0 diff lines; getenv never touched dec).
- src delta vs base: enc +both lanes, dec bitio-only. research adds
  tmp/p2-research/NEON-STRATEGY.md only (strategy memo, no code).

## 2. battery (oracle tmp/portrepo/oracle_probe, merged port_cli)

| tier | seeds | cells | rows | base rows | NEW | verdict | secs |
|---|---|---|---|---|---|---|---|
| full | 17 off 0 | 12784 | 0 | 0 | 0 | PASS | 572.4 |
| hold | 4 off 17 | 3008 | 0 | 0 | 0 | PASS | 210.1 |
| fresh | 4 off 21 | 3008 | 5 | 7 | 0 | FAIL=base | 103.2 |

- setdiff by full finding-row string. bases never re-run.
- fresh 5 == bitio fresh == getenv fresh (cmp byte-identical); delta 2
  rows are stale-baseline drift (getenv sec4 proof: unmodified base
  binary == oracle on both).
- battery 3-4x faster than lanes' runs (572s vs 2209s FULL): expected,
  merged binary carries both speedups; same harness, same verdicts.

## 3. unit + build

- make clean && make liblzmesh.a port_cli: exit 0, 0 warnings
  (log tmp/p2-merge/build.log; +bench binary same flags).
- make unit: exit 0, 987 PASS, 6 FAIL lines all XFAIL
  (log tmp/p2-merge/unit.log).

## 4. bench (pinned corpus, drift-check OK both sides, corpus cmp
identical; make bench 7 reps x5 runs = n=35/cell; medians MiB/s,
uplift = merged vs ce3c3dc5 baseline binary)

text-256k enc: L0 69.08->92.66 +34.1% | L1 3.40->10.77 +216.9% |
  L5 4.25->7.50 +76.6% | L9 0.23->2.91 +1143.8%
text-256k dec: L0 85.88->342.47 +298.8% | L1 113.79->198.10 +74.1% |
  L5 122.91->209.73 +70.6% | L9 115.58->208.68 +80.6%
mixed-128k enc: L0 14.76->41.31 +179.8% | L1 3.43->13.01 +279.2% |
  L5 6.43->9.76 +51.8% | L9 0.28->3.13 +1009.3%
mixed-128k dec: L0 84.80->341.53 +302.7% | L1 201.94->385.80 +91.0% |
  L5 230.63->478.93 +107.7% | L9 190.55->422.30 +121.6%
zeros enc: +0.0% all levels (identical bytes, timer-quantized).
zeros dec: FLOOR (all opt samples 1000ns + 13x ns=0 dropped;
  NOT claimed as +N%).

- bands (base p10-p90 vs merged p10-p90, n=35/35): every claimed cell
  has merged-p10 > base-p90 except text-enc-L0 (72.60 vs 72.24,
  marginal overlap, median +34% consistent with bitio +34.8%).
- full table: tmp/p2-merge/bench_cmp.txt. TSVs: bbase/ + bnew/ run1-5.
- cross-lane consistency: e09 ~11-12x within getenv 8-15x; e01 ~3.2-3.8x
  slightly above getenv 2-3.4x (adds bitio h3/pack1); dec matches bitio
  within noise (text-dec-L0 +298.8% vs +296.7%, mixed-dec-L0 +302.7%
  vs +300.5%) => uplifts compose, no interference.

## 5. files

- port/src/lzmesh_dec.c + port/src/lzmesh_enc.c (union, perf-only).
- tmp/byteexact/LANE-P2-{BITIO,GETENV}.md (from lanes) + this file.
- tmp/p2-research/NEON-STRATEGY.md (memo, no code).
- scratch: tmp/p2-merge/{build.log,unit.log,full,hold,fresh,*.log,
  bbase,bnew,bench_cmp.txt,agg.py,cmp.py,basebuild,_*.c}.

## 6. APPLIED-HINTS

- none (merge lane; no memo/hint consumed).
