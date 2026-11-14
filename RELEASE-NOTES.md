# RELEASE-NOTES.md — lzmesh 1.0.3 raw-webarchive conformance (2026-11-14)

Conformance patch over 1.0.2, driven by a raw-webarchive
consumer run (bplist00 files holding RAW NSData, black-box vs
Apple libcompression on macOS 27). Fixes the whole-stream
E01/E05 losses (16–49 KB on 750 KB inputs while 64 KiB
windows match Apple): pass-1 take-blindness after long
random deserts, discarded fixpoint rescues, HTML-first /
2x-scale residuals, and the 14 window-sum straddlers
(entropy-transition cuts). Byte-identical to 1.0.2 on every
previously-green cell (0 NEW bytes anywhere).

- Gated code HEAD: `ffba1ac93` (fix3-103 merge; full battery
  gate ran here first-hand at each merge — version bump plus
  port README/docs only past the code merges, units green
  post-bump).
- Docs HEAD (this tree): `a2c378523` (changelog close note;
  docs-only, no code delta past the gated HEAD).
- Release export: `port/release/export.sh a2c378523 <outdir>`
  → 1994 files, tree-sha256
  `3fc11f2eb5ebf5659a816bcfecb3774f228bc6ad442ba1ad57dc5c5ebc63f633`,
  0BSD LICENSE included, `make unit` exit 0 with zero warnings
  in the exported tree (re-export byte-identical).

## What changed (vs 472a3b28b / 1.0.2)

- Battery (`74adeb206`): new tier `webarchive-raw` — bplist00
  webarchives with raw NSData subresources (exact 750K shape:
  4 random blobs, JSON pair, near-incompressible pair,
  binary blob, 102674 B HTML main; plus 0.5x/2x/html-first/
  blob-sweep/no-json variants and an 8 MB pure-HTML shape),
  e00/e01/e05/e09, 224 cells over seeds 0-7. Corpus-only
  (F6 precedent); smoke/full/large/webarchive bytes
  untouched. Committed `gate_waraw.py`: consumer size rule
  per cell (within 1% or better than Apple; byte diffs
  allowed) plus the window-sum invariant gate (whole-file
  vs own 64 KiB windows +1%).
- WA103-DESERT (`b2f8722a9`): qualified fixpoint rescue for
  raw-desert tail blindness (L1/L5 only). Root cause
  (F1DBG): after a ~580 KB random desert the skip stride
  (~2.5 KB) + landing-only inserts leave 62 KB of pure HTML
  with zero takes, framed RAW (+49 KB); the re-parse FINDS
  the takes (823 -> 3912) but stock cap=2 / L1 rich-only
  cuts / conv-or-blind fail-safe discard them. A qualifier
  (longest tokenless gap >64K + gap-start 16 KB >=224
  distinct + tail-only) runs the fixpoint harder (L1
  all-cuts, cap 2->4). Exact shape E01 702043 -> 655000
  byte-identical to Apple, E05 701999 -> 651006 (-0.27%).
  New `tests/unit/test_wa103_desert.c` (10 pins, fail on
  the 1.0.2 library).
- WA103-FIX2 (`ef8d2e7e3`): clears the 24 fix1 residuals
  (2x-scale, html-first, seed-dependent non-convergence).
  Qualifier v2 on PRISTINE takes (fix1 read post-split
  phantom geometry — h3_split mutates litruns in place):
  longest true gap >128K, desert-inside (start/mid >=224
  distinct), gap-start non-b64 (<75%), tail (post<=64) or
  substantial post-gap (>8K); s00-wa750k b64 starts and
  the s07-wa1m 82 KB tail excluded by rule. Fixpoint: cap
  2->6, L5 synthetic window cuts past p0skip (raw3 class),
  keep-best-valid by emitted bytes with roundtrip check
  (oscillation no longer restores blind takes; L1 keeps
  converged, preserving E01 byte-identity). 63 -> 0 tier
  fails; fires on 0 gated-tier cells. Unit pins extended
  to 17 (midfire + raw3like paths; v2-only pins fail on
  fix1 too).
- WA103-FIX3 (`54c8e9f47`): closes the 14 window-sum
  invariant violations to 224/224 strict. Every viol came
  from one whole-file block spanning the desert->structured
  transition (a 2-part split at the HTML edge beats the
  6-window sum by 1.1 KB on e00). An entropy-transition scan
  (128K+ high span + low follower, edge refined to ~150 B)
  cuts H3 GEN blocks (L1/L5/L9 sea T-cuts + tail) and the e00
  u20 schedule at the boundary, qualifier-gated to
  desert-head shapes (raw3/html8m/all gated tiers
  byte-identical; L9 parse/conv untouched). Sanctioned
  tradeoff: exact-shape e00/e01 byte-identity yields to
  smaller-than-Apple (e01 655000 -> 650440, -0.7%). The cuts
  also close the 10 MB raw-desert E05 (+1.49% at fix1, now
  -1344 B vs Apple; no adaptive cap needed). New
  `tests/unit/test_fix3_cut.c` (25 pins; size pins fail on
  the pre-fix3 library).
- B5 (`f5fc63b31`): version 1.0.3, changelog, decisions log.

## Gate results (at ffba1ac93, carried to 252b7f61e)

Black-box battery vs the Apple oracle (`libcompression.dylib`,
this Mac), selectors e00/e01/e05/e09:

- Full corpus, seeds 0–16: 12784 cells, 0 fail, PASS.
- Holdout, seeds 17–20: 3008 cells, 0 fail, PASS.
- Fresh slice, seeds 21–24: 3008 cells, 5 fail — findings.jsonl
  byte-identical to the 1.0.2 baseline (0 NEW).
