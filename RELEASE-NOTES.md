# RELEASE-NOTES.md — lzmesh 1.0.2 webarchive conformance (2026-11-14)

Conformance patch over 1.0.1, driven by a webarchive-shape
consumer run (base64-plist webarchive payloads, black-box vs
Apple libcompression on macOS 27). Fixes the E01 b64-tail STORED
collapse, blob-transition table dilution, and take-blindness past
64K+ deserts (L1 + L5). Byte-identical to 1.0.1 on every
previously-green cell (0 NEW bytes anywhere).

- Gated code HEAD: `ff01790c5` (docs-v1 merge; behavior-neutral
  over `64b7bc0d6`, where the battery gate ran — version bump
  plus port README gate section only, units green post-bump).
- Docs HEAD (this tree): `59cc62a06` (port README gate section;
  docs-only, no code delta past the gated HEAD).
- Release export: `port/release/export.sh ff01790c5 <outdir>` →
  1991 files, tree-sha256
  `c6fcef90d3fb5f8d2b093df9c0561c53ce3fa6c6fa79e6f8e38aabec0d84c127`,
  0BSD LICENSE included, `make unit` exit 0 with zero warnings in
  the exported tree (re-export byte-identical).

## What changed (vs dc02f9387 / 1.0.1)

- Battery (`ee4052dd9`): new tier `webarchive` — binary-plist
  webarchives (HTML prose + inline rnd->b64 blob + css/png
  subresources), 200k/300k/500k/750k/1m/1.5m x e00/e01/e05/e09,
  192 cells over seeds 0-7. Corpus-only (F6 precedent);
  smoke/full/large bytes untouched. Size-bound gate (consumer
  rule: within 1% or better than Apple); byte diffs allowed.
- L1-TAIL (`83c2d0df7`): L1 take-end tails over the probe budget
  now subdivide (take-end cut + budget-chunk loop, twin of the
  L5/L9 tail subdivision) instead of emitting the whole tail
  STORED. Root cause: tails > 62896 fail the probe structurally
  (64KB working budget at rem>=62897, u16 lane counts at
  rem>=65536) — sok=0, no HUF rescue. A 66KB b64 plist tail cost
  +15KB vs Apple at E01; 267KB repro 160557 -> 144404 vs Apple
  145568 (was +10.3%, now -0.8%). New
  `tests/unit/test_wa_b64_e01.c` (5 cases: edge tails
  62896/62897/60000 roundtrip, 70KB b64 tail pin).
- WA-B64END + WA-DESERT2 (`7cf69663f`): (A) tokenless seas/tails
  now cut at ends of >=4096 b64-alphabet runs before
  budget-chunking (L1+L5; L9 stock-exact) instead of straddling
  the b64-blob->subs transition with one mixed HUF table
  (+4-13K). (B) L1 parses dense (step 1) past 64K+ tokenless runs
  until takes resume — the skip-walk never evaluated the plist
  subs past a desert (+7K). Uniform deserts have no len>=6
  matches so gated tiers stay byte-identical (7264-cell spot,
  0 diff). WA 2-seed x e01/e05/e09: 36/36 within bound (was
  30/36). New `tests/unit/test_wa_residual.c` (3 cases).
- WA-QUALIFY (`b4be58469`): the dense arm fired on 64K+ tokenless
  alphabet seas (s09/s15/s21-n262144-alphabet e01: +7/+9B vs
  oracle — skewed ~165-symbol inputs where dense finds takes the
  skip-walk misses). Dense now fires only past b64-qualified
  deserts (>=75% b64 over trailing 64K, once per run); alphabet
  seas peak 25.6%. Full 12784 0-diff; WA 36/36 byte-identical to
  pre-narrow. New `tests/unit/test_wa_regress.c` (3 LCG seas).
- L5-DESERT (`b9f21d5cc`): parse_L5 twin of the WA-DESERT2 dense
  arm (WA-DESERT3). E05's tight parse_L5 loop had no desert arm:
  past a 64K+ tokenless b64 run the skip lands ~1/KB and the
  100KB plist subs after the blob were never evaluated (+9-15K
  vs Apple). s06-wa1.5m 608388 -> 593171 vs Apple 598564; WA 192
  0 size fails. New `tests/unit/test_wa_e05.c` (2 cases).
- B5 (`c88720c56`): version 1.0.2, changelog, decisions log.

## Gate results (at 64b7bc0d6, carried to ff01790c5)

Black-box battery vs the Apple oracle (`libcompression.dylib`,
this Mac), selectors e00/e01/e05/e09:

- Full corpus, seeds 0–16: 12784 cells, 0 fail, PASS.
- Holdout, seeds 17–20: 3008 cells, 0 fail, PASS.
- Fresh slice, seeds 21–24: 3008 cells, 5 fail — findings.jsonl
  byte-identical to the 1.0.1 baseline (0 NEW).
- Large tier, seeds 0–7: 320 cells, 274 IDENT, 46 ENC_DIFF
  (all <=329 B, 0 STORED; same 46 as 1.0.1, byte-identical).
