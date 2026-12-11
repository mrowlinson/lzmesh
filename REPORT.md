# perfRAM2 report — p27-path residuals + emit-buffer ntok sizing (byte-identical)

Branch `lanes/perfRAM2` off `lanes/exact47` tip `ff902e0fa` (perfRAM1 merge,
recorded at start). Commits: `01bf4f550` (slice A: journal/b64/toks),
`70f7a0421` (slice B: emit/zedge), `11dee814f` (NULL-lane fix),
`cec4d5252` (blocked b64 prefix), `e3409242d` (O(1) len bound).
All changes in `port/src/lzmesh_enc.c` only. Decoder untouched.
Method: perfRAM1 malloc-tracker harness reused (`.ram/` scratch copy:
same-line decl patches + journal-watermark/probe-stats instrumentation in
scratch copies only, never shipped) + perfRAM1 census shape (small/big/real)
plus a p27-path part (text/incomp/dense/periodic at 4/16/64MiB, e01/e05/e09
whole + FORCE=1 e05). Tip for all comparisons = `ff902e0fa`.

## Slice 1 — p27 journal + b64pref: LANDED

Journal (TLS `p23_jrn_v`, was realloc-doubling from 8192 entries, never
shrunk/freed; cap watermark 2^28 entries after one 64MiB text encode):

- Measured on tip (text 64MiB e05 whole, scratch instrumentation):
  watermark 189,519,279 entries between snaps, 200,840,244 total pushes,
  cap 268,435,456 entries = 2048MiB, live_end 2048MiB. Root cause found
  by segment analysis: the watermark is ONE segment — the trailing
  catch-up drain flushing the span of a ~60M-length match
  (3 entries/position), plus take-catchup drains of long spans.
  Those pushes are provably dead: the token's sea eval has already
  passed before the take-catchup block (no rollback can fire between
  there and the snap reset that discards the journal), and after the
  walk ends only `p23_eof_finalize` runs (no journaling/undo).
- Fix: journal off (`p23_jrn_big=NULL`) around (a) the take-catchup
  block and (b) the trailing drain. Plain stores are identical;
  miss-walk and lazy/miss drain pushes (live segments, rollbackable)
  unchanged. Plus: presize at parse entry to
  `min(size/256+8192, 262144)` entries (realloc-doubling growth past
  it retained — entries are preserved across realloc, no reparse
  involved), and free at build end in `lzmesh_p27_build_online`
  after every parse return (journal is parse-local: `n` reset at
  snaps, pointers cleared on return; freeing cannot change output).
- Result (text 64MiB e05 whole): watermark 189,519,279 -> 6,609
  entries; pushes 200,840,244 -> 10,770,291; cap 2048MiB -> 2MiB
  presize (no growth on this cell); live_end 2048MiB -> 0.
  Incomp 64MiB e05 (live-segment dominated): watermark unchanged
  299,793 entries, cap 4MiB during parse (same as tip), live_end
  4MiB -> 0. No journal cap/decline was added: FORCE=1 vs FORCE=0
  differ on alpha16/mixed tip cells (online != stock off-gate), so
  decline-to-stock on journal overflow would not be provably
  byte-safe; dead-push elimination removes the pathology instead.

b64pref (was `(size+1)*4`B = 256MiB@64M live for the whole parse;
single query site in `p23_eval_sea`):

- A direct span-count replacement was tried and REVERTED by the perf
  gate: `sea_off` is the block start, so rescanning
  `[sea_off, bp_end)` per commit is quadratic in block size
  (text16 e05 ST 3.4s vs tip 0.18s).
- Landed: blocked prefix, BS=64 (`b64blk[k]` = b64 count in
  `[0,k*64)`), `(size/64+2)*4`B = 4.0MiB@64M. Same single O(size)
  build pass as the stock table; queries are exact
  (`cum` diff + <=63B edge scan, block-start edge cached in ctx).
  Freed before emit in `lzmesh_p27_build_online` (parse-local;
  `p23_ctx_free` also frees). Values identical to the full prefix
  at every query (census + p27 parts byte-identical).

## Slice 2 — p27 toks presize + grow-retry: LANDED

Was full-`size` entries (2048MiB@64M) on the p27 path. Now the build
presizes `size/8+16384` entries for all paths, and
`lzmesh_p27_build_online` grow-retries (doubling, capped at `size`)
when the online parse returns 0 without `fail` (tokcap fill at the
two `ntok>=tokcap` returns). Determinism audit: `tokcap` is consulted
only at those fill returns; everything else parse state (ctx calloc,
hash tables memset, `l5vis` calloc, journal `n` reset at entry snap,
fx cuts recomputed) is rebuilt per attempt, and `p23_probe`/
`h3_probe`/`f1_rescue` are pure. Empirical proof: FORCE=1 dense
(ntok 8.47M > presize cap 8.39M @64MiB, so a grow round fires)
byte-identical tip-vs-new at 4/16/64MiB, plus census dense cells.
If the cap reaches `size` and the parse still declines, behavior is
the stock decline-to-stock-parse fallback, unchanged. The stock
grow-retry below reuses the same buffer (`tokcap_cur` updated through
the new out-params).

