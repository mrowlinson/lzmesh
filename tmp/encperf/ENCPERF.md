# ENCPERF — encode performance + encoder-behavior anatomy (clean-room black-box)

Style: terse fragments. Numbers first. Every cell: bytes + sha + ns + verdict.
Provenance: own harness (`encperf.c`, built here) dlopening Apple
`/usr/lib/libcompression.dylib` on host; `clock_gettime` timing;
`task_threads` sampler on OWN process only. No Apple code read. No LZMESH-doc
search (read allow-list windows only, via read_file). No sibling reads except
CONSISTENCY*.md heads (A, B, B1a, B1b 80-line heads).

Host: macOS 27.0 arm64, hw.physicalcpu=10 hw.logicalcpu=10.
Dylib: /usr/lib/libcompression.dylib (dlopen per process).
Harness: `ep <sel> <in> <out> [trials] [sample]`; 1 untimed warmup + N timed;
min/med/mean/max ns; roundtrip check; opt thread sampler (tight task_threads loop).
Inputs: `gen.py` (6 std + mixed sweep 1K..8M + crowd K + period P + grid base),
`gen2.py` (hunt 19 + rand/text sweeps + mixed seeds). Deterministic seeds noted.
Walk: `walk.py` (S2 container from allowed spec window).

Files here: encperf.c, ep (built), gen.py, gen2.py, walk.py, run_all.py,
run_diff.py, run_grid.py, run_gain2.py, run_follow.py; census.csv, anat.csv,
crowd.csv, hunt.csv, sweeprx.csv, gain2.csv, gain2D.csv; grid.csv; logs/
(census, anat, crowd, hunt, sweeprx, grid, gain2, gain2D, q1, q1b2, q1comp,
hashstep, prefix, prefix2, smallD, thread, thread2, run_*.stdout); out/
(all encoded outputs, names encode sel+input); inputs/ (all inputs).

Caveat: shared 10-core box under concurrent agent load. Small-input ns stable
(+/-10%). Large-input (4M/8M) ns noisy up to 3x run-to-run (verified §c5).
Mins reported; ratios on large inputs carry that noise. No Instrument runs
(codec ops sub-ms..15ms; sampler subsumes).

## (a) LEVEL CENSUS L0..L15 x 6 std — verdict: VALID {E00,E01,E05,E09} only

Trials: 11 (empty/1B/100B/4K), 7 (64Kz), 5 (1Mm). Full cells in census.csv.
sha truncated 16 hex here; full in census.csv `sha_full` + out/census_*.bin.
ns = enc_ns_min (med in parens). walk: R=raw(ds), C(ds/bl/flags/tok/len/lit/dis).

| sel | input | out | sha16 | min(med)ns | rt | escratch | nb | shapes | verdict |
|---|---|---|---|---|---|---|---|---|---|
| E00 | empty | 1 | a8100ae6aa1940d0 | 3000(3000) | 1 | 323468 | 0 | - | VALID |
| E00 | 1B | 7 | 12350ded0afb8066 | 3000(4000) | 1 | 323468 | 1 | R1 | VALID |
| E00 | 100Btext | 106 | 90b5627d02b475fc | 5000(6000) | 1 | 323468 | 1 | R100 | VALID |
| E00 | 4Krand | 4102 | 4c49a5b3792f081b | 11000(12000) | 1 | 323468 | 1 | R4096 | VALID |
| E00 | 64Kzeros | 79 | 8a649a08b4fa1ed2 | 36000(37000) | 1 | 323468 | 3 | C16385/26/f0009/t1n5l16385d0 + C32768/26/same + C16383/26/same | VALID |
| E00 | 1Mmix | 782068 | cc45c230a9725302 | 1081000(1105000) | 1 | 323468 | 19 | C16385/12172/f000a/t1n5l16385d0; C32768/24260/...; C62448/... x16ish; last small | VALID |
| E01 | empty | 1 | a8100ae6aa1940d0 | 12000(13000) | 1 | 1372044 | 0 | - | VALID |
| E01 | 1B | 7 | 12350ded0afb8066 | 13000(13000) | 1 | 1372044 | 1 | R1 | VALID |
| E01 | 100Btext | 74 | b42c0422495c9155 | 15000(16000) | 1 | 1372044 | 1 | C100/73/f0208/t1n2l45d1 | VALID |
| E01 | 4Krand | 4102 | 4c49a5b3792f081b | 26000(27000) | 1 | 1372044 | 1 | R4096 | VALID |
| E01 | 64Kzeros | 27 | 82b7c0e271bf9187 | 27000(28000) | 1 | 1372044 | 1 | C65536/26/f0009/t1n5l1d0 | VALID |
| E01 | 1Mmix | 62352 | efd91b02c6ff5a1c | 324000(379000) | 1 | 1372044 | 3 | C60889/16311/f0490/t25n82l16164d24; C130490/32446/.../t64n181l32214d63; C857197/13594/.../t33n93l13433d33 | VALID |
| E05 | empty | 1 | a8100ae6aa1940d0 | 13000(14000) | 1 | 1388428 | 0 | - | VALID |
| E05 | 1B | 7 | 12350ded0afb8066 | 13000(13000) | 1 | 1388428 | 1 | R1 | VALID |
| E05 | 100Btext | 75 | 451efaab493b8229 | 15000(16000) | 1 | 1388428 | 1 | C100/74/f0000/t2n3l42d2 | VALID |
| E05 | 4Krand | 4102 | 4c49a5b3792f081b | 27000(28000) | 1 | 1388428 | 1 | R4096 | VALID |
| E05 | 64Kzeros | 27 | 82b7c0e271bf9187 | 26000(27000) | 1 | 1388428 | 1 | C65536/26/f0009/t1n5l1d0 | VALID |
| E05 | 1Mmix | 62323 | e1dfe5b640551357 | 525000(590000) | 1 | 1388428 | 3 | C60927/16340/f0080/t24n86l16201d16; C130591/32537/f0490/t58n189l32322d41; C857058/13445/.../t29n97l13297d21 | VALID |
| E09 | empty | 1 | a8100ae6aa1940d0 | 81000(119000) | 1 | 8728460 | 0 | - | VALID |
| E09 | 1B | 7 | 12350ded0afb8066 | 79000(80000) | 1 | 8728460 | 1 | R1 | VALID |
| E09 | 100Btext | 75 | 451efaab493b8229 | 81000(83000) | 1 | 8728460 | 1 | C100/74/f0000/t2n3l42d2 (same as E05) | VALID |
| E09 | 4Krand | 4102 | 4c49a5b3792f081b | 94000(98000) | 1 | 8728460 | 1 | R4096 | VALID |
| E09 | 64Kzeros | 27 | 82b7c0e271bf9187 | 180000(411000) | 1 | 8728460 | 1 | C65536/26/f0009/t1n5l1d0 | VALID |
| E09 | 1Mmix | 62323 | e1dfe5b640551357 | 779000(979000) | 1 | 8728460 | 3 | identical to E05 (all 3 blocks) | VALID |

