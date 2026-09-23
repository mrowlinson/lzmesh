# tests/ — root gate harness (cleanroom, from scratch)

Exercised by the root `Makefile` (`make test`). Built against
`port` sources + `include/lzmesh.h`; all binaries land under
`build/` (never beside sources).

- `test_api_contract.c` — scratch sizes, level validation
  (full-form-only), tiny-destination refusal, framing-walker zeros,
  empty-input behavior.
- `test_roundtrip.c` — encode/decode roundtrips for
  E00/E01/E05/E09 over 5 deterministic corpora (short/period/xorshift/
  textlike to 32 KiB): walker size, NULL- vs caller-scratch paths,
  determinism, truncation prefix.
- `smoke_cli.sh <port_cli> <workdir>` — `port_cli enc|dec` stdio-pipe
  roundtrip per selector + determinism.

Each C binary prints a `pass/fail` tally and exits nonzero on any
FAIL; the shell script exits nonzero on any FAIL. `make test` runs
all three and prints `ROOT-TEST-GREEN` only when everything passes.
