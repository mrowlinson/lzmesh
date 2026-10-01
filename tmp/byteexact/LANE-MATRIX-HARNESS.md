# LANE-MATRIX-HARNESS (Round 1 phase A: honest-chart tooling)

- Base: lanes/lane-4 @e4d30839 (P29 shipped). Tip verified, no drift.
  (Main checkout has uncommitted port/src dirt — NOT in this lane; this
  branch is clean @e4d30839 + harness files only.)
- Local-only lane. NO Air contact (P30 owns the slot). No timing claims
  from the local box (load1 52-60 during validation) — design validation only.
- No port/ functional edits. port/src, port/include, port/tests untouched.
  Build-only + flagged: port/Makefile (+28 matrix targets), .gitignore
  (+2 binary lines), port/bench/README.md (+docs).

## Numbers

- Build: `make matrix-bins` rc=0, warnings=0 (abench.c, encdump.c, bench.c).
- Smoke n=70 (RUNS=10 REPS=7, forced schema run, all 240 cell-sides OVERRIDE-logged):
  - cells 24/24 both sides, rows 168/168 per side per run (12x2x7), 10/10 runs rc=0.
  - bytes/run: IDENT=9 DIV=3 X-OK=12 XB=0, all 10 runs identical.
  - pin taskpolicy-t0l0 uniform (no VOID), side order flips by run parity.
  - cmp.py: 24/24 cells, n=70/70, verdicts computed (23 SEPARATED 1 OVERLAP —
    FORCED-RUN NUMBERS, quoted here only as schema proof, never as measurements).
- Byte table (encdump in-process) == P29 Air table exactly: all 12 sizes match,
  same 9 IDENT / 3 DIV (mixed L1 DIV@1151, L5 32799/32796, L9 32708/32707),
  X-OK 12/12. Independent corroboration of the byte path.

## Files (branch lanes/matrix-harness)

- port/bench/abench.c — Apple IN-PROCESS mirror of bench.c (dlopen
  libcompression, ORACLE_LIB; same CLI/TSV/exit codes; CLOCK_MONOTONIC
  around the codec call). Reuses P20 coldwarm.c in-process probe shape.
- port/bench/encdump.c — in-process port-vs-Apple byte compare + both-way
  cross-decode. `file level in port apple match xcode pfnv afnv`; DIV is
  data (exit 0), ENC-FAIL/X-FAIL exit 1.
- port/bench/matrix_gated.sh — interleaved driver. Per (file,level) cell:
  port+Apple back-to-back via run_gated.sh BENCH_RUNS=1 (per-cell load gate,
  EGATED=3 aborts with partial kept); odd runs port-first, even apple-first.
  Stitches port/runN.tsv + apple/runN.tsv (`# matrix v2`: box/load/pin/
  build-sha/side + cmp.py-compatible `# bin`/`# loadavg`), bytes/runN.tsv,
  raw/ audit trail, MATRIX.log, GATE.log. Corpus size pins enforced
  (262144/131072/65536); row-count + pin-void self-checks per run.
- port/bench/air/air_matrix.sh — GATE-READY Air job, phase B runs untouched:
  serial-slot guard, box facts, tree pins (enc 2771cff6/dec 84c00b6b),
  corpus pins, matrix-bins build (warnings fatal), oracle_probe build,
  oracle-gate 24/24 pinned (HALT on drift), quiet-wait + 60s cool-down,
  MATRIX_RUNS=10 REPS=7 COOLDOWN=60, cmp.py + bytes/void summaries.
- port/bench/air/oraclegate.py + oracle-air.pinned — 24-vector gate, copied
  from tmp/p29push (Oct 1, macOS 27). Vendored black-box oracle bytes, same
  class as port/tests/unit/vectors precedent. Ships with push (tmp/ excluded).
- Evidence (force-added, small): tmp/matrix-smoke/build-matrix.log,
  tmp/matrix-smoke/cmp-n70.txt, tmp/matrix-smoke/bytes-run1.tsv,
  tmp/matrix-smoke/n70/MATRIX.log. Full n70 TSVs stay in the worktree only.

## Hazards (documented, not claimed)

- Zeros/dec floor: zeros-64k enc -> 27 B, dec ~2us; L0-dec sub-ms. Timer
  granularity + call overhead dominate; bands quantize (observed flat
  31250.00). Record, never quote. Verdicts that matter: text/mixed enc L5/L9.
- Known DIVs: mixed L1/L5/L9 port-vs-Apple differ (P29-known, X-OK 12/12).
  Throughput cells still comparable (same input, both sides self-consistent);
  byte-identity claims must exclude those 3 cells.
- Local box: load1 52-60, every run BENCH_FORCE=1. All local ns values are
  schema smoke. First real numbers come from phase B on Air.

## Phase B handoff (after P30 releases the slot)

From this branch worktree root:
  export PATH="$HOME/.easy-ssh:$PATH"
  easy-ssh push
  easy-ssh submit "sh port/bench/air/air_matrix.sh"
  easy-ssh monitor   # Ctrl+C detaches; then: easy-ssh pull matrix-ev
Gate script path (in tree): port/bench/air/air_matrix.sh.
Commit: 5411657c (harness); this doc + evidence in the child commit on
lanes/matrix-harness.
