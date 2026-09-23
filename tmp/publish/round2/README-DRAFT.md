# lzmesh-port — standalone clean-room LZMESH port (README DRAFT, round 2)

> DRAFT — lives in `tmp/publish/round2/`, not in the port repo. Do not copy
> over until the blocker register in PUBLISH-R2.md clears. Source pins:
> `tmp/portrepo` M36 state (enc 5735/206343B, dec 1879/68842B),
> SPECFINAL-v2 + AMENDLOG through SPECAPPEND-R12, IOS-R3,
> REFRESH19-NOTES (verdict R19), MAILBOX #39.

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

## Platforms / deployment floors (from IOS-R3, M35 DUT — M36-stale)

- Code is pure C11 + libc (stdio/stdlib/string/signal only, zero Apple
  API), so nothing raises the floor above the toolchain minimum.
- device arm64: iOS 7.0 — GO (minos 7.0 honest, libc-only imports,
  libSystem-only link, 5/5 public syms, zero-warning build).
- sim x86_64: iOS 7.0 — GO (same, static verification).
- sim arm64: iOS 14.0 (ld-enforced floor; no arm64-sim runtime exists
  below 14) — GO, 558/558 executed PASS on a booted sim.
- 558/558 sim + 558/558 host, ZERO drift (byte-identical PASS lines);
  `nm -u` import set byte-identical to R2 (11th round, zero import delta).
- Gaps (not floor-blockers): no physical-device run (none attached);
  u32/c19 new shapes prove no-drift only, no absolute sim pins yet
  (u32-golden + over-long-5B pins owed); DUT is M35, re-green on the
  final tree owed. Qualifier-carry mandatory: no-drift + floors ONLY.

## Verification summary (M36 close — NOT releasable, blockers open)

Merge gates: `make all` zero warnings (`-O2 -std=c11 -Wall -Wextra`);
unit 933/0 over 34 binaries; selftest OK; smoke PASS 1232/0 (e05,
oracle live). Verdict lane: 9/21 gates hard-green, NO flips, ~96% UP-1
(REFRESH19-NOTES: dec97/enc94/ver95/pub55).

- P0 CLOSED in-tree (M36): dec-u6x merged; T5 load-bearing redrive vs
  PORT-built decoder — R10-47 valids 47/47 ACCEPT ret==raw EXACT +
  REV-8 8/8 refused (six-51B ARM cover) + o79-shape 6/6 identical +
  MUT-SPOT 43/43 accept, zero wrong-direction. First
  decoder-differential tree-proof. NOT verified — FUZZDEC-R11 on M36
  (47/47 + 8/8 + 422-triage + 0 new + lineage) is the campaign proof;
  pre-R11 gate (T4 native-11×key, T5-FROZEN replay, q1-gate review,
  pre-gates, fences, sanitizer) entirely unrun.
- Full battery R6 (M28c DUT, stale): FAIL-ENC-only — 17,731 ENC_DIFF
  fully classified (E1 16983 + E2a 0 + E2b 640 + E2c 108, sum-exact);
  decode ZERO (holds R4→R5→R6); Adv 4→0 (s313 port-closed). R7
  re-stage owed post-M36; two-build verdict absent.
- Compverify R19 (M35 DUT, second oracle-less round): TC2 PROVEN live
  port-side (18/18 pins + 126/216 sweep flips lane-EXACT + 21/21
  vetoes) + B2 LIVE (6/6 replicas + 13/13 twins) + durability HOLDS
  0-flip + unit 933/0 first-hand. Oracle cross-legs wall-blocked.
  #53/#58 wrap-probe tension STANDS (no wrap coverage).
- Sanitizer R2 (M35 DUT): GO — ASan/UBSan unit 933/0 both platforms +
  2698-op corpus (enc 496 ok, dec 1341 ok / 861 refuse) 0 crash/hits;
  c19 accept-path genuinely exercised (540/540). DUT one-tree-behind
  M36 (u6x 128 lines unsanitized); pre-T3 sequencing BREACH recorded.
  Never cite GO for M36.
- API fuzz R4 (M25 DUT, stale): GREEN, zero-delta (1526 lib + 400 CLI
  keys). No newer round filed.
- Packer: Task3 S3.8 header-DONE, solver-HELD — still PRE-EMISSION
  (zero merged emission bytes). Q7 packer-gating batch UPHELD
  (890/6000, dense-island/T3-4pt closed, (k,g) gate, edges).
- iOS-R3: GO all floors (above, M36-stale).

Unit 933/0 + smoke 1232/0 are PROVEN-BLIND to the R10 shapes (fuzzdec
is the gate that caught them) — green suites alone claim nothing.
G2 single-source caveat still carries (T5-replay at wall-lift owed).

## License

LICENSE: TBD (owner decision). Gated on the decision (see PUBLISH-R2.md
blocker register): LICENSE + NOTICE files, per-file headers,
first-commit shape (DECISIONS.md D10/O1), G20. No LICENSE/NOTICE
committed and no license headers invented until the owner names it.
