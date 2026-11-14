# RELEASE-NOTES.md — lzmesh 1.0.4 interleaved/TRW conformance (2026-11-14)

Conformance patch over 1.0.3, driven by a second-consumer
run (interleaved-bplist mid-desert shapes, black-box vs
Apple libcompression on macOS 27) plus an X001 10 MB HTML/text
E05 cell (+1.0099%, ~140 B over bound). Fixes the A-family
E01/E05 mid-desert gaps (edge-straddle cuts + keep-best), the
il632 E09 outlier (+53215 B via an L0 fallback; L9-only
REP->NEW rewrite), and the X001/TRW E05-only gaps (L5 G6
thrash; hb18-vs-hb21 keep-best). Byte-identical to 1.0.3 on
every previously-green cell (0 NEW fails anywhere; one
sanctioned smaller-than-Apple byte move on a passing waraw
cell, below).

- Gated code HEAD: `631635446` (fix-104 merge: battery-104
  waraw tier il+tw capture + WA104-FIX encoder work; full
  battery gate ran here first-hand at each merge — version
  bump plus port README/docs only past the code merges,
  units green post-bump).
- Docs HEAD (this tree): `a1e340206` (version 1.0.4;
  release-notes commit adds docs only, no code delta past
  the gated HEAD).
- Release export: `port/release/export.sh <docs-HEAD> <outdir>`
  → 1996 files (tracked port files minus results/build
  artifacts, + LICENSE + .gitignore, computed at this HEAD),
  tree-sha256 TODO-PARENT (parent fills after running
  export.sh post-merge), 0BSD LICENSE included, `make unit`
  exit 0 with zero warnings in the exported tree (parent
  verifies re-export byte-identical).

## What changed (vs 561c1b050 / 1.0.3)

- Battery (`185cc0c93`, merged `5708dd810`): webarchive-raw
  tier grows by 14 shapes — 9 interleaved bplists (HTML/JSON
  mids between 32-128K rnd blobs, HTML main last, 300-341 KB
  plains + a 160 KB anchor), 4 hermetic TRW shapes
  (template/ref/prose 125 B interleave at 10/12 MB,
  seed-pinned derived-RNG streams, no external text), and a
  10 MB HTML guard — 448 new cells, tier now 21 shapes / 672
  cells over seeds 0-7. Corpus-only; `gate_waraw.py` is
  comment-only (size rule + invariant semantics unchanged;
  old-shape vectors byte-identical, 1816/1816). At the
  battery tip: 55 size FAILs, all on new shapes (old 7
  shapes 0 FAIL).
- WA104-FIX (`17897e429`, merged `631635446`): three fix
  groups, all qualifier-gated (0 fires outside waraw;
  full/holdout/fresh/XL/WA byte-identical). FIX4/4K/4b: a
  3x16K-high-run + 3x16K-low-follower scan cuts H3 GEN
  blocks (L1/L5/L9, L9 cuts-only) at refined rnd->structured
  edges where FIX2 (gap>128K) and FIX3 (128K runs) stay
  blind; fix4-fired inputs also run the FIX2 keep-best
  fixpoint (wa103=1, L1 p0skip bypass), fix3-covered
  interleaves run keep-best with no new cuts (FIX4b), and
  e00 takes fix3+fix4+fix4k union cuts on a 4K grid (FIX4k).
  FIX6 (L9-only): REP->NEW rewrite + re-probe + retry in
  the h3_multi loop (terminates: >=1 REP/retry; slot>3 still
  declines). FIX5/XQUAL (L5-only): period-vote (64B grams,
  T=16) or h1-skew (>=220) qualifier + 4 MB floor keep-bests
  hb18-vs-hb21 (min nonzero, ties hb18; declines are clean
  0s). Repro closes: il128-s06 E01 +30666 -> -3110,
  il632-s01 E01 +5968 -> -510, il632-s05 E09 +53215 (1.24x)
  -> -3206, X001 c250 E05 +18429 -> -801912, r211 +13517
  -> -479806, tw shapes +21-30K -> beaten by 600-940 KB.
  New `tests/unit/test_wa104_fix4.c` (11 pins) and
  `tests/unit/test_wa104_xqual.c` (7 pins, incl. a never-hurt
  pin where hb21 runs +30 KB and keep-best holds hb18);
  size pins fail on the 1.0.3 library.
- B5 (`a1e340206`): version 1.0.4, changelog, decisions log.

## Gate results (at 631635446, carried to a1e340206)

Black-box battery vs the Apple oracle (`libcompression.dylib`,
this Mac), selectors e00/e01/e05/e09:

- Full corpus, seeds 0–16: 12784 cells, 0 fail, PASS.
- Holdout, seeds 17–20: 3008 cells, 0 fail, PASS.
- Fresh slice, seeds 21–24: 3008 cells, 5 fail — findings.jsonl
  byte-identical to the 1.0.3 baseline (0 NEW).
- Large tier, seeds 0–7: 320 cells, 274 IDENT, 46 ENC_DIFF
  (all <=329 B, 0 STORED; same 46 as 1.0.3, byte-identical).
- Webarchive tier, seeds 0–7: 192 cells, 0 size-bound
  fails (same 143 byte diffs as 1.0.3, byte-identical;
  e00 48/48 IDENT).
