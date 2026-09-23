# perfbench baseline — Apple oracle

- date: 2026-09-17T03:59:08.889808-04:00
- rig: Darwin MacBook-Pro.lan 27.0.0 Darwin Kernel Version 27.0.0: Tue Aug 11 21:22:49 PDT 2026; root:xnu-13432.1.9~1/RELEASE_ARM64_T6000 arm64
- os: ProductName:		macOS; ProductVersion:		27.0; BuildVersion:		26A428
- cpu: Apple M1 Max (10 cores)
- mode=apple-only matrix=all warmup=5 reps=15 cells=1064 elapsed=4s
- oracle algs: {'0': '0xe00', '1': '0xe01', '5': '0xe05', '9': '0xe09'}
- oracle enc scratch: {'0': 323468, '1': 1372044, '5': 1388428, '9': 8728460}; dec scratch: 65536
- verdict: **PASS**

## Assertions (Appendix B only)

| id | kind | verdict | detail |
|---|---|---|---|
| A6-ORACLE-VALIDITY | GATE | PASS | {"bad_cells": 0, "sample": []} |
| A1-ENC-NOINV | MUST-NOT | PASS | {"equal": 204, "inversions_E09_gt_E05": 12, "max_inversion_bytes": 26, "normal_E09_lt_E05": 50, "note": "inversions recorded as INFO; never fail", "pairs": 266} |
| A2-DEC-LEVELBLIND | MUST | PASS | {"below_floor": 195, "failed": 0, "identical_stream_sets": 6, "worst": {"group": ["m1", 0, 100000, "runs", 0], "levels": [1, 5, 9], "skew": 0.1445}} |
| A3-DEC-E00-TEXT-SLOWEST | INFO | INFO | {"E00_slowest": 8, "hold_rate": 0.1818, "text_groups": 44} |
| A4-ENC-TRAT-BANDS | INFO | INFO | {"large_65537p": {"byte_ratio_med": 0.9999, "n": 26, "trat_time_med": 1.5088}, "mid_1025_65536": {"byte_ratio_med": 1.0, "n": 75, "trat_time_med": 1.2804}, "... |
| A5-RATIO | WARN | SKIP | {"reason": "apple-only run"} |
| A7-PORT-PARITY | INFO | SKIP | {"reason": "apple-only run"} |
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
| 1024 | 378 | 183 | 195 | 203 |
| 16384 | 1966 | 1051 | 1029 | 1066 |
| 65536 | 2203 | 1209 | 1381 | 1263 |
| 262144 | 2092 | 1337 | 1671 | 1673 |

## T2 encode MB/s (fam=text, m2)

| size | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| 1024 | 198 | 69 | 66 | 73 |
| 16384 | 917 | 267 | 212 | 154 |
| 65536 | 952 | 261 | 219 | 170 |
| 262144 | 914 | 330 | 207 | 207 |

## T3 decode MB/s @262144 by family (median over seeds)

| fam | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| text | 2092 | 1337 | 1671 | 1673 |
| random | 2350 | 1070 | 784 | 1380 |
| zeros | 1958 | 3063 | 2865 | 3601 |
| runs | 4720 | 4606 | 5140 | 4623 |
| mixed | 2250 | 3009 | 3811 | 3675 |
| edge | 2618 | 1627 | 2009 | 2099 |

## T4 encode MB/s @262144 by family (median over seeds)

| fam | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| text | 914 | 330 | 207 | 207 |
| random | 889 | 294 | 220 | 192 |
| zeros | 653 | 509 | 680 | 541 |
| runs | 1456 | 2849 | 2566 | 1303 |
| mixed | 747 | 477 | 417 | 245 |
| edge | 777 | 262 | 225 | 126 |

## T5 enc/dec time ratio @262144 (median over seeds; <1 = enc faster)

| fam | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| text | 2.31 | 3.90 | 7.89 | 7.10 |
| random | 2.64 | 3.64 | 5.48 | 7.44 |
| zeros | 3.52 | 5.30 | 5.04 | 6.14 |
| runs | 3.72 | 1.54 | 1.60 | 3.53 |
| mixed | 2.74 | 7.02 | 8.76 | 14.01 |
| edge | 3.14 | 6.40 | 8.93 | 16.81 |

## T6 fixed overhead (E05, m1 seed0; median ns over rotation fams)

| size | enc med ns | dec med ns |
|---|---|---|
| 0 | 1604 | 1125 |
| 1 | 1771 | 1271 |
| 2 | 1875 | 1187 |
| 4 | 2292 | 1249 |
| 8 | 2270 | 1208 |
| 16 | 2542 | 1104 |
| 32 | 2187 | 1187 |
| 64 | 4083 | 1229 |
| 256 | 7708 | 2792 |
| 1024 | 3417 | 1208 |

## T7 E09/E05 trat (median over groups; full data in JSON)

| band | n | time ratio | byte ratio |
|---|---|---|---|
| small_1_1024 | 163 | 1.000 | 1.0000 |
| mid_1025_65536 | 75 | 1.280 | 1.0000 |
| large_65537p | 26 | 1.509 | 0.9999 |

