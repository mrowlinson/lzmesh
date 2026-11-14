# RELEASE-NOTES.md — lzmesh 1.0.1 conformance patch (2026-11-14)

Conformance patch over 1.0.0, driven by an independent consumer
conformance run (black-box vs Apple libcompression on macOS 27;
decode was fine: 0 failures). Fixes the large-input encoder
collapse, a byte-diff class, and bounds the finder walk.

- Gated code HEAD: `517b3e1b7` (version commit; behavior-neutral
  over `acf95537b`, where the battery gate ran).
- Docs HEAD (this tree): `50b4d7303` (port README gate section;
  docs-only, no code delta past the gated HEAD).
- Release export: `port/release/export.sh 50b4d7303 <outdir>` →
  1987 files, tree-sha256
  `3fed11d1a8636f953d1bf818d96c205aba8842c6cc4c11f1eee3301da3fd4fc8`,
  0BSD LICENSE included, `make unit` exit 0 with zero warnings in
  the exported tree (re-export byte-identical).

## What changed (vs b6d1b080a / 1.0.0)

- Battery (`cbd1011d9`): new tier `large` — 256 KiB, 512 KiB,
  768 KiB, 1 MiB, 2 MiB x 13 shapes (6 legacy + krun/longrun/
  html/json/mixedseg/repnoise/prose), 10 inputs/seed, 320 cells
  over seeds 0-7. Corpus-only (F6 precedent); smoke/full bytes
  untouched. Reproduced all three consumer findings with own
  Apple-oracle vectors (38 STORED collapses + diff classes).
- XL-RECLAIM (`66d034365`): clean k-runs no shape owner claims
  fall through to u37 GEN instead of STORED at any size (k>10 or
  Huffman len lanes vs the no-H rep-chain arms). Predicate mirrors
  p11_arm exactly; all other u37 gates still apply. m22 huf-k11
  unit pin flipped RAW->COMP (47B oracle-identical; old pin stale).
- XL-SEACUT/XL-SEANEW (`ac24edffd`): L5/L9 mid-sea cuts for giant
  seas (join provably unframable past u16 litc) and long-NEW seas
  over the full block budget (L1 has no mlen gate; oracle cut
  positions match the sea-loop formula). Fixes repnoise-2M
  STORED at e05/e09 (2M STORED -> ~84K within 11B of oracle).
- H6-SHADOW (`6e621f20f`): H6 (L1 multi-block litonly) range
  1M->2M (hb cap 22 keeps hash load<=1/2); fresh6 decline scoped
  to MX-visible hits (D3-stop mirror), bounded past 16 shadowed
  hits. Fixes alphabet-2M e01 (+203K degraded -> IDENT).
- XL-G1T2 (`280b6dca3`): TIER-2 re-checked on actual G1 bytes at
  both emit sites (L1 + H5) with want() temp-prove (p14
  want==>emit contract kept). G1's 65b per-stream rollback
  ignores lane round-up + idx while the keep measured RAW-fo.
- XL-RAZOR (`8bf833b64`): dead X-E01RAZOR pad rule removed
  (0 correct firings on full+smoke+XL ~25K cells; s03-e01 bedded
  cell is padsim-covered now; live k-run contras). Fixes the
  1-byte HUF-lane edge class (incl. s01-xl 143B).
- XL-AASP (`f68bf9a01`): AA-SPARSE pad scoped to tok-last lanes
  (lastS==1; 4/4 tok-last IDENT vs 10/10 len-last DIFF over 890
  cases). Fixes equal-run k12/k30 residues.
- XL-J1CAP (`acf95537b`): both L1 J1 walkers capped at 4096
  links/query (10x the observed max 389 over 4789 e01 encodes);
  past the cap the walk ends like chain exhaustion. Bounds the
  documented chain-corruption spin (self-loop/cycle + all-hidden
  links; s12 precedent 0.03s->415s) — the consumer's 14-minute
  stall class. New `tests/unit/test_parse_bound.c`: corrupt-chain
  pins (self-loop/cycle terminate, cap==exhaustion incl. K5) plus
  adversarial completes-fast encodes to 2 MiB.
