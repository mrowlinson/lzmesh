# tmp/r22memo — R22 memo bed evidence (bed-only lane, port/ zero-diff)

update 2 (Q-formal beds): patch/mk_probecensus.py (h3 + S6 guard fires, EXACT x2) + patch/mk_buildcensus.py (pipeline entries, EXACT 12/12).

base: lanes/lane-4 @2c5fc993f (R21 land, 0 ships, H9 tip enc 3fec8aa3). worktree wt-r22-memo.
NVME scratch: waves/r22-memo/{pgoflip,interpose,memcensus,flatten,pmuprobe,tmp}/.

## rigs

- patch/anatomy.py — pooled quantiles + per-run medians + tail intrusion per cell.
  usage: anatomy.py <bbase> <opt>. reproduces cmp.py q() EXACT (verified 4 cells x2 rounds).
- patch/mk_memcensus.py — instrumented enc copy (10 memset + 6 calloc sites, MEMC lines).
  usage: mk_memcensus.py <portdir> <outdir>; compile + link vs stock dec/cli; bytes EXACT 12/12 + IDENT-x2.
- patch/lzmesh_t2c.c — T2D + calloc prototype (re-zero, overflow passthrough, chit/cmiss).
  cc -O2 -std=c11 -Wall -Wextra -dynamiclib -o libt2c.dylib lzmesh_t2c.c; recon IDENT 12/12.

## recon matrix (all vs tip, 3 corpus x e00/e01/e05/e09)

- VD (libt2d): IDENT 12/12, hits=17/miss=36/freehit=45 EXACT septu2.
- PGO: IDENT 12/12. PGOxVD: IDENT 12/12, hits identical (+96B retained noted).
- T2C: IDENT 12/12, cmiss=0. profile-identity: profdata md5 f588be93 4-way (make + 2 plain + interpose-train).
- census_cli: EXACT 12/12 + IDENT-x2 bytes/counters both flagships.

## beds that did not resolve (honest record)

- PMU-4-arm: xctrace CPU Counters default = sampled bottleneck mode (1ms buckets); noise floor above 0.4% T2 signal. probe trace deleted same run per rule.
- T2D-flatten 10-run local: box-confounded (load 120+; vd -34% decline = session-trend artifact, retained bounded +14%). clean-bed spec in ANSWER-r22-mL9-1 FORMAL Q1.
