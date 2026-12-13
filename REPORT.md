# HELDOUT — held-out real corpus + distance/classifier sweep + packed-field asserts

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/heldout/wt/r`, branch
  `lanes/heldout` off `1e1860c19`. Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/heldout/tmp-api-tmp/`
  (all inputs, drivers, generators under `work/` there).
- Harness: `batch_driver.c` (evidence `perfharness1-src/`), built from WT
  sources (`port/src/lzmesh_enc.c` + `lzmesh_dec.c`), `dual --full` vs live
  Apple libcompression in-process. FAIL = any `plen>alen` cell or decode
  break (`our_ok`/`apple_ok`/`full_ok != 1`).
- This file supersedes the ramBound2 lane REPORT.md in-tree (in git history
  at `87fc7e20b`).

## Result (numbers first)

- Item 1 held-out corpus: **152 files, 608 cells, pre-fix viols 27 →
  post-fix 23, decode breaks 0 throughout.** Routing subclass (Mach-O
  distant repeats, 4 cells incl. worst +263182) FIXED by cls=8 below.
  Remaining 23 = whole-stream parse micro-gaps (+1..+1645B, all n<8MiB),
  documented open (below). Verdict: **FAIL (open micro-gap class)**.
- Item 2 distance sweep: **280 cells, pre-fix viols 10 → post-fix 5,
  breaks 0.** Fixed classes: distant-donor chunked miss (random bg),
  periodic stitch loss. Remaining 5 = poolfrag e05 small-n schedule
  divergence (census3 open class B analog), documented open.
- Item 3 classifier-flip: **71-cell coarse grid viols 0 pre/post** (both
  sides of the flip verified). Boundary probes found a real flip-OUT
  failure: diluted growing pools (repeat 2–15%) flip out of cls=9 to
  cls=0 and violated by +0.31..+1.80MB pre-fix; **fixed by cls=8**
  (all pass post-fix). Residual: fliprep-20% stays cls=9 with +9109
  parse gap (POOLFRAGXL residual analog), documented open.
- Item 4 packed-field asserts: **83 cells, zero assert fires**, assert
  build plen-identical to fixed build on every cell (census shapes,
  64MiB sweep cells, generated 256MiB inputs).
- Gates: census2 **564 cells viols 0** (plen vs tip: ident 542, grew 6
  all ≤Apple, shrank 12); `make test` **ROOT-TEST-GREEN** (BUILDDIR in
  scratch). No pin changes.

## Item 1 — held-out corpus

Inventory (real files copied into scratch `work/corpus/`, native sizes,
≤32MiB/file; symlink-free copies so the gate is self-contained):

| class | files | sources |
|---|---|---|
| macho | 60 | `/bin`, `/usr/bin`, `/usr/lib/*.dylib`, `lib/system`, `lib/swift`, framework dylibs, homebrew python binary |
| image | 30 | `/Library` help PNGs, `/System/Library/CoreServices` JPG/PNG wallpapers/icons |
| doc | 40 | system `Info.plist`, homebrew python3.14 stdlib `.py`/`.json` |
| sqlite | 1 | `~/.gemini/antigravity-cli/conversation_summaries.db` (16.3MB) |
| archive | 6 | `~/Projects/**/*.zip` (SwiftParquet parts, app Archive.zips) |
| font | 15 | `/System/Library/Fonts/*.ttf` |
| total | **152** | **67,850,909 bytes** |

Absent on this machine (searched): ML weights (`*.onnx`, `*.mlmodel` —
none), sparse/VM images (`*.sparseimage`, `*.dmg`, `*.vhd*` — none),
tar archives (zip only). SQLite availability was thin under the
32MiB cap in the assembled set (1 file; a top-up assembly job was
stopped after >1h in recursive system-tree glob walks — the completed
152-file run1 manifest above is what was gated, ≥60 minimum met).

Pre-fix gate (tip `1e1860c19`): 608 cells, **viols 27, breaks 0**,
margin histogram: min −263182, median +1, ≤0B: 242, ≤16B: 496,
≤256B: 583. Port tracks Apple within a few bytes on most real files
(median margin 1B), so tiny parse divergences flip the sign.

Worst pre-fix cells (tag/level, plen vs alen):

- `macho-rvim` e09 +263182 (3308391 vs 3045209), `macho-vi` e09 same
  (identical binary), both e01 +40750. n=8469280 (just over the 8MiB
  MT threshold): default chunked cls=0 (R11 trace), whole-stream
  passes at every level (e09 whole 3036288 < Apple). Distant-repeat
  chunked-prime miss — same class as Item 2A/3 below. **Fixed (cls=8).**