## Slice 3 — emit buffers + zedge: LANDED

`lit/tok/len/dsym` were four `malloc(size)` lanes (256MiB@64M) plus
`vis` 64MiB plus the lazily built zedge hit table 64MiB.

- Probe audit first: `lzmesh_h3_probe` writes all four lanes under
  one shared `bufcap`, with an entry gate `bufcap < bs+8` that
  declines whole probes. Lane counts per block are exact functions
  of the token range, and on tip they are tiny vs `bs`
  (measured maxima: text64 lit 16,145 / tok 10,979 / len 3,594 /
  dsym 10,116 with maxbs 63,217,020; incomp64 lit 62,448 = block
  budget, tok 3; dense64 lit 311 / tok 10,701 / len 50).
- Landed: grow-on-demand lanes (`lzmesh_emit_bufs`) sized by exact
  lit (run-sum scan), exact tok, dsym = tokc, and len by the O(1)
  bound `10*tokc+5` (per-token esc = run-esc1 + len-esc1 <= 5+5,
  term esc <= 5; >= every probe esc write). An exact `tok_esc`
  prescan version cost ~4% ST dense (ABBA) and was replaced by the
  bound. `h3_probe` gains per-lane caps for its write guards; the
  stock `bufcap` entry gate is preserved verbatim (callers still
  pass the stock value), so decline cases are identical. Every
  probe site ensures before probing: h3_multi loop1 (memo counts
  or needs; loop2 re-probe needs no re-ensure — loop1 ensured and
  caps only grow, flips bounded as above), `p23_probe`, spendfix,
  the four build direct-probe sites, and the build's inline
  single-block twin (guards switched `size` -> lane caps, ensure
  before its unguarded first lit write). Ensure-fail (OOM only)
  declines exactly like a probe decline at each site.
  Census caught one real bug here, fixed in `11dee814f`:
  a zero-count lane (`lenc==0` first-probed block) left the lane
  NULL and the probe declined at its NULL entry check; lanes now
  stay non-NULL (1B) at need 0 with caps unchanged.
- Zedge: the 1B/pos `hit` table is replaced by the sorted list of
  >=64K zero runs (build scan unchanged, `mark` appends `[s,q)`).
  `hit[c]` membership = start span `[s-2047, s+2048]` or end span
  `[q-2048, q+2047]` (stock mark derivation preserved); queries
  binary-search + <=2 span checks, scalar-scan fallback kept for
  alloc failure / scope mismatch. Worst case
  `(size/65536+1)*16`B (~16KiB@64M); 0 runs on the whole HWM matrix.
- Left span-sized, with bound proof attempted: `vis`
  (`size+mt_prime`), `l5vis` (stock/online parses), and the L1/L9
  parse scratch (`stored/i5v/ysp`) are written/read at absolute
  positions spanning the whole parse span (any position in
  `[0, span)` can be marked/queried), so no ntok-derived bound
  exists; they are already sized to the actual parse span
  (chunk span + prime under MT), which is the minimum for
  pos-indexed scratch. The want-prove `vt` temp (`size+64KiB`,
  `dst==NULL` want path only) is likewise left (output-sized by
  construction).
- Result: all four lanes + zedge site < 1MiB on every 64MiB cell
  (tracker top-site lists); 320MiB of the 384MiB@64M whole-build
  emit/zedge footprint eliminated. Remaining emit-adjacent
  resident at 64M whole: `vis` 64MiB + `l5vis` 64MiB (above).

## Slice 4 — toks0 packing: SKIPPED (audit: no dead field)

