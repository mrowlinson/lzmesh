# HOLDOUT2 — frozen disjoint holdout #2 (R3-9), large-bucket ABBA real-only (R3-8), ours-only feature inventory (R3-10), default-workers machine-dependence (R3-12)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/holdout2/wt/r`, branch
  `lanes/holdout2` off `085e180cb`. Scratch/TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/holdout2/tmp-api-tmp/`
  (corpus, drivers, results under `work/`). Machine: Apple M5 Max,
  `hw.ncpu`=18, `hw.perflevel1.physicalcpu`=12 (`hw.perflevel1count`
  absent), clang `-O2 -std=c11`.
- Harness: evidence `batch_driver` (perfharness1-src), `dual --full`
  vs live Apple libcompression in-process (tip driver built from WT
  `port/src/`). FAIL = any `plen>alen` cell or decode break.
  Item 3 token dump: scratch `tokdump` = forced-generic instrumented
  copy of `lzmesh_dec.c` (fast/eq replay legs disabled in the copy;
  every stream decode-verified byte-identical to its source).

## Frozen manifest (committed before any gate ran on it)

- Manifest file: `HOLDOUT2-MANIFEST.tsv` (WT root), freeze commit
  **`18e3a35a1b83256b9f63f599c6f7b7e72511e07b`**, sha256
  `14fc1e12a63860c90a6c42e861aa6115ae058467e868c06767fa1bd09d1e67c7`.
  Driver manifest (`work/manifest.tsv`, tag/path/size) is the mechanical
  3-column projection. No gate ran before this freeze (see correction
  note below).
- **312 rows (1248 cells), 262,472,823 bytes**, sizes 296 B..25,937,920 B
  (256 B..32 MiB window), symlink-free copies under scratch
  `work/corpus/<class>/`.

| class | files | sources |
|---|---|---|
| macho | 75 | Xcode `usr/bin`/`usr/lib`, SDK `usr/lib`, brew Cellar bin/lib (Mach-O magic verified) |
| doc | 100 | Xcode SDK `usr/include` headers (50), ~/Projects sources/docs (50) |
| image | 50 | ~/Projects assets (40), Xcode.app templates/resources (10) |
| archive | 35 | ~/Projects zip/tar/gz/7z/dmg/xz/bz2/lzma (walk order) |
| sqlite | 20 | ~/Library DBs (SQLite-header verified) |
| font | 20 | ~/Projects fonts (ttf/otf/woff/woff2) |
| ml | 12 | remaining gguf-vocab (llama.cpp) + onnx/mlmodel exports (pool exhausted at quota walk; total still ≥300) |

- Disjointness (asserted in assembler + independently re-verified
  post-assembly): every source's resolved path is absent from the
  census2 manifest (141 rows, parent-verify `finalcensus2/manifest.tsv`)
  and from all 315 freshhold fresh sources (`FRESHHOLD-MANIFEST.tsv`
  col 6, plus absolute-path tokens in smallalpha col 6); every source's
  sha256 is absent from the 474 excluded-file hashes (census2 inputs +
  freshhold sources that exist on disk) and unique within holdout2
  (46 within-set duplicate candidates skipped). Held-out-608 exclusion
  is by tree + exact path + basename, because the heldout 152-file
  manifest itself does not survive (scratch gone; `heldout-REPORT.md`
  in evidence is the inventory): banned trees `/bin`, `/usr/bin`,
  `/usr/lib`, `/System/Library/Fonts`, `/System/Library/CoreServices`,
  `/Library/**` except `/Library/Fonts/**`, brew python3.14 trees
  (`Cellar/python@3.14`, `lib/python3.14`); banned basenames
  `Info.plist` + the 23 heldout viol-table names +
  `conversation_summaries.db`; banned exact paths
  `~/Projects/WhichPoints/Archive.zip`,
  `~/Projects/WhichPoints/Archive1.zip`,
  `~/Projects/SwiftParquet/part{1_core,3_compress}.zip` (the heldout
  archive files located on disk).
- **Freeze correction (disclosed):** first freeze `3cd98398c`
  (sha256 `f081283b…`) included `~/Projects/WhichPoints/Archive.zip` —
  a heldout-608 file — because the v1 basename ban used the heldout
  tag form `WhichPoints--Archive.zip` and missed the generic basename
  `Archive.zip`. A post-freeze audit (heldout tag/path cross-check)
  found exactly this one overlap; the v1 gate run (31/1248) is
  discarded as an invalid-set run. Corrected freeze `18e3a35a1`
  excludes the heldout archive paths + `Archive.zip` basename;
  replacements entered by deterministic assembler (sorted-walk)
  order, blind to gate outcomes. All numbers below are on the
  corrected set. Residual heldout exposure is bounded to files the
  lost manifest cannot name (heldout non-viol files outside the
  banned trees/basenames); the banned-tree + exact-archive coverage
  above is the auditable bound.

## Item 1 (R3-9) — holdout2 gate at tip `085e180cb`: viols 30/1248 = 2.40%

`batch_tip dual --full`, all 4 levels, breaks **0** (dual-decode and
full-decode clean on every cell). No tuning was done on this set in
this lane (report-only, per brief); it is reserved as the validation
set for future parse work.

| level | viols/cells | rate |
|---|---|---|
| e00 | 2/312 | 0.64% |
| e01 | 0/312 | 0% |
| e05 | 1/312 | 0.32% |
| e09 | 27/312 | 8.65% |
| **all** | **30/1248** | **2.40%** |

Per class: archive 2/140, doc 7/400, font 8/80 (10.0% — worst class
rate), image 1/200, macho 6/300, ml 3/48, sqlite 3/80. 28 of 312
files carry ≥1 viol. Margin (plen−alen): min −8,736,336 B, median
−2 B, ≤0 B: 1218/1248, ==0: 408, ≤16 B: 1233, max +9,512 B. For
context (different tips/sets, not same-tip comparisons): freshhold
post-fix 44/1260 = 3.49% at its lane tip; heldout post-fix
23/608 = 3.78% at its lane tip. Holdout2 sits in the same band at
the current tip, e09-concentrated like its predecessors.

Worst cells by +B (full 30-row table in scratch `work/holdout2-viols.tsv`):

| cell | lvl | n | delta | delta % | class |
|---|---|---|---|---|---|
| h2-ml-ggml-vocab-gemma-4-006 | e09 | 15776467 | +9512 B | +0.233% | ml |
| h2-sqlite-session-names-018 | e09 | 14503936 | +8275 B | +0.242% | sqlite |
| h2-archive-openssl-3.4.1.tar-014 | e05 | 18346056 | +7492 B | +0.041% | archive |
| h2-ml-ggml-vocab-qwen35-010 | e09 | 5928682 | +1437 B | +0.088% | ml |
| h2-ml-ggml-vocab-aquila-003 | e09 | 4825676 | +616 B | +0.049% | ml |
| h2-macho-cktool-014 | e09 | 7106880 | +524 B | +0.042% | macho |
| h2-macho-heap-029 | e00 | 475488 | +189 B | +0.070% | macho |
| h2-font-Vollkorn-Italic-VF-013 | e09 | 441264 | +90 B | +0.044% | font |
| h2-font-Inter-VF-009 | e09 | 876576 | +71 B | +0.017% | font |
| h2-font-inter_italic-015 | e09 | 412848 | +39 B | +0.021% | font |
| h2-font-Alegreya-VF-005 | e09 | 425288 | +38 B | +0.019% | font |
| h2-sqlite-app-004 | e09 | 1503232 | +28 B | +0.034% | sqlite |

Worst by +%: h2-sqlite-session-names-018 e09 +0.242% (+8275 B),
h2-ml-ggml-vocab-gemma-4-006 e09 +0.233% (+9512 B),
h2-doc-build_and_render_cheap_version_perfect-039 e09 +0.175% (+9 B).
19 of 30 viols are ≤ +28 B. No cell exceeds +0.25%.

## Claim restatement draft (R3-9) — REPORT-only proposal for parent at re-land

Current shipped claim (`port/README.md`, Correctness gates):
"(1) the port's encoded size never exceeds Apple's" with census2
564 cells / 0 violations as the evidence. That absolute form is
true on census2 and false as a universal on disjoint real files
(above). Exact proposed replacement wording for those two
paragraphs (parent applies; this lane does not edit README):

> Correctness is gated on two rules, measured black-box against
> Apple's shipping codec: (1) on the census2 bed (564 cells) the
> port's encoded size never exceeds Apple's, and (2) extraction
> is identical under both decoders in both directions
> (dual-decode failures 0). On disjoint real-file holdouts the
> size rule is statistical, not absolute: the port exceeds
> Apple's encoded size on 2.40% of (file, level) cells on
> holdout2 (30/1248 at tip `085e180cb`; e09 27/312 = 8.7%,
> e05 1/312, e00 2/312, e01 0/312; median margin −2 B; worst
> +9,512 B, +0.24% of Apple's size) and on 3.49% on freshhold
> post-fix (44/1260 at the freshhold lane tip; worst +15,571 B).
> Violations are whole-stream e09 parse divergences of +1 B to
> +15.6 KB. Where the port is smaller the encoding is
> deliberate keep-best routing, so encode byte-identity with
> Apple is not claimed. Holdout2 is reserved as a validation
> set: no encoder tuning is gated against it.

The historical 1.0.5 byte-exact section below it stays as history
(it already carries its own not-a-current-claim framing). If the
parent prefers one combined rate, the two beds combine to
74/2508 = 2.95% with worst +15,571 B (freshhold ggml-vocab-command-r
e09 at its lane tip) — but the per-bed form above is preferred
because the beds were gated at different tips.

## Item 2 (R3-8) — large-bucket ABBA, real-only >2MiB: median 2.00× (>1.1× must-decide)

Bucket per brief: real-file cells >2MiB from freshhold+census pools,
synthetic families excluded. Freshhold fresh rows >2MiB: **26 files,
239,509,271 B, 104 cells** (all sources present at manifested sizes;
manifest `work/manifest-large.tsv` over source paths). Census2
contributes **zero** real >2MiB cells: its 53 >2MiB rows are all
generated synthetics (excluded) and its 25 unit vectors max out at
65,536 B. (The freshhold lane's old >2MiB bucket mixed in the census
64 MiB synthetics: 89 rows, tip/base 1.579× — not comparable; this
lane's bucket is the real-only subset of that pool.)

Method: `batch_tip` (WT `085e180cb` sources) vs `batch_base`
(worktree of `1e1860c19` in scratch), `port_enc` leg totals,
interleaved ABAB/BAAB… 5 rounds. Tip rounds (ms): 9777, 9647, 9766,
11907, 12107. Base rounds (ms): 4720, 4826, 5255, 4984, 4898.

| measure | tip median | base median | ratio |
|---|---|---|---|
| bucket total (5 rounds) | 9777 ms | 4898 ms | **2.00×** (paired median 2.07×; paired range 1.86–2.47) |
| sum of per-file medians (2–3 rounds/file) | 9560 ms | 5240 ms | 1.83× |

Size bought by the tip over base on this bucket (r1 pair, 104 cells):
plen total **−794,233 B**, 14 cells shrank, 90 identical, **0 grew**.

Per-file extremes (per-file median ratio, tip/base):

| file | n | tip med | base med | ratio | plen Δtip−base |
|---|---|---|---|---|---|
| fresh-archive-BetterDisplay-v5.1.1-000 | 29221663 | 2435 ms | 222 ms | **10.99×** | −770,954 B |
| fresh-archive-claude-logs-lzma-032 | 33158399 | 315 ms | 139 ms | 2.26× | 0 |
| fresh-archive-DeepFilterNet2-008 | 8629708 | 126 ms | 55 ms | 2.28× | −135 B |
| fresh-archive-DeepFilterNet2-004 | 8629708 | 115 ms | 57 ms | 2.01× | −135 B |
| fresh-archive-opus-1.5.2.tar-028 | 7839412 | 230 ms | 116 ms | 1.99× | 0 |
| fresh-macho-ctest-019 | 15575224 | 360 ms | 219 ms | 1.64× | 0 |
| fresh-sqlite-knowledgeC-010 | 7778304 | 835 ms | 897 ms | 0.93× | 0 |
| fresh-ml-ggml-vocab-llama-bpe-010 | 7818140 | 268 ms | 333 ms | 0.80× | 0 |

**Root-cause buckets.** (a) *Whole-routed ≥16 MiB archives*
(BetterDisplay-class): detector classes (cls8/cls10 far-repeat,
cls9 pool keep-best) route single-threaded whole-stream legs where
base chunked MT in parallel; BetterDisplay alone is 2213 ms of the
4320 ms total excess (51%) and bought −770,954 B (97% of the bucket
shrink) for it. (b) *Keep-best double-leg cost* on 2–16 MiB
near-raw/pool archives (DeepFilterNet family, claude-logs, dragnet,
opus): ~1.7–2.3× across most of the bucket — whole + chunked (or
candidate) legs where base paid one chunked pass; size effect
≈0 on most of these files (plen unchanged), i.e. pure insurance
cost against the size gate. Excluding BetterDisplay alone, the
per-file ratio is still 1.42×.

**Must-decide proposal (decide at re-land; no fix in this lane).**
*Recommended: accept with explicit note* — the bucket's 2.00× is
the measured price of the size gate on detector-routed classes
(0 cells grew vs base; −794 KB total), concentrated in two named
classes above; absolute cost ≈ +4.9 s per 104-cell pass over
239 MB (≈47 ms/cell average, +2.2 s on the one 29 MB file).
Alternative if large-archive encode latency is owner-visible:
scoped fix lane to size-cap the cls8/cls10 whole leg (chunked +
wide-prime fallback), re-gated on census2 + freshhold beds with
holdout2 as validation-only — note the census evidence against
pure-chunked candidates (routes2 R2-9: +31,788 B class), so any
cap needs its own bed. Either way the decision and its cost
statement should land in RELEASE-NOTES, not silently.

## Item 3 (R3-10) — ours-only feature inventory: 3 mode tuples (5 blocks), nothing else

Method: `batch_tip encdump` (both streams kept per cell), then
scratch `tokdump` (forced-generic instrumented decoder copy: fast
grouped + eq legs disabled, per-token recorder in the generic
loop, per-COMP-block footer recorder) on **every** stream, each
decode memcmp-verified against its source. Sample (regenerable
in-scratch): census2 rows ≤16 MiB (138 unique tags; 139 manifest
rows incl. the duplicated `gen-inc-16777216` census row; the two
64 MiB synthetics excluded for dump cost), freshhold fresh sources
(315 files), heldout-equivalent (46 files tree-reselected from
`/usr/bin` 14 + `/bin` 6 + `/System/Library/Fonts` 10 +
`/System/Library/CoreServices` images 8 + `/Library` help images 8;
the original heldout manifest is lost, so this is a same-trees
equivalent, not the 152-file set). Total **1996 cells, 3992
streams, tokdump fails 0, tok_total == footer tok-count sum on
3992/3992** (generic forcing complete — no leg missed a token).

Overall histograms (ours = port streams, apple = Apple streams):

| feature | ours | apple |
|---|---|---|
| RAW blocks | 5531 | 7215 |
| COMP blocks | 19363 | 19464 |
| tokens (rep / new) | 73,763,710 (8,535,393 / 65,228,317) | 74,482,056 (8,470,829 / 66,011,227) |
| mlen range | 2..16,777,215 | 2..16,777,215 |
| dist range | 1..29,196,384 | 1..29,196,384 |
| litrun range | 0..62,448 | 0..62,448 |
| sel histogram (0..7) | 6907095/1040978/587320/**0**/41446685/20307524/2438945/1035163 | 6888548/1009705/572576/**0**/41635498/20821709/2536484/1017536 |
| mode tuples observed | 36 | 33 |

