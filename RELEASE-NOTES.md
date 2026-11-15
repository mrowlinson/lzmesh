# RELEASE-NOTES.md — lzmesh 1.0.5 robustness patch (2026-11-15)

Robustness patch over 1.0.4 from a review pass (owner request,
"quick pass ... fix or enhance anything it finds"). Hermetic
ASan/UBSan mutation fuzz of the decoder plus encode/decode
roundtrip sweeps over seeded synthetic inputs found five defects
on paths the batteries do not reach; each was confirmed black-box
against Apple libcompression (macOS 27) and fixed. No format
change. Every previously gated cell is byte-identical to 1.0.4.

- Gated code HEAD: `b72313bad` (R105-FIX: codec + tests +
  header incl. version 1.0.5; all gates below ran here
  first-hand).
- Docs HEAD (this tree): `f6ace338b` (changelog, decisions,
  READMEs, these notes; one comment line in `lzmesh.h` past
  the gated HEAD, units re-run green).
- Release export: `port/release/export.sh f6ace338b <outdir>`
  → 1997 files, tree-sha256
  `28641febb2ca9f4e245657358a80ed5a0e5d0fc3a279e26fdb78b00a75e803c6`,
  0BSD LICENSE included, `make unit` exit 0 with zero warnings
  in the exported tree (re-export byte-identical). Exported
  copy for the consumer sessions:
  `/Volumes/NVME/articlekit-ws/lanes/lzmesh-fable-1115/export/`.

## Findings fixed (vs 76ebb9049 / 1.0.4)

- CRITICAL, decoder (`src/lzmesh_dec.c`, former
  `lz_u6v_q1_gate`, call in `lz_u3_fetch`): refused VALID
  streams. The Q1 lane-head gate (exactly-N active tags + 51B
  L0 field rules, shape-gated to dc==0 + Huffman + 10/2, 11/3,
  13/5 lane geometries) fired on entropy-coded data. 204 valid
  streams in a 9.4M-cell sweep of run-shaped 50-300 B inputs
  returned 0 although the bytes equal Apple's encode and Apple
  decodes them. Gate removed.
- CRITICAL, encoder L1 (`lzmesh_u35m_prepare`, G4
  single-block lit-HUF multitok): a lit0 terminator token was
  emitted when the last take ended exactly at n. Undecodable
  by the port and by Apple (33 cases in the same sweep). Now
  byte-identical to Apple on all 33.
- CRITICAL, encoder L1 (`lzmesh_h6_plan_block` + block emit,
  H6 multi-block lit-HUF multitok, 16 KB-2 MB): terminator
  literal run one short on a first block that holds a take.
  Undecodable by both (9 of 3000 skewed-alphabet inputs in
  one seed). Now byte-identical to Apple on all 11 captured
  cases; exact-end blocks decline.
- HIGH, encoder L5/L9 (`lzmesh_u21_layout`, R12 short-bearing
  rep-chain): `lzmesh_encode` returned 0 on valid input (fold
  with no run-escape byte; 21 of 1200 cells in a hand family,
  e.g. `A`x8 + 5x `" AAAAAA"`). Layout declines; 14 of the
  21 are now byte-identical to Apple, 7 valid (+6 B).
- MEDIUM, encoder L5/L9 (`lzmesh_i5_span`): 1-byte read past
  the end of src (fused 8-byte load at i == size-7). Bytes
  unchanged; could fault at an unmapped page edge.
- Hardening: RAW last resort in `lzmesh_encode` (an arm that
  selects COMP but emits nothing returns one RAW block when
  dst >= src+6); header/API capacity + untrusted-input
  contract; `docs/API.md` de-staled.

New pins: `tests/unit/test_r105_fable.c` (34 pins, 26 fail on
the 1.0.4 library) and a guard-page encode pin in
`tests/unit/test_p5_wordload.c` (faults on 1.0.4).

## Gate results (at b72313bad)