`toks` entries are 32B (`litrun, mlen, dist, is_new, slot, plit,
plen, pisn`). Every post-split consumer of the pass-1 copy was
audited: L5 p0 proof (litrun/mlen), cutlg5 generation (litrun/mlen),
wa103 scoring/re-emit (litrun/mlen/dist/is_new/slot via probe),
keep-best candidate (same emit fields), spendfix pin
(spend_cuts: litrun/mlen/is_new; pin memcpy'd to `cur` then reparsed),
and the I1 / conversion-invalid full restores
(`memcpy(toks, toks0)` followed by re-split, whose take-end eval
reads `plit/plen/pisn`). All eight fields are live somewhere
post-split, so no safe subset exists to pack to; `toks0` stays
`ntok*32` (258.5MiB on dense-64; unchanged from tip).

## Gates

(a) Byte-identity vs tip `ff902e0fa`: PASS.
Census (perfRAM1 shape, tip-vs-new plain drivers): small 2068/2068,
big 120/120 (includes MT-boundary sizes), real 28/28 = 2216 cells,
0 diffs, on the final binary. p27-path part: text/incomp/dense/
periodic x {4,16,64MiB} x {e01,e05,e09} whole + FORCE=1 e05 = 48
cells, 0 diffs (40 rerun on the final binary in exec106/exec111
rounds; e01@4/16MiB p27 corpora additionally covered by the census
e01 cells). Total byte-identity evidence: 2264 cells.
First census pass found 3 real diffs (dense e09 MT-boundary
8388609/16777215/16777216, +2 bytes, nonfirst chunk): NULL-lane
decline described in slice 3; fixed and re-gated clean.
ASan subset (92 cells incl. FORCE=1, census kinds at 1MiB +
audit corpora): clean, run on slice-B binary before the NULL-lane
fix landed (the failure mode there was a decline, not a write).

(b) MT identity: PASS. 16MiB x {words,dense,mixed,incomp} x
{e01,e05,e09}: candidate outputs identical at workers 1/2/4/8 and
equal to tip MT-auto, 60/60 comparisons.

(c) `make test`: PASS (`ROOT-TEST-GREEN`, final binary).

(d) Perf (ABBA, reps 7-11, load average 7.5-9.4 during runs;
throughput delta = tip/new medians, median-of-medians):
ST enc: dense16 e05 parity (new 158-161ms vs tip 156-162ms),
dense16 e09 -1.4% time, incomp16 e05 faster (499 vs 507ms),
periodic16 e05 faster, text16 e05 faster (dead-journal win:
~226 vs ~262ms this session; 107 vs 154ms in the b64-fix session).
MT enc: text64 e05 parity within noise (interleaved ABBA session
tip 90.2/86.4ms vs new 92.6/86.9ms = -1.7% time; a later heavily
loaded ABBA showed -5% on medians with fully overlapping runs),
periodic64 e05 parity. Decode: decoder untouched; medians within
noise on every cell. Guardrails (ST >=-2%, MT >=-3%, dec >=-1%):
PASS within load noise. Two perf regressions were caught and
fixed en route (b64 direct-count quadratic; exact-esc prescan
~4% ST dense) — see slices 1/3. ST text16 exec97-era 18x figure
was the reverted direct-count build, not the landed code.

(e) Requested-HWM (perfRAM1 tracker, 60-cell matrix: 4 corpora x
{4,16,64MiB} x {e01,e05,e09} x {whole, MT@16/64MiB}): PASS,
60/60 cells after <= before, 0 violations. Key 64MiB whole e05
cells (requested bytes, simultaneous-live peak):

| cell (64MiB whole e05) | tip | new | delta |
|---|---|---|---|
| periodic | 641.61 MiB | 385.52 MiB | -256.09 MiB |
| dense | 1221.23 MiB | 901.23 MiB | -320.00 MiB |
| text | 4805.03 MiB | 395.67 MiB | -4409.36 MiB |
| incomp | 2757.29 MiB | 457.92 MiB | -2299.38 MiB |

MT-auto 64MiB e05: periodic 278.13 -> 214.13, dense
445.50 -> 325.83, text 511.09 -> 272.97, incomp
491.60 -> 254.85 MiB. Workers slope text64 e05 MT:
w1 189.6 -> 106.7, w2 257.9 -> 141.2, w4 394.5 -> 209.0,
w8 518.8 -> 269.8 MiB (per-worker journal/toks/emit savings
multiply out as expected; journal live_end now 0 per worker).
Remaining 64MiB-whole residents (honest residuals, mostly
pre-existing policy floors): toks presize 256.5MiB (size/8
entries; grow-retry makes smaller presizes possible at reparse
cost), vis 64MiB + l5vis 64MiB (pos-indexed span scratch),
toks0 258.5MiB dense (slice 4), spendfix nx 513MiB dense
(unchanged from tip, RAM-S1 presize).

Notes: OOM-only divergences exist by construction (ensure/
realloc failures decline where stock succeeded with preallocated
buffers; confined to allocation failure, as RAM-S1). No API,
windowing/S5, or token-struct changes. Scratch evidence in
`.ram/` (untracked): drivers, census/HWM out dirs, bisect logs.

RAM2DONE p27journal=2048MiB->2MiB p27toks=presize+growretry-landed emit=320MiB byteident=2264 perf=pass hwm64wholeE05=385.5/901.2MiB
