# Entropy curves — LZMESH (0xE05) vs zero-order entropy, LZFSE, zlib

Role: entropycurves. Independent re-measurement for 03 §6.1 coder-family inference.
Part A claims treated as UNPROVEN; nothing below cites them. All numbers MEASURED unless tagged.

## Provenance

- Host: macOS 27.0 build 26A428 (sw_vers), Apple silicon [MEASURED: `sw_vers` this session]
- Selectors from SDK `compression.h` (Xcode MacOSX.sdk): LZMESH=0xE05, LZFSE=0x801, ZLIB=0x205 [APPLE-DOC]
- Harness: `enc.c` (own C, `compression_encode_buffer`/`compression_decode_buffer`, NULL scratch,
  dst cap = src+1MiB), built `xcrun clang -O2 -o enc enc.c -lcompression` [own artifact]
- Inputs: Python `random.Random(seed).randrange(A)` per byte, seed 20260916 (seed2 20260917 for variance) [own artifact]
- Entropy: empirical zero-order H = -Σ p·log2(p) over 256-symbol histogram of actual bytes;
  ideal = H·N/8; ratio = enc/ideal; excess = (ratio-1)·100%. Theory column = N·log2(A)/8. [own computation]
- Raw data: `curves.csv` (44 rows), inputs in `inputs/`, encoded outputs in `encout/` — same dir as this file.

## Controls (all MEASURED)

- Roundtrip: 44/44 decode to byte-identical input (match=1), zero fails.
- Determinism: every LZMESH input encoded twice → byte-identical (sha256 equal), 16/16 IDENTICAL, zero mismatches.
- Scratch sizes: LZMESH enc=1388428 dec=65536; LZFSE enc=684288 dec=47376; ZLIB enc=270336 dec=131072.
- Seed variance (LZMESH, 64KB): A=2: 12056 → 12092 (+0.30%); A=256: 65542 → 65542 (+0.00%). Stable.

## T1 — LZMESH excess over zero-order entropy, primary sweep (N=65536, seed 20260916) [MEASURED]

| A | H_emp (bits) | ideal (B) | enc (B) | ratio | excess | bps |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 0.99996 | 8191.69 | 12056 | 1.47174 | 47.174% | 1.47168 |
| 4 | 1.99994 | 16383.49 | 20059 | 1.22434 | 22.434% | 2.44861 |
| 8 | 2.99991 | 24575.30 | 30314 | 1.23351 | 23.351% | 3.70044 |
| 16 | 3.99985 | 32766.77 | 38121 | 1.16340 | 16.340% | 4.65344 |
| 32 | 4.99970 | 40957.76 | 42758 | 1.04395 | 4.395% | 5.21973 |
| 64 | 5.99930 | 49146.36 | 49788 | 1.01306 | 1.306% | 6.07837 |
| 128 | 6.99860 | 57332.85 | 57550 | 1.00379 | 0.379% | 7.02441 |
| 256 | 7.99740 | 65514.51 | 65542 | 1.00042 | 0.042% | 8.00049 |

SHRINKS=yes overall: 1.47174 → 1.00042 monotonic except one reversal A=4→8 (+0.00917 ratio, +0.92pp).
Excess collapses past A=16 (16.3% → 4.4% → 1.3% → 0.38% → 0.04%).

## T2 — Same-input size tracking, LZMESH vs LZFSE vs ZLIB (N=65536) [MEASURED]

| A | LZMESH | LZFSE | Δ vs LZFSE | ZLIB | Δ vs ZLIB |
|---:|---:|---:|---:|---:|---:|
| 2 | 12056 | 11870 | +1.57% | 10942 | +10.18% |
| 4 | 20059 | 20576 | −2.51% | 19814 | +1.24% |
| 8 | 30314 | 29679 | +2.14% | 29262 | +3.60% |
| 16 | 38121 | 36122 | +5.53% | 37793 | +0.87% |
| 32 | 42758 | 41926 | +1.98% | 43224 | −1.08% |
| 64 | 49788 | 49879 | −0.18% | 49622 | +0.33% |
| 128 | 57550 | 58143 | −1.02% | 57508 | +0.07% |
| 256 | 65542 | 66262 | −1.09% | 65556 | −0.02% |

TRACKS_LZFSE=yes. Max |Δ| vs LZFSE 5.53% (A=16); mean |Δ| 2.00%. All 8 within ±6%.
Vs ZLIB: max |Δ| 10.18% (A=2 only); other 7 within ±3.6%; mean |Δ| 2.17%.
No alphabet where LZMESH diverges from the LZ+Huffman pack.

## T3 — Excess ratios per codec (enc/empirical-ideal, N=65536) [MEASURED]

