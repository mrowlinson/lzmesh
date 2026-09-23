# MERGELOG — stage-6 integration (merge → build → smoke)

Integrator: cleanroom-re (black-box: copy + build + run only, lane sources never read).
Scope: `tmp/portrepo` merge of `tmp/impldec/lzmesh_dec.c` + `tmp/implenc/lzmesh_enc.c`.

## Cycle 1 — 2026-09-17T08:26Z (green, 1 cycle, no retries)

### Lane inputs copied
- `tmp/impldec/lzmesh_dec.c`: 25822 bytes, mtime Sep 17 04:22
  sha256 `1bd3457d15480dcd1e3a92ae4c947c96945d7aa78db6d4a4853e64d12f533806`
- `tmp/implenc/lzmesh_enc.c`: 37642 bytes, mtime Sep 17 04:22
  sha256 `0be030a5784af31689a4c8b1da115621ed4ee5e4bc3fbd8e16d4e4c6ed7c92d4`
- Post-copy shas in `tmp/portrepo/src/` match lane shas exactly (verified).
- Superseded prior `src/` copies dated Sep 17 04:00 (dec 25432 B, enc 36641 B).

### Build (`make clean` + `make`, Apple clang 21.0.0 arm64, `-O2 -std=c11 -Wall -Wextra`)
clean log verbatim:
```
rm -f src/lzmesh_dec.o src/lzmesh_enc.o src/port_cli.o src/port_cli.o liblzmesh.a port_cli
rm -rf results tmp-selftest-*
```
clean exit: 0.

make log verbatim:
```
cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/lzmesh_dec.o src/lzmesh_dec.c
cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/lzmesh_enc.o src/lzmesh_enc.c
cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/port_cli.o src/port_cli.c
ar rcs liblzmesh.a src/lzmesh_dec.o src/lzmesh_enc.o
cc -O2 -std=c11 -Wall -Wextra -Iinclude -o port_cli src/lzmesh_dec.o src/lzmesh_enc.o src/port_cli.o
```
make exit: 0. Warnings: none. Errors: none.

### Smoke
1. `make selftest` (framework sanity, no codec): exit 0 —
   selftest 1 PASS cells=1232; selftest 2 FAIL-as-expected
   buckets={'ENC_DIFF': 8, 'CROSS_FAIL': 16, 'ROUNDTRIP_FAIL': 8}; selftest OK.
2. Battery smoke tier, port-only (oracle=port=`port_cli` absolute path; no
   `oracle_probe` binary present, none built — port_cli only per brief):
   exit 0, verdict PASS —
   `cells=1232 fail_cells=0 buckets={} seconds=278.4 tier=smoke
   seeds=[0,76,77] selectors=[0xe05]`, findings.jsonl empty (0 lines).
   NOTE: default smoke tier covers selector e05 only (harness default, not overridden).
   NOTE: first attempt with relative `./port_cli` argv failed inside harness with
   `FileNotFoundError: './port_cli'`; absolute-path argv fixed it (harness cwd
   behavior, not a codec defect). No lane action.
3. Direct `port_cli` probes (all selectors × zeros/textlike 1024 B + e05
   determinism re-run): 8/8 enc exit 0, 8/8 dec exit 0, 8/8 roundtrip OK,
   stderr empty, back-to-back enc shas identical. See `cycle1-probes.log`.

### Observations for lanes (not build failures, no retry triggered)
- OBS-1 (owns: implenc): enc output byte-identical across e00/e01/e05/e09 for
  same input (zeros→`e09248a1…`, text→`8a49fd39…` for all 4 selectors);
  1024 zeros → 1030 bytes (no compression, +6 overhead). Selector appears
  ignored and/or all levels currently store. Roundtrip + determinism hold, so
  smoke stays green, but oracle-vs-port battery will diverge if Apple levels
  differ. Lane decision needed: intended (stub) or bug.
- OBS-2: battery smoke default selectors = e05 only; full-tier
  `--selectors e00,e01,e05,e09` run (needs oracle) still required for verdict.

### Verdict cycle 1: BUILD GREEN
- Build: green, 0 warnings, 0 errors.
- Smoke: battery port-only PASS 1232/1232 + direct probes 8/8 roundtrip OK.
- Failures: none. Retry loop: not entered (cycle 1 of max 5 used).
- Unresolved: OBS-1 (implenc), OBS-2 (oracle run out of scope for port-only brief).

### Artifacts (this dir)
- `cycle1-clean.log`, `cycle1-make.log`, `cycle1-selftest.log`,
  `cycle1-smoke.log` (= summary JSON), `cycle1-probes.log`.
- Battery out dir: `tmp/portrepo/results/smoke-portonly/`
  (`summary.json`, empty `findings.jsonl`, empty `vectors/`).