Lane-mode marginals are shared completely: every lane
(lit/tok/len/dist) takes values {0,1,2} on both sides (e.g. dist
0/1/2 = 9771/235/9357 ours vs 9853/204/9407 apple; tok 0/1/2 =
652/9121/9590 vs 635/9172/9657). Exact small values and every
log-bucket of mlen/dist/litrun that appears on one side appear on
the other (bucket presence lists identical); sel=3 never appears
on either side in this sample. Apple-only feature set is empty.
Top tuples both sides: `2100` (8181/8239), `2222` (6249/6263),
`0202` (1940/2049), `1100` (846/846) — tuple order (lit,tok,len,dist).

**Ours-only feature set (the old-OS risk list) — 3 mode tuples,
5 blocks total, all e01, all in freshhold cells:**

| tuple (L,T,N,D) | ours blocks | cells |
|---|---|---|
| `0002` | 1 | fresh-archive-dragnet_HTML.tar-013 e01 |
| `0100` | 3 | dragnet e01 ×2, fresh-image-rules-shot1-048 e01 ×1 |
| `2201` | 1 | fresh-macho-ctest-019 e01 |

Risk reading: these are novel *combinations* of individually
Apple-emitted lane modes (0/1/2 are the standard valid codes;
3–7 are reserved and never emitted by either side). No ours-only
sel value, token kind, or value range exists in 73.8M tokens —
maxima are identical on both sides (mlen 2^24−1, dist 29,196,384,
litrun 62,448). A decoder implementing the lane-mode spec decodes
these tuples by construction (the port decoder does, verified
above); the residual risk is only that some old Apple decoder
builds gate on tuple combinations its own encoder never emits,
which cannot be tested locally against old OS versions (no
downloads per brief). **No removal shipped**: suppressing three
tuples would change bytes on those cells for no gated-safe
evidenced gain. Documented here as the complete ours-only set;
re-run this inventory on any future bed before claiming it empty.

