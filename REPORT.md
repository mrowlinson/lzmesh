# perfRAM6 report — MT bounded output ring + budgeted spill + shrink (byte-identical)

Branch `lanes/perfRAM6` off tip `af8e6bf96`. Change in
`port/src/lzmesh_enc.c` only. Geometry, chunk encode, decoder,
API untouched. Scratch harness in `$TMPDIR/r6/` (census/probe
drivers, malloc tracker, instrumented lens/staging builds).

## Contract audit (read first, per brief)

- Public header ([lzmesh.h](/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfram6/wt/r/port/include/lzmesh.h:89)):
  "In the chunked path dst is written only on success: if
  dst_capacity cannot hold the chunked total the call returns 0
  with dst untouched (never partial)."
- Driver assembly (tip): buffers every chunk, computes
  `total = 1 + sum(len_i - 1)`, returns 0 before any `memcpy`
  when `total > dst_capacity`. Chunk buffers are held precisely
  to allow that pre-check. Early dst writes are therefore
  forbidden unless fit is proven in advance.

Bound proof. Let `cap0(cl) = cl + cl/64 + 4096` (RAM3 attempt-0
cap) and `bound = 1 + sum(cap0(cl_i) - 1)`. `cap0 >= cl + 6`
(raw-emit bound) and every accepted emit returns
`<= dst_capacity` (need guards throughout; chunk 0's
`encode_whole` last-resorts to RAW at the same cap; non-first
paths RAW-fallback on 0 in-attempt). So attempt 0 always
succeeds with `len_i <= cap0(cl_i)`, hence `total <= bound`
always (tracker: `nalloc == nchunks` on all 64MiB MT cells,
retries 0). When `dst_capacity >= bound` overflow is
impossible and the completed prefix may stream into dst with
the dst-untouched-on-overflow contract preserved vacuously.
Standard sizing `n + n/8 + 4096` (75,501,568 at 64MiB) exceeds
bound (65.13MiB @2MiB geometry, 65.06MiB @4MiB), so streaming
is the common case; tight dst (exact-fit) uses retained mode.

## Baseline (tip, instrumented, 64MiB e05 MT auto)

| corpus | chunks | eff workers | sum caps | sum lens-1 |
|---|---|---|---|---|
| periodic | 32 x 2MiB | 8 | 65.13MiB | 9KiB |
| text | 16 x 4MiB (long-repeat) | 6 | 65.06MiB | 1.22MiB |
| dense | 16 x 4MiB | 6 | 65.06MiB | 14.64MiB |
| incomp | 16 x 4MiB | 6 | 65.06MiB | 64.00MiB (cl+6 each) |

Worst case for pure streaming-retention reasoning: chunk
offsets need prefix lens; if chunk 0 finishes last, all other
lens must be held (incomp: ~60MiB). Typical in-order
completion bounds the window to about the worker count.

## Landed design (dual mode)

Streaming mode (`dst_capacity >= bound`): workers encode into
a ring of `ceil(eff_workers/2)` lazily-touched slots
(`ci % nslots`, buffer `cap0(chunk)`; encode still called with
capacity `cap0(cl)` so cap-dependent emit branches on the
last partial chunk are unchanged). A worker claims its slot
only on its resume turn (`ci == slot_resume[s]`, slot free);
otherwise it spills to a private buffer (shrink-to-len when
`len < cap/2`) while the spill budget allows, else waits for
a drain broadcast. Publishers drain the completed prefix
into dst under `smu`, freeing slots/spill buffers. The
resume rule prevents a later same-slot chunk snatching the
freed slot from the drain_next owner (preemption window);
the owner always claims (free slot, resume == drain_next,
alloc inside reserve): no deadlock under any completion
order. Spill budget `sumcaps - reserve` caps total staging
(slots touched + spill in-flight caps + retained spill lens)
at `sumcaps` — never worse than tip.

Retained mode (`dst_capacity < bound`, or slot setup OOM):
tip structure unchanged (total checked before any dst write),
plus shrink-to-len after encode when `len < cap/2` (near-cap
raw chunks skip: shrink realloc measured +5.8% on incomp for
~68KiB/chunk saved). Bytes unchanged; failed shrink keeps
the buffer.

Quantified rejections (ABBA, this box, load 12-17):
pure ring slots=workers, no spill: text64 e05 +29.5% time,
periodic +9.1% (straggler chunk 0: lens 1.1MiB vs <=27KiB for
text chunks 1+; workers idle at full slots). slots=16 (=nch,
no waits) still +6.9% (broadcast herd under one cond).
Spill budget = reserve (total <= 2*reserve): incomp +12.6%.
Budget = sumcaps-2*reserve: incomp +4.8..+11.2%. Both
rejected on perf; landed budget above passes (below).

## Staging results (requested bytes)