- B5 (`517b3e1b7`): version 1.0.1, changelog, decisions log.

## Gate results (at acf95537b, carried to 517b3e1b7)

Black-box battery vs the Apple oracle (`libcompression.dylib`,
this Mac), selectors e00/e01/e05/e09:

- Full corpus, seeds 0–16: 12784 cells, 0 fail, PASS.
- Holdout, seeds 17–20: 3008 cells, 0 fail, PASS.
- Fresh slice, seeds 21–24: 3008 cells, 5 fail — findings.jsonl
  byte-identical to the 1.0.0 baseline (0 NEW).
- Large tier, seeds 0–7: 320 cells, 274 IDENT, 46 ENC_DIFF
  (all <=329 B, 0 STORED; baseline at 1.0.0 was 83 fails incl.
  38 STORED). All 46 are take/split micro-gaps (finder
  long-tail): mixedseg 21, repnoise 15, json 5, alphabet 3,
  html 1, prose 1.
- `make unit`: 49/49 binaries exit 0, fail=0, zero warnings
  (48 + new test_parse_bound). Concurrency: 8 threads,
  1184 checks, fail=0.

## Exported symbols (`nm -g liblzmesh.a`)

Unchanged from 1.0.0 (exactly the 5 public API symbols):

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
| arm64 macOS (host) | Apple clang 21 | 222472 | 47416 |
| wasm32-wasi | wasi-sdk 24 (clang 18) | 199942 | 72578 |
| arm64 Android | Apple clang 21 `--target=aarch64-linux-android21`, no NDK sysroot | n/a (needs NDK headers) | 48344 (codegen-only) |

Host `liblzmesh.a`: 270296 bytes. Decoder objects bit-identical in
size to 1.0.0 (decoder untouched). wasm32 unit suites: 47/47
runnable pass under node (1MB link stack; concurrency compiles for
wasi-threads but node cannot run threads; `test_m19_cli_cap` is
host-only; guard-page probes self-skip). 160/160 wasm-vs-native
encode cells + 160/160 decode cells byte-identical (40 inputs x 4
selectors incl. k-runs, giant seas, H6 shapes). Android/NDK/BE
status unchanged from 1.0.0 (see below).

## Remaining known mismatches

The 5 fresh-slice ENC_DIFFs (pre-existing, identical at 1.0.0 and
1.0.1):

- s21-n262144-alphabet e05 + e09 (o234023/p234032)
- s22-n255-alphabet e01 (o131/p131, same length, bytes differ)
- s24-n49-alphabet e09 (o55/p49)
- s24-n65536-alphabet e09 (o58594/p58587)

Plus the 46 large-tier micro-gaps (take/split finder long-tail;
every output self-roundtrips and cross-decodes; magnitudes:
mixedseg <=329 B, repnoise <=11 B, json <=3 B, alphabet <=51 B,
html 5 B, prose 97 B; 0 STORED) and the 3 mixed-corpus bench DIVs
carried from 1.0.0. k5t27-class marginal keeps (single-digit byte
margins on sparse-take inputs) stay open. K5-hidden takes are not
modeled in H6-SHADOW (theoretical gap, fuzz-verified, no observed
case). Stack floor unchanged: encode needs ≥512KB thread stacks.

## 1.0.0 summary (superseded)

Production cut for ArticleKit (Apple/Android/Web); fixed all five
consumer-review ship blockers (B1–B5) with output bytes unchanged:
research knobs compiled out (B1), thread-safety + 175KB stack fix
(B2), static symbols (B3), API prefix (B4), version 1.0.0 (B5),
plus a 32-bit decoder fail-open fix found via wasm32. Gated
12784/0 + 3008/0 + 5 pre-existing fresh. Export tree-sha256
`85dab160565eeddb7ac59b5d2332a7df85e1b1eae18f25ce43d60526f58211d2`
(1986 files). Perf (unchanged by 1.0.1, not re-measured): port
encode ~1/3–1/2 Apple speed, all 8 cells SEPARATED; `lzmesh_u37_parse`
~73% of encode time.