| A | LZMESH | LZFSE | ZLIB |
|---:|---:|---:|---:|
| 2 | 1.47174 | 1.44903 | 1.33574 |
| 4 | 1.22434 | 1.25590 | 1.20939 |
| 8 | 1.23351 | 1.20768 | 1.19071 |
| 16 | 1.16340 | 1.10240 | 1.15336 |
| 32 | 1.04395 | 1.02364 | 1.05533 |
| 64 | 1.01306 | 1.01491 | 1.00968 |
| 128 | 1.00379 | 1.01413 | 1.00305 |
| 256 | 1.00042 | 1.01141 | 1.00063 |

All three codecs show the same falling curve. Binary-source ordering: ZLIB 1.336 < LZFSE 1.449 < LZMESH 1.472.
LZMESH never approaches 1.00 on binary source: +47.2% over entropy.

## T4 — N-sweep, fixed-overhead slope (seed 20260916) [MEASURED]

| A | N | LZMESH | ratio | LZFSE | ZLIB |
|---:|---:|---:|---:|---:|---:|
| 2 | 16384 | 3092 | 1.50978 | 3098 | 2770 |
| 2 | 65536 | 12056 | 1.47174 | 11870 | 10942 |
| 2 | 262144 | 48024 | 1.46561 | 47242 | 43760 |
| 256 | 16384 | 16390 | 1.00172 | 16692 | 16389 |
| 256 | 65536 | 65542 | 1.00042 | 66262 | 65556 |
| 256 | 262144 | 262150 | 1.00012 | 264844 | 262224 |

A=256 LZMESH: enc−N = +6 exactly at all three N (16390−16384, 65542−65536, 262150−262144). [MEASURED]
Incompressible expansion is a constant 6 bytes, independent of size over 16KB–256KB.
A=2 LZMESH marginal rate: 1.459 b/sym (16K→64K), 1.464 b/sym (64K→256K); ratio converges ~1.46 from above.
[INFERRED chain: falling ratio with N ⇒ small fixed cost amortized + ~1.46 b/symbol marginal on binary
source; fixed part order ~70–100B from two-point intercept; strength: weak, 3 points, single seed.]

## T5 — Text anchors, N=65536, ratio = enc/orig (seed 20260916) [MEASURED]

| dataset | H_emp | LZMESH | ratio | LZFSE | ratio | ZLIB | ratio |
|---|---:|---:|---:|---:|---:|---:|---:|
| text_repeat (own paragraph ×~140) | 4.2325 | 295 | 0.00450 | 425 | 0.00648 | 557 | 0.00850 |
| text_words (own 48-word list, seeded salad) | 4.1065 | 14325 | 0.21858 | 14861 | 0.22676 | 13348 | 0.20367 |

Anchor (0xE05): repeated-text 295 B (0.45%), word-salad 14325 B (21.86%).
LZMESH best of three on repeated text; middle of three on word salad.

## Evidence lines (for 03 §6.1)

- EXCESS_BIN=1.47174 (47.174% over empirical zero-order entropy; N=65536, A=2, seed 20260916) [MEASURED]
- TRACKS_LZFSE=yes; deltas +1.57/−2.51/+2.14/+5.53/+1.98/−0.18/−1.02/−1.09% across A=2..256; max|Δ|=5.53% [MEASURED]
- SHRINKS=yes; 1.47174→1.00042 with one +0.00917 reversal at A=4→8 [MEASURED]
- Table path: `/Users/mrowlinson/Projects/LZMESH/tmp/re/entropycurves/CURVES.md`, raw `curves.csv` alongside.
- Extra: incompressible overhead exactly +6 B at N=16K/64K/256K (A=256) [MEASURED]

## Unresolved

1. A=4→8 reversal (+0.92pp): noise or structural (table/grouping step)? Needs repeat seeds at A=4,8 + finer
   alphabet grid (5,6,7,10,12). Not run.
2. Binary asymptote ~1.46 b/symbol: consistent with ≥1-bit-min symbol code + per-block table cost, but this
   sweep alone cannot separate code-floor from table cost. Needs block-count vs size data (other role).
3. Single Apple build only (macOS 27.0 26A428 host codec). No second-build validation (no sim/ramdisk target
   in this role's scope).
4. Text anchors synthetic (own paragraph/wordlist). No natural corpus (book, code, HTML) measured.
5. N>256KB untested; multi-block regime overhead per extra block not isolated.
6. LZFSE 0x801 / ZLIB 0x205 measured at default settings only; no level sweeps for the comparison codecs.

## Artifacts (all in `/Users/mrowlinson/Projects/LZMESH/tmp/re/entropycurves/`)

`CURVES.md` (this file), `curves.csv`, `curves.py`, `enc.c`, `enc`, `inputs/` (14 inputs), `encout/` (44 outputs).
Forbidden material touched: none. Wall intact.