Generous dst (n+n/8+4096, streaming): simultaneous staging
peak from instrumented counter (slot bytes + spill bytes):

| corpus | tip staging | RAM6 staging peak | overall tracked HWM tip -> RAM6 |
|---|---|---|---|
| periodic | 65.13MiB | 24.42MiB | 147.8 -> 107.1MiB |
| text | 65.06MiB | 32.59MiB | ~187 -> 154.0MiB |
| dense | 65.06MiB | 37.5-38.4MiB | ~227 -> 199.7MiB |
| incomp | 65.06MiB | 65.06MiB (ceiling) | ~180 -> 180.2MiB |

Incomp honest residual: chunk 0 (whole semantics) straggles
the fast primed raw chunks, workers spill ahead until the
budget (sumcaps) fills; lens ~= caps so work-ahead buffers
cost cap-size each. Any smaller budget fails incomp perf
(above). Staging is nevertheless never above tip (budget
proof), and down 27-41MiB on the other three corpora.

Tight dst (dcap == total, retained+shrink; tracker sites
cap-inflight / retained-lens, overall in parens):
per8192 16.28MiB + 9KiB (99.0 vs tip 147.8 overall);
dense 24.40MiB + 14.67MiB (204.4 vs 224.8);
incomp 65.06MiB + 0 (shrink skipped; 180.0 vs 178.9, noise).
Tip staging site is 65.13/65.06MiB on every cell.

## Gates (final binary vs tip af8e6bf96)

Byte-identity 1193 cells, 0 fails: census 484 (13 kinds x
9 sizes incl 0..2MiB+1 x e00/e01/e05/e09, forced chunk
64KiB, + seed subset) + workers 144 (1MiB/2MiB/8MiB x
words/dense/mixed/incomp x e01/e05/e09 x workers 1/2/4/8)
+ natural 114 (8MiB-1/8MiB/8MiB+1/12MiB/16MiB/32MiB boundary
sizes) + overflow 240 (dcap = T-1/T/T+1 per config;
T-1 asserts rc=0 and dst byte-identical to prefill on both
binaries) + bound 136 (dcap = B-1/B/B+1, forced and natural
geometry; B = 68,288,481 @2MiB-geom / 68,222,961 @4MiB-geom
at 64MiB) + skew 75. Decode-check asserted on every
successful probe cell.

Adversarial completion-order mixes (gate + stress): skewA
dense chunk0 + periodic rest, skewB incomp chunk0 + dense
rest, skewC periodic/periodic/dense/incomp/periodic
segments, skewD alternating incomp/periodic, skewE words +
incomp; forced 1MiB chunks at 16MiB x e01/e05/e09 x workers
1/2/4/8, natural 4MiB segments at 64MiB, tight-dcap variants.
Stress: 30 further repeats (24 forced + 6 natural 64MiB e09),
60-120s timeouts, 0 timeouts/diffs.

Sanitizers/tests: ASan 7 cells (skew generous, incomp
dcap=T-1/T) clean; TSan streaming skewC and tight incomp
0 warnings (tip tight also 0); port concurrency unit
1184 checks pass; root tests api_contract 41 + roundtrip
152 + CLI smoke pass (run manually: root Makefile breaks
with absolute BUILDDIR in its `./` recipe; builds used
$TMPDIR scratch, code unaffected).

## MT perf (ABBA enc time delta, B=RAM6; neg = faster)

| cell | delta | sets x reps | load |
|---|---|---|---|
| periodic64 e05 | -1.59% | 3x5 | ~14 |
| text64 e05 | -4.64% | 6x7 | ~14 |
| dense64 e05 | +2.95% | 3x5 | 29-36 (sets overlap fully; dec +6.9% noise) |
| incomp64 e05 | +0.75% | 3x5 | 29-36 |
| text64 e01 / incomp64 e01 (slots=workers variant) | -5.30% / -1.25% | 3x5 | ~14 |

All within the >=-3% throughput bar at final settings under
load; dense e05 sets fully overlap. Decoder untouched
(dec deltas are noise, -9.7..+6.9% across runs).

Residuals/corners: (1) streaming chunk-fail after partial
drain would return 0 with a dst prefix — unreachable under
the encoder invariants (slot pre-touch allocs, RAW fallback
at cap0 >= cl+6 always succeeds, END/len validated before
publish; drain re-checks len <= cap0 and dst room). Slot
alloc OOM in streaming sets fail the same way; setup OOM
before any write falls back to retained mode. (2) Staging
worst case = sumcaps = tip (budget), not the pure-ring
slot bound: the price of preserving work-ahead perf.
(3) Tight-mode incomp staging = tip (lens ~= caps).

RAM6DONE ring=landed staging64MT=65.1->24.4 byteident=1193 perf=pass-ABBA-loadnoise
