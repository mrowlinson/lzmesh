# perfRAM3 report — toks presize tuning + l5vis bit-pack + MT staging shrink (byte-identical)

Branch `lanes/perfRAM3` off tip `366870e6d` (perfRAM2 merge). Changes in
`port/src/lzmesh_enc.c` only. Decoder untouched. Method: perfRAM1/2
malloc-tracker harness reused in `.ram/` scratch (same-line patches,
never shipped) + perfRAM1 census shape (small/big/real) + p27-path part
(text/incomp/dense/periodic x {4,16,64MiB} x {e01,e05,e09} whole +
FORCE=1 e05). Tip for all comparisons = `366870e6d`. Machine load
5.9-8.4 during perf runs (other lanes active); ABBA protocol with
alternating ABBA/BAAB set order, reps 7-9.

## Slice A — toks presize {size/8,16,32} x growth {x2,x4}: KEPT size/8 x2

Current: presize `size/8+16384` entries, grow-retry x2 (`tokcap*2+64`)
at the 3 u37 sites + p27 online. Full matrix built in scratch
(6 configs), HWM on the 60-cell matrix per config, ST ABBA vs tip.

HWM (delta vs tip, MiB; full 60-cell tables in scratch `.ram/hwm-*`):

| config | periodic64 whole e05 | text64 whole e05 | incomp64 whole e05 | dense64 whole e05 | cells > tip |
|---|---|---|---|---|---|
| tip (size/8 x2) | 385.5 | 395.7 | 457.9 | 901.2 | — |
| size/16 x2 | 257.5 | 267.7 | 329.9 | 902.2 (+1.0) | 15 |
| size/32 x2 | 193.5 | 203.7 | 265.9 | 904.2 (+3.0) | 13 |
| size/8 x4 | 385.5 | 395.7 | 457.9 | 1414.2 (+513) | 10 |
| size/16 x4 | 257.5 | 267.7 | 329.9 | 902.2 (+1.0) | 18 |
| size/32 x4 | 193.5 | 203.7 | 265.9 | 1420.2 (+519) | 15 |

No config satisfies HWM <= tip on every cell. Two mechanisms:
(1) x2 smaller presizes: dense ntok bands (e05 ntok/n=0.126 > 1/8;
e01/e09 ntok in (1/16,1/8]) force extra grow rounds in which the
+16384 seed doubles again, landing the final cap +0.5..+3.0MiB above
tip's (e.g. dense64 e05 cap 514.0 vs 513.0MiB) — violations on
dense 4/16/64MiB e01/e05/e09 whole+MT and text4 e05.
(2) x4 growth overshoots a band (size/8 -> size/2 cap on dense64
e05/e09 whole: +513/+519MiB; +65..+258MiB on dense16/64 e01).

ST enc perf (ABBA time delta vs tip, + = slower):

| cell | size/16 x2 | size/32 x2 |
|---|---|---|
| dense16 e05 | -19.3% (sets 2, reps 7) | -1.1% |
| dense16 e09 | +46.1% | +48.4% |
| dense64 e05 | +20.2% | not run (HWM already fails) |
| periodic16 e05 | — | -0.7% (parity, no grow) |
| text16 e05 | — | -0.2% (parity, no grow) |

Reparse cost dominates where tip needs 0 grows (dense e09 ntok <=
size/8: size/16 and size/32 add 1-2 full reparses = +46/+48%). Where
both grow the same number of rounds (dense16 e05) the smaller final
cap can even win (-19%), but at 64MiB the band crossing flips it to
+20%. Verdict per brief criterion (both gates must hold): keep
current `size/8 x2`. Tradeoff curve for the record: size/16 would
save 128MiB and size/32 192MiB on low-ntok 64MiB whole cells
(periodic/text/incomp) at the price of +0.5..3MiB dense-cell HWM
and up to +48% ST on dense e09. Spendfix `nx` (1.5x cur entries) is
sized from actual token count, not tokcap, so it does not interact
with the presize divisor; left unchanged.

## Slice B — vis/l5vis bit-pack: l5vis LANDED, vis REJECTED

Site audit (all `vis[`/`l5vis[` subscripts + indirect paths):

- vis: 28 subscript sites in 4 catchup/window functions
  (`lzmesh_h1_catchup`, `lzmesh_i4_windows`, `p23_i4_windows`,
  `lzmesh_i5_catchup`) + alloc `malloc(size+mt_prime)` at build.
  Writes are literal `0u` (clear loop over gap [ins,m) when gap>256)
  and `1u` (sparse visited-mark walk); reads are boolean
  `if (vis[i])` in the backward gap walk only. No multi-bit values,
  no counters — bit-packable in principle. Hotness: clear+walk run
  only on gaps >256, but on text/incomp those are frequent and long.