- `archive-WhichPoints--Archive.zip` e05 +1645, `archive-Archive1.zip`
  e05 +273: whole-stream (<8MiB) e05 parse gaps (Item 2C analog).
- `font-SFCompact.ttf` e09 +240, `image-...preroll...png` e09 +140,
  `macho-curl` e01 +127, fonts e09 +31..+57, assorted macho/doc e09
  +1..+8: whole-stream parse micro-gaps.

Post-fix gate: **viols 23, breaks 0, fixed cells 4 (rvim/vi e01+e09),
new viols 0, grew cells 0.** Margin histogram: min −1645, median +1,
≤16B: 492. Remaining viols (all n<8MiB whole-stream):

| tag | level | plen | alen | delta |
|---|---|---|---|---|
| archive-WhichPoints--Archive.zip | e05 | 1242637 | 1240992 | +1645 |
| archive-Archive1.zip | e05 | 848226 | 847953 | +273 |
| font-SFCompact.ttf | e09 | 710493 | 710253 | +240 |
| image-_default_preroll_cg_s45_01.png | e09 | 537976 | 537836 | +140 |
| macho-curl | e01 | 226894 | 226767 | +127 |
| font-Monaco.ttf | e09 | 152235 | 152178 | +57 |
| font-SFNSItalic.ttf | e09 | 458741 | 458702 | +39 |
| font-SFCompactItalic.ttf | e09 | 442590 | 442559 | +31 |
| archive-WhichPoints--Archive.zip | e00 | 1314169 | 1314147 | +22 |
| archive-part3_compress.zip | e05 | 20366 | 20344 | +22 |
| doc-test_file_eintr.py | e09 | 3164 | 3156 | +8 |
| font-Apple Braille Pinpoint 8 Dot.ttf | e09 | 14982 | 14976 | +6 |
| font-NewYork.ttf | e09 | 334047 | 334043 | +4 |
| font-SFNSMonoItalic.ttf | e09 | 101478 | 101474 | +4 |
| macho-networkQuality | e09 | 87799 | 87796 | +3 |
| macho-pax | e09 | 97444 | 97442 | +2 |
| macho-trimforce | e01 | 9857 | 9855 | +2 |
| doc-audiotests.py | e09 | 2167 | 2165 | +2 |
| archive-part1_core.zip | e05 | 20067 | 20065 | +2 |
| font-Apple Braille Pinpoint 6 Dot.ttf | e09 | 14830 | 14828 | +2 |
| font-SFNSMono.ttf | e09 | 103452 | 103450 | +2 |
| macho-ul | e09 | 12117 | 12116 | +1 |
| doc-test_pkgutil.py | e09 | 5469 | 5468 | +1 |

Root-cause note (tested, rejected): span-insert cap
(`LZMESH_RAM9_SPAN_MIN` 64KiB) — a loose-span variant build
(`lzmesh_span_loose=1` default) changed only `macho-curl` e01
(226894→226546, passes); the other 10 probed cells byte-identical.
Remaining gaps are whole-stream parse token-choice divergences
(port e09/e05 parse vs Apple parse differ in a few tokens), the same
family as census3's open alpha5-e09/rd20-e05 classes. No bounded
gated fix is evidenced; reported, not guess-fixed. curl-e01 is a
span-cap micro-gap (+348B swing) — ungated loose span costs periodic
whole-stream 2.4–3.4× (E09CAPGATE measurement), not shipped.

## Item 2 — distance sweep

Grid: donor block (random bytes) at position 0, repeat at exactly
distance D; D ∈ {32KiB,64KiB,128KiB,256KiB,512KiB,1MiB,2MiB,4MiB,
8MiB,16MiB,32MiB,64MiB} (log-spaced), L ∈ {256,4KiB,64KiB} (D<L
skipped: 8 cells), backgrounds {random, text words, periodic
(64KiB tile), pool-frag (64×4KiB)} × {e05,e09}, input ≥ D+L+64KiB.
140 files, **280 cells**. Pre-fix: **viols 10, breaks 0**, min margin
−65581, median +4, ≤16B: 154.

Pre-fix viols by class (route-forced comparisons: whole / chunk 1MiB /
chunk 2MiB / R11 trace):