- Webarchive-raw tier, seeds 0–7: 672 cells (224 old + 448
  new), 0 size-bound fails. Per-level worst-5 by excess
  (all PASS; rows: wa104/merge/pv_size.jsonl):
  e00: all <= +0 (56 IDENT, 112 smaller, 0 bigger);
  e01: s06-wrraw3 +1360 (+0.20%), s03-wrraw3 +767,
  s07-wrhtml8m +156, s07-wrraw3 +38, s01-wrtwq211b +28;
  e05: s04-wrraw3 +1606 (+0.24%), s02-wrraw3 +121,
  s00-wrraw3 +120, s01-wrraw3 +118, s06-wrraw3 +55;
  e09: s05-wrraw3 +5660 (+0.85%), s03-wrraw3 +4417,
  s06-wrraw2 +3150, s07-wrraw3 +2947, s03-wrraw0 +2885
  (worst is the same old-shape cell as 1.0.3's worst).
  Window-sum invariant: 672/672 strict PASS, 0 violations
  (whole-file vs own 64 KiB windows +1% on every cell;
  base batt-tip carried 55 size FAILs + 103 viols).
- `make unit`: 57/57 binaries exit 0, fail=0, zero warnings
  (55 + 2 new: test_wa104_fix4, 11/11 pins;
  test_wa104_xqual, 7/7 pins; 5 mechanism pins fail on the
  1.0.3 library). Concurrency: 8 threads, 1184 checks, fail=0.
- ASAN+UBSAN: 0 stderr (fix pins + tw/skew/il632/il450 CLI).

## Exported symbols (`nm -g liblzmesh.a`)

Unchanged from 1.0.3 (exactly the 5 public API symbols;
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
| arm64 macOS (host) | Apple clang 21 | 239616 | 47416 |
| wasm32-wasi | wasi-sdk 24 (clang 18) — measured on final code | 217467 | 72578 |
| arm64 Android | Apple clang 21 `--target=aarch64-linux-android21`, no NDK sysroot | n/a (needs NDK headers) | 48344 (codegen-only, re-measured: dec.c untouched) |

Host `liblzmesh.a`: 287440 bytes. Decoder objects bit-identical in
size to 1.0.0/1.0.1/1.0.2/1.0.3 (decoder untouched). wasm32 unit
suites: 55/55 runnable pass under wasmtime 50.0.1 (53 + 2 new
pin sets; concurrency needs threads; `test_m19_cli_cap` is
host-only; 2 guard-page suites link a scratch mprotect-success
shim — PROT_NONE is unemulatable on wasm32 linear memory, all
edge value-checks execute and pass, zero repo change), 53/55
under node 22.23.3 (wa103_desert + wa104_xqual crash the node
process itself — V8 SIGSEGV in GC during uvwasi FdWrite
bookkeeping, host-runner bug with prior art; identical bytes
green under wasmtime).
96/96 wasm-vs-native encode cells + 96/96 decode cells
byte-identical (24 inputs x 4 selectors, incl. 9
interleave/TRW/XQUAL-geometry vectors exercising the new code
on 32-bit; green under both runners).
Android/NDK/BE status unchanged from 1.0.3 (see below). Speed
(fix CLI medians, loaded box, high variance — method caveat, no
strong claims): exact-750K e01 51.2 -> 53.5 MiB/s; e05
interleaved 20.5 -> 20.1 ms (-2.3%, IQR overlap); own-10M tiled
e01 151.7 -> 142.4 (fix4 scan), e05 160.3 -> 136.2 (XQUAL+hb21
inherent); c250-TRW e05 78.8 -> 82.2 MiB/s FASTER. Gated R28
text/mixed matrix untouched (identical code path there).

## Remaining known mismatches

The 5 fresh-slice ENC_DIFFs (pre-existing, identical at 1.0.0
through 1.0.4):

- s21-n262144-alphabet e05 + e09 (o234023/p234032)
- s22-n255-alphabet e01 (o131/p131, same length, bytes differ)
- s24-n49-alphabet e09 (o55/p49)
- s24-n65536-alphabet e09 (o58594/p58587)

Plus the 46 large-tier micro-gaps (take/split finder long-tail;
every output self-roundtrips and cross-decodes; magnitudes:
mixedseg <=329 B, repnoise <=11 B, json <=3 B, alphabet <=51 B,
html 5 B, prose 97 B; 0 STORED), the 143 webarchive-tier byte
diffs (allowed under the consumer size rule; 0 size-bound fails),
the X001 10 MB HTML/text E05 cell (port 1420797 vs Apple 1406592,
+14205, +1.0099%; UNCHANGED since 1.0.2 — the hermetic TRW tier
shapes capture the class, 128/128 green), one sanctioned
waraw-old byte move (s05-wrraw1 e01 337268 -> 334800, smaller
than Apple 336474, SELF+ORC OK — like 1.0.3's tradeoff) plus an
s04-wrraw4 e09 invariant winsum +8 B FIX6 side-effect (OK), the
e09 canary (+515/+987 hunt shapes, untouched by design: L9 tables
are already hb21 and the cells pass within bound), the tiny-input
STORED-vs-COMP gap (not reproduced: 200+ tiny seeds fuzzed, no
repro — not fixed, not a blocker; the 151 B STORED case passes
under the amended rule) and the 3 mixed-corpus bench DIVs carried
from 1.0.0. k5t27-class marginal keeps (single-digit byte margins
on sparse-take inputs) stay open. K5-hidden takes are not modeled
in H6-SHADOW (theoretical gap, fuzz-verified, no observed case).
Scratch HOLD: E05 peak scratch runs 9.3-58 MB vs 1.39 MB
declared — no code change (partial carve worthless). Stack floor
unchanged: encode needs ≥512KB thread stacks (wasm32 linked with
8 MB for the same reason as 1.0.3).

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
