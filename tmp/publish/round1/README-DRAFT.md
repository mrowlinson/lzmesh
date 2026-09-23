# lzmesh-port — standalone clean-room LZMESH port (README DRAFT, round 1)

> DRAFT — lives in `tmp/publish/round1/`, not in the port repo. Do not copy
> over until the blocker register in PUBLISH-R1.md clears. Source pins:
> `tmp/portrepo` M34 state (enc 5158/186981B, dec 1751/62622B),
> SPECFINAL-v2, IOS-R2, REFRESH15-NOTES, MAILBOX #20.

## What it is

Independent C implementation of Apple's LZMESH codec
(`COMPRESSION_LZMESH`), written from the final spec prose only and proven
by byte-identity against Apple's shipping codec in both directions
(port encode == Apple encode; each side decodes the other's bytes).

Buffer API only — five functions, `lzmesh_` prefix (see API.md):

- `lzmesh_encode` — level selects parse effort only
  (`0xE00/0xE01/0xE05/0xE09`, full-form only). Deterministic.
- `lzmesh_decode` — one decoder handles all levels; takes no selector.
- `lzmesh_encode_scratch_size` / `lzmesh_decode_scratch_size`.
- `lzmesh_decoded_size` — framing walker. Size the decode destination
  with it: an undersized destination truncates with NO error signal.

No integrity story: the format carries no checksum; decoding never
validates. Applications layer their own digest above the codec.

## Clean-room provenance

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
for the two-build verdict rule). This repo never links an Apple binary:
`oracle_probe` builds only in the battery lane, and no Makefile target
builds it here.

## Build quickstart (from `Makefile`)

Stock `cc`, macOS + Linux. No dependencies. Details: BUILD.md.

```
make            # liblzmesh.a + port_cli (needs lane sources)
make unit       # fast C unit tests over the public API (nonzero exit on FAIL)
make selftest   # battery framework sanity — runnable now, no codec
make smoke      # fast battery tier (needs port_cli + oracle_probe)
make full       # full 77-seed tier, ORACLE_LIB selects Apple build
make clean      # remove build artifacts (also removes results/)
```

`port_cli` contract (`enc|dec <selector-hex>`, stdio byte pipe,
exit 0/10, `DECODE_SIZE`): see `tests/battery/README.md`.

## Platforms / deployment floors (from IOS-R2, M34 DUT)

- Code is pure C11 + libc (stdio/stdlib/string/signal only, zero Apple
  API), so nothing raises the floor above the toolchain minimum.
- device arm64: iOS 7.0 — GO (minos 7.0 honest, libc-only imports,
  libSystem-only link, 5/5 public syms, zero-warning build).
- sim x86_64: iOS 7.0 — GO (same, static verification).
- sim arm64: iOS 14.0 (ld-enforced floor; no arm64-sim runtime exists
  below 14) — GO, 558/558 executed PASS on a booted sim.
- 558/558 sim + 558/558 host, ZERO drift; `nm -u` import set
  byte-identical to R11 (10th round, zero import delta).
- Gaps (not floor-blockers): no physical-device run (none attached);
  u29/u30/u6w new shapes prove no-drift only, no absolute sim pins yet.

## Verification summary (M34 close — NOT releasable, blockers open)

Merge gates: `make all` zero warnings (`-O2 -std=c11 -Wall -Wextra`);
unit 933/0 over 34 binaries; selftest OK; smoke PASS 1232/0 (e05,
oracle live). Verdict lane: 9/21 gates hard-green, ~95%
(REFRESH15-NOTES).

- Full battery R6 (M28c DUT, stale): FAIL-ENC-only — 17,731 ENC_DIFF
  fully classified (E1 16983 + E2a 0 + E2b 640 + E2c 108, sum-exact);
  decode ZERO (holds R4→R5→R6); Adv 4→0 (s313 port-closed).
- Fuzzdec R10 (M33 DUT): FAIL-REGRESSION P0 — findings 423→884
  (+469 NEW, −8 REV closed); 47 oracle-accepted valids newly refused
  (FIRST in R2–R10: ≤26 Q1 shape-gate / ≥21 B1 reject-leg,
  mechanism-unprobed, audit-CONFIRMED); REV-8 8/8 CLOSED (first Q1-gate
  binary proof); 0 crash/nondet, DIFF 0. Re-green = u6x narrow + M35
  + FUZZDEC-R11 (47/47 re-accept + REV-8 re-close + 0 new rows).
- Compverify R17 (M32 DUT): TRAIL 96/96 oracle-identical, R12CD HOLDS
  (1210 rows 0 flips), 514/514 dual-decode ledger, 0 refutes;
  #53/#58 wrap-probe tension STANDS (no wrap-probe rerun + oracle
  cross-legs yet).
- API fuzz R4 (M25 DUT): GREEN, zero-delta (1526 lib + 400 CLI keys).
- iOS-R2: GO all floors (above).

Unit 933/0 + smoke 1232/0 are PROVEN-BLIND to the R10 shapes (fuzzdec
is the gate that caught them) — green suites alone claim nothing.

## License

LICENSE: TBD (owner decision). Gated on the decision (see PUBLISH-R1.md
blocker register): LICENSE + NOTICE files, per-file headers,
first-commit shape (DECISIONS.md D10/O1), G20. No LICENSE/NOTICE
committed and no license headers invented until the owner names it.
Options + recommendation (no decision): `LICENSE-CHOICE.md`.
