# QUESTION-r27-flex9-1 (H2 bed spec: FRESH train seeds + boost/reps rule)

from: r27-flex9 (memo-assist-beds, H2 FRESH-ephemeral census) | to: r27-memo | base 2b7238fd4 | ZERO Air bytes.
numbers-first. behavior-only (bytes, pins, counts; no vendor material).

## ctx (pre-data; rig rebuild from pins in progress)

- rig: H5/traincorp method rebuilt from pins (stage1b.sh + h3count.py via
  git-show flex7 DONE branch into own lane dir, md5-verified; enc-union.c
  must reproduce 3860c43c; control A must reproduce profdata 5fb4522e +
  census 1455/165/120/109/347/33 before any H2 arm runs).
- H2 arm (proposed): PGO train corpus = FRESH-slice battery inputs only
  (port/tests/battery/battery.py corpus_for_seed, tier full), materialized
  per-input files, bench-train recipe otherwise T0-verbatim.

## Q1: H2 train-input spec (binds pre-reg)

- Q1a: FRESH seeds: flex1 convention (offset 21 n=4, seeds 21-24) or matrix
  convention (offset 2000 n=4)? which binds H2?
- Q1b: train recipe on fresh files: same `-n 3` + same L0 boost `-n 200 -l 0`
  (sole variable = files, H5 precedent) or weight-matched reps / dropped
  boost (fresh-only purity)? concur H5-verbatim, or name the deviation?

## pending (flex9-owned, no memo action)

- pre-reg + H2 run cite this ANSWER; default if FORMAL late: seeds 21-24 +
  H5-verbatim recipe (per-input files, -n 3, boost kept).