- Webarchive tier (new), seeds 0–7: 192 cells, 0 size-bound
  fails (143 byte diffs allowed under the consumer size rule;
  e00 48/48 IDENT). Worst positives pass via the 1% bound
  (e01 +2186 B +0.73%, e09 +1236 B +0.89%); e05 port <= Apple
  everywhere.
- `make unit`: 53/53 binaries exit 0, fail=0, zero warnings
  (49 + 4 new: test_wa_b64_e01, test_wa_residual,
  test_wa_regress, test_wa_e05). Concurrency: 8 threads,
  1184 checks, fail=0.

## Exported symbols (`nm -g liblzmesh.a`)

Unchanged from 1.0.1 (exactly the 5 public API symbols;
verified on a fresh -O2 build of this tree):

```
_lzmesh_decode
_lzmesh_decode_scratch_size
_lzmesh_decoded_size
_lzmesh_encode
_lzmesh_encode_scratch_size
```

## Per-target object sizes (-O2)

| Target | Toolchain | enc.o | dec.o |
|---|---|---|---|
| arm64 macOS (host) | Apple clang 21 | 224208 | 47416 |
| wasm32-wasi | wasi-sdk 24 (clang 18) — not re-measured, no wasi-sdk on box; 1.0.1 values (encoder stale, decoder stands: decoder untouched) | 199942 | 72578 |
| arm64 Android | Apple clang 21 `--target=aarch64-linux-android21`, no NDK sysroot | n/a (needs NDK headers) | 48344 (codegen-only, re-measured) |

Host `liblzmesh.a`: 272032 bytes. Decoder objects bit-identical in
size to 1.0.0/1.0.1 (decoder untouched). wasm32 unit suites: 51/51
runnable pass under node (47 + 4 new WA pins;
concurrency compiles for wasi-threads but node cannot run threads;
`test_m19_cli_cap` is host-only; guard-page probes self-skip).
160/160 wasm-vs-native encode cells + 160/160 decode cells
byte-identical (40 inputs x 4 selectors). Android/NDK/BE status
unchanged from 1.0.1 (see below). Speed not tuned this patch (not
a blocker per task order); perf figures carried from 1.0.0.

## Remaining known mismatches

The 5 fresh-slice ENC_DIFFs (pre-existing, identical at 1.0.0,
1.0.1 and 1.0.2):

- s21-n262144-alphabet e05 + e09 (o234023/p234032)
- s22-n255-alphabet e01 (o131/p131, same length, bytes differ)
- s24-n49-alphabet e09 (o55/p49)
- s24-n65536-alphabet e09 (o58594/p58587)

Plus the 46 large-tier micro-gaps (take/split finder long-tail;
every output self-roundtrips and cross-decodes; magnitudes:
mixedseg <=329 B, repnoise <=11 B, json <=3 B, alphabet <=51 B,
html 5 B, prose 97 B; 0 STORED), the 143 webarchive-tier byte
diffs (allowed under the consumer size rule; 0 size-bound fails),
the tiny-input STORED-vs-COMP gap (not reproduced: 200+ tiny seeds
fuzzed, no repro — not fixed, not a blocker) and the 3
mixed-corpus bench DIVs carried from 1.0.0. k5t27-class marginal
keeps (single-digit byte margins on sparse-take inputs) stay open.
K5-hidden takes are not modeled in H6-SHADOW (theoretical gap,
fuzz-verified, no observed case). Stack floor unchanged: encode
needs ≥512KB thread stacks.

## 1.0.1 summary (superseded)

Conformance patch over 1.0.0, driven by an independent consumer
conformance run (large-input encoder collapse + byte diffs +
possible parse stall; decode fine). New `large` battery tier (320
cells); fixes: XL-RECLAIM (k-runs to u37 GEN), XL-SEACUT/SEANEW
(giant/long-NEW sea splits), H6-SHADOW (visibility fresh6 + NMAX
2M), XL-G1T2 (TIER-2 on actual G1 bytes), XL-RAZOR (dead pad rule
removal), XL-AASP (pad tok-last scope), XL-J1CAP (4096-link chain
cap + test_parse_bound). Gated 12784/0 + 3008/0 + 5 pre-existing
fresh + XL 274/320 (46 micro-gaps, 0 STORED). Export tree-sha256
`3fed11d1a8636f953d1bf818d96c205aba8842c6cc4c11f1eee3301da3fd4fc8`
(1987 files). wasm32 47/47 suites + 160/160 enc + 160/160 dec.

## 1.0.0 summary (superseded)

Production cut for ArticleKit (Apple/Android/Web); fixed all five
consumer-review ship blockers (B1–B5) with output bytes unchanged:
research knobs compiled out (B1), thread-safety + 175KB stack fix
(B2), static symbols (B3), API prefix (B4), version 1.0.0 (B5),
plus a 32-bit decoder fail-open fix found via wasm32. Gated
12784/0 + 3008/0 + 5 pre-existing fresh. Export tree-sha256
`85dab160565eeddb7ac59b5d2332a7df85e1b1eae18f25ce43d60526f58211d2`
(1986 files). Perf (unchanged by 1.0.1/1.0.2, not re-measured):
port encode ~1/3–1/2 Apple speed, all 8 cells SEPARATED;
`lzmesh_u37_parse` ~73% of encode time.
