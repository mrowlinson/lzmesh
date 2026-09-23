# DEPLOYENC predictions — committed before battery
Date: 2026-09-17. Smoke seen: host+sim265 scr identical (E05 65536/1388428, E00 323468, E01 1372044, E09 8728460, D05 0/0 on 265), 4 enc cells identical (r0 1B ff, r1 7B, r22 23B, r4k_ab 29B), E00-4k 561B, D05/FFFF rc0 on 265. Predictions below for FULL battery (12 raws × E05 + selectors + cross).

## Raws (12)
- r0 empty, r1 1B A, r2 2B AB, r21 21×A (stored), r22 22×A (compressed), r64 64×A
- r4k_ab AB×2048, r4k_zero 4096×00, r4k_rand 4096 pseudo-random, r64k_a 65536×A, r64k_text 65536 text, r256k_text 262144 text (multi-block)

## E: enc bytes 265-vs-host (12 cells E01..E12, 0xE05)
- PREDICT: ALL 12 MATCH (byte-identical). Rationale: rename-only Pal→Msh, scr identical all selectors, smoke 4/4 identical, decode floor byte-exact x6.
- Sizes predicted: r0 1B, r1 7B, r2 8B, r21 27B (5+21+1 raw), r22 23B, r64 ~27B (run), r4k_ab 29B, r4k_zero ~27-30B (run), r4k_rand ~4102B (raw fallback +6), r64k_a ~27B (single run block), r64k_text ~200-400B, r256k multi-block ~1-2KB.
- Falsifier: any DIFF = encoder heuristic/format delta 265→270. Record first-diff offset + walk.

## X: cross-decode (24 cells X01..X24)
- X-HD: host-dec(265-bytes)==raw (12 cells). PREDICT ALL MATCH.
- X-SD: sim265-dec(host-bytes)==raw (12 cells). PREDICT ALL MATCH.
- MOK = decoded==raw memcmp. PREDICT all MOK.
- Rationale: decode floor 265-dec-270 x6 MATCH; symmetric expected; walk sums to input len.

## S: selector bytes 265-vs-host (6 cells S01..S06)
- r4k_ab × E00/E01/E09, r64k_text × E00/E01/E09. PREDICT ALL 6 MATCH.
- Sizes predicted: E00 largest (literals-only, ~500-600B on 4k_ab), E01 mid, E09 smallest-or-equal E05. Monotonic E00>E01>E05>=E09 (per KICKOFF ratios).
- Falsifier: any DIFF = level heuristic moved.

## N: negative controls (6 cells N01..N06)
- N01 265-enc-D05 r1 rc=0. N02 host-enc-D05 r1 rc>0 (supported 27). N03 265-enc-FFFF rc=0. N04 host-enc-FFFF rc=0. N05 265-scr-D05 0/0. N06 host-scr-D05 35424/10907568.
- PREDICT all hold as stated (N01/N03/N04/N05 already smoke-observed; N02/N06 host-observed scr, enc pending).

## Total 48 cells (12+24+6+6). Verdict rule
- ALL MATCH → ENCODE-FLOOR: 26.5 ships 0xE05 encode byte-identical to 27.0; no port needed at 26.5 for encode.
- ANY E/S DIFF but X all MATCH → encode ships-with-delta (dec compatible, bytes differ); port needed only for byte-identity.
- ANY X FAIL → encode/decode asymmetry; record + stop.
