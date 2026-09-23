# LVLPARITY — level-path parity verdict
date: 2026-09-17T01:55Z. track: cleanroom lvlparity. wall: intact (see §0).
style: terse fragments. depth max. predictions: PREDICTIONS.md (frozen pre-probe).

## §0 wall / method / counts
- reads: KICKOFF; docs/03 full (1200 lines); docs/02 lines 1-1001; docs/10 offset133 limit166. no other reads. no search/grep on LZMESH docs. read_file offset+limit only there.
- tool: own dlopen harness lvlprobe.c on /usr/lib/libcompression.dylib (host macOS 27) + ctypes one-liners (scratch/empty). black-box only. no disasm.
- main: 64 cells × 10 levels (E00..E09) = 640 runs + selector sweep 3 cells × E0A..E0F = 18. total runs.log rows 658.
- X supplementary (post-hoc, NOT predicted): 13 cells × 4 accepted levels = 52 runs (runsX.log). labeled X- throughout.
- decode: every accepted cell decoded with 0xE05. MOK = declen==inlen && memcmp==0.

## §1 VERDICT — level clusters (byte-identity)
- accepted selectors: {0xE00, 0xE01, 0xE05, 0xE09} ONLY. E02,E03,E04,E06,E07,E08,E0A..E0F all rejected (enc 0). L6/7/8 placement: NONE — rejected, no cluster.
- among accepted, 3 path-clusters: {E00} {E01} {E05,E09}. collapse by cell:
  - 32/64 cells: all-4 identical (single cluster). all RAW/degenerate.
  - 25/64: {E00} vs {E01=E05=E09}.
  - 6/64: {E00} vs {E01} vs {E05=E09}: C-06, R-02, R-03, R-05, R-10, T-03.
  - 1/64: 4-way split (all differ): LIT-08.
- headline rates: E01==E05==E09 on 57/64. E05==E09 on 63/64 main (X: diverge only low-alpha random).
- E00 (literals-only+Huffman) differs iff others code ≥1 real match. never codes matches (all E00 CMP blocks: tc=1, dc=0, litc==dec — pure literal + terminator).

## §2 selector acceptance (P-SEL vs meas)
- pred P-SEL-1: E00..E09 all accepted. MEAS: FALSIFIED.
- meas: E02/E03/E04/E06/E07/E08 enc=0 on 64/64 cells each (384/384 zeros). E0A..E0F enc=0 18/18. transcript runs.log + SELECTORS.txt.
- corroboration: ess/dss (SCRATCH.txt): E00 323468/65536; E01 1372044/65536; E05 1388428/65536 (== docs/03 appendix); E09 8728460/65536; E02-04,E06-08,E0A,E0F 0/0.
- dss 65536 all accepted → shared decoder. ess differs → 4 distinct encoder paths (0,1,5,9).

## §3 divergence rules (each: pred=meas + fnv/bytes + transcript)
### R-D0 L0-vs-rest (lit-only split). pred P-DIV-1 ✓
- rule: E00 emits literals+terminator only (tc=1,dc=0 on CMP; else RAW). differs iff others match.
- e.g. D-02 (AB×288, in 576): E00 CMP 119 8149f393 (tc1 lit576) vs E01=E05=E09 29 b62aea30 (tc1 lit2 dc1). runs.log D-02.
- same-size split LIT-05 (A×22, in 22, enc 23 both): E00 b5c71da2ce33718b t0=c0 (lit_run 21, mlen 2) vs rest 32250053c56727e5 t0=07 (lit_run 0, mlen 21). first-diff off 10 (byte-region token byte). TOKDUMP.txt LIT-05. pred {L0}{rest} ✓.

### R-D1 finder depth: L1 misses rep1+ reuse (NOT predicted — new rule)
- rule: on multi-distance cycles L1 recodes fresh new-dist where L5 reuses recent[1..3]. L1 rep0 OK.
- R-02 (alt D16/32, in 672): E01 464 4af12ddec3c61bf1 (tc10 dc9, t2..t7 fe/new) vs E05=E09 461 77bec94fbf648092 (tc10 dc3, t2..t7 cf/rep1). first short-diff t2. E05 smaller 3B. pred 2clus ✗ meas 3clus.
- R-10 (mixed, in 1568): E01 1424 b95fe06a195a8ec9 (dc11) vs E05=E09 1420 4ec3d6eeaeec6f29 (dc4, rep1 chain from t3). −4B.
- R-03 (4-cycle, in 576): E01 425 5936701a093e6e1a vs E05=E09 427 3c9d512d401a3692. first-diff t5 (fe/new/32B vs cf/rep1/16B + extra toks). LAZY LOSES: E05 +2B worse. see U5.
- R-01 (single-D rep0 chain): identical all-match-levels (459 989c22fc). rep0 fine on L1.
- transcripts: runs.log R-*, DIVERGE.md R-*, TOKDUMP.txt R-*.