- **Class A — random bg, L=4KiB, D≥8MiB, e05+e09** (4 cells, worst
  D8M +3289 both levels): chunked cls=0 emitted all-RAW (merged
  single RAW, plen=n+6) — donor at lag 8–32MiB invisible to chunk
  prime (2–4MiB). Whole-stream finds it (e09 whole ==Apple exactly;
  e05 whole +18 residual). FIXED by cls=8 (+e05 keep-best leg).
- **Class B — periodic bg, L=64KiB, D=16MiB, e05 +65581** (1 cell):
  cls=2 mean=989 gcd=65536, stitch_want=1 at e05 (first stitch
  clause) → stitch emits 197111; whole ==Apple 131530. FIXED by
  stitch clause tightening (below). e09 unaffected (want=0).
- **Class C — poolfrag bg, e05 only, n≤1.2MiB** (5 cells: L4096/D1M
  +3366, L64K/D1M +2233, L4096/D32K +1935, L256/D256K +20, L256/D512K
  +13): default == whole (below MT threshold); e01 and e09 pass at
  every cell (e01 ≤Apple same-level on all 5). Port e05
  parse/schedule diverges from Apple e05 where Apple e05 gains more
  over e01 than port does — census3 open class B analog (rd20-e05,
  whole-stream emit schedule). Chunk1M improves two cells but still
  violates (+1398/+442), so not an MT-routing defect. **Documented
  open** (needs an e05-schedule bed; census3 precedent: no
  guess-fix without one).

Post-fix: **viols 5 (Class C only), breaks 0**, min margin −3366,
median +6, ≤16B: 152. Classes A/B cells now plen ≤ alen (A: e09
==Apple at D8M points; B: 131530==131530).

## Item 3 — classifier-flip (cls=9 boundary)

Method: `LZMESH_R11_TIME=1` trace on batch_driver (one R11CLS line
per cell, `lvl/cls/mean/gcd/want`). Grids (all e09 unless noted):

- Coarse pool-frag grid: F ∈ {4K,16K,64K,256K,1M} × pool ∈
  {16,64,256,1024} × n ∈ {8MiB,16MiB} (40 cells) + repeat-fraction
  sweep 40–60% (21 cells) + interior-donor dilution (6 cells) +
  e05 controls (4 cells) = **71 cells, viols 0 pre/post, breaks 0**.
  cls map: cls=9 almost everywhere; flip-out side verified passing:
  F256K/P1024/n8M cls=0 margin 0, F1M/P64/n8M cls=0 margin 0,
  F1M/P256+P1024 (both sizes) cls=0 margin 0 (plen==alen), one cls=2
  whole cell (F256K/P16/n8M, +21830 margin). e05 controls cls=7 PASS.
  Min margin 0, ≤16B: 9 cells (ties).
- Boundary probes (this lane, 14 cells): growing-pool repeat
  fraction {2,4,5,6,8,10,15}% at F=64K/n=16MiB **flips OUT of cls=9
  (cls=0) and violates pre-fix by +306515..+1802504** — sampled-grid
  pool_sig misses shifted fragment repeats (fragment alignment vs
  stride grid), chunked prime (≤4MiB) misses lags to 16MiB. At 20%
  cls=9 fires but still gaps Apple +9109 (both cls=9 legs >Apple;
  POOLFRAGXL residual analog, documented open); 30% passes.
  Interior-donor dilution (random donor 0/256K/512K/1M/2M/4M/6M/8M
  spliced mid-stream in F4K/P16/n16M pool): stays cls=9, all PASS
  (margins +268..+870; dn≥8M splices truncate to the same file —
  noted). F1M/P256 flip-out cell at e01/e05: PASS (tie, both STORE).
- Post-fix (cls=8): repeat 2–15% all route cls=8 and **PASS**
  (15%: 14625625 < Apple 14691093); 20% residual +9109 unchanged
  (cls=9 path untouched by the fix).

## Item 4 — packed-field asserts

Debug build: scratch copy of `lzmesh_enc.c` with hard asserts at
11 packed-field store sites (repo source untouched by this item;
asserts active — no NDEBUG): `lzmesh_u4_modes_pack` (3b/lane),
`lzmesh_u4_token` (lit2/sel3/len3), `lzmesh_u7_token_rep`
(lit2/rep≤2/len3), `lzmesh_u7_token_new` (lit2/len5), `tk_init`
(litrun/mlen 31b, slot 2b, dist 30b, plit 31b), `lzmesh_u4_footer_emit`
(modes + 4 counts u16), ctab `codes|lens<<16`, fused esc cost
(`ei≤15` at <<24; ci overflow is by-design ovf bit, not asserted),
`lzmesh_u2_hash_bits` cap, `lzmesh_u35_put_fast` /
`lzmesh_u35_acc_put_fast` width (n≤32 claimed-unreachable guard).