## Item 4 (R3-12) — default workers: bytes machine-independent; scratch query is machine-derived (header fixed)

Derivation (grep-verified): `lzmesh_mt_perf_workers()`
(`port/src/lzmesh_enc.c:3575`) reads `hw.perflevel1count` →
`hw.perflevel1.physicalcpu` → `hw.ncpu` on Apple (`sysconf`
elsewhere), clamps [1,8], fallback 8. It sizes the thread pool
(`lzmesh_mt_pool_reinit`, `:3638`), clamps chunked execution to
pool size (`:4671`), and clamps the effective-worker bound used
by the scratch query (`lzm_eff_workers`, `:5549`). Dispatch
defaults: env `LZMESH_MT_WORKERS` unset → 8 (`:5100`, `:5536`),
then pool + transient-budget clamps. Chunk geometry
(`lzmesh_mt_geometry2`, `:4428`; content detectors + n/32 snap)
has **no workers term** — workers only parallelize per-chunk
encodes whose bytes are fixed per chunk. This machine: perf
12 → clamp **8** (default ≡ w8; w10 clamps to 8).

Evidence (20 cells ≥8 MiB via `port_cli enc`, plen+sha256,
settings default/w1/w4/w8/w10): **byte-identical on 20/20 cells**
(6 holdout2 files × e05/e09 = 12, 4 freshhold-large × e05,
4 census-generated × e05; incl. chunked cls0 shapes
`gen-inc/words/mixed-16MiB`, per1m-8MiB). Corroborates routes2
R2-13 (19 cells × workers {1,2,3,4,6,8} × 50 repeats identical).

