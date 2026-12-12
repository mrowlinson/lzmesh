# E05SCHED — e05 whole-stream emit schedule on moderate-run inputs (census3 open class B)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/e05sched/wt/r`, branch
  `lanes/e05sched` off `525938edf`. Scratch (all artifacts):
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/e05sched/tmp-api-tmp/e05/`
  (TMPDIR there; no `/tmp`, no repo `tmp/`).
- Gates: size <= Apple per cell + dual-decode identical + full legs clean
  (`batch_driver dual --full` vs live Apple libcompression, in-process).
- Bed generator: census3 `gen_census3.py` `rundensity_file` replicated
  verbatim (SEED 20261211, seed+1000+pct, unit 10000, runlen=pct%). Prefix
  property asserted (slice == regenerate-at-n bit-identical).

## Result (numbers first)

- Family bed: rd{10,15,20,25,30,35}% x {256KiB,1MiB,4MiB,8MiB+1KiB,16MiB}
  x {e01,e05,e09} = **90 cells, viols 8 -> 0**, dualfail 0, fullfail 0,
  grew 0 / shrank 8 (exactly the 8 pre-fix viols).
- Pre-fix viols (all e05): rd20 +2053@16MiB, +1018@8MiB+1K, +464@4MiB,
  +67@1MiB, +10@256K; rd15 +33@256K, +14@1MiB; rd30 +5@256K.
  Census3 cell rd20-e05 +1018 @8MiB+1K reproduced byte-size exact.
- Census3 rd sweep (rd30..70 step5 @8MiB+1K, e01/e05/e09 = 27 cells):
  **viols 0 -> 0**, grew 0 / shrank 1 (rds50-e05 -3295, bonus).
- Census2 rerun (564 script cells / 560 keys, levels e00/e01/e05/e09,
  parent-verify manifest+inputs): **viols 0**, dual/full clean.
  vs tip batch: grew 2 (pool-16MiB e05 +262 / e09 +227, both still
  -5205/-8715 vs Apple; isolated reruns byte-identical pre/post fix —
  pre-existing batch-order effect in tip, see below), shrank 0.
- `make test BUILDDIR=<scratch>/build_root`: **ROOT-TEST-GREEN**.
- Determinism spot (`encode_ex`, workers 1/2/4/8/16 + plain encode):
  rd20-8MiB+1K e05/e01/e09, rd25-16MiB e05, rd15-256K e05 all
  byte-identical per cell (len+fnv64).
- Perf (single-pass leg sums): bed port_enc 3.407s -> 4.780s (+40% over
  90 cells; only probe-tier>=1 e05 cells pay a second whole encode);
  rd-sweep leg 0.888s -> 1.091s. Gated class already pays cls=6
  whole-stream cost (census3 measured 2.09x accepted).

## Diagnosis — exact condition

Block parse (`parse_blocks.py` over `batch_driver encdump` streams),
rd20-1MiB e05: Apple e01=e05=e09 byte-identical streams (842442), ds
schedule 22300/40624/76179/78163... (lit 16357/32724/62371/62360, tokc
4/5/8/9, modes 128). Port e01=e09 match that schedule (842431). Port e05
emits steady ds=22000/40000/70000x14 + RAW tail (lit 16057/32112/56196,
tokc 3/4/7, modes 136), 842509.

Instrumented trace (`p23_takeend_eval`, rd20-1MiB e05, blk2 site):
`Cb=56273 B=62448 rem=6175 lit=8005 mlen=1995 prevmlen=1972 lenb=70
new=0 dist=1` — run takes are REP0 (dist=1), not NEW. Apple mints
mid-sea at P=pos+rem; port take-end-cuts before the take
(`S_new+cn_max > M`). Every existing mid-sea entry leg misses this band
in all three mirror sites (`lzmesh_h3_split` B3 entry,
`p23_takeend_eval` seacut, `p23_sea_eval` entry):
stock leg needs rem<2048 (rem=6175); WA6/LG6 REP legs need lit>=8192
(lit=8005, misses by 187B); FIX2/FIX10 legs need NEW or prevmlen<=20
(prevmlen=1972). Same band at blk0 (rem=300, lit=8016) and blk1
(rem=612), and on rd15 (lit=8503, prevmlen=1472: takeend REP leg
prev<=20 gate misses; sea_eval entry exists but takeend fires first).

## Fix options measured

**(a) Schedule-rule correction — measured-fail (both directions).**
Added REP leg (`!NEW && mlen>=6 && prevmlen>=512 && lenb<=128 &&
rem>=40 && rem<lit`) in the three mirror sites:
- lit>=4096 version: rd20 all sizes fixed, rd30-256K fixed, but
  **6 new viols** (rd25 +90@8M/+53@4M/+24@16M, rd30 +84@8M/+45@4M,
  rd35 +10@1M) — viols 8 -> 9. Minting at port-spend positions churns
  alignments on cells the take-end schedule already wins.
- lit>=8000 version: rd20 fixed, rd15-256K/1M fixed, but rd15-big
  **new viols** (+172@8M, +139@16M, +35@4M) and rd30-256K +5 remains —
  viols 8 -> 4.
Any floor that mints rd20/rd15-small breaks rd15-big/rd25/30/35
elsewhere; oracle-exact entry would need token-exact spawn parity
across the 39k-line split labyrinth. Not shipped.

**(b) Keep-best — SHIPPED.** `lzmesh_encode_whole` wrapper
(`port/src/lzmesh_enc.c` only): stock body renamed
`lzmesh_encode_whole_stock`; wrapper, at bare level 5 with
size>=256KiB and existing run-probe tier>=1 (moderate/heavy runs,
probe thresholds and cls=6 routing unchanged), emits the e09
candidate into a scratch buffer and keeps the smaller measured
output (malloc/cap failure keeps stock bytes; never larger than
stock e05). Verified exact on the bed: post e05 plen ==
min(pre e05, pre e09) on all 30 e05 cells, 0 mismatches.
Candidate choice measured: port-e09 <= Apple-e05 on all 30 family
e05 cells (deltas -3..-326); port-e01 was rejected — it diverges
at >=4MiB on this family (+69@rd20-4M .. +11938@rd25-16M vs
Apple-e05) and keep-best(e05,e01) still left 3 viols.

**(c) Gated route to e01 schedule — not needed** ((b) subsumes it
where measured-safe; e01 measured-fails the family gate above).
No decoder, API, or detector-threshold changes.

## Census2 pool grow note (pre-existing, not this fix)

Tip batch results for gen-pool-16777216 (1880533 e05 / 1875661 e09)
differ from isolated reruns of tip code (1880795 / 1875888) — the
tip encoder is batch-order dependent on this cell (ambient memo/TLS
state across cells in one process). Post-fix batch == post-fix
isolated == tip isolated, byte-exact. Viols unaffected (0).

## Files changed

- `port/src/lzmesh_enc.c` only (+38/-1): `lzmesh_encode_whole_stock`
  rename + keep-best wrapper (`lzmesh_mt_run_probe` forward decl,
  existing thresholds untouched). No decoder/API/test changes.
  Scratch harness/scripts/results under
  `.../e05sched/tmp-api-tmp/e05/` (`gen_bed.py`, `parse_blocks.py`,
  `batch_driver.c`, `det_driver.c`, `enc_dbg.c` trace builds,
  `results_*`, `streams_pre/`, `inputs/`).

E05SCHEDDONE family_cells=90 viols=8->0 fix=keepbest