Black-box battery vs the Apple oracle (`libcompression.dylib`,
this Mac), selectors e00/e01/e05/e09:

- Full corpus, seeds 0–16: 12784 cells, 0 fail, PASS.
- Holdout, seeds 17–20: 3008 cells, 0 fail, PASS.
- Fresh slice, seeds 21–24: 3008 cells, 5 fail — findings.jsonl
  byte-identical to the 1.0.4 baseline (0 NEW).
- Large tier, seeds 0–7: 320 cells, 274 IDENT, 46 ENC_DIFF
  (findings.jsonl byte-identical to 1.0.4, sha256
  `40b32529…ee1a4ee`).
- Webarchive tier, seeds 0–7: 192 cells, 0 size-bound fails
  (same 143 byte diffs, findings.jsonl byte-identical to
  1.0.4, sha256 `a2467aeb…9354aa4d`).
- Webarchive-raw tier, seeds 0–7: 672 cells, 0 size-bound
  fails; per-cell rows byte-identical to 1.0.4 (per-level
  worsts unchanged: e00 +0, e01 +1360, e05 +1606, e09
  +5660 / +0.85%). Window-sum invariant: 672/672 strict PASS, 0
  violations (rows byte-identical to 1.0.4).
- `make unit`: 58/58 binaries exit 0, 1217 PASS, fail=0,
  zero warnings (57 + test_r105_fable 34/34; wordload 5/5
  with the new guard-page pin). Concurrency: 8 threads, 1184
  checks, fail=0.
- ASan+UBSan (scratch harness, hermetic inputs): ~24M
  mutated decodes (~15M on the final decoder), 0 reports;
  encoder tight-capacity + malloc-failure injection (~25K
  injections), no overrun, no leak, every nonzero output
  roundtrips. Roundtrip sweeps on the final tree: ~7M cells,
  0 failures.

## Exported symbols (`nm -g liblzmesh.a`)

Unchanged (exactly the 5 public API symbols; verified on a
fresh -O2 build of this tree):

```
_lzmesh_decode
_lzmesh_decode_scratch_size
_lzmesh_decoded_size
_lzmesh_encode
_lzmesh_encode_scratch_size
```

No writable data in either object (0 data/bss/common symbols).

## Per-target object sizes (-O2)

| Target | Toolchain | enc.o | dec.o |
|---|---|---|---|
| arm64 macOS (host) | Apple clang 21 | 239184 | 46440 |
| wasm32-wasi | wasi-sdk 24 (clang 18) | 218153 | 64488 |
| arm64 Android | Apple clang 21 `--target=aarch64-linux-android21`, no NDK sysroot | n/a (needs NDK headers) | 47120 (codegen-only) |

Host `liblzmesh.a`: 286032 bytes. The decoder object changes
for the first time since 1.0.0 (Q1 gate removed: 47416 ->
46440). wasm32 unit suites: 56/56 runnable pass under wasmtime
50.0.1 (55 + test_r105_fable; concurrency needs threads;
`test_m19_cli_cap` is host-only; the guard-page suites link a
scratch mprotect-success shim as before; node not re-run).
96/96 wasm-vs-native encode cells + 96/96 decode cells
byte-identical (the 1.0.4 parity harness, 24 inputs x 4
selectors); native cells also byte-identical to the 1.0.4
run. Android/NDK/BE status unchanged. Speed: one
sanity check only (4 MiB hermetic text, CLI best-of-5, loaded
box): encode e01/e05/e09 36.7/36.8/39.9 -> 35.0/36.5/40.2 ms,
decode 10.2/9.8/10.0 -> 9.9/9.6/9.7 ms, bytes identical — no
change beyond noise; the R28 matrix was not re-run.

## Remaining known mismatches