What *is* machine-derived: the scratch **query size** at chunked
shapes (probe `lzmesh_encode_scratch_size_ex`, this machine):

| n | level | default (q0) | env W4 (q0) |
|---|---|---|---|
| 16 MiB | e01 | 307,988,215 | 163,998,179 |
| 16 MiB | e09 | 298,222,433 | 159,312,737 |
| 32 MiB | e05 | 397,923,067 | 282,818,507 |
| ≤8 MiB grid | all | env-insensitive in probe | same |

Verdict: **no machine-dependent bytes; no chunk pinning needed**
(geometry is already workers-free). The query variance is
documented-in-header fix, applied comment-only in `2395b0da1`
(`port/include/lzmesh.h:187`): default-policy derivation named
(perf-core sysctls, clamp 8, undetectable→8) + "query result
varies with effective worker count — query on the target
machine/env; encoded bytes never vary with it". The header
already stated byte-identity across workers (`:120`, ex-API
paragraph); this closes the derivation/query gaps. No other
code change.

## Gates (final tree `2395b0da1`)

- **Census2-subset vs tip** (full census2 manifest run, stronger than
  subset): tip driver (pre-header-edit sources) and final driver
  (final tree) both **564 cells, viols 0, breaks 0** vs live Apple;
  plen diffs tip-vs-final = **0**; viols_new (tip-clean → final
  viol) = **0**. The only code-tree delta is the header comment.
