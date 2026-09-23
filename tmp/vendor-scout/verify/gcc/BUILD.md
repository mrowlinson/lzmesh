# BUILD.md — lzmesh-port build + test

Stock toolchain only. macOS + Linux. C11, no dependencies, no Apple
libraries linked (oracle builds only in the battery lane; no Makefile
target builds it here).

## Build

```
make            # liblzmesh.a + port_cli (needs lane sources in src/)
```

Flags: `-O2 -std=c11 -Wall -Wextra`, zero warnings required.
Single Makefile + direct `cc` (no CMake; see DECISIONS.md D2).

## Test gates (in order)

```
make selftest   # battery framework sanity — no codec needed
make unit       # fast unit tests (roundtrip, e00-vectors, comp XFAILs)
make smoke      # fast battery tier (needs port_cli + oracle_probe)
make full       # full 77-seed tier, ORACLE_LIB selects Apple build
```

- `make unit` green baseline: roundtrip 112/0/8, e00-vectors 4/0/6/0;
  8 comp-emit + 6 comp-vector XFAILs are spec-gap state, not breakage.
- `make smoke` green baseline (RAW-only port): only ENC_DIFF +
  DEC_ZERO_ASYM buckets on oracle-COMP cells; any CRASH / TIMEOUT /
  NONDET / DEC_DIFF / CROSS_FAIL / ROUNDTRIP_FAIL = breakage, stop.
- `make full` gates publish per PROMOTE-CHECKLIST.md (two Apple builds).

## port_cli contract

`port_cli enc|dec <selector-hex>`: stdio byte pipe, exit 0/10,
DECODE_SIZE support, deterministic, no chatter. Full contract:
`tests/battery/README.md`. Selectors: bare 0/1/5/9 accepted everywhere
(see DECISIONS.md MERGE-M1; full-form 0xE00/0xE01/0xE05/0xE09 also
accepted at encode entry pending O3/O4 ruling).

## Layout notes

- `include/lzmesh.h`: public API (encode/decode + scratch sizes +
  framing walker). Declarations + one-line docs only.
- `src/`: port sources + `port_cli.c`.
- `tests/battery/`: vendored framework copy (pinned; see VENDORED.md).
  Resync wholesale + re-pin only.
- `tests/unit/`, `bench/`: lanes own these (bench scope OPEN, O5).
- `spec-queries/`: one-way channel to spec side; blocked on a clause →
  file here, never guess.

## Clean-room rules for contributors

Read the pinned spec Part A only (version in docs/CLEANROOM-LOG.md) +
battery CLI contract + own lane's divergence reports. Never the Apple
binary, third-party sources, other lanes, or spec-side transcripts. Log
every session's inputs in docs/CLEANROOM-LOG.md.