INVALID (all 6 inputs each; 100B row shown; out files empty sha
e3b0c44298fc1c14): E02,E03,E04,E06,E07,E08,E0A,E0B,E0C,E0D,E0E,E0F:
out=0 enc_ns_min=0 med=0 enc_scratch=0 dec_scratch=0 roundtrip=0.
12/16 reject. dec_scratch VALID = 65536 all 4 sels.
Verdict: API accepts exactly 4 levels; low-byte values 2,3,4,6,7,8,10,11,12,13,14,15
dead (encode 0 + scratch 0, no timing signal, fail-fast, not attempted).

Token-shape notes census: empty -> `ff` all 4 (byte-identical a8100ae6...).
1B/4Krand RAW all 4 (byte-identical across levels: 1B 12350ded..., 4K 4c49a5b...).
100B: E00 RAW(106); E01 1-match COMP(74, tok REPEAT); E05/E09 2-match COMP(75, all RAW modes).
64Kz: E00 3 blocks lits-only (t1 each, lit=ds); E01/E05/E09 single 27B (t1n5l1d0).
1Mmix: E00 19 blocks t1/lit=ds (no matches); E01/E05/E09 3 blocks, E01 splits
(60889/130490/857197) vs E05/E09 (60927/130591/857058), counts differ (E01
t25+64+33=122 vs E05 t24+58+29=111; dist 24+63+33=120 vs 16+41+21=78).

## (f) SELECTOR SHAPES E00/E01 vs E05 (same 6 inputs)

| input | E00 out/ns | E01 out/ns | E05 out/ns | E00vsE05 | E01vsE05 |
|---|---|---|---|---|---|
| empty | 1 / 3000 | 1 / 12000 | 1 / 13000 | IDENT bytes; E00 4.3x faster | IDENT bytes; 1.08x |
| 1B | 7 / 3000 | 7 / 13000 | 7 / 13000 | IDENT; E00 4.3x faster | IDENT; 1.00x |
| 100B | 106 / 5000 | 74 / 15000 | 75 / 15000 | RAW vs COMP; E00 1B bigger (+41%), 3x faster | 74 vs 75 (-1B E01 wins); same time |
| 4Krand | 4102 / 11000 | 4102 / 26000 | 4102 / 27000 | IDENT (all RAW n+6); E00 2.5x faster | IDENT; 1.04x |
| 64Kz | 79 / 36000 | 27 / 27000 | 27 / 26000 | 3blk/79B vs 1blk/27B; E00 2.9x bigger, 1.4x slower | IDENT bytes+shape; 1.04x |
| 1Mmix | 782068 / 1081000 | 62352 / 324000 | 62323 / 525000 | 12.5x bigger; 2.1x slower (19 Huffman-lit blocks vs 3 match blocks) | +29B (+0.05%); E01 1.62x FASTER |

Verdicts: E00 = literals-only + per-substream Huffman/REPEAT/RAW + same block
budget/fallback (t1 terminator blocks, lit=ds, dist=0 everywhere; still emits
COMP when Huffman pays, RAW otherwise). E00 faster only on tiny/incompressible
(fixed overhead 3us vs 13us); SLOWER on compressible (1Mmix 2.1x: 19 blocks of
Huffman lits vs 3 match blocks — match skipping beats literal coding).
E01 vs E05: identical on degenerate/incompressible (empty/1B/4Krand/64Kz);
differ on text/mixed (100B: 1-match vs 2-match parse; 1Mmix: block splits +
fewer tokens at E05 111 vs E01 122, fewer distances 78 vs 120).
E01 faster everywhere measured (1.0-1.6x); E05 pays lazy.
E00 enc_scratch 323468 (no hash tables); E01 1372044; E05 1388428 (+16384 =
+2^14 bytes over E01: lazy/cost tables); E09 8728460 (+7340032 over E05 ~ 7MB:
2^21 hash table + wider search state). Deltas are MEASURED scratch sizes, not
allocations observed — treat widths as hints, not proof.

## (b) L9-vs-L5 FULL DIFF — verdict: IDENTICAL on easy content (48 cases), DIFFER on match-rich (11/19 hunt)

Prior: zero-evidence. Closed: E09==E05 byte-identical on 48/59 comparisons;
differs on 11/19 hunt files (text-words, code, sparse, alpha2..32).
Full cells: hunt.csv + out/hunt_*.bin; shapes in logs/hunt.log.

IDENTICAL (full-sha equal, all blocks): 6 census std + 14 mixed sweeps
(1K..8M) + 17 crowd/period (K1..K4096+rand, P1..P256) + 5 mixed seeds 256K +
alpha64/128/256 64K + text-words 4K/8K/12K (prefix test §d5) = 48 cases.
Includes: empty 1B, 1B 7B, 4Krand 4102B, 64Kz 27B, 1Mmix 62323B,
mixed 8M 62326B, crowd_K4096 32814B, period_P64 2681B (known anomaly shape
shared), alpha256 65542B (single RAW). E09 never differs on: degenerate,
incompressible (RAW fallback), ultra-repetitive (single-match blocks),
or the synthetic mixed/crowd/period families.

DIFFER (all full-sha differ; time ratio E09min/E05min; shapes = first blocks):

