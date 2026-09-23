# BUILD.md — toolchain, targets, platform notes

## Toolchain

Stock compiler only. No configure step, no third-party dependencies.

- Compiler: `cc` (override with `CC=`), flags `CFLAGS` default
  `-O2 -std=c11 -Wall -Wextra -Iinclude`.
- Archiver: `ar` (override with `AR=`), used as `ar rcs`.
- Python 3: needed only to run the battery (`selftest`/`smoke`/`full`),
  not to build the library or CLI.
- Single `Makefile`, direct `cc` invocation. There is no CMake or
  second build system (DECISIONS.md D2).

Library sources live in `src/` (added by implementer lanes); the public
API is `include/lzmesh.h`. Until lanes land, `make` fails loudly with
`no lane sources yet`.

## Make targets

| Target     | Builds / runs | Needs |
|------------|---------------|-------|
| `all`      | `liblzmesh.a` + `port_cli` (default) | lane sources in `src/` |
| `port_cli` | battery CLI from `src/*.c` incl. `src/port_cli.c` | lane sources |
| `selftest` | battery framework sanity (`battery.py --selftest`) | python3 only — always runnable, no codec |
| `smoke`    | fast battery tier vs `port_cli` | built `port_cli` (+ `oracle_probe` from battery lane) |
| `full`     | full 77-seed tier, selectors `e00,e01,e05,e09` | built `port_cli`, `ORACLE_LIB`, `oracle_probe` |
| `clean`    | removes objects, lib, CLI, `results/`, `tmp-selftest-*` | — |

Variables: `CC`, `CFLAGS`, `AR` (toolchain); `BATTERY` (default
`tests/battery/battery.py`); `ORACLE` (default `./oracle_probe`);
`PORT` (default `./port_cli`); `ORACLE_LIB` (Apple build under test,
consumed by `oracle_probe` at run time — see `docs/TESTING.md`).

There is deliberately no `oracle_probe` target here: the oracle builds
only in the battery lane, and this repo must build with Apple
libraries absent (DECISIONS.md D13).

`port_cli` CLI contract (`enc|dec <selector-hex>`, stdio byte pipe,
exit 0/10, `DECODE_SIZE`, determinism, no chatter): defined in
`tests/battery/README.md`.

## macOS notes

- Stock Xcode CLT `cc` (clang) is sufficient; no extra packages.
- `make selftest` runs anywhere (loopback adapters, no codec).
- `smoke`/`full` need `oracle_probe` from the battery lane plus the
  macOS 27 Apple build under test via `ORACLE_LIB` (default
  `/usr/lib/libcompression.dylib`).

## Linux notes

- Stock `cc` (gcc or clang) + `ar` + python3. No Apple libraries exist
  here, so only `all`/`port_cli`/`selftest`/`clean` run locally; the
  oracle-backed tiers (`smoke`/`full`) require a macOS host with the
  battery lane's `oracle_probe`.

## OPEN

- `make unit` hook: lanes add it when `tests/unit/` lands
  (DECISIONS.md D12).
- Bench build wiring: pending bench-scope decision (DECISIONS.md O5).
