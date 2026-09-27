# lzmesh-port — standalone clean-room LZMESH port

Goal: independent C implementation of Apple's LZMESH codec
(`COMPRESSION_LZMESH`), written from the final spec prose only, proven by
encode byte-identity against Apple's shipping codec: port encode ==
Apple encode on 15792 gated cells, and the port self-roundtrips its own
bytes in unit tests. (Identical bytes decode identically under any
correct decoder, so encode byte-identity is the operative proof; no
cross-decoder battery has been run.)

Status: decoder-complete candidate (2026-09-19, NOT a versioned
release — see `../tmp/portrepo/release/MANIFEST.md`, scratch until re-cut). Decoder multi-build
proof planned (2026-09-19 candidacy figures — 4 Apple builds, 116,612
mutants, battery PASS — not evidenced in this tree; re-run planned);
encoder OPEN (encbatt lane owns it). No version, tag, host, or license claimed
(coordinator-OPEN).

## Provenance

Clean-room side. Implementers read the final spec Part A only (exact
version pinned per session in `docs/CLEANROOM-LOG.md`), plus the battery
CLI contract section and their own lane's divergence reports. Never the
Apple binary, never third-party sources, never other lanes, never
spec-side transcripts. Every session logs its inputs in
`docs/CLEANROOM-LOG.md`; per-file provenance lives in
`docs/DERIVATION.md`. Blocked on a spec clause → file under
`spec-queries/`, never guess from forbidden sources.

Oracle: macOS 27 Apple build only. The battery compares this port
against the macOS 27 system `libcompression` (plus a second Apple build
for the two-build verdict rule — see `docs/TESTING.md`). This repo never
links an Apple binary: the oracle adapter source ships pinned
(`tests/battery/oracle_probe.c`, see `tests/battery/VENDORED.md`), and
no Makefile target builds it here.

No integrity story: the format carries no checksum; decoding never
validates. Applications layer their own digest above the codec.

## Layout

```
include/lzmesh.h     public API (stub: declarations only)
src/                 port sources + port_cli.c (lanes write these)
tests/battery/       vendored divergence-battery framework (pinned copy)
tests/unit/          fast unit tests (lanes write these)
bench/               benchmarks (scope OPEN)
docs/                BUILD / TESTING / API / PERF + clean-room log + derivation
spec-queries/        one-way channel to spec side
DECISIONS.md         every skeleton choice + its source directive
```

## Build

Stock `cc`, macOS-tested (Linux build unrun, expected-trivial).
No dependencies.

```
make            # liblzmesh.a + port_cli (needs lane sources)
make selftest   # battery framework sanity — runnable now, no codec
make smoke      # fast battery tier (needs port_cli + oracle_probe)
make full       # full 77-seed tier, ORACLE_LIB selects Apple build
```

Details, variables, and platform notes: `docs/BUILD.md`.

`port_cli` contract (`enc|dec <selector-hex>`, stdio byte pipe,
exit 0/10, DECODE_SIZE): see `tests/battery/README.md`.
`oracle_probe` builds from the pinned in-tree
`tests/battery/oracle_probe.c`; this repo never links an Apple binary.

## Test

Gates, in order: `make selftest` (framework) → unit tests (fast,
content checks) → `make smoke` → `make full` against two Apple builds.
Ship blocked by any divergence cell, crash, timeout, skipped cell, or
single-build-only evidence. Verdict procedure: verdict record not
shipped in this tree; per-tier verdicts are the `summary.json` files in
each `--out` dir. Full procedure: `docs/TESTING.md`.

## API overview

Buffer API only; no streaming path. Five functions (see `docs/API.md`
and `include/lzmesh.h`):

- `lzmesh_encode` — buffer in, buffer out, level selects parse effort
  only (0/1/5/9). Deterministic: same input + level → identical bytes.
- `lzmesh_decode` — one decoder handles all levels; takes no selector.
- `lzmesh_encode_scratch_size` / `lzmesh_decode_scratch_size`.
- `lzmesh_decoded_size` — framing walker; size the decode destination
  with it, because an undersized destination truncates with no error
  signal.

## Perf

Method and empty results tables: `docs/PERF.md`. No numbers until a
lane lands code and the bench scope (OPEN, DECISIONS.md O5) is settled.

## Deployment floor

- Platforms: macOS-tested (Linux build unrun, expected-trivial),
  stock toolchain (C11, no dependencies).
- Minimum SDK / deployment target: TBD — coordinator names it. No
  Apple version-specific behavior is claimed or depended upon beyond
  byte-identity against the 27 oracle (see Provenance above).

## License

OPEN — coordinator names the license (see DECISIONS.md D10). No
LICENSE/NOTICE committed until then; no license headers invented.
Options + recommendation (no decision): `LICENSE-CHOICE.md`.

## Publish readiness (Stage-6 derivation, 2026-09-17)

Status vs the skeleton line above: implementer lanes have merged into
`src/` (see DECISIONS.md MERGE-M1..M4). Current shape: decoder handles
framing + RAW + fail-closed COMP stubs; encoder emits RAW only; helpers
for COMP/budgets/finder/lazy/Huffman/pads are merged but unwired.
`make all` zero warnings; `make unit` exit 0; `make selftest` OK; smoke
(77 seeds) shows only expected raw-only buckets, zero crashes.

NOT publishable yet. Publish blocked on:
- Decoder COMP path: LANDED, proof re-run planned (2026-09-19
  candidacy figures — fixes #1 input-cap + #2 lit-run bound;
  116,612 mutants gaps=0; battery PASS; 4 Apple builds unanimous —
  not evidenced in this tree). Remaining: encoder COMP path (block
  loop + budgets + scheduler + residency of R-100 fo model).
- R-002 F5 finder-skip model for any byte-identity encoder claim.
- Full battery PASS on two Apple builds + port fuzz clean + perf MUSTs
  measured (see `PROMOTE-CHECKLIST.md` — gate list, all RED today).
- License decision (O1) + NOTICE + per-file headers.
- API-shape ruling O3/O4 (MERGE-M1 dual full+bare accept vs
  full-form-only; port_cli + tests + header move together).

Build/test instructions: `BUILD.md` (this directory).
