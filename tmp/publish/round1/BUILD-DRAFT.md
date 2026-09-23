# BUILD.md (DRAFT, round 1)

> DRAFT — lives in `tmp/publish/round1/`, not in the port repo.
> Transcribed from `tmp/portrepo/Makefile` (M34 state) + DECISIONS.md
> D2/D13. Nothing here invents flags or targets.

## Requirements

- Stock `cc` on macOS or Linux. No configure step, no third-party
  dependencies. Library sources live in `src/`; public API is
  `include/lzmesh.h`.
- `ar` for `liblzmesh.a`.
- `python3` for the battery tiers (`smoke`, `full`, `selftest`).
- `oracle_probe` for `smoke`/`full` — supplied by the battery lane,
  NEVER built here (DECISIONS.md D13: port repo must build with Apple
  libs absent). Point at it with `ORACLE` (default `./oracle_probe`).

## Toolchain / flags (exact, from `Makefile`)

```
CC ?= cc
CFLAGS ?= -O2 -std=c11 -Wall -Wextra -Iinclude
AR ?= ar
```

Zero-warning gate: `make all` must exit 0 with zero warnings under
these flags (holds every round M9–M34). `CC`/`CFLAGS` are `?=` —
overridable from the environment, e.g. `make CC=clang`.

## Targets (exact, from `Makefile`)

| Target      | Command | Needs |
|---|---|---|
| `all`       | `make` / `make all` → `liblzmesh.a` + `port_cli` | lane sources in `src/`; fails loudly (`no lane sources yet`, exit 1) without |
| `port_cli`  | `make port_cli` | battery CLI: `port_cli enc\|dec <selector-hex>`, stdio byte pipe |
| `selftest`  | `make selftest` → `python3 tests/battery/battery.py --selftest` | nothing — loopback adapters, zero codec, always runnable |
| `smoke`     | `make smoke` → battery `--oracle $(ORACLE) --port $(PORT) --out results/smoke --tier smoke` | built `port_cli` (+ `oracle_probe`) |
| `full`      | `make full` → battery `--out results/full --tier full --selectors e00,e01,e05,e09` | built `port_cli` (+ `oracle_probe`); Apple build selectable via `ORACLE_LIB` env |
| `unit`      | `make unit` | each `tests/unit/test_*.c` builds to a same-dir binary linked against the port lib; each binary exits nonzero on any FAIL (XFAIL/XPASS lines never fail the gate). Run from the repo root so the e00-vector fixtures resolve under `tests/unit/vectors/` |
| `clean`     | `make clean` | removes `$(OBJ) src/port_cli.o $(LIB) port_cli $(UNIT_BIN)` + `results/` + `tmp-selftest-*`. NOTE: `results/` (incl. probe dirs) is deleted — standard behavior |

Variables: `ORACLE ?= ./oracle_probe`, `PORT ?= ./port_cli`,
`BATTERY := tests/battery/battery.py`.
Override per-invocation, e.g. `make smoke ORACLE=/path/to/oracle_probe`.

## Sanitizer / hardening targets

None exist in the `Makefile` — no ASan/UBSan/LSan target is defined.
Recorded practice (merge-lane, ad-hoc, not a repo target): macOS ASan
runs on unit + skewed-Huffman decode cells, zero reports; Linux LSan
owed; A2 quiet-rig rerun owed. A release must either add a sanitizer
target or record why the ad-hoc runs suffice (release-blocker
register, PUBLISH-R1.md).

## iOS slices (from DECISIONS.md IOS-3 + IOS-R2)

Recipe `ios/Makefile.ios` (separate makefile, zero `src/` edits):
`IOS_MIN=7.0` default, host-mirror flags, device + sim-arm64 +
sim-x86_64 slices, all outputs under `ios/build/`. `verify` target
gates minos + libc-only undefined symbols + libSystem-only link.
Rebuild: `make -f ios/Makefile.ios clean && make -f ios/Makefile.ios all`
(exit 0, zero warnings all 3 slices at R2); floors check
`make -f ios/Makefile.ios verify` (exit 0 at R2).
