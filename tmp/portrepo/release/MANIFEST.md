# MANIFEST — decoder-complete candidate 2026-09-19

This is a release CANDIDATE snapshot, NOT a versioned release.
`docs/RELEASING.md` §1 (version, tag, host) and the license (D10/O1)
remain coordinator-OPEN with "do not invent values" — so no version
number, tag, or publication location is claimed here. The candidate
freezes the decoder-complete tree plus its proof matrix for review.

## Contents

- `lzmesh-port-20260919-candidate.tar.gz` (229,846 bytes, 116 entries):
  full source snapshot of `tmp/portrepo/` at candidacy — Makefile,
  docs, `include/lzmesh.h` (with provisional `LZMESH_VERSION_*`
  0.0.0-dev marker), `src/*.c`, `tests/battery/` + `tests/unit/`
  (35 test sources + vectors), `bench/`, `ios/`, `spec-queries/`.
  Excluded: build objects, `liblzmesh.a`, `port_cli`,
  `oracle_probe` (Apple-linked, battery-lane-only by D13),
  `results/`, `release/`, `probe-r4/`, unit binaries.
- `lzmesh-port-20260919-candidate.tar.gz.sha256`:
  `20a1a3e011088b82e83975155978040bb92eea338415801fa0e90647640db63b`
- `evidence/`: proof-matrix logs + summaries from the candidacy run
  (all commands run from the portrepo root at HEAD):
  - `portgap5-build.log` — `make clean && make all`: RC=0, 0 warnings.
  - `portgap5-unit.log` — `make unit`: RC=0, 35/35, 950 PASS + 6 XPASS
    + 13 XFAIL + 0 FAIL.
  - `portgap5-unit2.log` — `make unit` re-run after the header
    version-marker edit: RC=0, identical 950+6+13+0.
  - `portgap5-smoke.log` + `smoke-e05-host.summary.json` — `make
    smoke` (host Apple build): PASS, 1232 cells, 0 fail, buckets
    EMPTY, 200.5s.
  - `portgap5-smoke4.log` + `smoke-4sel-host.summary.json` —
    4-selector smoke (e00,e01,e05,e09, host Apple build): PASS, 4928
    cells, 0 fail, buckets EMPTY, 841.1s.
  - `gap5-gap3verify2.log` — decoder suspect-seed gate: RC=0, TOTAL
    divs=0/4608, valid identity 384/384.
  - `gap5-gap3full.log` — full decoder neighborhood vs oracle:
    mutants=116612 gaps=0 over_accepts=0.
  - `tarball-standalone-unit.log` — tarball extracted to a clean dir,
    `make all` (0 warnings) + `make unit`: RC=0, identical 950+6+13+0.

## Proven state (decoder COMPLETE, encoder OPEN)

- Decoder agrees with Apple on every mutant probed: 116,612/116,612
  (host build) plus the adopted 5-way unanimous result across 4
  distinct Apple builds (host macOS 27.0, iOS-sim 26.5 + 27.0, tvOS-sim
  27.0 — see `tmp/portgap/GAP-RUN-4.md` FINAL).
- Encoder is OPEN and owned by the encbatt lane (3,957 ENC_DIFF at last
  count): full-tier battery verdict is FAIL on encoder buckets only;
  zero decoder buckets anywhere. Decoder candidacy is unaffected.
- Platform builds (adopted GAP-RUN-4, zero portrepo writes): iOS
  device + sim-arm64 + sim-x86_64, tvOS 3 slices, watchOS arm64 +
  sim-arm64 + arm64_32, macOS-x86_64 — all rc=0, zero warnings,
  libc-only. Sim slices run + units 34/35 (single gap is TEST-ONLY
  `system()` unavailable on iOS/tvOS SDKs). Linux unbuilt (Docker
  daemon down; expected-trivial pure C11+libc).

## Verify

```
shasum -a 256 -c lzmesh-port-20260919-candidate.tar.gz.sha256
mkdir /tmp/lzcheck && tar -xzf lzmesh-port-20260919-candidate.tar.gz -C /tmp/lzcheck
cd /tmp/lzcheck && make all && make unit && make selftest
```

Expect: build 0 warnings; unit RC=0 950+6+13+0; selftest OK.
`make smoke` / `make full` additionally need the battery lane's
`oracle_probe` + a macOS host (D13: this repo never builds the oracle).

## Still OPEN (coordinator)

Version number + scheme, tag name + policy, host/repo location,
license (blocks checklist gate 1), upload artifact list, verdict
threshold (O7), bench scope (O5), API shape (O3), level repr (O4),
lane fill (O6), spec freeze hash (O2). See `docs/RELEASING.md`.