Coverage (assert driver vs live Apple, `--full`):

- Census-shape subset: 16 generated inputs (zero/per7/per64k/
  dense4/words/inc/runs/sparse/mixed/pool/per1m/longrep/dense2/
  per1000003 at 4–16MiB) × 4 levels = **64 cells, rc=0**.
- 64MiB sweep cells: 5 files (D=64MiB random/text/periodic/poolfrag
  + periodic D16M) × e05/e09 = **10 cells, rc=0**.
- Generated 256MiB inputs: text-words, random+64KiB donor@128MiB,
  periodic-1MiB-tile × e01/e05/e09 = **9 cells, rc=0** (all PASS vs
  Apple; e09 donor cell plen==alen exactly).

**Zero assert fires**; assert-build plen byte-identical to the fixed
build on every shared cell. Process note: an early assert-build
prototype flipped e00 mixed128k COMP→STORE — root-caused to my own
patch (assert statement became the unbraced ctab loop body, leaving
the ctab store at index 256; UBSan caught `index 256 out of bounds
for uint32_t[256]`, blank-line control clean). Stock encoder was
innocent; patch fixed with braces and re-verified plen-identical.

## Fixes (this lane, port/src/lzmesh_enc.c only)

1. **cls=8 far-repeat whole routing** (`lzmesh_mt_far_repeat` +
   geometry2 leg + dispatch leg). Content-defined detector:
   rolling 32B-window polynomial hash sampled at `(H&1023)==0`
   (~1/1024 positions, alignment-free by content), first-occurrence
   hash table, fires on a same-lag run of ≥3 sampled 32B-verified
   hits at dist >2MiB (beyond chunk prime reach). Calibration
   (maxruns): html template text 2 (no fire — keeps
   `test_wa104_xqual` nf-html8m pin), census words/mixed 3 (fire;
   whole verified ≤Apple), true classes 6 (isolated 4KiB donor),
   47 (Mach-O vi), 80 (diluted pool). Placed after pool/long-repeat
   detectors (cls0 fallthrough only, level_bare≠0); cost O(n)
   rolling scan on that path only. Dispatch: cls=8 at e05 keeps
   best of whole@e05 vs stock-whole@e09 memo legs (fixes the e05
   whole +18 residual on Class A; POOLFRAGXL pattern).
2. **Stitch cls=2 clause tightening**: dropped the first clause
   (mean 960–995, gcd<1MiB); stitch now requires mean∈[850,995)
   && gcd≤4096 (the former second clause alone). Beds: splice-tile
   P65536 mean989/gcd65536 (+65581 stitch → whole ==Apple), noisy
   tiles P4096 stitch −1084B (kept), P65536 stitch +590B vs whole
   (whole still <Apple), census runs gcd256 stitch kept. Census2
   has zero first-clause cells (only runs fires stitch), so census
   plen moves only via fix 1.

Gates (final build): census2 564 cells viols 0 / breaks 0, plen vs
tip ident 542 / grew 6 (gen-mixed e01/e09 @8MiB+1B variants,
+67..+588B, margins to Apple ≥2937B) / shrank 12 (words + mixed
e05); dist 280 viols 5 (Class C only); flip 71+14 viols 1 residual
(fliprep-20 +9109); heldout 608 viols 23 (micro-gap class);
`make test` ROOT-TEST-GREEN, no pin changes; ASan+UBSan clean on
dist/flip/html8m/rvim cells. Perf note: words/mixed
≥8MiB inputs that fire cls=8 now encode whole-stream ST (slower
than MT chunked; bench corpus <8MiB unaffected) — accepted cost of
the size fix, same trade as cls=3/6/7 precedents.

## Open (documented, not guess-fixed)

- Class C / census3-B analog: e05 whole-stream schedule divergence
  on poolfrag small inputs (dist 5 cells +1645/+273 zip cells in
  Item 1 share the signature: e05 gaps, e01/e09 pass).
- Held-out parse micro-gaps: 23 cells +1..+1645B (whole-stream
  token-choice divergence; span-cap test above covers curl-e01 only).
- fliprep-20% cls=9 residual +9109 (both keep-best legs gap Apple).
