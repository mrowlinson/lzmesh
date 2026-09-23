# CROSSCHECK-ARM64E — Pal(26.5 sim arm64) vs Msh(27.0 ramdisk arm64e)

Verdict: 4/4 named codec tables STABLE across rename + arch + OS. T-2 cross-check SATISFIED statically.

## D1 symbol-set diff — 7=7, 4=4, rename clean

- codec fns: Pal 7 (26.5) vs Msh 7 (27.0), one-for-one same suffixes [SYMBOL]
- tables: Pal 4 vs Msh 4, same suffixes [SYMBOL]
- Pal needle on 27.0: 0. Msh needle on 26.5: 0. No mixed generation [SYMBOL]
- exports T: 54 = 54. locals grew: t 431->500, s 101->118, d 4->5, total 621->729 [MEASURED]
- cosmix_/cosl_ counts: 10/11 = 10/11 identical both builds [SYMBOL]. [INFERRED strong]: not new with LZMESH, reference-only per R3.23/R3.24.

## D2 table bytes — programmatic cmp, file offsets via python3 (R3.22)

- 26.5 __TEXT,__const addr 0x5b160 off 373088 sz 485569. 27.0 addr 0x65590 off 415120 sz 487057 [MEASURED]
- offsets: 265 rep/4/8/maxD = 504940/504956/504972/505024. 270 = 415164/415180/415196/415248 [MEASURED]
- rep 16B: EQUAL. `00 11 12 12 14 14 12 15 18 12 14 16 18 1a 1c 1e` [MEASURED]
- rep4 16B: EQUAL. `00 05 06 06 08 05 06 07 08 09 0a 0b 0c 0d 0e 0f` [MEASURED]
- rep8 52B: EQUAL. 16B head `00 09 0a 09 0c 0a 0c 0e 10 09 0a 0b 0c 0d 0e 0f` + 9x u32le 1 [MEASURED]
- maxD first 28B: EQUAL. `00*12 00 10 00 00 | 00 00 01 00 | 00 00 10 00 | 00 00 00 80` = u32le [0,0,0,4096,65536,1048576,0x80000000] [MEASURED]
- 72B windows diverge at byte 32 (bytes 28-31 `00 00 00 00` coincide across different neighbors) [MEASURED]
- next-symbol: 265 maxD sz72 -> _kLSymbolVBits; 270 maxD sz28 -> _kBrotliInsBase. Different __const layout order [SYMBOL]
- [INFERRED moderate]: true maxDistance extent <=28B, stable. 72-vs-28 + tails = neighbor bleed (265 tail doubles, 270 tail Brotli u32s), NOT table change. Use-site extent needs MshFilterMatch disasm — out of scope, do not overclaim.
- spacing invariant: rep->rep4 +16, rep4->rep8 +16, rep8->maxD +52 in BOTH builds [MEASURED]

## D3 per-clause hold (this gap's clauses only)

- C1 T-2 acquirable via ramdisk Erase DMG: HOLDS (both DMG variants mapped; Erase fetched+mounted) [MEASURED]
- C2 27.0 device codec named Msh with 4 named tables: HOLDS [SYMBOL]
- C3 Pal->Msh tables stable: HOLDS 16+16+52+28 bytes equal [MEASURED]
- C4 maxDistance corroborates >=16MiB window: OPEN — 28B prefix parses as u32 ladder to 0x80000000-tagged tail, not a direct window scalar read; needs use-site analysis [INFERRED weak]
- C5 behavioural equality sim-vs-device: OPEN — static only; needs R3.41 differential probes [MEASURED]

## D4 method notes / traps hit

- M1 mental hex arithmetic produced 768B-low offsets (zeros dump). Caught by sanity (all-zero "table"), redone in python3. Same bug class as R3.22 awk strtonum [MEASURED]
- M2 quoted glob `ls "$GAP/*.dylib"` fails while file exists — quoting, not absence [MEASURED]
- M3 F1 grep `t _` counts 430 vs awk 431 — 431st is `vec_table` (no underscore) [MEASURED]
- M4 F3 prefix-grep counts 81 not 79 — pattern also matches .map/suffixed files; 82 entries + 2.3G + 0 symbols files all nominal [MEASURED]