| input | E05 out | E09 out | delta | trat59 | E05 nb/shape0 | E09 nb/shape0 | note |
|---|---|---|---|---|---|---|---|
| textwords64K | 12967 | 12953 | -14 | 1.74x | 2; C27965/5696/f0412/t2695n14l465d2643 | 2; C27990/5695/same-flags/t2695n14l465d2643 | same counts blk0, ds +25, bl -1; blk1 differs (t3465v3462) |
| textwords256K | 50718 | 50670 | -48 | 1.04x | 4; C27906/5700/... | 4; C27913/5695/... | all 4 blocks ds/counts shift by ~10-150 |
| code64K | 3659 | 3659 | 0 | 2.36x | 1; C65536/3658/f0492/t1476n1101l754d1411 | 1; C65536/3658/f0492/t1476n1101l753d1411 | SAME SIZE, diff bytes: lit 754v753 (1 lit moved to match) |
| code256K | 14238 | 14232 | -6 | 1.41x | 2; C103473/5779/...l1048... | 2; C103502/5778/...l1049... | ds +29/-29, counts +-1 |
| sparse256K | 253120 | 253116 | -4 | 1.20x | 6; blk4 C64473/62220 | 6; blk4 C64477/62220 | only last 2 blocks differ (ds +4/-4, lit -4) |
| sparse1M | 1005661 | 1005510 | -151 | 1.59x | 18 | 18 | blks 5..17 shift (ds +-30, tok/lit +-2); blks 0..3 identical |
| alpha2_64K | 12084 | 12046 | -38 | 1.59x | 2; C23578/4377/f0492... | 2; C23616/4380/f0492... | ds +38, counts shift ~10-40 |
| alpha4_64K | 20117 | 20126 | +9 REGRESS | 1.45x | 3; C16578/5347/f0412... | 3; C16786/5464/f0412... | E09 9B WORSE; blk splits differ ~200B |
| alpha8_64K | 30352 | 29929 | -423 | 2.26x | 3; C9471/4499/f0412/t2707... | 3; C10012/4726/f0492/t2667... | biggest win; blk0 MODE DIFF f0412 vs f0492 (len RAW vs REPEAT?) + splits |
| alpha16_64K | 38148 | 38008 | -140 | 1.53x | 3; C9876/5744/f0492... | 3; C9928/5729/f0492... | splits + counts (tok 2133v2129, lit 3300v3334) |
| alpha32_64K | 42728 | 42736 | +8 REGRESS | 1.69x | 3; identical blk0/1 splits, blk2 counts t1844v1848 | 3 | E09 8B worse; last-block only |

Token-shape diff summary: never a mode/grammar change (same 4-substream
structure, same flags except alpha8 blk0 f0412->f0492); always small parse
shifts: block splits move 4..200B, tok/lit/dis counts move 1..40, ds moves with
budget. No case of E09 finding matches where E05 emitted RAW (fallback
identical everywhere). code64K proves byte-diff at zero size-delta (lit 754v753).
Sparse1M proves diffs can start mid-stream (blks 0..3 identical, 5..17 differ).

Time ratios E09/E05 (min): hunt range 1.00x (mixed seeds, identical outputs)
to 2.36x (code64K); census 100B 5.4x (81us v 15us), 1Mmix 1.48x (779us v 525us);
mixed sweep 1K 5.0x (85v17us) -> 8M 1.59x (1438v904us); text 8M 1.33x
(702v528us); rand 8M 0.99x (11556v11660us, noise). Rule: E09 overhead ~70us
fixed (§c5) + ~1.0-1.6x variable on compressible; ~1.0x on incompressible
(no matches -> lazy never fires). E09 pays for p+1 full search only when
matches exist. Matches S5.8-step-1-gate behaviorally.

E01-vs-E05 reference (same hunt): differ 16/19 (only alpha128/256 IDENTICAL).
E01 BEATS E05 on: code64K 3592v3659 (-67), code256K 14156v14238 (-82),
alpha2 11590v12084 (-494), alpha4 19705v20117 (-412), alpha8 26256v30352
(-4096!), alpha16 33077v38148 (-5071), alpha32 41142v42728 (-1586),
100B 74v75 (-1). E01 LOSES only on: textwords64K 14127v12967 (+1160),
textwords256K 55287v50718 (+4569), sparse256K 254216v253120 (+1096),
sparse1M 1011902v1005661 (+6241). So E01 wins 9/16 differs, all
low-entropy/structured (code, alpha2..32); loses only on text-words/sparse.
Fast path beats lazy on small alphabets; lazy wins on natural text/sparse.
trat15 (E05/E01): 1.12x (alpha256) .. 4.75x (alpha32). E05 pays most where it
gains least (alpha32: 4.75x slower for 1586B worse). Port MUST note: lazy is
not uniformly better; byte-identity needs exact heuristic incl. its failures.

## (c) TIME ANATOMY per valid level — sweep 1KB..8MB

Full cells: anat.csv (mixed 14 sizes), sweeprx.csv (rand/text 8 sizes).
min = enc_ns_min. perB = min/in_bytes. nb = block count. sha in CSVs.

### (c1) mixed sweep (text/zeros/rand/period 4K-chunk interleave)

| size | E00 out/min/perB/nb | E01 out/min/perB/nb | E05 out/min/perB/nb | E09 out/min/perB/nb |
|---|---|---|---|---|
| 1K | 634/6000/5.86/1 | 78/16000/15.6/1 | 79/17000/16.6/1 | 79/85000/83.0/1 |
| 2K | 1212/7000/3.42/1 | 78/17000/8.30/1 | 79/18000/8.79/1 | 79/88000/43.0/1 |
| 4K | 2370/9000/2.20/1 | 78/20000/4.88/1 | 79/21000/5.13/1 | 79/89000/21.7/1 |
| 8K | 3395/13000/1.59/1 | 86/29000/3.54/1 | 86/29000/3.54/1 | 86/98000/12.0/1 |
| 16K | 12172/25000/1.53/1 | 4472/37000/2.26/1 | 4472/42000/2.56/1 | 4472/115000/7.02/1 |
| 32K | 24325/46000/1.40/2 | 8617/50000/1.53/1 | 8612/52000/1.59/1 | 8612/147000/4.49/1 |
| 64K | 48598/83000/1.27/3 | 16903/84000/1.28/2 | 16898/95000/1.45/2 | 16898/295000/4.50/2 |
| 128K | 97057/152000/1.16/4 | 33421/137000/1.05/2 | 33406/152000/1.16/2 | 33406/317000/2.42/2 |
| 256K | 195270/294000/1.12/6 | 62350/260000/0.99/3 | 62324/277000/1.06/3 | 62324/483000/1.84/3 |
| 512K | 390521/647000/1.23/10 | 62350/287000/0.55/3 | 62325/333000/0.64/3 | 62325/448000/0.85/3 |
| 1M | 782068/1094000/1.04/19 | 62352/280000/0.27/3 | 62323/356000/0.34/3 | 62323/420000/0.40/3 |
| 2M | 1563776/2917000/1.39/35 | 62353/349000/0.17/3 | 62325/565000/0.27/3 | 62325/625000/0.30/3 |
| 4M | 3130674/6094000/1.45/69 | 62353/490000/0.12/3 | 62326/580000/0.14/3 | 62326/998000/0.24/3 |
| 8M | 6263036/8766000/1.05/136 | 62353/754000/0.09/3 | 62326/904000/0.11/3 | 62326/1438000/0.17/3 |

