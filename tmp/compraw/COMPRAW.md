# COMPRAW — COMP-vs-RAW positional marginality probe (AM3C U8 gap-close)

Style: terse fragments. 215 encodes, 0 match fail, 0 walk fail, 0 encode-zero.
Harness: compraw_enc.c (dlopen TARGET_DYLIB + dlsym, no link-time compression).
Dylib: /usr/lib/libcompression.dylib via dyld cache (on-disk file absent).
Scratch: dec 65536, enc 1388428 (e05) every cell.
Input: TOTAL 8192B. Sea rand seed 0xC0FFEE (Random.getrandbits/8) unless noted.
Island default: 'A'×N at pos P (replace, total stays 8192). Level default e05.
Verdict def: single-block stream tags RE=RAW (enc always 8198=n+6), CE=COMP.
ALL 215 cells single-block. No multi-block anywhere (S1 max ~8190 < B0 16384).

## (a) pos sweep: 300B A-island, rand sea, e05 — ALL COMP, premise NOT reproduced

| pos | enc | tags | footer |
|---|---|---|---|
| 0 | 7925 | CE | 0x0000 t2 l10 L7893 d0 |
| 500 | 7930 | CE | 0x0000 t2 l15 L7893 d0 |
| 1000 | 7932 | CE | 0x0000 t2 l15 L7895 d0 |
| 1500 | 7933 | CE | 0x0000 t2 l15 L7896 d0 |
| 2000 | 7936 | CE | 0x0000 t2 l15 L7899 d0 |
| 3000 | 7941 | CE | 0x0000 t2 l15 L7904 d0 |
| 4000 | 7941 | CE | 0x0000 t2 l15 L7904 d0 |
| 6000 | 7938 | CE | 0x0000 t2 l15 L7901 d0 |
Spread 16B (7925..7941). Margin to RAW ≥257B. Pos cannot flip. Baselines: pure-rand RAW 8198;
pure-zeros COMP 27; pure-text COMP 167.

Same sweep at e00 (logs2): ALL COMP, enc 8182..8185, footer 0x000a t1 l5 L8192 d0 all 8.
Margin 13..16B. Still no flip. Spread 3B only (Huffman, no matches).

## (b) size sweep pos2000 rand e05 {100,200,300,500,1000} — ALL COMP

| sz | enc | footer |
|---|---|---|
| 100 | 8132 | 0x0000 t2 l11 L8099 d0 |
| 200 | 8032 | 0x0000 t2 l11 L7999 d0 |
| 300 | 7936 | 0x0000 t2 l15 L7899 d0 |
| 500 | 7745 | 0x0200 t3 l20 L7696 d1 |
| 1000 | 7236 | 0x0000 t2 l15 L7199 d0 |
No threshold in 100..500. True threshold far below (see e).

## (c) sea effect pos2000 300B e05 — same verdict (COMP), sizes differ wildly

| sea | enc | footer |
|---|---|---|
| rand | 7936 | 0x0000 t2 l15 L7899 d0 |
| zeros | 41 | 0x0000 t3 l15 L3 d0 |
| text | 190 | 0x0002 t16 l27 L122 d15 |
Verdict same. Sea dominates size. At threshold size (A40@2000): zeros 37 (t3 l11 L3 d0),
text 184 (t16 l24 L122 d13) — still COMP; threshold flicker is rand-sea-only phenomenon.

## (d) level effect

300B@2000 rand: e00 COMP 8182 (0x000a t1 l5 L8192); e01=e05=e09 COMP 7936 byte-identical
sha841fdc6a83117113 (0x0000 t2 l15 L7899). L1/L5/L9 same bytes. L0 same verdict, diff encoding.
A40@2000 (threshold): e00 RAW 8198; e01=e05=e09 COMP 8192 byte-identical sha9c0d918e2b8c0442.
Level splits verdict ONLY at threshold sizes (e00 needs ~7x bigger island: 274 vs 39).

## (e) boundary rule — premise ranges wrong, phenomenon real at threshold

### e05 size threshold at pos2000 (A-island): EXACT 38|39
31..38 RAW (8198); 39 COMP 8193 (fo 8182 t2 l11 L8160); 40 COMP 8192.
Note sz39: blen 8192 == ds, kept COMP. Gate = fo<ds (8182<8192) + stream ≤ n+6 (8193<8198).
Second-level fallback compares vs raw-form size, not vs n. match=1 exact=1.

### e00 size threshold at pos2000: EXACT 273|274
≤273 RAW; 274 COMP 8193; 275 COMP 8192; 280 COMP 8191; 300 COMP 8182. Footer 0x000a always.