- **make test**: `ROOT-TEST-GREEN` rc=0
  (`make BUILDDIR=<scratch>/build-final test`; the 5 `FAIL`-substring
  log lines are XFAIL/summary text, gate itself passes).

## Files changed

- `HOLDOUT2-MANIFEST.tsv` (new; freezes `3cd98398c` superseded by
  `18e3a35a1`, see correction note).
- `port/include/lzmesh.h` (comment-only, `2395b0da1`).
- `REPORT.md` (this file; routes2 report preserved in git history).
- No encoder/decoder logic changes; no tuning on holdout2; no
  README/claim edits (proposal above for parent at re-land).
  Scratch harness, corpus, drivers, results under
  `.../holdout2/tmp-api-tmp/work/` (`assemble.py`, `manifest.tsv`,
  `results-holdout2-tip.tsv`, `holdout2-viols.tsv`, `abba-large.json`,
  `abba-large-perfile.json`, `run_abba*.py`, `workers.json`,
  `run_workers.py`, `maketokdump.py`, `tok/`, `item3-records.json`,
  `item3-summary.json`, `results-census2-{tip,final}.tsv`,
  base worktree `base-1e1860c19/`).

## Reproduction (scratch)

```
S=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/holdout2/tmp-api-tmp/work
python3 $S/assemble.py            # corpus+manifests (pre-freeze form)
cc -O2 -std=c11 -Iport/include -o $S/batch_tip \
  /Volumes/NVME/lzmesh-cleanroom-ws/evidence/lane-reports/perfharness1-src/batch_driver.c \
  port/src/lzmesh_enc.c port/src/lzmesh_dec.c -ldl -lpthread
$S/batch_tip dual $S/manifest.tsv --levels e00,e01,e05,e09 --full
git worktree add --detach $S/base-1e1860c19 1e1860c19  # + batch_base build
python3 $S/run_abba.py && python3 $S/run_abba_perfile.py
python3 $S/maketokdump.py         # forced-generic tokdump.c in scratch
python3 $S/run_item3.py           # encdump + tokdump all streams
python3 $S/run_workers.py         # port_cli plen+sha256 cross-check
make test BUILDDIR=$S/build-final # ROOT-TEST-GREEN
```

HOLDOUT2DONE freeze=18e3a35a1(312files,sha256:14fc1e12) viols=30/1248=2.40% worst=+9512B/+0.24% abba-large-real=2.00x(mustdecide:accept-proposed) ours-only=3-tuples/5blocks workers=bytes-identical(header-doc-fixed) census2=0 maketest=GREEN