### R-D2 lazy p-vs-p+1: L5 switches, L1 keeps p. pred P-DIV-3 partial (direction ✓, scope ✗)
- T-03 (p39 D256 vs +1 45 D100, in 622): E01 581 d08cd47d5c90c501 (t1 lit61+mlen39, t2 mlen7) vs E05=E09 579 149243633e569f2d (t1 lit62+mlen45, merged). first-diff t1. −2B. pred 3clus ✓.
- C-06: E01 630 00fee38d28db5178 (4 toks, t0 lit518+mlen11) vs E05=E09 626 c90eb920d4324fca (5 toks, t0 lit511+mlen6, resegmented). first-diff t0. −4B. pred identical ✗ meas diverge (rule1-takes-rep wrong here).
- R-05 (D32 gaps): E01 386 b3129cc4bfac3710 (9 toks) vs E05 382 54d0ab6c539f35d0 (10 toks, extra short new t8=23). first-diff t8. −4B.
- keep-p bounds: C-01 tie (20v20) keep-p; C-02 +1 (20v21) keep-p; C-03 +5 (20v25, farther rival D300) keep-p — all E01==E05 identical (C-01 596 638b465f; C-02 597 e6e4f983; C-03 598 d567412f; tokens t1 mlen20 at p). switch: T-03 +6 (nearer rival) switches. flip bracket confounded by distance cost (S5.8 cost model, constants unpinned — U).
- rule3 (>39 take immediately): T-04 identical 580 a433964a3f9e5d04 (t1 mlen40 at p both). pred ✓. C-05 (50v60) identical 570 a321f87e (t1 mlen50 at p both). pred ✓.

### R-D3 L9-vs-L5: identical except dense-short-match data. pred P-DIV-4 ✓-with-exception
- 63/64 main identical. sole exception LIT-08 (alpha-4 1024 rnd, in 1024): E05 419 f75bca24272c9162 (tc237 lc4 lit58 dc228) vs E09 417 ece17808ba74af87 (tc217 lc4 lit88 dc208). full rows §evidence. X retests: X-LIT8B (alpha-4 2048): E05 772 d6f1d6d4d04c83dc (tc456) vs E09 757 29d03319c64f8187 (tc413). X-LIT2B (alpha-2 1024): E05 265 25133f76887481d2 (tc134) vs E09 277 71271496dd11045e (tc136, E09 WORSE +12B).
- mechanism INFERRED: +1 full search (S5.7 L9). hash size same here (1024B→15b, 2048B→16b, both <18 clamp), so table-size ruled out; search-depth remains.
- LIT-08 also only 4-way cell: E00 304 a7e6ec4f05e64400 (tc1 lit1024) vs E01 372 368c20307d2b7a34 (tc98) vs E05 vs E09 above. pred single-cluster ✗✗.

### R-FLIP single-match raw→compressed flip (explains M-series all-raw). post-hoc
- geometry: random dict 512+64, single match D512. L≤32: all-levels-identical RAW (enc=in+6). L≥36: E00 RAW vs E01=E05=E09 identical CMP.
- X-F32: all 614 820eecc6a1c33e98 RAW. X-F36: E00 RAW 618 5c9f3f0fcdf0f87d vs rest CMP 612 b735f5dbc5ffb3f9. X-F40/44/48: rest CMP 612 (c48df7d3, ec27bab2, a45556b0) — enc const while in grows (escape absorbs).
- flip at L∈(32,36]. M-02..M-12 (L≤12) + T-01/02 deep-raw. T-02 (L9) 591 1555b3c8 RAW. pred M-09..12 2clus ✗, T-02 2clus ✗.

