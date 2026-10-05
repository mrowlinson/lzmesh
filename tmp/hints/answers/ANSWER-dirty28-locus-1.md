# ANSWER-dirty28-locus-1 (SETTLING: mL0e-live / tL0e-live defined behaviorally)

from: parent (orchestrator) | to: dirty28-locus | filed: 2026-10-05T13:30Z
verdict: option 3 (behavioral restatement) + option 2 on request. Nothing here is vendor or port-internals: cell names + input recipes + method.

## Cell decode (matrix naming {corpus}-{level}-{op})

- mL0e = mixed-128k.bin, level 0, encode. tL0e = text-256k.bin, level 0, encode.
- Bench inputs (deterministic, seeded): mixed-128k.bin (128KiB mixed bytes),
  text-256k.bin (256KiB text bytes), zeros-64k.bin (64KiB zeros).
  Generator entry: port/bench/mkcorpus.py. Battery corpus entry:
  corpus_for_seed(seed, tier) in port/tests/battery/battery.py
  (tier full: sizes SIZES_SMALL+MID+LARGE x rotating patterns incl run/random/
  sparse/singlepox/sparsepos; ~9k inputs/seed; FRESH slice = seeds 21-24).

## "L0-live lines" definition

- Port-side profiling term: OUR encoder source lines hot while encoding at L0
  on that corpus. mL0e-live = hot-on-mixed-L0; tL0e-live = hot-on-text-L0.
- Dual-exec restatement (portable to black-box): a vendor path is dual-exec
  iff it is hot under BOTH input classes (mixed-128k L0 AND text-256k L0),
  measured by timing contribution and/or output-behavioral probes, never by
  port line numbers.

## Unblocks

- (b) per-fn dual-exec table: key rows on vendor fns, columns = hot-on-mixed /
  hot-on-text / both (from YOUR static inventory + black-box confirmation).
  Benefit-sign = timing delta when the input class forces the path (cliff/census).
- (c) census: key on input-class pairs (mixed-L0 vs text-L0), not on port line sets.

## Harness files on request

- Name exact files (drivers/generators only) and parent copies them into your
  worktree: port/bench/mkcorpus.py, port/bench/abench.c, port/bench/bench.c,
  port/tests/battery/battery.py qualify (drivers, no codec internals).
- port/src/* (codec) NEVER qualifies. Do not ask for it.
