# perfbench baseline — Apple oracle

- date: 2026-09-17T04:14:59.083596-04:00
- rig: Darwin MacBook-Pro.lan 27.0.0 Darwin Kernel Version 27.0.0: Tue Aug 11 21:22:49 PDT 2026; root:xnu-13432.1.9~1/RELEASE_ARM64_T6000 arm64
- os: ProductName:		macOS; ProductVersion:		27.0; BuildVersion:		26A428
- cpu: Apple M1 Max (10 cores)
- mode=compare matrix=all warmup=5 reps=15 cells=1064 elapsed=5s
- oracle algs: {'0': '0xe00', '1': '0xe01', '5': '0xe05', '9': '0xe09'}
- oracle enc scratch: {'0': 323468, '1': 1372044, '5': 1388428, '9': 8728460}; dec scratch: 65536
- verdict: **PASS**

## Assertions (Appendix B only)

| id | kind | verdict | detail |
|---|---|---|---|
| A6-ORACLE-VALIDITY | GATE | PASS | {"bad_cells": 0, "sample": []} |
| A1-ENC-NOINV | MUST-NOT | PASS | {"equal": 204, "inversions_E09_gt_E05": 12, "max_inversion_bytes": 26, "normal_E09_lt_E05": 50, "note": "inversions recorded as INFO; never fail", "pairs": 266} |
| A2-DEC-LEVELBLIND | MUST | PASS | {"below_floor": 195, "failed": 0, "identical_stream_sets": 6, "worst": {"group": ["m2", 0, 262144, "runs", 0], "levels": [1, 5, 9], "skew": 0.0729}} |
| A3-DEC-E00-TEXT-SLOWEST | INFO | INFO | {"E00_slowest": 10, "hold_rate": 0.2273, "text_groups": 44} |
| A4-ENC-TRAT-BANDS | INFO | INFO | {"large_65537p": {"byte_ratio_med": 0.9999, "n": 26, "trat_time_med": 1.4917}, "mid_1025_65536": {"byte_ratio_med": 1.0, "n": 75, "trat_time_med": 1.2434}, "... |
| A5-RATIO | WARN | WARN | {"below_0.5x": 4, "cells": 2128, "worst": {"cell": "m1-s00-n000009-mixed-v1-L9", "op": "dec", "ratio": 0.3803}} |
| A7-PORT-PARITY | INFO | INFO | {"enc_mismatch_cells": 678, "port_bad_cells": 0, "sample_bad": [], "sample_mismatch": ["m1-s00-n000022-mixed-L0", "m1-s00-n000022-mixed-L1", "m1-s00-n000022-... |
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
| 1024 | 439 | 189 | 197 | 203 |
| 16384 | 1966 | 1071 | 1063 | 1032 |
| 65536 | 1976 | 1077 | 1259 | 1408 |
| 262144 | 2011 | 1149 | 1385 | 1437 |

## T2 encode MB/s (fam=text, m2)

| size | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| 1024 | 230 | 81 | 68 | 74 |
| 16384 | 894 | 189 | 94 | 193 |
| 65536 | 840 | 278 | 217 | 173 |
| 262144 | 902 | 323 | 198 | 173 |

## T3 decode MB/s @262144 by family (median over seeds)

| fam | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| text | 2011 | 1149 | 1385 | 1437 |
| random | 2194 | 1229 | 1036 | 928 |
| zeros | 1956 | 3019 | 3694 | 3869 |
| runs | 5896 | 5119 | 5341 | 5094 |
| mixed | 2103 | 3343 | 3581 | 3989 |
| edge | 2316 | 1683 | 2302 | 2181 |

## T4 encode MB/s @262144 by family (median over seeds)

| fam | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| text | 902 | 323 | 198 | 173 |
| random | 731 | 306 | 168 | 153 |
| zeros | 593 | 558 | 590 | 520 |
| runs | 1115 | 3182 | 2552 | 1398 |
| mixed | 679 | 538 | 304 | 222 |
| edge | 731 | 256 | 195 | 128 |

## T5 enc/dec time ratio @262144 (median over seeds; <1 = enc faster)

| fam | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| text | 2.23 | 3.78 | 6.81 | 6.76 |
| random | 2.82 | 4.76 | 5.80 | 6.05 |
| zeros | 3.39 | 4.77 | 5.33 | 6.88 |
| runs | 6.31 | 1.61 | 2.09 | 3.64 |
| mixed | 2.95 | 6.22 | 9.65 | 17.94 |
| edge | 3.15 | 5.56 | 12.64 | 17.03 |

## T6 fixed overhead (E05, m1 seed0; median ns over rotation fams)

| size | enc med ns | dec med ns |
|---|---|---|
| 0 | 1521 | 1354 |
| 1 | 1729 | 1291 |
| 2 | 1958 | 1166 |
| 4 | 2124 | 1145 |
| 8 | 2145 | 1104 |
| 16 | 2583 | 1124 |
| 32 | 2083 | 1333 |
| 64 | 3729 | 1145 |
| 256 | 8916 | 2916 |
| 1024 | 3500 | 1333 |

## T7 E09/E05 trat (median over groups; full data in JSON)

| band | n | time ratio | byte ratio |
|---|---|---|---|
| small_1_1024 | 163 | 1.000 | 1.0000 |
| mid_1025_65536 | 75 | 1.243 | 1.0000 |
| large_65537p | 26 | 1.492 | 0.9999 |