### pos flip: NO single boundary — verdict flickers (non-monotonic)
A40 e05 dense: 2000 C,2050 C,2100 R,2150 C,2200 C,2250 C,2300 C,2350 C,2400 R,2450 C,
2500 R,3000 R,4000 R,4100 C,4200 R,4300 R,4400 R,4500 C,4600 R,4700 R,4800 C,4900 C,
5000 C,5100 C,5200 C,5300 R,5400 R,5500 C,5600 R,5700 C,5800 R,5900 R,6000 R,7000 R,7800 R.
A38 std grid: C C C C R R R R at 0/500/1000/1500/2000/3000/4000/6000 — MATCHES premise
pattern (COMP@0/1000, RAW@2000/4000) at size 38, not 300. Dense 1500..2500: C C C R C R R R R R R.
A39 std: C C C C C R R R. Dense 2000..3000: C R R C C C R R R C R.
Bisection ill-posed: ≥3 transitions per size, direction alternates.

### e00 threshold flicker is seed-driven too
A275 e00 across 8 seeds: COMP 2/8 (seeds 2, c0ffee; enc 8191/8192), RAW 6/8.
A280 e00 std possweep: ALL COMP (8190..8193). e00 jitter source = Huffman table (±7B
across seeds, ±3B across pos — multiset changes as island displaces diff sea bytes).
e05 300B across 6 seeds: enc IDENTICAL 7936 all — sea contributes zero matches; jitter
source is parse-local (adjacent bytes), not sea-global.

## Mechanism

COMP-candidate (all-RAW-modes cells): enc = lit + len + 22. Observed lit 8153..8160 (Δ7),
len ∈ {6,7,11} (Δ5). Total jitter ~17B straddles gate fo<ds (COMP) vs RAW.
- lit ±7: backward-extension (up to 7B per 02 S5.8) + lazy/terminator choices keyed on sea
  bytes adjacent to island → salt-and-pepper in pos. Range exactly 7 = max extension.
- len steps: literal-run escape 1B vs 5B at run≈258 (pos≈258: l11→l7; pos0: l6 single-run).
- NOT block-budget splits: every cell 1 block, S1 « 16384. NOT sea-match noise: 6-seed
  identical at e05.
- e00: literals-only Huffman; jitter from symbol counts (±7B seed, ±3B pos).

## Block-type bytes (specimens, head16 hex)

- RAW pure-rand: `00 00 20 00 00 f5 95 9e 2c 04 1f a9 6d 30 4c c4` (tag00 ds8192 + verbatim, END ff)
- COMP e05 300B: `01 00 20 00 00 f5 1e f5 1e f5 95 9e 2c 04 1f a9` (bo=fo=0x1ef5, empty bitstream)
- COMP e00 300B: `01 00 20 00 00 0f 00 eb 1f c0 ff fc 1f 00 00 00` (bo15 fo8171, Huffman lanes)
- COMP e05 sz39: bo=fo=8182, flags 0x0000 t2 l11 L8160 d0, blen 8192, END ff.

## Premise verdict (AM3C U8: 300B COMP@0/1000 RAW@2000/4000)

NOT reproduced at 300B under any tested axis: pos 8/8 COMP (e05 spread 16B, e00 spread 3B),
sizes 100..1000 all COMP, seas rand/zeros/text all COMP, levels e00/e01/e05/e09 all COMP,
seeds 6/6 identical, island kinds A/AB/ABC/TEXT/COPY/two-run all COMP (enc 7935..8103).
Pattern DOES reproduce at 38B e05 on std grid (C@0/500/1000/1500, R@2000/3000/4000/6000).
Likely premise size wrong (38 vs 300) or premise sea/island unrecoverable from brief.

## Unresolved

1. RAW-cell COMP-attempt size unobservable (encoder discards) — RAW-side distance-to-gate unknown.
2. Exact per-pos lit/len decomposition (which token took backward extension) needs token dump;
   identifiers only inferred from counts (lit range = 7 exactly).
3. e00 threshold pos-flicker untested at exact size 274 (only 275-seeds, 280-pos done).
4. Premise original sea/island/level combo unknown — 300B flip not found; could exist for
   pathological island (e.g. gain ≈10B engineered), not searched further.
5. Second-level gate exact form (total ≤ n+6?) — single data point (8193 kept); no 8194..8202 case seen.

## Artifacts

compraw_enc.c, compraw_enc (dlopen harness), run_grid.py, run_batch2..5.py,
logs/MATRIX.tsv (23), logs2/MATRIX2.tsv (29), logs3/MATRIX3.tsv (47),
logs4/MATRIX4.tsv (62), logs5/MATRIX5.tsv (54). Per-cell .bin/.lz/.log beside each matrix.
Determinism: A40@2000 e05 ×3 sha9c0d918e2b8c0442 identical.

## Script bug note (honest)

run_batch3 planted-"match" island + run_batch2 HALF150 used `bytes(Random(x).getrandbits(8)
for ...)` with re-seeded Random inside genexpr → constant-byte runs, not random. Cells
relabeled: t3_match_* = RUN280(0xCC)+RUN20(0x67) two-run island (all COMP 7918..7928);
weak_HALF150 = A150+X150 two-run (COMP 7935). Conclusions unaffected (all COMP either way);
true random+copy island not probed (expected COMP, gain ~290B, non-marginal).