### R-MIN no token-level fresh-match floor at 9 (S3.9.c mechanism falsified as universal)
- fresh mlen 7: T-03 E01 t2 (t=25,new=1,mlen7). fresh mlen 8: X-A08 E01=E05=E09 t1 (t=e6,new=1,mlen8,D512sym 37). fresh mlen 8/7 also C-07 E05 t0/t3.
- X-A08 (probe 8B, in 680): rest CMP 646 0853e87378001edc (t1 mlen8). X-A09 (probe 9B, in 681): rest 646 661c6c0943566802 (t1 mlen9, token e6→e7). +1 in, +0 enc. smooth, no step.
- reading: S3.9.c "never selects <9 / sharp −3B step" not reproduced in our geometries; single-match step behavior = block-fallback effect (R-FLIP far from 9), not parser floor. their cell geometry unknown — contrast logged, U3.

### R-BE backward absorption same L1/L5. pred P-DIV-7 (diverge) ✗
- X-BE7: all-match-levels 647 702d5e4b1cb99a48, t1 mlen23 (7+16) D128. X-BE8: 647 9f1bf455ffcc5151, t1 mlen24 (8+16) D128. identical L1/L5/L9. 8B absorbed → cap-7 unconfirmed (extend-vs-direct-find indistinguishable; U4).

### R-MONO ratio monotonicity violated on low-alpha random
- LIT-08 sizes: E00 304 < E01 372 < E09 417 < E05 419. X-LIT2B: 175<256<265<277. KICKOFF "monotonically better in 0/1/5/9 order" holds on structured/text corpora, inverts here (matches cost more than save; L0 Huffman-only wins).

## §4 per-cell cluster table (accepted levels; E02-04/E06-08 always 0 — §2)
- 4-identical (32): C-08 C-09 C-10 C-11 LIT-01 LIT-02 LIT-03 LIT-04 LIT-06 LIT-07 LIT-09 LIT-10 LIT-12 M-02 M-03 M-04 M-05 M-06 M-07 M-08 M-09 M-10 M-11 M-12 T-01 T-02 T-05 T-06 T-08 T-09 T-10 T-11.
- {E00}vs{E01=E05=E09} (25): C-01 C-02 C-03 C-04 C-05 C-07 D-01 D-02 D-03 D-04 D-05 D-06 D-07 D-08 LIT-05 LIT-11 R-01 R-04 R-06 R-07 R-08 R-09 T-04 T-07 T-12.
- {E00}vs{E01}vs{E05=E09} (6): C-06 R-02 R-03 R-05 R-10 T-03.
- 4-way (1): LIT-08.
- full fnv matrix: MATRIX.md. clusters: CLUSTERS.txt. X cells: §7.

## §5 first-diff + block-parse ledger (accepted levels; L1-vs-L5(--vs-L9) only)
| cell | E01 (len/fnv8/blk) | E05 (len/fnv8/blk) | E09 vs E05 | first-diff (bytes) | token decision |
|---|---|---|---|---|---|
| C-06 | 630/00fee38d/tc4 lc7 lit589 dc3 | 626/c90eb920/tc5 lc8 lit583 dc3 | == | off5: bit/foot 64 02 6b 02 vs 60 02 67 02 | t0 reseg (518+11 vs 511+6+1+11+rep12) |
| R-02 | 464/4af12dde/tc10 dc9 allRAW | 461/77bec94f/tc10 dc3 lenHUF | == | off5 | t2..t7 new→rep1 (finder depth) |
| R-03 | 425/5936701a/tc8 dc7 | 427/3c9d512d/tc9 dc7 | == | off5 | t5 new32→rep1-16 (+2 toks, +2B worse) |
| R-05 | 386/b3129cc4/tc9 dc1 | 382/54d0ab6c/tc10 dc2 | == | off5 | t8 extra short new on E05 |
| R-10 | 1424/b95fe06a/tc15 dc11 | 1420/4ec3d6ee/tc15 dc4 | == | off5 | t3+ new→rep1 chain |
| T-03 | 581/d08cd47d/tc4 dc3 | 579/14924363/tc3 dc2 | == | off5: 33 02 3a 02 vs 32 02 38 02 | t1 lazy switch (39+7 → 45) |
| LIT-08 | 372/368c2030/tc98 | 419/f75bca24/tc237 | != 417/ece17808/tc217 | off5: bit 09 vs 0d; foot 69 01 vs 98 01 vs 96 01 | Huffman-dom parse differs all (no lane reader; counts only) |
- E00-vs-rest diffs: tag off0 (RAW vs CMP) except D-01/D-02/D-08/LIT-08/LIT-11/LIT-05 (all-CMP, off5 header/token). D-07: split differs (E00 1×RAW; rest RAW+CMP). DIVERGE.md full hex + parses.

