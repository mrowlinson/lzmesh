# tests/ — root CLI smoke (cleanroom, from scratch)

The C test gate moved to `port/tests/unit/` (cctests T3
consolidation): `test_api_contract.c` now lives there, and the root
roundtrip corpora/cases were ported into port's
`test_roundtrip.c` (root `test_roundtrip.c` deleted). The root
`Makefile` (`make test`) is a thin wrapper: it builds lib + CLI,
runs `make -C port unit`, then runs the smoke below.

- `smoke_cli.sh <port_cli> <workdir>` — `port_cli enc|dec` stdio-pipe
  roundtrip per selector + determinism.

Exits nonzero on any FAIL; `make test` prints `ROOT-TEST-GREEN`
only when the port unit suite and this smoke both pass.