Mixed notes: E00 out grows linearly (ratio ~0.75, nb 1..136 by budget);
E01/E05/E09 out FLAT ~62.3KB for 256K..8M inputs (nb=3; randpool 64K repeats
-> long matches; matches span MBs). perB: E00 flat ~1.0-1.6 (linear);
E01/E05/E09 perB collapses 16.6->0.09 (SUBLINEAR: match skip-ahead; cost per
token not per byte). No superlinear limb; no sharp knee except fixed-overhead
amortization (1K->8K perB drops 3-7x) and block-count steps (nb 1->2 at 64K,
2->3 at 256K, visible as out jumps, no time discontinuity).

### (c2) rand sweep (incompressible; all levels single RAW n+6)

| size | E00 min/perB | E01 min/perB | E05 min/perB | E09 min/perB | out (all) |
|---|---|---|---|---|---|
| 1K | 9000/8.79 | 21000/20.5 | 22000/21.5 | 100000/97.7 | 1030 |
| 4K | 11000/2.69 | 25000/6.10 | 27000/6.59 | 95000/23.2 | 4102 |
| 16K | 22000/1.34 | 40000/2.44 | 40000/2.44 | 119000/7.26 | 16390 |
| 64K | 74000/1.13 | 96000/1.46 | 106000/1.62 | 247000/3.77 | 65542 |
| 256K | 299000/1.14 | 315000/1.20 | 343000/1.31 | 446000/1.70 | 262150 |
| 1M | 1051000/1.00 | 1146000/1.09 | 1215000/1.16 | 1329000/1.27 | 1048582 |
| 4M | 4914000/1.17 | 5401000/1.29 | 6386000/1.52 | 6076000/1.45 | 4194310 |
| 8M | 11964000/1.43 | 13142000/1.57 | 11660000/1.39 | 11556000/1.38 | 8388614 |

Rand = worst-case path (hash every position, all miss, RAW fallback).
Linear ~1.0-1.6ns/B all levels; E00 fastest (no hash), E09 slowest small
(fixed overhead) but ties large (hash-miss cost dominates equally).
4M->8M ratios (same-run): E00 2.43x, E01 2.43x?? — see (c5): NOT reproduced,
noise.

### (c3) text sweep (pangram repeat; E01/E05/E09 single 78/79B block all sizes)

| size | E00 out/min/perB/nb | E01 min/perB | E05 min/perB | E09 min/perB | E01/E05/E09 out |
|---|---|---|---|---|---|
| 1K | 634/6000/5.86/1 | 16000/15.6 | 17000/16.6 | 85000/83.0 | 78/79/79 |
| 4K | 2370/9000/2.20/1 | 21000/5.13 | 21000/5.13 | 91000/22.2 | 78/79/79 |
| 16K | 9300/20000/1.22/1 | 25000/1.53 | 25000/1.53 | 108000/6.59 | 78/79/79 |
| 64K | 37138/68000/1.04/3 | 28000/0.43 | 29000/0.44 | 243000/3.71 | 78/79/79 |
| 256K | 148186/254000/0.97/6 | 40000/0.15 | 41000/0.16 | 173000/0.66 | 78/79/79 |
| 1M | 592435/949000/0.91/19 | 86000/0.08 | 85000/0.08 | 314000/0.30 | 78/79/79 |
| 4M | 2369355/4411000/1.05/69 | 315000/0.08 | 275000/0.07 | 601000/0.14 | 78/79/79 |
| 8M | 4738593/9910000/1.18/136 | 505000/0.06 | 528000/0.06 | 702000/0.08 | 78/79/79 |

Text: E00 linear (0.56 ratio literals); E01/E05/E09 one block to 8MB
(ds=8M, single huge match) — sublinear extreme (0.06ns/B = skip-ahead;
8MB encoded in ~0.5ms). E09/E05 8M text 1.33x.

### (c4) knees

K1 fixed-overhead knee: perB drops 4-7x from 1K to 16K all levels/families
(E05 mixed 16.6->2.56; E09 rand 97.7->7.26). Cause: per-call fixed cost
(E00 ~3us, E01/E05 ~13us, E09 ~80us, §c5) amortized. No content knee.
K2 block-count steps (mixed 64K nb1->2, 256K nb2->3): out jumps, time smooth
(no discontinuity in min slope). Budget-driven, not size-driven.
K3 content knees (mixed 8K->16K out 86->4472: first rand chunk enters;
E00 8K->16K 3395->12172): content, not algorithm.
No hash-table-size knee detected 1K..8M (prefix test §d5: first-block
byte-identical across 32K/48K/64K/80K totals at E05 AND E09 despite
hash_bits 20v21 boundary at 64K for E09).

### (c5) superlinear limbs — verdict: NONE beyond machine noise

Claim candidate: rand 4M->8M 2.43x (E00), 2.43x?? (E01) in sweep run.
Retest 3 runs (5 trials min, same files): E00 4M: 4384000/13215000/6293000;
E00 8M: 16120000/17219000/11771000; E01 4M: 9636000/6361000/8030000; E01 8M:
19953000/10984000/20678000. Run-to-run 3x (4.3ms..13.2ms same file) — box
noise (concurrent agents) dominates. Within-run ratios 1.3x..3.7x random.
E05/E09 sweep 4M->8M 1.83x/1.90x (sub-2x). Verdict: NO supportable
superlinear limb; rand path linear ~1.0-1.6ns/B; report ranges not points
for >=4M inputs.

### (c6) fixed overheads (stable, 11 trials min)