- Large tier, seeds 0–7: 320 cells, 274 IDENT, 46 ENC_DIFF
  (all <=329 B, 0 STORED; same 46 as 1.0.2, byte-identical).
- Webarchive tier, seeds 0–7: 192 cells, 0 size-bound
  fails (same 143 byte diffs as 1.0.2, byte-identical;
  e00 48/48 IDENT).
- Webarchive-raw tier (new), seeds 0–7: 224 cells
  (192 plist + 32 html8m), 0 size-bound fails (e00 all
  <= Apple, smaller via content cuts). Worst positive
  passes via the 1% bound (e09 +5660 B +0.85% s05-wrraw3).
  Window-sum invariant: 224/224 strict PASS, 0 violations
  (whole-file vs own 64 KiB windows +1% on every cell).
- `make unit`: 55/55 binaries exit 0, fail=0, zero warnings
  (53 + 2 new: test_wa103_desert, 17/17 pins; test_fix3_cut,
  25/25 pins). Concurrency: 8 threads, 1184 checks, fail=0.

## Exported symbols (`nm -g liblzmesh.a`)

Unchanged from 1.0.2 (exactly the 5 public API symbols;
verified on a fresh -O2 build of this tree):

```
_lzmesh_decode
_lzmesh_decode_scratch_size
_lzmesh_decoded_size
_lzmesh_encode
_lzmesh_encode_scratch_size
```

(Note: enc.o now has private undefined refs to
`_lzmesh_decode`/`_lzmesh_decoded_size` — the keep-best
roundtrip check calls the in-lib decoder. Same archive,
no new exports.)

## Per-target object sizes (-O2)

| Target | Toolchain | enc.o | dec.o |
|---|---|---|---|
| arm64 macOS (host) | Apple clang 21 | 232040 | 47416 |
| wasm32-wasi | wasi-sdk 24 (clang 18) — measured on final code | 209895 | 72578 |
| arm64 Android | Apple clang 21 `--target=aarch64-linux-android21`, no NDK sysroot | n/a (needs NDK headers) | 48344 (codegen-only, carried: dec.c untouched) |

Host `liblzmesh.a`: 279864 bytes. Decoder objects bit-identical in
size to 1.0.0/1.0.1/1.0.2 (decoder untouched). wasm32 unit suites:
53/53 runnable pass under node (51 + 2 new pin sets;
concurrency compiles for wasi-threads but node cannot run threads;
`test_m19_cli_cap` is host-only; guard-page probes self-skip;
one-process runner SIGSEGVs past ~38 sequential instances under
node 22 — host-runner pressure, suites verified per-process
with fresh instances, equivalent coverage).
192/192 wasm-vs-native encode cells + 192/192 decode cells
byte-identical (48 inputs x 4 selectors, incl. 8
webarchive-raw vectors exercising the new code on 32-bit).
Android/NDK/BE status unchanged from 1.0.2 (see below). Speed
(exact 750 KB shape, same box, in-process medians): e05 61.6
-> ~69 MiB/s (recovered; transition scan + cuts cost a few
ms vs the 80.0 pre-fix3 tip); e01 169.5 -> ~108 MiB/s
(fixpoint + cut cost, bounded to desert-blind inputs —
non-desert inputs measure 0.92-1.17x, noise). Gated R28
text/mixed matrix untouched (identical code path there).

## Remaining known mismatches

The 5 fresh-slice ENC_DIFFs (pre-existing, identical at 1.0.0
through 1.0.3):

- s21-n262144-alphabet e05 + e09 (o234023/p234032)
- s22-n255-alphabet e01 (o131/p131, same length, bytes differ)
- s24-n49-alphabet e09 (o55/p49)
- s24-n65536-alphabet e09 (o58594/p58587)

Plus the 46 large-tier micro-gaps (take/split finder long-tail;
every output self-roundtrips and cross-decodes; magnitudes:
mixedseg <=329 B, repnoise <=11 B, json <=3 B, alphabet <=51 B,
html 5 B, prose 97 B; 0 STORED), the 143 webarchive-tier byte
diffs (allowed under the consumer size rule; 0 size-bound fails),
the second-consumer 10 MB pure-HTML +140 B instance
(not reproduced: ~1400 encodes across b64/raw/non-desert/
marginal/scale/content families, stock <= Apple+2.5 KB on every
HTML-class input tried — the 8 MB html8m tier shape guards the
class, 32/32 green), the 10 MB raw-desert E05 residual (+1.49%,
needs an adaptive fixpoint cap — follow-up; E01 is IDENT there),
the tiny-input STORED-vs-COMP gap (not reproduced: 200+ tiny seeds
fuzzed, no repro — not fixed, not a blocker; the 151 B STORED
case passes under the amended rule) and the 3 mixed-corpus bench
DIVs carried from 1.0.0. k5t27-class marginal keeps
(single-digit byte margins on sparse-take inputs) stay open.
K5-hidden takes are not modeled in H6-SHADOW (theoretical gap,
fuzz-verified, no observed case). Stack floor unchanged: encode
needs ≥512KB thread stacks (wasm32 linked with 8 MB for the
same reason as 1.0.2).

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
(1986 files). Perf (unchanged by 1.0.1/1.0.2/1.0.3, not re-measured):
port encode ~1/3–1/2 Apple speed, all 8 cells SEPARATED;
`lzmesh_u37_parse` ~73% of encode time.
