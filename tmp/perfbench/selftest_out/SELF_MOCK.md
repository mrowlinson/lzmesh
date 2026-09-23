# perfbench baseline — Apple oracle

- date: 2026-09-17T04:00:03.551074-04:00
- rig: Darwin MacBook-Pro.lan 27.0.0 Darwin Kernel Version 27.0.0: Tue Aug 11 21:22:49 PDT 2026; root:xnu-13432.1.9~1/RELEASE_ARM64_T6000 arm64
- os: ProductName:		macOS; ProductVersion:		27.0; BuildVersion:		26A428
- cpu: Apple M1 Max (10 cores)
- mode=compare matrix=tiny warmup=5 reps=15 cells=12 elapsed=0s
- oracle algs: {'0': '0xe00', '1': '0xe01', '5': '0xe05', '9': '0xe09'}
- oracle enc scratch: {'0': 323468, '1': 1372044, '5': 1388428, '9': 8728460}; dec scratch: 65536
- verdict: **PASS**

## Assertions (Appendix B only)

| id | kind | verdict | detail |
|---|---|---|---|
| A6-ORACLE-VALIDITY | GATE | PASS | {"bad_cells": 0, "sample": []} |
| A1-ENC-NOINV | MUST-NOT | PASS | {"equal": 0, "inversions_E09_gt_E05": 0, "max_inversion_bytes": 0, "normal_E09_lt_E05": 0, "note": "inversions recorded as INFO; never fail", "pairs": 0} |
| A2-DEC-LEVELBLIND | MUST | SKIP | {"below_floor": 6, "identical_stream_sets": 0} |
| A3-DEC-E00-TEXT-SLOWEST | INFO | INFO | {"E00_slowest": 0, "hold_rate": null, "text_groups": 0} |
| A4-ENC-TRAT-BANDS | INFO | INFO | {"large_65537p": {"n": 0}, "mid_1025_65536": {"n": 0}, "small_1_1024": {"n": 0}} |
| A5-RATIO | WARN | PASS | {"below_0.5x": 0, "cells": 12, "worst": {"cell": "tiny-s00-n000013-zeros-L5", "op": "dec", "ratio": 1.084}} |
| A7-PORT-PARITY | INFO | INFO | {"enc_mismatch_cells": 12, "port_bad_cells": 6, "sample_bad": ["tiny-s00-n000013-text-L0", "tiny-s00-n000013-text-L5", "tiny-s00-n001000-text-L0", "tiny-s00-... |
| PM-D1 | STATIC | STATIC | {"note": "verified by code inspection at port landing, not by buffer timing"} |
| PM-D2 | STATIC | STATIC | {"note": "verified by code inspection at port landing, not by buffer timing"} |
| PM-D3 | STATIC | STATIC | {"note": "verified by code inspection at port landing, not by buffer timing"} |
| PM-D4 | STATIC | STATIC | {"note": "verified by code inspection at port landing, not by buffer timing"} |
| PM-D5 | STATIC | STATIC | {"note": "verified by code inspection at port landing, not by buffer timing"} |
| PM-D6 | STATIC | STATIC | {"note": "verified by code inspection at port landing, not by buffer timing"} |
| PM-D7 | STATIC | STATIC | {"note": "verified by code inspection at port landing, not by buffer timing"} |
| PM-D8 | STATIC | STATIC | {"note": "verified by code inspection at port landing, not by buffer timing"} |
| PM-D9 | STATIC | STATIC | {"note": "verified by code inspection at port landing, not by buffer timing"} |
| PM-D10 | STATIC | STATIC | {"note": "verified by code inspection at port landing, not by buffer timing"} |
| PM-D11 | STATIC | STATIC | {"note": "verified by code inspection at port landing, not by buffer timing"} |
| PM-D12 | STATIC | STATIC | {"note": "verified by code inspection at port landing, not by buffer timing"} |
| PM-D13 | STATIC | STATIC | {"note": "verified by code inspection at port landing, not by buffer timing"} |

## T1 decode MB/s (median-of-cell-medians, fam=text, m2 sizes x seeds)

| size | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| 1024 | - | - | - | - |
| 16384 | - | - | - | - |
| 65536 | - | - | - | - |
| 262144 | - | - | - | - |

## T2 encode MB/s (fam=text, m2)

| size | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| 1024 | - | - | - | - |
| 16384 | - | - | - | - |
| 65536 | - | - | - | - |
| 262144 | - | - | - | - |

## T3 decode MB/s @262144 by family (median over seeds)

| fam | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| text | - | - | - | - |
| random | - | - | - | - |
| zeros | - | - | - | - |
| runs | - | - | - | - |
| mixed | - | - | - | - |
| edge | - | - | - | - |

## T4 encode MB/s @262144 by family (median over seeds)

| fam | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| text | - | - | - | - |
| random | - | - | - | - |
| zeros | - | - | - | - |
| runs | - | - | - | - |
| mixed | - | - | - | - |
| edge | - | - | - | - |

## T5 enc/dec time ratio @262144 (median over seeds; <1 = enc faster)

| fam | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| text | - | - | - | - |
| random | - | - | - | - |
| zeros | - | - | - | - |
| runs | - | - | - | - |
| mixed | - | - | - | - |
| edge | - | - | - | - |

## T6 fixed overhead (E05, m1 seed0; median ns over rotation fams)

| size | enc med ns | dec med ns |
|---|---|---|
| 0 | - | - |
| 1 | - | - |
| 2 | - | - |
| 4 | - | - |
| 8 | - | - |
| 16 | - | - |
| 32 | - | - |
| 64 | - | - |
| 256 | - | - |
| 1024 | - | - |

## T7 E09/E05 trat (median over groups; full data in JSON)

| band | n | time ratio | byte ratio |
|---|---|---|---|
| small_1_1024 | 0 | - | - |
| mid_1025_65536 | 0 | - | - |
| large_65537p | 0 | - | - |