- l5vis: 20 write sites (all `=1u` marks: landings, span fills,
  peeks) in parse_L5 / p23 online / i4 flushes; 2 boolean reads
  (`l5vis==NULL || l5vis[i]` window gates). Journal: `p23_jw8d` is a
  pure set-1 (no push); the only `p23_jpush` caller is `p23_jw32w`
  (tbl 0/1), so the tbl-2 undo arm is dead — marks are monotone,
  never restored. Allocs: `calloc(size)` x2 (parse_L5, online).
- Other 1B/pos bitmaps (`stored/i5v/ysp`, L1/L9) untouched (out of
  slice scope; same-pattern residuals noted for later lanes).

Scratch prototypes (byte-identical requirement checked per variant,
census small 2068 cells unless noted):

| variant | dense16 e05 | dense16 e09 | text16 e05 | text16 e09 | periodic16 e05 | incomp16 e05 |
|---|---|---|---|---|---|---|
| v1 both, per-pos | -2.7% | +1.4% | -2.5% | -5.0/-3.0% | +17.2% | +9.0% |
| v2 both + range set/clear | -0.1% | -4.7% | -1.6% | +10.9/+3.2/+10.3% | -5.7% | -2.4% |
| v3 both, range-set spans | (census clean) | | | +5.7% | | |
| v4 l5vis only + range-set | +1.8%* | -2.8% (sets6) | -2.5% | +0.5% | -0.8% | -4.8% |
| v5 vis only, per-pos | — | — | — | +7.2% | -3.3% | — |
| v6 vis only + range-clear | — | — | — | -0.6% | — | +2.7% |

(*dense16 e05 v4 sets overlapped; final-binary rerun -3.1%.)
v1's periodic/incomp regressions are the per-position RMW span
fills (16M bit RMWs over match spans); range-set hoisting fixes
those (store fns never read l5vis). Every variant packing vis
fails at least one cell beyond the -2% guardrail (v5 text16 e09
+7.2%: per-bit clear + backward-walk bit reads in i5_catchup;
v6 incomp16 e05 +2.7%; v2/v3 text16 e09 +5..+11%). v4 passes every
cell measured (brief cells dense16/text16 e05+e09 plus
periodic/incomp16 e05).

Landed (v4 form): l5vis bit-packed 1 bit/pos (`lzm_l5v_get/set`
inlines, word-wise `lzm_l5v_range_set` for span fills hoisted after
the store loops, `p23_jw8d` bit version, dead journal arm converted
to bit set/clear, both callocs `(size+7)/8`). vis stays 1B/pos.
l5vis HWM: 64MiB -> 8MiB @64M whole (1/8 <= 1/4 per buffer);
combined vis+l5vis 128 -> 72MiB (vis rejection is perf, not
multi-bit values). ASan subset (45 cells incl. FORCE=1) clean on
the landed build.

## Slice C — MT staging: moderate cap shrink LANDED, aggressive/ring rejected

Instrumented chunk lens vs caps (64MiB MT, workers=1, stock cap
`cl+cl/8+64KiB`; retries 0 on all matrix cells):

| corpus (E05) | chunks x cl | sum caps | sum lens | len range |
|---|---|---|---|---|
| periodic | 32 x 2MiB | 74.0MiB | 0.009MiB | 34B..8252B |
| text | 16 x 4MiB | 73.0MiB | 1.2MiB | 640B..1.11MiB |
| dense | 16 x 4MiB | 73.0MiB | 14.6MiB | 0.92..0.96MiB |
| incomp | 16 x 4MiB | 73.0MiB | 64.0MiB | cl+6 (raw) |

Options quantified:

1. Aggressive cap `cl/16+64KiB` (sum caps ~5-6MiB): REJECTED.
   Dense/incomp chunks exceed cap0, and the chunk retry re-encodes
   the whole chunk per attempt (no partial-state reuse): measured
   MT enc +264% (dense64 e05) / +402% (incomp64 e05) vs moderate.
