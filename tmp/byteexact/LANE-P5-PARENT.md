# LANE-P5-PARENT (parent landing report; lanes/lane-4 past f333e4ac)

Merge: lanes/p5-merge @ 85e85460 (0 conflicts). Landing port/ == merge
port/ (diff 0). Ship: make-pgo (opt-in) + predicate-hoist + word-load
heads + test_p5_wordload.c + bench -l filter.

VERDICT: PASS. Headline e09 enc +28.5% text / +31.6% mixed, p10-p90
bands separated, n=35/35 (criterion +15% EXCEEDED both corpora). PGO
binary: L9 enc +13.5%, dec L1/L5/L9 +34-39%, L0-dec flat (+1.9/-1.6,
no W19 regression). No owner decision needed.

DECISION (parent, autonomous): PGO stays OPT-IN (make pgo), not
default. Rationale: 2-stage build + training-workload coupling don't
belong in the default library build; gains available to whoever wants
them; bytes proven identical either way.

FIRST-HAND (fresh clean rebuild 0 warn, default env, base verify-p4):
- merged-full 12784: 0 rows NEW 0 PASS. merged-hold 3008: 0 NEW.
- merged-fresh 3008: exact same 5 rows (byte-identical). NEW 0.
- PGO-binary FULL 12784: 0 rows NEW 0 PASS (PGO preserves bytes).
- Unit: 40 suites fail-sum 0 in default, LZMESH_SCALAR=1, AND pgo-unit.
- Bench recompute from committed TSVs: 3.33->4.28 / 3.48->4.58,
  bands separated — matches filed.
- Review: hoist snapshots already-cached values (zero semantic delta);
  wordload loads inside old loop ranges (max n=8, clamp never fires;
  guard-page + edge tests); bench -l additive (default identical).
- PGO build emits 1 known warning (-Wprofile-instr-out-of-date, 1 of 5
  port_cli.c functions, training-coverage gap, falls back to non-PGO
  for it; benign, documented). Normal build: 0 warnings.
- Evidence: tmp/verify-p5/ (untracked) + committed tmp/p5-merge/
  (batteries incl pgofull, unit x3 logs, bench + bench-pgo TSVs).
