# fuzzharness — differential fuzzers for Stage 6 (pre-port stub)

Differential Apple-vs-port fuzzing behind the battery CLI contract
(`<cli> enc|dec <selector-hex>`, stdio bytes, exit 0/10, `DECODE_SIZE`
for dec). Black-box: both sides are opaque byte functions. No codec
logic, no format constants, stdlib-only Python. Taxonomy buckets reuse
the battery verdict buckets (`ENC_DIFF`, `DEC_DIFF`, `*_ZERO_ASYM`,
`CROSS_FAIL`, `NONDET`, `CRASH`, `TIMEOUT`, `ORACLE_BAD`).

Status: STUB-TOLERANT. Port code has not landed (`portrepo/src/` empty),
so today everything runs vs mock DUTs (`mock_dut.py`) and oracle
selfchecks. When `port_cli` lands, point `--port` at it — no edits needed.

## Files

| File | Role |
|---|---|
| `common.py` | Child-proc runner (crash/signal/timeout classify), seeded corpus gen, finding/summary writers, DUT-argv pre-splitter |
| `mutators.py` | 18 format-agnostic byte mutations (+ layered stacking) |
| `encode_fuzz.py` | (b) structured inputs → encode byte-compare + cross-decode + determinism |
| `decode_fuzz.py` | (a) valid Apple streams → mutate → decode-compare; pool save/load |
| `crash_harness.py` | (c) single-case / batch child-proc prober, SIGSEGV/timeout findings |
| `mock_dut.py` | Mock CLI for selftest (`--sabotage` modes per bucket) |
| `selftest.py` | (d) full matrix vs mocks + oracle smoke; writes `selftest.log` |
| `oracle_probe.c` | Vendored copy of scaffold oracle probe (build here, Apple lib via `dlopen`) |
| `selftest.log` | Latest selftest evidence |

## Build oracle (once)

```
cp ../stage6scaf/battery/oracle_probe.c .   # already vendored; resync = re-copy
cc -O2 -o oracle_probe oracle_probe.c
printf test | ./oracle_probe enc e05 | wc -c  # expect nonzero
```

`ORACLE_LIB` selects the Apple build (default `/usr/lib/libcompression.dylib`,
resolves via shared cache on modern macOS). Second Apple build → separate
result dirs, same as battery discipline.

## Run procedure

Selftest first (zero Apple/codec, always runnable):

```
python3 selftest.py; echo $?   # 0 = GREEN; evidence in selftest.log
```

Encode fuzz (needs oracle + port; `--selfcheck` = oracle-vs-oracle sanity):

```
python3 encode_fuzz.py --oracle ./oracle_probe --port <port_cli> \
  --out results/enc --seeds 20 --selectors e00,e01,e05,e09
```

Decode fuzz (phase 1 builds valid-stream pool via oracle enc):

```
python3 decode_fuzz.py --oracle ./oracle_probe --port <port_cli> \
  --out results/dec --seeds 10 --muts 50 --pool-save pool.jsonl
python3 decode_fuzz.py --oracle ./oracle_probe --port <port_cli> \
  --pool-load pool.jsonl --muts 200 --out results/dec2
```

Crash repro (single recorded crasher, or batch manifest):

```
python3 crash_harness.py --cmd <cli...> --op dec --selector e05 \
  --input results/dec/vectors/<case>.bin --decode-size <N> --out repro/
python3 crash_harness.py --cmd <cli...> --cases manifest.jsonl --out repro/
```

Outputs per `--out` dir mirror the battery: `findings.jsonl` (one row per
divergence), `summary.json` (buckets + `PASS`/`FAIL`), `vectors/` (failing
inputs only; decode vectors carry a `.meta` sidecar with stream provenance).

## When port code lands

1. Build `port_cli` from the lane (`make port_cli` in portrepo).
2. `python3 selftest.py` — must stay GREEN (proves harness, not port).
3. Run encode + decode fuzz vs `./oracle_probe` + `<port_cli>` (commands above).
4. Triage: any `CRASH`/`TIMEOUT` → repro via `crash_harness.py`; byte diffs →
   per-cell report (input + selector + oracle build id) to the lane.
5. Rerun whole campaign after any harness edit; one uninterrupted campaign
   per Apple build counts as evidence (no assembled-from-reruns PASS).

## Honest-unknown choices (documented, not guessed)

- Decode `dec_size` for mutants = original raw length. True expected length
  is unknowable post-mutation; both sides get the same value so comparison
  stays fair. Over-long decodes are observable via `+1024` slack.
- Mutated streams get NO cross-check vs original input (mutation legitimately
  changes bytes); only oracle-vs-port agreement is classified.
- Missing `--port` binary is a hard error (exit 2), never a silent pass.
- `ORACLE_BAD` (Apple fails its own bytes) invalidates the pool row, not
  the port — same as battery Gate 0.
