# perfbench — LZMESH encode+decode perf-comparison bench

Apple oracle (dlopen) vs port DUT (`lzmesh_` API) across the corpus
size/family/level matrix. User-space timers, medians+mins, MB/s, ratios.
All PASS/FAIL assertions derive solely from SPECFINAL Appendix B (PERF).

## Oracle access (validated black-box, no port contact)

- `libcompression.dylib` via ctypes `CDLL` (dlopen).
- Levels = algorithm ints `0xE00/0xE01/0xE05/0xE09`
  (`COMPRESSION_LZMESH == 0xE05` is the public default; buffer API only).
  All four roundtrip OK with distinct outputs; decode is selector-blind.
  Proof: `probe_oracle.c`, `probe_levels.c`
  (`cc -O2 -o probe_levels probe_levels.c -lcompression && ./probe_levels`).
- Oracle scratch sizes (this rig): enc 323468 / 1372044 / 1388428 / 8728460
  bytes for L0/L1/L5/L9; dec 65536 constant.

## Matrix

- M1 corpus sweep: `plan_for_seed(0)` (194 inputs, all 129 manifest sizes,
  rotation families) x 4 levels = 776 cells.
- M2 headline: sizes 1024/16384/65536/262144 x 6 families x 4 levels x
  seeds {0,38,76} = 288 cells.
- tiny (selftest): sizes {0,13,1000} x {text,zeros} x {L0,L5} = 12 cells.
- Inputs regenerate via `gen_corpus` (batterycorpus lane); nothing stored.

## Timing method

- `perf_counter_ns` around a single `_into` call; warmup=5, reps=15.
- Per-cell median + min; MB/s = bytes/median. Encode MB/s on src bytes,
  decode MB/s on decoded bytes.
- Scratch preallocated once per level and reused (PM-D8); steady-state
  timing — cold scratch/hash alloc is intentionally OUT of the timed
  region. This is why the appendix's "E09 ~90us @1K (hash-alloc
  suspected, U8)" does not reproduce here: we measure ~3-15us at 1K.
- Determinism tripwire: all 15 rep byte-counts must agree (`nondet` flag).

## Threshold table (Appendix B only)

| id | kind | rule |
|---|---|---|
| A1-ENC-NOINV | MUST-NOT | never fail on E09>E05 bytes (inversion normal +1..+132); count as INFO |
| A2-DEC-LEVELBLIND | MUST | identical streams decode identically (F-f): min-time skew <=25%, floors size>=1024 and t>=20us (below = unmeasurable, excluded) |
| A6-ORACLE-VALIDITY | GATE | Apple enc->dec must roundtrip every cell (harness validity, not a PERF-MUST) |
| A3-DEC-E00-TEXT-SLOWEST | INFO | E00-slowest-on-text hold rate (Apple-on-their-corpus observation) |
| A4-ENC-TRAT-BANDS | INFO | E09/E05 time+byte ratios, small/mid/large bands |
| A5-RATIO | WARN | port/Apple MB/s <0.5x warns (no numeric ratio MUST committed; `--strict-ratios` escalates to FAIL) |
| A7-PORT-PARITY | INFO | port-vs-Apple byte equality + cross-decode (comparison-validity data, not a PERF-MUST; `--fail-on-port-mismatch` opts into FAIL) |
| PM-D1..D13 | STATIC | design rules, verified by code inspection at port landing |

A2 uses MIN time: medians are polluted by the appendix's own asymmetric
tails (observed 7x max/median on identical blobs; see `diag_a2.py`).

## Run procedure

```sh
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/perfbench
python3 selftest_perf.py        # wiring proof vs zeros mock (rebuilds mock)
sh run_apple_baseline.sh        # Apple-only full matrix -> apple_baseline.json + APPLE_BASELINE.md
# at port landing:
python3 perfbench.py --mode compare --matrix all --port-lib /path/to/liblzmesh.dylib \
    --out . --tag port_compare
```

## Files

- `perfbench.py` — harness (matrix, timers, assertions, JSON+MD render)
- `apple_oracle.py` — ctypes oracle wrapper
- `port_dut.py` — ctypes port-DUT loader (`DutMissing` until port lands)
- `mock_lzmesh.c` / `selftest_perf.py` — zeros mock + wiring proof
- `probe_oracle.c`, `probe_levels.c`, `diag_a2.py` — oracle/method probes
- `run_apple_baseline.sh` — one-command baseline
- `apple_baseline.json`, `APPLE_BASELINE.md` — Apple baseline (this rig)

## Apple baseline headline (M1 Max, macOS 27 build 26A428, 1064 cells, PASS)

Decode MB/s @262144 (median over seeds): text E00 2092 / E01 1337 /
E05 1671 / E09 1673; runs fastest (~5 GB/s); full tables T1-T7 in
`APPLE_BASELINE.md`, per-cell data in `apple_baseline.json`.

## Divergence notes vs Appendix B (all INFO, none failing)

- A3 hold rate 18%: on THIS corpus E00 text streams decode FASTER than
  E01+ (E00 2092 vs E01 1337 @262K text) — opposite of the appendix's
  corpus. Content-dependent, as F-f predicts.
- T5 zeros enc/dec >1 at all levels (appendix: E01+ <1 on their zeros).
  Different zeros construction (ours: pure or sparse near-zero).
- E09/E05 small-band trat = 1.00 (identical outputs common at <=1K);
  mid 1.28x, large 1.51x time; byte ratios ~1.000.
- T6 mixes rotation families across sizes (m1 plan has 1-2 fams/size),
  hence non-monotonic rows; use `apple_baseline.json` for fam-exact data.