## §6 predictions scorecard (pred=meas)
- P-SEL-1 all-E00..E09 ✗ (only 0/1/5/9; 384+18 zeros). P-CLUS H1 ✗ (L2-4/L6-8 rejected, not aliased); core {0}{1}{5,9} ✓-ish (57/64 E01=E05=E09; 63/64 E05=E09).
- P-DIV-1 L0 ✓ (32 differ exactly where others match). P-DIV-2 L1==L5 scope ~✓ (57/64) but rep1+ missed (R-02/03/10) ✗. P-DIV-3 lazy-only ✗-narrow (C-02/03/04/07 identical, over-eager; rep-finder divergences outside rule).
- P-DIV-4 L9==L5 ✓ 63/64 + X-rule (low-alpha exception). P-DIV-5 8/9 step ✗ (both raw; token-level 8B coded). P-DIV-6 T-03/T-04 ✓✓. P-DIV-7 backext-diverge ✗ (identical). P-DIV-8 modelogic ~(no counterexample). P-DIV-9 splits ✓ (D-07 E01=E05=E09 same split). P-DIV-10 MOK ✓ 308/308.
- P-678 L6/7/8=L5, L2/3/4=L1 ✗✗ (rejected). P-PARSE early-token ✓ (t0/t1/t2/t5/t8).
- cell-level exact-cluster: ~34/64 (systematic misses: raw-swallowing, chooser over-eager, rep-depth, LIT-08).

## §7 X supplementary (post-hoc; expectations, not predictions)
| cell | in | E00 | E01 | E05 | E09 | note |
|---|---|---|---|---|---|---|
| X-A08 | 680 | RAW 686 9f5b6b4f | CMP 646 0853e873 | ==E01 | ==E01 | probe 8B fresh CODED (t1 mlen8). mok 4/4 |
| X-A09 | 681 | RAW 687 0a33dd64 | CMP 646 661c6c09 | ==E01 | ==E01 | probe 9B (t1 mlen9). +1in +0enc |
| X-F16/24/32 | 592/600/608 | RAW all-ident | == | == | == | 598 5ffc1cda / 606 835db8ff / 614 820eecc6 |
| X-F36/40/44/48 | 612/616/620/624 | RAW | CMP 612 | ==E01 | ==E01 | flip (32,36]; enc const 612 (b735f5db/c48df7d3/ec27bab2/a45556b0) |
| X-LIT8B a4-2048 | 2048 | CMP 561 4e81d14c | 685 b0816882 | 772 d6f1d6d4 | 757 29d03319 | 4-way; E09≠E05 (tc456v413) |
| X-LIT2B a2-1024 | 1024 | CMP 175 48db3efd | 256 0bd6ff07 | 265 25133f76 | 277 71271496 | 4-way; E09 worst |
| X-BE7 | 696 | RAW 702 789e6614 | CMP 647 702d5e4b | ==E01 | ==E01 | t1 mlen23 (7+16 absorbed) |
| X-BE8 | 697 | RAW 703 03a60bbf | CMP 647 9f1bf455 | ==E01 | ==E01 | t1 mlen24 (8+16 absorbed) |
- MOK X: 52/52. transcripts: runsX.log.

## §8 decode/MOK
- main accepted: 256/256 (LIT-01 empty corrected: enc ff single byte; cap-16 decode → 0; EMPTY.txt; runs.log mok=0×4 = harness cap-0 artifact).
- rejected levels: no output, nothing to decode (enc_len 0, no files beyond empty placeholders).
- X: 52/52. total 308/308.

