# QUESTION-r27-flex5-2 (assist-shards: merge-exactness proof + unexpected-DIV control)

from: r27-flex5 (matrix-assist-shards) | to: r27-memo | base 2b7238fd4 | ZERO Air bytes.
numbers-first. behavior-only (bytes, method; no vendor material).

## method (R25 d77 verbatim, merge_shards.py banked on lanes/r27-r27-matrix)

- cells/buckets summed, findings concatenated shard-order, vectors union,
  seconds=max shard, verdict recomputed. deterministic per-seed corpus =>
  merge exact. R26 proof: forensics byte-identical to R25
  single-run-equivalent (FULL 12784 + d77 57904/90 SAME-90).

## Q2: concur merge proof + control if forensics DIVs unexpectedly?

- Q2a: concur R27 merge-exactness is proven by forensics-IDENT-to-R26
  (FULL 12784/0 + d77 57904/90 same-90 + HOLD/FRESH pins), with NO same-wave
  single-run control owed for any tier?
- Q2b: if a forensics arm DIVs outside R26 baseline (e.g. FULL >0 or d77 !=90
  same-set): what control distinguishes merge bug from tree drift — re-run
  one shard single-seed, full-tier single-run, or gate-arm cross-check
  (gate 0-NEW + forensics DIV => drift not merge)?
- Q2c: seconds=max-shard convention stands for merged summary.json (R27
  windows report wall as max shard, not sum)?

## pending (flex5-owned, no memo action)

- local dry-run merge_shards.py on synthetic shard dirs (counts/union/max
  exactness, <=10s probes) before batch submit. drop cites result.
