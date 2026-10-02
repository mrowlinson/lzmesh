# tmp/r4memo — r4-memo beds + run logs (lanes/r4-memo)

flags: -DLZMESH_R4MEMO_CENSUS=1 (census), -DLZMESH_R4MEMO_DEMOTEH1=1
(demote-h1 variant, bed-only). env gates: LZMESH_R4MEMO_CENSUS=1
(enc/L0 dumps), LZMESH_R4MEMO_DCENSUS=1 (dec dump),
LZMESH_R4MEMO_TAKEDUMP=<path> (take stream).

## rigs
- run_beds.sh <census-cli> <outdir> — consolidated enc+dec beds.
- r4take.py — take-dump census + L9-vs-L5 identity (R4TAKE_FULL=1
  uncapped, R4TAKE_NOIDX=1 skips index-aligned).
- r4frame.py — framing walk (black-box header scan).
- r4dec_loop.c — in-process decode-only PMU looper (DEC_LOOP_QUIET=1).
- r4pmu_matrix.sh + agg_dec.py — xctrace CPU-Counters matrix + aggregator.
  r4pmu_matrix2.sh = lighter rerun used for the numbers (watchdogs).
- join_bn_dec.py — cycle-weighted bottleneck join. r4interpose.c —
  DYLD memcpy/memmove counting interposer.

## logs
- enc.beds.log — enc E01/E05/E00/E09 census (R4MEMO/R4M0 lines).
- dec.beds.log — dec census port bytes (6 cells) + oracle bytes (7).
- enc9.beds.log — oracle take census (mixed/text L9+L5).
- enc9mix.ident.log / enc9text.ident.log — full pos-anchored non-ident
  lists (L9-vs-L5).
- demote.roster.log — 36-cell demote-h1 byte sweep (4 diffs).
- pmu.cells.csv — PMU matrix aggregates (decres-2b).
- pmu.runs.log — PMU run audit trail.