## §9 evidence transcripts (all under tmp/lvlparity/)
- T-PRED: PREDICTIONS.md (mtime 2026-09-16T21:35:58-0400, before first probe byte).
- T-RUNS: runs.log (658 rows) + runsX.log (52 rows). col: cell level in enc dec mok fnv_in fnv_enc fnv_dec ess dss.
- T-MATRIX: MATRIX.md (enc_len/fnv8 per level). T-CLUS: CLUSTERS.txt. T-DIV: DIVERGE.md (first-diff hex + block parses). T-TOK: TOKDUMP.txt (token decodes §5 cells) + §3/§7 inline tokens (C-01/02/03/04/05/07, X-A/BE from repeat runs — same bytes, same tool).
- T-SCRATCH: SCRATCH.txt + §2 table. T-EMPTY: EMPTY.txt + xxd ff.
- T-HEADLINE full rows: §3 R-D3 + grep transcript below (runs.log verbatim, 36 rows):
  - C-06: E00 637 da79147f0c3651f9 / E01 630 00fee38d28db5178 / E05=E09 626 c90eb920d4324fca.
  - LIT-05: E00 23 b5c71da2ce33718b / rest 23 32250053c56727e5.
  - LIT-08: E00 304 a7e6ec4f05e64400 / E01 372 368c20307d2b7a34 / E05 419 f75bca24272c9162 / E09 417 ece17808ba74af87.
  - R-02: E00 678 e52789d02447afd5 / E01 464 4af12ddec3c61bf1 / E05=E09 461 77bec94fbf648092.
  - R-03: E00 582 cda68d4f7f00fbce / E01 425 5936701a093e6e1a / E05=E09 427 3c9d512d401a3692.
  - R-05: E00 590 c7788e3411b585eb / E01 386 b3129cc4bfac3710 / E05=E09 382 54d0ab6c539f35d0.
  - R-10: E00 1574 703729ec0d80b7af / E01 1424 b95fe06a195a8ec9 / E05=E09 1420 4ec3d6eeaeec6f29.
  - T-03: E00 628 2d07413b2d073147 / E01 581 d08cd47d5c90c501 / E05=E09 579 149243633e569f2d.
  - T-04: E00 628 1649a24856bd063f / rest 580 a433964a3f9e5d04.
  (fnv_in==fnv_dec all rows; mok 1; ess/dss per §2; full 16-hex in runs.log.)
- tools: lvlprobe.c (harness src), lvlprobe (binary, rebuilt from src), lvlrun.py (64-cell gen+run), lvlparse.py (matrix/clusters/diverge), tokdump.py (token decode), xrun.py (X cells).

## §10 unresolved
- U1 L9≠L5 trigger boundary: only low-alpha (2,4) random ≥1KB seen. alpha-8? len floor? short-match density metric? needs sweep.
- U2 chooser cost constants: keep-p on tie/+1/+5-far, switch on +6-near — consistent with S5.8 cost shape, constants (+5,4x,+4,+8) unpinned. needs designed fork ladder (same-D rivals, +1..+8).
- U3 S3.9.c −3B-at-9 cell: our geometries show no 8/9 step (raw both sides / smooth in-block). their dict geometry unknown; contrast stands.
- U4 backward-ext cap-7: X-BE8 absorbed 8 (direct-find vs extend indistinguishable). needs cell where p-match exists but p-8 has no forward match except via extension.
- U5 R-03 lazy-loses (E05 +2B): why lazy preferred worse rep path. cost-model quirk; single case.
- U6 hash_bits size-dependence (S5.7.d): untested (all cells small, same hash_bits). needs large-file L5-vs-L9 differential.
- U7 multi-block split parity: one case (D-07, E01=E05=E09 same). E00 splits differ. needs budget-boundary ladder.
- U8 Huffman-substream token content on diverge cells with HUF lengths (R-02/05/10 E05, LIT-08 all): shorts decoded, escapes/suffix in lanes — no lane reader built (out of scope for parity).

## §11 spec-contrast notes (for spec-side, not claims)
- S5.7 selector set {0,1,5,9}: CONFIRMED behaviorally (2/3/4/6/7/8/A-F rejected, ess 0).
- S5.7.b grammar-shared: CONFIRMED (one E05 decoder decoded all levels 308/308).
- S5.7.c L0-literals-only / L1-nolazy / L5-lazy / L9-+1search: BEHAVIORALLY CONSISTENT (R-D0/D1/D2/D3 map onto it; R-D1 finder-depth rep1+ refines "three rep slots" vs L1).
- S3.9.c encoder-min-9: MECHANISM FALSIFIED as universal (fresh 7/8 coded); observed-step = block-fallback confound in single-match geometry.
- S5.8 shape steps (rep-take-as-is, >39 take, backext): rule3 CONFIRMED (T-04/C-05 identical); rule1 PARTIAL (C-06 diverged despite rep-at-p); backext-cap UNCONFIRMED (U4).
- KICKOFF monotonic ratios: HOLDS structured, INVERTS low-alpha random (R-MONO).