empty/1B/100B/4K E09: 82000/83000/85000/95000 (verify rerun; census
81000/79000/81000/94000 agree). E05 census: 13000/13000/15000/27000. E01:
12000/13000/15000/26000. E00: 3000/3000/5000/11000.
Overhead ladder: E00 ~3us, E01 ~12us, E05 ~13us (+1us lazy init),
E09 ~82us (+69us: big-table alloc/setup). E09 overhead constant to 4K
(+13us for 4K Rand hashing). 64Kzeros E09 noisy 180000/411000 (min/med) —
single 27B output; timer fine, box noise on first-touch? noted, not chased.

## (d) FINDER/HASH inference (behavioral) — Q1-skip, chains, min-match, backext, rep slots

### (d1) crowding families 256KB (K distinct 8B words round-robin; K=rand ~32K distinct)

Full cells: crowd.csv. min ns, perB, out bytes. E09==E05 bytes all 10 rows.

| input | E00 out/min | E01 out/min/perB | E05 out/min/perB | E09 out/min/perB |
|---|---|---|---|---|
| K1 | 98644/253000 | 36/37000/0.14 | 36/44000/0.17 | 36/191000/0.73 |
| K2 | 127342/254000 | 49/40000/0.15 | 49/39000/0.15 | 49/180000/0.69 |
| K4 | 156096/255000 | 65/39000/0.15 | 65/44000/0.17 | 65/187000/0.71 |
| K8 | 183297/266000 | 97/42000/0.16 | 97/43000/0.16 | 97/185000/0.71 |
| K16 | 210491/264000 | 161/43000/0.16 | 161/42000/0.16 | 161/185000/0.71 |
| K64 | 249012/270000 | 550/42000/0.16 | 550/42000/0.16 | 550/180000/0.69 |
| K256 | 260858/307000 | 2092/43000/0.16 | 2092/48000/0.18 | 2092/177000/0.68 |
| K1024 | 262150/275000 | 8252/48000/0.18 | 8252/48000/0.18 | 8252/180000/0.69 |
| K4096 | 262150/275000 | 32814/73000/0.28 | 32814/78000/0.30 | 32814/201000/0.77 |
| rand | 262150/264000 | 262150/304000/1.16 | 262150/328000/1.25 | 262150/440000/1.68 |

E00 (no-hash control): time FLAT 253-307us across K (content-independent;
proves crowd time variation at E01/E05/E09 is hash-driven). E00 out grows
K1->K256 (98K->261K) then caps at RAW (262150 = n+6; K1024+ incompressible
to literals-only Huffman).
E01/E05: time FLAT 37-48us K1..K1024, step at K4096 (73/78us), jump at rand
(304/328us, 8.2x/7.5x over K1). MORE collisions = FASTER. No chain penalty:
worst-case crowding (K1: every 8B word identical, 32K repeats) is the
FASTEST, not slowest. Cost driver = lookup COUNT (matches skip ahead; K1
~1-2 tokens vs rand ~32K lookups all-miss + RAW fallback), not chain depth.
E09: K1..K1024 flat 177-191us, K4096 201us, rand 440us (2.3x over K1).
E09/E05 ratio: K1 4.3x (191v44us), rand 1.34x (440v328us). E09 overhead
concentrated where matches exist (p+1 full search fires per match);
vanishes on miss-everywhere (S5.8 step-1 gate: no match -> skip lazy).
E01/E05 ratio: K1 0.84x (37v44us, E01 faster); rand 1.08x
(304v328us). Lazy + 3-hash cost small (8-19%) on these shapes.

### (d2) period families 256KB (P1..P256)

| input | E00 out/min | E01 out/min | E05 out/min | E09 out/min |
|---|---|---|---|---|
| P1 | 157/133000 | 27/39000 | 27/39000 | 27/174000 |
| P2 | 33049/258000 | 29/38000 | 29/42000 | 29/179000 |
| P4 | 65831/249000 | 32/38000 | 32/40000 | 32/184000 |
| P8 | 98611/251000 | 36/38000 | 36/41000 | 36/175000 |
| P16 | 131388/317000 | 49/39000 | 49/41000 | 49/171000 |
| P64 | 154949/246000 | 67/39000 | 2681/96000 | 2681/222000 |
| P256 | 156479/257000 | 67/40000 | 722/52000 | 722/184000 |

