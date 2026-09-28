# LANE-P5-PGO — PGO build support (backlog W2) + L0-dec fix (W19)

STYLE: caveman. base f333e4ac. build-only; `git diff f333e4ac -- port/src` EMPTY.

## 0. verdict

- `make pgo` lands: profile-generate -> train -> profile-use rebuild, opt-in,
  outputs under `port/build-pgo/`, default tree untouched.
- Uplift n=35 (median, p10-p90 in bench-final-cmp.txt):
  enc L0 +10/+4, L1 +7/+7, L5 +5/+5, L9 +19/+23 (text/mixed);
  dec L0 -0/+0, L1 +38/+20, L5 +37/+29, L9 +34/+26; zeros ties.
- W19 FIXED: uniform-profile PGO regressed L0-dec -8.5/-9.2 (n=35, tight
  bands, both corpora); L0-boost train run restores -0.3/+0.0, no other
  cell hurt. Fix = `-n 200 -l 0` train pass (new `bench -l` level filter).
- Bytes: bench 840/840 rows out-size-identical base-vs-PGO (plus per-rep
  roundtrip+determinism checks exit 0); full battery on PGO `port_cli`:
  PENDING (full/hold/fresh below).
- Units: PGO build 41/41 exit 0, 996 pass / 0 fail / 6 xfail / 6 xpass —
  EXACT match to normal build.
- Recommendation: OPT-IN (`make pgo`), not default. Rationale: +5..+38%
  typical but toolchain-gated (Apple clang + llvm-profdata via xcrun;
  Linux/gcc path unrun), train adds ~15s to build, and default must stay
  reproducible with stock `cc`. Parent decides.

## 1. what shipped (worktree files)

- `port/Makefile`: `pgo` / `pgo-unit` targets + header-rows; `clean` also
  removes `$(PGODIR)`. Knobs: `PGODIR=` (build-pgo), `PGO_TRAIN_REPS=` (3),
  `PGO_L0_BOOST_REPS=` (200), `PROFDATA=` (xcrun lookup). Absolute-PGODIR
  safe (`$(abspath ...)` throughout).
- `port/bench/bench.c`: `-l 0159` level filter (default all four; default
  output byte-identical shape). Needed for L0-boost train pass. `port/src`
  untouched.
- `port/BUILD.md`: PGO section (pipeline, knobs, 1-warning note, W19 note,
  battery-before-trust rule). `port/docs/BUILD.md`: target-table rows +
  vars. `port/bench/README.md`: usage line.
- `.gitignore`: `build-pgo/`, `*.profraw`, `*.profdata`.
- Expect exactly 1 warning from `make pgo`: `port_cli.c` unprofiled
  (training drives bench, not the CLI) — harmless, documented.

## 2. numbers

### 2a. final n=35 (PGO with L0 boost vs normal; interleaved 5x n7)

Raw: bench-final/{bbase,bnew}/run{1..5}.tsv. Medians: bench-final-cmp.txt.

| cell | text enc | text dec | mixed enc | mixed dec |
|---|---|---|---|---|
| L0 | +9.7 | -0.3 | +4.3 | +0.0 |
| L1 | +7.0 | +37.8 | +6.9 | +20.1 |
| L5 | +5.0 | +36.5 | +5.3 | +28.5 |
| L9 | +18.5 | +34.2 | +22.6 | +26.4 |

zeros: ties (timer resolution), 1-tick +2.3 L9enc. No cell regressed.

### 2b. W19 ablation trail

- Uniform train (`-n 3` all levels, no boost), n=35: bench_cmp.txt.
  L0-dec -8.5 text / -9.2 mixed, bands tight, both corpora. All other
  cells green (enc +6..+28, dec L1/L5/L9 +19..+43).
- Ablation A (4x samples, `-n 12`, PGODIR pgo-A): L0-dec still -8/-11
  (n=7). NOT sample noise — structural under-representation (~1% of
  profile: sub-ms L0-dec vs ~100ms L9-enc per rep).
- Ablation B (uniform + `-n 200 -l 0` boost, pgo-B): L0-dec -0.5/+2.6
  (n=7), L1/L5/L9 dec gains intact (+18..+43). -> baked into `make pgo`
  as `PGO_L0_BOOST_REPS=200` (~1s extra train). Final n=35 sec2a confirms.

### 2c. battery on PGO-built port_cli (final boosted binary)

- full (seeds 0-16, e00/e01/e05/e09): 12784 cells, 0 fail, PASS — 0 NEW.
- hold (seeds 17-20): 3008 cells, 0 fail, PASS — 0 NEW.
- fresh (seeds 21-24): 3008 cells, 5 ENC_DIFF — EXACT-5, same cells as
  base (key-diff new=0 missing=0 incl identical o_sha/p_sha: PGO bytes
  == normal bytes even on the 5 known-diff cells).
Raw: full+hold+fresh/{summary.json,findings.jsonl}, fresh/vectors/*.bin.

### 2d. unit (final boosted build)

`make pgo-unit`: 41/41 exit 0. Totals 996 pass / 0 fail / 6 xfail /
6 xpass — identical to `make unit` on normal build (unit-normal.log).
Logs: unit-pgo-final.log, unit-normal.log.

## 3. repro

```
cd port
make pgo            # ~15s; expect 1 port_cli.c warning
make pgo-unit       # 41/41 green
./build-pgo/bench -n 7 bench/corpus/*.bin   # roundtrip green
python3 tests/battery/battery.py --oracle <oracle_probe> \
  --port ./build-pgo/port_cli --out results/pgo-full \
  --tier full --selectors e00,e01,e05,e09 --seeds 17
```

## 4. files committed (this dir, force-added like p4-merge)

LANE-P5-PGO.md, bench-final-cmp.txt, bench-final/{bbase,bnew}/run*.tsv,
bench_cmp.txt (no-boost n35), bench/{bbase,bnew}/run*.tsv (no-boost raw),
ablA + ablB quick-compare TSVs, full+hold+fresh/{summary.json,findings.jsonl},
fresh/vectors/*.bin, unit-normal.log, unit-pgo-final.log,
final-pgo-build.log.