Unchanged from 1.0.4: the 5 fresh-slice ENC_DIFFs
(s21-n262144-alphabet e05 + e09, s22-n255-alphabet e01,
s24-n49-alphabet e09, s24-n65536-alphabet e09), the 46
large-tier micro-gaps, the 143 webarchive-tier byte diffs
(allowed), the X001 10 MB E05 cell (+1.0099%), the waraw
residuals, the e09 canary, k5t27-class keeps, K5-hidden,
scratch HOLD, the >=512KB encode stack floor. New, from this
pass (not fixed): small run-shaped inputs still show valid
byte diffs vs Apple (hand family of 1200 cells: 847 IDENT,
47 smaller, 228 bigger, 78 same-size; all roundtrip and
cross-decode) — same micro-gap class as the fresh/XL
residuals. Decoder refusal of damaged streams is best-effort
and no longer mirrors Apple on the former Q1 mutant classes.
Encode needs dst working room beyond its output (documented;
src+6 always succeeds). Release-checklist gate 6 (wired
fuzzers) stays open: this pass used scratch harnesses.

## 1.0.4 summary (superseded)

Conformance patch over 1.0.3, driven by a second-consumer run
(interleaved-bplist mid-desert shapes + an X001 10 MB E05
cell, black-box vs Apple libcompression on macOS 27). Fixes
A-family E01/E05 mid-desert gaps (FIX4/4K/4b edge cuts +
keep-best), the il632 E09 outlier (FIX6 L9-only REP->NEW
rewrite) and the X001/TRW E05 gaps (FIX5 hb18-vs-hb21
keep-best). Byte-identical to 1.0.3 on every previously-green
cell. Gated 12784/0 + 3008/0 + 5 pre-existing fresh + XL same
46 + WA 192 0 size fails (143 byte diffs allowed) + WA-RAW 672
0 size fails, invariant 672/672. Export tree-sha256
`c3f6cbe43a15563f61cab28ff65d85d4cbb09c34c0769a33be253b9529412620`
(1996 files). wasm32 55/55 suites + 96/96 enc + 96/96 dec.

## 1.0.3 summary (superseded)

Conformance patch over 1.0.2, driven by a raw-webarchive
consumer run (bplist00 files holding RAW NSData, black-box vs
Apple libcompression on macOS 27). Fixes whole-stream E01/E05
take-blindness after long random deserts (qualified fixpoint
rescue), HTML-first/2x-scale residuals, and 14 window-sum
straddlers (entropy-transition cuts). Byte-identical to 1.0.2 on
every previously-green cell (0 NEW bytes anywhere). Gated 12784/0
+ 3008/0 + 5 pre-existing fresh + XL same 46 + WA 192 0 size fails
(143 byte diffs allowed) + WA-RAW 224 0 size fails, invariant
224/224. Export tree-sha256
`3fc11f2eb5ebf5659a816bcfecb3774f228bc6ad442ba1ad57dc5c5ebc63f633`
(1994 files). wasm32 53/53 suites + 192/192 enc + 192/192 dec.

## 1.0.2 summary (superseded)

Conformance patch over 1.0.1, driven by a webarchive-shape
consumer run (base64-plist webarchive payloads, black-box vs
Apple libcompression on macOS 27). Fixes the E01 b64-tail STORED
collapse, blob-transition table dilution, and take-blindness past
64K+ deserts (L1 + L5). Byte-identical to 1.0.1 on every
previously-green cell (0 NEW bytes anywhere). Gated 12784/0 +
3008/0 + 5 pre-existing fresh + XL same 46 + WA 192 0 size fails
(143 byte diffs allowed). Export tree-sha256
`c6fcef90d3fb5f8d2b093df9c0561c53ce3fa6c6fa79e6f8e38aabec0d84c127`
(1991 files). wasm32 51/51 suites + 160/160 enc + 160/160 dec.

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
(1986 files). Perf (unchanged by 1.0.1/1.0.2/1.0.3/1.0.4, not re-measured):
port encode ~1/3–1/2 Apple speed, all 8 cells SEPARATED;
`lzmesh_u37_parse` ~73% of encode time.