E01 flat 38-40us all P (out 27..67B, 1 block). E05/E09: P64 anomaly 2681B
(2 blocks, t2047?) 96us/222us; P256 722B 52us/184us — reproduces known
period64 fragmentation (E01 67B constant vs E05 growing). E05/E09 identical
bytes all 7 rows. E00 P1 fast 133us (single-distinct REPEAT) vs P2+ ~250us.
Verdict: period>=64 at E05/E09 fragments (block split + many tokens);
E01 immune (single-probe parse doesn't fragment). Port MUST reproduce
fragmentation exactly (block splits move with parse).

### (d3) gain2 min-match grid — verdict: fresh threshold L=9 ALL levels, +1B/B slope, cost 8B

Method: base0 = rand4K+zeros4K (COMP at all levels: E00 5180, E01/E05/E09
4139, 1 block) + append L copy of base0[100:100+L] (D=8092, unique src).
gain = L - (out_ext - out_base). Full: gain2.csv. Base refs: E01/E05/E09
out=4139 each (byte-identical? sha logged; shapes 1 COMP block).

| L | 1|2|3|4|5|6|7|8|9|10|11|12|14|16|20|24|32|40|64|128 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gain E01 | -1|-1|-2|-2|-2|-2|-2|-2|+1|+2|+3|+4|+6|+8|+12|+16|+24|+31|+55|+119 |
| gain E05 | -1|-1|-2|-2|-2|-2|-2|-2|+1|+2|+3|+4|+6|+8|+12|+16|+24|+31|+55|+119 |
| gain E09 | -1|-1|-2|-2|-2|-2|-2|-2|+1|+2|+3|+4|+6|+8|+12|+16|+24|+31|+55|+119 |

IDENTICAL all 3 levels all 20 L. Step at 9: L<=8 gain<=0 (lits cheaper),
L=9 +1, slope +1/B (L128 +119 = 128-9). Match cost 8B (L9: 9-8=1).
L32 gain 24 = 32-8 (code 30, no escape); L40 gain 31 = 40-9 (code 38 > 31,
+1 length-escape byte); L64 55 = 64-9; L128 119 = 128-9. Confirms:
new-dist len_short escape at code 31 (L33) costs exactly 1B; token+distance
base cost 8B at D8092. Q: is threshold 9 = min-match-9 (parser) or cost
crossover? Both: L8 COULD be coded (format min 2) but costs 8B to save 8B
(gain -2 with table effects) -> parser rejects; L9 saves 9B for 8B -> takes.
Threshold is cost-driven AND equals 9 (hash8/lookahead9 per S3.9.c notes;
consistent, not separately proven here).
Naive grid (single plant in 64K RANDOM base, grid.csv) confounded: base is
RAW (65542), plants L<=64 give gain 0 (COMP attempt still loses to RAW);
only L128+/D32768 (gain 53/181) overcome fallback overhead. Lesson: measure
marginal matches on COMP bases only. Naive-grid cells retained in grid.csv
(486 cells, all levels identical gains — fallback identical too).

### (d4) distance-cost sweep L=32 — verdict: gain 24 flat D=64..266K, 23 at 1M (suffix +8 bits = +1B)

Full: gain2D.csv. Dreal 8092 (x5, method floor, §follow), 20380, 69532,
266140: gain 24 all levels. Dreal 1052572: gain 23 all levels.
D8092: v=8099, sb=9. D1052572: v=1052579, sb=17. +8 suffix bits = +1B out.
Confirms S3.11 suffix_bits = floor(log2(d+7))-3 behaviorally (byte
granularity). No level difference (distance coding level-independent).
Small-D (crafted uniq, §follow): D64/256/1024/2048: E01 gain 27, E05/E09
gain 29. D4096: E01 23, E05/E09 29. Small-D gains EXCEED D8092 (24) ->
backward extension absorbs preceding zeros (byte-before equal, S5.8 step 2):
E05/E09 +5 (29v24), E01 +3 (27v24). D4096 splits E01 23v29 (E05 cheaper by
6B: rep-slot>0 (E05 checks 3 rep slots, E01 only rep0?) or backext E01 lacks).
D1/D8 L32 untestable via plant (D<L = run/periodic by construction; covered
by P1/P8 families: 27B/36B). Cells: logs/smallD.log (bytes+sha+ns per cell
in out/fD_*.bin + ep reruns).

### (d5) Q1 probes — verdicts: shift null; p+1 competition null (E01 defers to p+1 too); backext supported

Q1a shift (16K rand + 32B plant shifted 0..3, §grid): all out=16390 (n+6
RAW) all levels all shifts; sha differs per shift (content) but sizes
identical. Null (RAW confound) — redone on COMP bases below where possible.
Q1b TRUE competition (crafted overlap: 41B tail = X+P with 20B match at p
(srcA) + 40B match at p+1 (srcB), 3 trials, COMP base): A20->d9, B40->d9,
BOTH41->d10 at ALL levels ALL trials (d = out-base, base 4139).
E01 takes B at p+1 TOO (else d18 = 9+9 for two matches). Supports S5.8 step 6
"single hash probe otherwise" INCLUDES L1: E01 probes p+1 (single) and takes
the longer match. "No lazy" (S5.7.c) overstates: E01 lacks the COST MODEL
(steps 4-5,7 penalties?) but still defers to a longer p+1 match found by
single probe. Distinguishing E01-vs-E05 lazy test needs a case where single
probe MISSES the p+1 match but full search FINDS it (hash-collision masking
at p+1) — not constructed here (OPEN, §unresolved U2).
Q1c p+2: same null pattern on rand base (all RAW 16390); COMP-base p+2
penalty (+8) untested (OPEN U3).
Q1d backext on rand base: null (RAW). Backext evidence instead from (d4)
small-D gains (E05/E09 +5 over D8092 where byte-before equal; E01 +3
partial) + hunt code64K lit 754v753 (1 lit absorbed into match at E09? or
moved). Direct backext byte-proof (7B absorption counting) OPEN U4.

### (d6) hash-size / total-size effect — verdict: NO effect 32K..80K at E05/E09 (prefix-causal holds)

Text-words prefixes 4K/8K/12K/16K single-block (ds=n trivially differs):
E05vsE09 identical to 12K, differ at 16K (3450v3447, -3 E09).
Multi-block prefix test (same 7-seed text-words, first-block compare):
E05 fb(32K)=fb(48K)=fb(64K)=fb(80K) byte-identical (ds27965/bl5696/f0412/
t2695n14l465d2643, sha e840edcb...); E09 fb identical across 4 totals
(ds27990/bl5695/same-counts, sha 4ee7bec9...). 32K (hash_bits 20) vs 64K
(21) at E09 straddles the S5.7.d step — NO byte difference. Prefix-causality
holds across the predicted hash-step boundary. OF-08 (hash_bits size effect)
un-triggered here: either table always big enough on this content (no
collision evicts a taken match) or size formula inactive. E05 fb != E09 fb
(levels differ from block 0: ds 27965v27990 — hash WIDTH 2^18v2^21 and/or
p+1 search differ immediately). Text-size steps 4095/6/7..131071/2 (§hashstep):
out flat 78/79B single block all n, no discontinuity (content too
compressible — single match, hash-insensitive). Cells: logs/prefix*.log,
logs/hashstep.log, out/pm_* + out/hs_*.

### (d7) chain/probe timing side-channel — verdict: NO chain penalty; cost = lookup count + lazy gating

Evidence: (1) crowd time DECREASES with collision density (K1 37-44us vs
rand 304-328us E01/E05; E09 191us vs 440us) — max collisions fastest.
A chain-walking finder would slow on K1; observed opposite. Finder is
~single-probe/early-exit per position (or chains capped ~1-2 with negligible
walk). (2) E00 control flat (253-307us) proves variation is finder-driven.
(3) E09/E05 ratio 4.3x on K1 (matches everywhere -> p+1 search always fires)
vs 1.34x on rand (no matches -> lazy gated off) — lazy cost gated by match
presence (S5.8 step 1). (4) E01/E05 1.08-1.19x on crowd (extra probes cheap).
(5) rand perB ~1.1-1.6ns linear = hash-miss + insert cost per position (~4-6
cycles/B? ~1.2ns/B @3.5GHz ~ 4 cycles/B — plausible for hash+store+loop).
Unresolved: exact chain cap / probe count (needs collision-forced buckets
with FIXED match count — hard blind; U5); hash width/function (table sizes
from scratch deltas only, hints).

## (e) THREADING — verdict: SINGLE-THREADED encode+decode; no scaling; no hw correlation

Method: task_threads sampler (own process) during one encode + one decode per
cell; baseline (no codec) = 1 thread (main); with sampler = 2. maxEnc/maxDec
= max observed incl. sampler. Cells: logs/thread.log, logs/thread2.log.

| input | sel | out | enc_min | dec_ns | base | maxEnc | maxDec |
|---|---|---|---|---|---|---|---|
| 1Mmix | E01 | 62352 | 787000 | 148000 | 1 | 2 | 2 |
| 1Mmix | E05 | 62323 | 470000 | 63000 | 1 | 2 | 2 |
| 1Mmix | E09 | 62323 | 885000 | 100000 | 1 | 2 | 2 |
| 4Mmix | E01 | 62353 | 738000 | 156000 | 1 | 2 | 3* |
| 4Mmix | E05 | 62326 | 633000 | 191000 | 1 | 2 | 2 |
| 4Mmix | E09 | 62326 | 973000 | 196000 | 1 | 2 | 2 |
| 8Mmix | E01 | 62353 | 1127000 | 623000 | 1 | 2 | 2 |
| 8Mmix | E05 | 62326 | 1195000 | 300000 | 1 | 2 | 2 |
| 8Mmix | E09 | 62326 | 1077000 | 419000 | 1 | 2 | 3* |
| 8Mtext | E01 | 78 | 736000 | 976000 | 1 | 2 | 2 |
| 8Mtext | E05 | 79 | 511000 | 807000 | 1 | 2 | 2 |
| 8Mtext | E09 | 79 | 668000 | 856000 | 1 | 2 | 2 |
| 8Mrnd | E01 | 8388614 | 14735000 | 198000 | 1 | 2 | 2 |
| 8Mrnd | E05 | 8388614 | 11915000 | 230000 | 1 | 2 | 2 |
| 8Mrnd | E09 | 8388614 | 15735000 | 186000 | 1 | 2 | 2 |

Retest: 8Mmix x6 reps x3 sels (18 cells): maxEnc 2/18 (18/18 at baseline),
maxDec 2 in 15/18, 3 in 1/18 (rep2 E09), 0 in 2/18 (too-fast-to-sample,
sampler never scheduled before flag clear). Empty control x3: maxEnc 2,2,2;
maxDec 0,2,3 (3 occurs with ~1us no-op decode -> independent of codec load).
Totals: maxEnc=2 in 39/39 encode samples (15 + 18 + 6 empty/misc); maxDec=2
in 33/39, 3 in 4/39, 0 in 2/39 (fast path).
*maxDec=3 (4 events, levels/inputs scattered: 4Mmix-E01, 8Mmix-E09 x2,
empty-E05): transient system thread (GCD/malloc helper), NOT codec workers —
a worker pool would appear consistently on large inputs and scale with size;
observed 10% randomly incl. on empty. Sampler + sleep-less control (empty)
proves 3 arises without codec work.
Scaling vs size: 1M->8M maxEnc flat 2 (no new threads at any size).
hw correlation: hw.physicalcpu=10; codec uses 1 (main) at all sizes/levels.
_get_default_nthreads caller (known symbol, not probed here): no observable
effect — thread count never exceeds baseline+sampler. If it sizes a pool,
pool is 1 or gated off for these shapes/sizes. No evidence of multi-threaded
encode OR decode on 8MB at any level.
Decode times (ns, single-threaded memcpy/expand): 8Mmix 300K-623K
(13-28GB/s expand of 62KB -> 8MB via huge matches); 8Mtext 807K-976K
(8-10GB/s single-match run); 8Mrnd 186K-230K (36-45GB/s RAW copy).
Encode 8Mrnd 12-16ms vs 8Mmix ~1ms vs 8Mtext ~0.5-0.7ms (hash-miss path 20x
the skip-ahead path).

## (g) PORT MUSTs (encoder behavior + speed drivers)

Per-level algorithm-shape verdicts (what a byte-identical port encoder MUST
do; what drives speed). Evidence pointers to sections above.

- E00 MUST: no match finding (hash tables absent; 323468 scratch); cut blocks
  by budget only (B0 16384/B1 32768/Bmax 62448 visible in 64Kz splits
  16385/32768/16383 and 1Mmix 19 blocks); per-substream mode select
  (REPEAT single-distinct e.g. zeros lits; Huffman lits when pays; RAW else +
  RAW fallback when COMP loses: 100B text -> R100); t1 terminator blocks with
  lit=ds, dist=0. Speed: Huffman lit coding dominates (1Mmix 2.1x SLOWER than
  E05!); tiny fixed cost 3us. Port driver: lit entropy coding + budget loop.
- E01 MUST: rep0 2B check + single hash probe per position; p+1 single probe
  with defer-to-longer (d5: takes B40 at p+1 over A20 at p, same as E05);
  NO cost model (differs from E05 on text/sparse by +1K..+6K; BEATS E05 on
  code/alpha by -67..-5071 — MUST reproduce both the wins and losses);
  fresh threshold L9 cost-driven (d3 identical to E05/E09); new-dist escape
  31 +1B (d3); distance suffix S3.11 (d4, level-independent); block budget +
  RAW fallback identical to E05 (all fallback cells identical). Rep slots
  >0 NOT checked (d4 D4096: E01 gain 23 vs E05 29 — MUST reproduce miss).
  Backext: partial/absent (d4: E01 +3 vs E05 +5). Speed: fastest match level
  (1.0-1.6x over E05); rand 1.1-1.6ns/B; skip-ahead sublinear on matches.
  Port driver: single-probe hash + no-lazy parse.
- E05 MUST: 3 rep slots + 3 hashes + lazy chooser (S5.8 shape); cost model
  with distance-bit cost + p+1/p+2 penalties (exact constants NOT re-derived
  here — hunt diffs vs E01/E09 constrain but don't pin; port from spec S5.8
  + S6 procedure); backext up to 7B (d4 +5); L9 threshold + escape costs
  (d3); budget + fallback (identical cells everywhere); fragmentation on
  period>=64 (d2: P64 2681B 2 blocks — MUST split same way); E01-divergence
  map (b: wins text/sparse, loses code/alpha — all MUST match byte-exact).
  Speed: lazy ~1.1-1.6x over E01 on compressible, ~1.0x on random (gated);
  fixed 13us. Port driver: lazy evaluation frequency (= match frequency).
- E09 MUST: E05 + full hashed search at p+1 (d1: 4.3x over E05 on K1 where
  p+1 always fires, 1.34x on rand where gated off) + wider hash table
  (scratch +7MB; first block differs from E05 immediately: ds 27965v27990
  textwords); E09==E05 bytes on 48/59 (degenerate/incompressible/repetitive/
  synthetic — MUST NOT diverge there); differs small on match-rich natural
  (11 hunt: -423..+9B, splits +-200B, counts +-40, 2 regressions alpha4 +9/
  alpha32 +8 MUST reproduce); same fallback/budget/thresholds/escapes/suffix
  (all identical cells). Speed: fixed +69us (82us total) + 1.0-2.4x variable;
  overhead vanishes on random. Port driver: p+1 full search + table size.
- ALL MUST: deterministic (448+ streams prior + all cells here roundtrip 1,
  no nondeterminism warnings); prefix-causal first blocks (d6 identical
  across 32K-80K totals both E05/E09); single-threaded (e: no worker threads
  to emulate); fallback gates (per-block fo<ds + whole-output + dst-fit —
  identical across levels in every cell); terminator length-2 rep0
  (census t1 blocks; E00 maintains identical terminator shape f0009/f000a).
- SPEED PORTs (non-byte-identical MAY): skip-ahead dominates (match parse
  jumps L bytes; rand 1.2ns/B vs text 0.06ns/B = 20x); hash-miss path is the
  floor (~1.0ns/B E00 memcpy-ish, ~1.2ns/B E01/E05 hash-miss); Huffman coding
  is NOT the encode bottleneck on match-rich (E00 slower than E05 on 1Mmix);
  E09's table (8MB) risks cache pressure (not isolated; rand 8M ties E05
  despite 8x table — prefetcher-friendly sequential insert?).

