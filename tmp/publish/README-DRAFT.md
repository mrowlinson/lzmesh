# lzmesh-port — standalone clean-room LZMESH port (README DRAFT)

DRAFT for coordinator review. Replaces the skeleton README at publish
(current portrepo README status line "Zero codec code" is stale since
MERGE-M1..M4). Sources: DECISIONS.md + BUILD.md + Makefile +
DERIVATION.md + PROMOTE-CHECKLIST.md + VERDICT-DRAFT.md + IOS-BUILD.md +
IOS-RESMOKE2.md + SPECFINAL-v2.md. No .c contact.

---

Goal: independent C implementation of Apple's LZMESH codec
(`COMPRESSION_LZMESH`), written from the final implementer spec prose
only, proven by byte-identity against Apple's shipping codec in both
directions (port encode == Apple encode; each side decodes the other's
bytes).

Status: IN DEVELOPMENT — NOT publishable yet. Verdict: NO-GO for publish
/ NO-GO for general byte-identity claim (~70%: decoder ~92%, encoder
~50%, verification ~50%, publish ~30%; 9/21 PROMOTE-CHECKLIST gates
GREEN at refresh2). See "Status" below and PROMOTE-CHECKLIST.md.

## Scope

- 27-only: all byte-identity claims hold on macOS 27 host (26A428) and,
  where tagged, sim27-24A434. Pal/26.5 legs are discarded per scope and
  never cited as evidence (SPECFINAL-v2 S7.4). Single-host27 clauses are
  provisional until second-build breadth replay (R-130).
- Buffer API only; no streaming path exists (S1.1). Five functions (see
  `include/lzmesh.h` and `docs/API.md`):
  - `lzmesh_encode` — buffer in, buffer out, full-form level
    {0xE00,0xE01,0xE05,0xE09}; level selects parse effort only.
    Deterministic: same input + level → identical bytes.
  - `lzmesh_decode` — one selector-blind decoder handles all levels.
  - `lzmesh_encode_scratch_size` / `lzmesh_decode_scratch_size`.
  - `lzmesh_decoded_size` — framing walker; size the decode destination
    with it, because an undersized destination truncates with no error
    signal.
- Full-form-only API boundary: {0xE00,0xE01,0xE05,0xE09} accepted; bare
  0/1/5/9, wide ids, and negatives reject (encode 0 + scratch 0 /
  port_cli exit 10). Interior dispatches on the bare value below the
  strip point (S1.3; DECISIONS M14).
- No integrity story: the format carries no checksum; decoding never
  validates (S4.6: data-bit flips decode silently, pads ignored).
  Applications layer their own digest above the codec.

## Clean-room method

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
links an Apple binary: `oracle_probe` builds only in the battery lane,
and no Makefile target builds it here. Neutral identifiers throughout:
no upstream `mesh_*`/`MESH_*`, no Apple-private `Msh*`/`msh_*`.

## Layout

```
include/lzmesh.h     public API (5 functions, full-form-only)
src/                 port sources + port_cli.c
tests/battery/       vendored divergence-battery framework (pinned copy)
tests/unit/          fast unit tests (318 PASS / 0 FAIL at M17)
bench/               benchmarks (scope OPEN until O5 settles)
docs/                BUILD / TESTING / API / PERF + clean-room log + derivation
ios/                 iOS target recipe (Makefile.ios + NOTES.md + build/)
spec-queries/        one-way channel to spec side
DECISIONS.md         every skeleton choice + merge record (M1..M17)
PROMOTE-CHECKLIST.md publish gates G1..G21 (all GREEN or waived to ship)
```

## Build

Stock `cc`, macOS + Linux. No dependencies. Pure C11 + libc.

```
make            # liblzmesh.a + port_cli
make selftest   # battery framework sanity — no codec needed
make unit       # fast unit tests (nonzero exit on FAIL)
make smoke      # fast battery tier (needs port_cli + oracle_probe)
make full       # full 77-seed tier, ORACLE_LIB selects Apple build
```

Details, variables, and platform notes: `docs/BUILD.md`.

`port_cli` contract (`enc|dec <selector-hex>`, stdio byte pipe,
exit 0/10, DECODE_SIZE): see `tests/battery/README.md`.
`oracle_probe` builds only in the battery lane; this repo never links
an Apple binary.

## Test

Gates, in order: `make selftest` (framework) → `make unit` (fast,
content checks) → `make smoke` → `make full` against two Apple builds.
Ship blocked by any divergence cell, crash, timeout, skipped cell, or
single-build-only evidence. Verdict procedure: PROMOTE-CHECKLIST.md G5;
killer vectors per P-H3 (G6). Full procedure: `docs/TESTING.md`.

## Perf

Method and results: `docs/PERF.md`. Port PERF MUSTs PM-D1..D13
(table-index ≤1ns/sym, batched refill, dual-path copy, raw=memcpy,
REPEAT=fill, token loop ≤6ns, 64-bit LSB window, no level input to
decoder). Bench scope OPEN (O5); MUST numbers owed on the final tree.

## Deployment floor

- Platforms: macOS + Linux, stock toolchain (C11, no dependencies).
- iOS: device arm64 7.0, sim x86_64 7.0 (sim arm64 stamps ld-enforced
  14.0 — no arm64-sim runtime exists below 14). Code is pure C11 + libc
  (16–17 libc syms + stack/dyld, libSystem-only link, zero Apple
  frameworks), so nothing raises the floor above the toolchain minimum;
  arm64 iOS begins at 7.0. Recipe: `ios/Makefile.ios` (`IOS_MIN=7.0`
  default); `verify` target gates minos + symbols; sim smoke recipe in
  `ios/NOTES.md`. Physical-device run owed (install steps in docs).

## Status

Current shape (MERGE-M17): decoder handles framing + RAW + COMP
(fetch/index/Huffman/suffix/dist + counts gates + first-byte pre-emit +
MTF dedup + scratch ceiling + EXP/REV guards); encoder emits run COMP
(all levels) + periodic SHAPE-P COMP (L1/L5/L9) + RAW fallback; seq/text
general COMP still open. `make all` zero warnings; `make unit` 318/0;
`make selftest` OK; `make smoke` PASS (1232 cells, 0 fail).

NOT publishable yet. Publish blocked on (see PROMOTE-CHECKLIST.md):

- Full battery PASS on two Apple builds (G5) + killer vectors (G6).
- Encoder general COMP remainder + R-002/R-100 models (G8/G11/G12).
- Port fuzz clean on the final build + re-audit (G16/G19).
- Perf MUST numbers + harness asserts (G17/G18).
- License decision (O1) + NOTICE + per-file headers (G20).
- Publish docs final review (G21).

## License

OPEN — coordinator names the license (see DECISIONS.md D10). No
LICENSE/NOTICE committed until then; no license headers invented.
Options + recommendation (no decision): `LICENSE-CHOICE.md`.