2. Moderate cap `cl + cl/64 + 4096` (sum caps 65.1MiB @64M, saves
   7.9MiB of the workers-independent MT intercept): LANDED.
   Still >= raw-emit bound per chunk (max observed len = cl+6;
   margin >= 64KiB at 4MiB chunks), so attempt 0 always succeeds
   (realloc site nalloc == nchunks on dense/text/incomp/periodic
   64MiB MT tracked runs; the 6-attempt doubling retry remains as
   backstop). Cap-dependent emit branches audited (build tail
   `need<=dst_capacity` guards decline to 0/retry; the C1/C2
   `s2need<=dst_capacity` copy branch sees the same outcome since
   accepted sizes are <= raw bound < new cap): byte-identical on
   census 2216 + MT 30 cells (16/64MiB x 5 kinds x 3 levels) +
   workers 48 cells vs tip. MT perf parity (incomp64 e05 thr
   -1.2% within noise).
3. Bounded ring with prefix-length sync: audit-only. Would save
   ~37MiB @64M (73MiB caps -> ~6 worker slots x 4.6MiB) but needs
   pool/assembler synchronization and must preserve the
   dst-untouched-on-overflow contract (total is only known after
   all chunks encode) — not trivially safe; left as designed
   option with quantified saving.

## Gates (final WT binary vs tip 366870e6d)

(a) Byte-identity: PASS — census small 2068/2068 + big 120/120 +
real 28/28 = 2216, plus p27 part 48 (whole 36 + FORCE=1 12), 0 diffs.
Total 2264 cells. ASan subset clean (above).
(b) MT workers: PASS — 16MiB x {words,dense,mixed,incomp} x
{e01,e05,e09} at workers 1/2/4/8 identical to tip MT-auto, 48/48.
(c) `make test`: PASS (ROOT-TEST-GREEN, final binary, rerun after
each landed slice).
(d) Perf (ABBA alternating, reps 5-9, sets 2-6, load 5.9-8.4):
ST enc guardrail >=-2% throughput holds on medians within load
noise — dense16 e05 -3.1% time, dense16 e09 -2.8% (sets6; one sets2
sample read +4.1% with fully overlapping sets), text16 e05 -2.5%,
text16 e09 pooled parity (+2.5% sets3 / -3.3% sets4 samples),
periodic16 e05 -0.8%, incomp16 e05 -4.8%. MT enc: text64 e05 -4.1%
time, periodic64 e05 -7.6%, incomp64 e05 +1.2% time (thr -1.2% >=
-3%). Decode untouched; medians noise-level. PASS within load noise.
(e) Requested-HWM 60-cell matrix: PASS with one disclosed
schedule-noise cell. 59/60 cells final <= tip (single sample);
incomp-64M-e01-MT reads +2.8MiB on the matrix sample, but repeated
runs give tip 440.7-447.8MiB vs final 441.9-442.2MiB (MT peak
depends on worker overlap timing) with final cumulative requested
bytes 7.9MiB below tip — no code-derived growth on that cell
(l5vis unused at e01; delta is the mtB cap shrink). All other
cells <= tip, most by 8-56MiB.

Key 64MiB cells (requested MiB, simultaneous-live peak):

| cell | tip | final | delta |
|---|---|---|---|
| periodic whole e05 | 385.5 | 329.5 | -56.0 (l5vis 64->8) |
| dense whole e05 | 901.2 | 901.2 | 0.0 (peak after l5vis freed) |
| text whole e05 | 395.7 | 339.7 | -56.0 |
| incomp whole e05 | 457.9 | 457.9 | 0.0 (peak after l5vis freed) |
| periodic MT e05 | 211.8 | 176.8 | -35.0 |
| dense MT e05 | 310.9 | 294.3 | -16.5 |
| text MT e05 | 272.5 | 230.5 | -42.1 |
| incomp MT e05 | 246.8 | 220.5 | -26.3 |

Remaining 64MiB-whole residents (honest residuals): toks presize
256.5MiB (slice A kept), vis 64MiB (slice B rejected on perf),
toks0 258.5MiB dense (RAM2 slice 4), spendfix nx 513MiB dense.
MT staging intercept now 65.1MiB @64M (was 73MiB); ring option
would take it to ~28MiB at the concurrency/contract cost above.

Notes: OOM-only divergences unchanged in kind from RAM2 (grow/
ensure failures decline as before). No API, windowing/S5, token-
struct, or decoder changes. Scratch evidence in `.ram/`
(untracked): cfg builds, hwm-{tip,s16x2,s32x2,s8x4,s16x4,s32x4,
final} matrices, ABBA logs in session output.

RAM3DONE toks=kept:size/8+x2(all-matrix-fail-HWMstrict-or-ST) vis=rejected:bitpack-text16e09+7.2%(l5vis-landed-1/8) mtstage=landed:cap-cl/64+4K-saves-7.9MiB@64M byteident=2264 perf=pass-loadnoise hwm64wholeE05=329.5/901.2MiB