## UNRESOLVED (with next experiment each)

- U1 p+1/p+2 lazy constants (S5.8 steps 4-7: +5/bitlen cost, 4x weight, +4/+8
  penalties, 39B take-all, 7B backext cap): hunt constrains sign, doesn't pin
  numbers. Next: COMP-base threshold bisection per constant (vary p+1 length
  at fixed p length + fixed distances; find flip point; solve cost equation).
- U2 E01-vs-E05 lazy discriminator (single-probe-misses/p+1-full-finds):
  not constructed. Next: force bucket collision at p+1 (many distinct 8B
  words aliasing same bucket — needs hash fn; OR brute-force random tails
  until E01/E05 differ on a p+1-competition shape, then minimize).
- U3 p+2 penalty (+8) and rep0-at-p+1/p+2 paths: untested on COMP bases.
  Next: gain2-style append probes with crafted p+2-only matches, bisect.
- U4 backext byte-proof (7B cap, exact trigger incl. boundary bytes):
  supported (+5 gain) not proven byte-exact. Next: vary pre-match run 0..9B
  with controlled byte-before equality; count absorbed lits via out delta.
- U5 chain cap / probe count / hash function: single-probe/early-exit
  inferred (d7), exact cap unknown. Next: fixed-match-count collision
  forcing (same tokens, engineered bucket pile-ups) + timing; needs hash fn
  (static, other lane) or brute-force collision search on 8B words.
- U6 E09 fixed +69us anatomy (alloc? table clear? thread-less pool init?):
  constant to 4K, not decomposed. Next: scratch-supplied vs NULL timing
  (pre-touched scratch) + size-0 vs size-N overhead split.
- U7 large-input timing variance (3x run-to-run >=4M): box contention;
  numbers above are mins with noise. Next: rerun sweeprx + anat 4M/8M on
  quiescent box (or elevated priority + pinned core) for tight perB.
- U8 alpha8 E01-vs-E05 -4096B mechanism + alpha8 E09 mode diff (f0412v0492):
  biggest divergences, token-level cause unknown. Next: block walk + lit/token
  histogram compare per block (shapes in hunt.log/out/hunt_*).
- U9 second Apple build (R3.41): ALL single-build (host 27.0). No sim/ramdisk
  validation. Next: rerun census+hunt (fast cells) against 27.0-sim/ramdisk
  dylib when a target lane publishes one (do NOT fetch here; wall).
- U10 Q1-skip rule identity: brief names a "Q1-skip rule"; no definition in
  allow-list windows. Probed as skip-ahead/competition/backext (d5). If Q1
  names a specific gate (e.g. E01 skip condition), point to its CONSISTENCY
  head line and re-probe.

## RAW LOG + OUTPUT INDEX

- logs/census.log (96 cells raw ep output) + census.csv (matrix) +
  out/census_*.bin (96 outputs).
- logs/anat.log + anat.csv + out/anat_*.bin (56).
- logs/crowd.log + crowd.csv + out/crowd_*.bin (68).
- logs/hunt.log + hunt.csv + out/hunt_*.bin (57); logs/sweeprx.log +
  sweeprx.csv + out/rx_*.bin (64).
- logs/grid.log + grid.csv + out/g_*.bin (486 naive cells); logs/gain2.log +
  gain2.csv + out/g2_*.bin (63); logs/gain2D.log + gain2D.csv + out/g2D_*.bin
  (54); logs/q1.log + out/q1_*.bin (33); logs/q1b2.log; logs/q1comp.log +
  out/q1c_*.bin (36); logs/hashstep.log + out/hs_*.bin (51);
  logs/prefix.log + logs/prefix2.log + out/pre_*.bin + out/pm_*.bin (16);
  logs/smallD.log + out/fD_*.bin + out/f_*.bin (33).
- logs/thread.log + logs/thread2.log + out/thr_*.bin (36+) + out/v_*.bin
  (verify reruns).
- logs/run_all_phase1.stdout, logs/run_diff.stdout, logs/run_grid.stdout,
  logs/run_gain2.stdout, logs/run_follow.stdout (console transcripts).
- inputs/ (all generator outputs + _tmp_*.bin scratch of last run).
- Harness: encperf.c (source of truth) + ep (built arm64, rebuild via
  `xcrun clang -O2 -o ep encperf.c -ldl -lpthread`).




