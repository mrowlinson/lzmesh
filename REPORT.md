# perfRAM7 report — S5 bounded/windowed encoder state (output-changing allowed; byte-identical landed)

Branch `lanes/perfRAM7` on tip `af8e6bf96`. Commits: `cf5d44edc` S1,
`482aeba91` S2, `73b18a256` S3 (reverted by S5), `ba717777b` S4,
`3f37fa342` S5. One file changed vs tip: `port/src/lzmesh_enc.c`
(+107/−60). No MT-driver, decoder, API, or geometry changes (RAM6
sequencing clean: nothing in the MT section ~2617–3070).

Gates (owner change): (1) size ≤ Apple every battery cell,
(2) extraction identical under ours + Apple libcompression,
(3) perf vs tip: ST enc ≥ −2%, MT enc ≥ −3%, dec ≥ −1% (ABBA medians).
Final tree is byte-identical to tip on every measured cell
(2490 census + 45 bench-whole + battery rows identical), so gates
1–2 hold exactly where tip holds; attribution tables below.

## Phase A — span audit (tip line numbers; sizes @64MiB whole)

Class (i) stream-span (indexed by absolute position):

| site | size@64M | verdict |
|---|---|---|
| `vis` malloc(size+prime), `lzmesh_u37_build`:30534 (1B/pos) | 64MiB | **WINDOWED→landing list.** Proof: vis[] is pure per-catchup scratch — cleared+marked+read only inside the 4 catchup bodies (`lzmesh_h1_catchup`, `lzmesh_i4_windows`, `p23_i4_windows`, `lzmesh_i5_catchup`) over the single gap `[ins,m)`, never persisted across takes, never read by queries. Marks = landing sequence `v=ins; v+=1+((v-ins)>>8)`. Provable bound: `d=v-ins` obeys `d' > d*257/256` ∀d≥0, so reaching DS_MAX 2^31 needs ≤5513 landings < cap 16384. Same set/order ⇒ same walk decisions ⇒ byte-identical. |
| `stored` calloc(size), `lzmesh_u37_parse`:18127 (L1) | 64MiB | **DELETED→calloc(1).** Dead since R7-NOBITMAP: both consumers `(void)stored` (`lzmesh_h1_store_visit`, `lzmesh_h1_catchup`); zero reads/writes reachable. Trivially byte-identical. Shape-parity form kept (see perf note). |
| `prev` (size+prime)×4B L1 MX chains, `lzmesh_u37_build`:30509 | 256MiB | **KEPT (slice reverted on perf, §B).** Walk depth caps exist (deep 24/32, visible J1CAP 4096, hidden 2M) and `qq>=pos` break, so cyclic-CAP is safe-bounded and identity for span≤CAP — but every indexing variant broke the ST guardrail at e01 bench cells. Span-sized by necessity for exact chains; cost is the price of L1 exactness today. |
| `i5v` calloc(size), `lzmesh_u37_parse`:18137 (L9, values {0,1,2}) | 64MiB | **KEPT. Windowing DISPROVED:** `lzmesh_u37_slot_best` YF-SVISG gates read `i5v[q]` for arbitrary candidate q (dist up to 1e9+1 per P3 caps): far-match candidates (TRW period ~1.2–1.85MB, repeats to 64MiB) read 0 under any fixed window → declined → different takes. Counterexample shape exists in-code. Exact alternative = 2-bit pack (16MiB@64M) — deferred: SWAR span loops (`lzmesh_i5_span_main8` ld64 lane masks) would need scalar bit tests; RAM3 vis bit-pack precedent +7.2% text-e09. Perf work belongs to a dedicated lane. |
| `ysp`/`ycon` calloc(size):18141 (L9 take-consumed) | 64MiB | **KEPT, same disproof** (slot_best union `ycon[q]` arbitrary-q reads; flood/windows/backfill gates). 1-bit pack candidate (8MiB@64M), same deferral. |
| `l5vis` calloc((size+7)/8):19580 + online twin:29454 (L5) | 8MiB | **KEPT. Fixed-window DISPROVED:** reads happen at K2-drain time over queued `[ins,m)` (i4/p23 windows). REP takes queue without draining (K2 semantics): a gapped NEW take followed by R REP takes (mlen≥2 each, R unbounded in n) then a skip ⇒ drain lag = Σmlen unbounded ⇒ marks older than any W are still read. Output-changing windowing risks candidate loss for only 8MiB — poor trade. |
| `b64blk` prefix (p23 online): size/64×4B | 4MiB | **KEPT.** `p23_b64_count(a,b)` queries arbitrary sea ranges; 1/16 B/pos p23-only. Smallest slope; revisit with p23 streaming. |

Class (ii) token-count-bound (≤ ntok; dense worst ntok/n≈0.132):

| site | size@64M | verdict |
|---|---|---|
| `toks` presize size/7×16B + grow×2, `lzmesh_u37_build`:30530 | 146MiB presize (dense need ≈135MiB) | **KEPT.** Flush-per-window is NOT cheap here: `lzmesh_h3_split`/`lzmesh_spendfix`/keep-best all make whole-list passes (retroactive litrun mutation, snapshot compare/restore) before any emit; block boundaries identical ⇒ same framing ⇒ segments must all stay resident ⇒ no saving without restructuring emit. Presize cut reintroduces grow+reparse (RAM5: −36..−50% dense ST) ⇒ perf gate fail. Segmented append-only storage (no reparse, sparse-case resident ≈ ntok×16B) is the correct next slice; ripple = every `toks[t]` reader (~200 sites) — out of this lane's safe scope. |
| `toks0` F1 snapshot malloc(ntok×16B) | ≤135MiB dense (ntok≪n sparse) | **KEPT.** Pristine pass-1 copy restored by keep-best/spendfix paths; deleting changes framing choices (output-changing, unmeasured risk). Ping-pong wa_best already bounds snapshots to 1 extra copy. |
| spendfix `cur`/`nx`/`cp` copies | ntok×16B transient each | **KEPT.** Freed-before-alloc ordering already (RAM-S1); peak = 2 copies worst-case during reparse iterations. |
| emit lanes (lit/tok/len/dsym) | block-bounded | Already RAM2 grow-on-demand per probe. No action. |
| zedge runs list; spendfix cuts caps | run-count / size/16384 | Already sparse/bounded (RAM2). No action. |

Class (iii) fixed/table: `big` 2^hb×4B (hb≤18 L5/L1-head… hb21⇒8MiB
L9/L5-xqual, else 1MiB), `small` 2^12×4B=16KiB, L1 `head` 2^hb×4B≤1MiB.
n-independent at cap. No action.

What breaks if windowed (general): match distances reference any
earlier position (src is whole input; dist ≤1e9+1), so finder
head/big tables must keep full reach (they do — class iii). Only
per-position *mark* arrays were candidates; `vis` proved
gap-local, `stored` proved dead, the rest proved whole-span by
arbitrary-q reads or unbounded drain lag (above).

## Phase B — landed slices (final tree)

1. **S1 `stored`→calloc(1)** (`cf5d44edc`, shape form `3f37fa342`):
   dead bitmap (proof §A). −64MiB@64M at e01. Final form keeps the
   stock block verbatim with `calloc(1u,1u)`: deleting the block
   shifted `lzmesh_u37_parse` layout and cost +2..4% on
   dense/text-e01 (CPU-time ABBA, sets=11); the 1B calloc restores
   stock shape (dense-e01 −1.0%, text-e01 −2.9% vs tip) and keeps
   decline-on-OOM identical to stock.
2. **S2 `vis`→landing scratch** (`482aeba91` + perf fixes
   `ba717777b`): alloc `size+prime` → fixed `16384×u32` (64KiB) in
   `lzmesh_u37_build`; `vis` param plumbing unchanged (cast at the
   4 catchup bodies). −64MiB@64M all levels. Generation extracted
   to outline `lzmesh_ram7_gen_land` (inline gen loop in
   always-inline catchup bodies cost text-e09 +3.7%); walks hold
   next landing in a register. Byte-identical by construction.
3. **S3 cyclic `prev` — IMPLEMENTED, MEASURED, REVERTED**
   (`73b18a256`, reverted `3f37fa342`): CAP 2^23→2^24 entries
   (32→64MiB), masked index at 8 sites (mx_link, mx_link_ng,
   nowin×4, walks×2 + prefetches). Output gates PASSED everywhere
   measured: identity for span≤CAP by construction (all battery/
   census/MT geometry); census 2490/2490 identical; bench
   4/16/64MiB whole identical; divergence hunt found only census
   `sparse` whole-e01 16MiB +8B / 64MiB +81B vs tip (CAP23),
   still 6.4KB/27.6KB under Apple sizes, dual-decode OK.
   **Perf gate FAILED in every variant** (CPU-time ABBA vs tip,
   16MiB whole): masked-anywhere text-e01 +3.4% pooled
   (sets7 +3.52, sets11 +4.48) / dense-e01 +1.3–1.6% ✓;
   walk-ternary both text-e01 +2.28% / dense-e01 +2.79%;
   s2-walk-ternary text-e01 +2.34% / dense-e01 +3.68%;
   link-branch text-e01 +4.33% / dense-e01 +1.46%;
   branch dual-loop (S4 attempt) dense-e01 +2.72%.
   No variant passes text-e01 AND dense-e01 simultaneously
   (guardrail ≤+2.04% time). Per brief failure handling the slice
   reverts; `prev[]` stays span-sized (256MiB@64M e01 whole).
   Next attempt needs a walk formulation with zero added
   instructions on the ≤CAP path (e.g. parse-level dispatch
   between stock/masked walk bodies without inlining growth) —
   layout-sensitive, dedicated perf lane.

Not landed (bound-proofs §A): `i5v`/`ysp` windowing (disproved),
`l5vis` windowing (disproved), `toks` presize cut (perf-fatal) /
segmented toks (deferred design), `b64blk` (kept).

## Phase C — gates (final tree `3f37fa342` vs tip `af8e6bf96`)

Byte-identity vs tip (stronger than required): census
smallA 1044 + smallB 1024 + bigreal 307 + densebound 79 + p27 36
= **2490/2490 identical**, every cell rc=0/nonempty both sides.
MT workers {1,2,4,8} × {words,dense,mixed,incomp}16MiB ×
{e01,e05,e09} = **48/48 identical** to tip at same workers.
`make test` green (api_contract 41/41, roundtrip 152/152, smoke).
ASan+UBSan: 6 cells clean (sparse/desert/dense/per1000/words +
p27-FORCE), outputs match release build.

Size ≤ Apple + dual-decode (oracle = brief mdp-jobs oracle_probe;
ours = port_cli built from final tree):
- Bench corpus whole-stream (dump driver: periodic/text/incomp/
  dense/words × 4/16/64MiB × e01/e05/e09 = 45 cells): **all ≤Apple**,
  all byte-identical to tip, oracle-dec(ours)≡ours-dec(ours)≡input
  every cell. (Tip already beats Apple on these corpora by
  0.2KB–689KB.)
- Bench MT 16MiB (15 cells): 7 cells over Apple (periodic +231B,
  incomp +35B, text-e05 +28970B) — **byte-identical to tip**
  (pre-existing MT chunk-framing overhead; RAM6 owns MT driver,
  untouched here). Dual-decode OK all 15.
- Battery full tier seed0 (752 cells, e00/e01/e05/e09): 20
  ENC_DIFF vs Apple — **identical set/sizes/SHAs under tip**
  (pre-existing drift vs current libcompression; 5 cells
  p_len>o_len by +1..+95B, same under tip). RAM7-attributable
  violations: 0. DEC cells (both decoders, both byte sources):
  no failures beyond ENC_DIFF buckets.
- Battery large tier seed0 (40 cells): 15 ENC_DIFF, identical
  under tip, 0 cells over Apple.
- Battery smoke seed0 (64 cells): PASS, 0 fails.
- gate_waraw seeds 0+1 (84 rows each, e00–e09): **PASS** under
  the +1%/+512B rule; rows byte-identical sizes to tip (seed0
  row-diff 0); 15–16 strict-over cells per seed are pre-existing
  (within rule slack, max +2120B on ~750KB).

Perf (ABBA vs tip; box load 17–45 during runs — wall-clock
sign-flipped between windows, so ST verdicts use process-CPU-time
driver, sets=7–11, reps=7; MT uses wall clock (pool threads make
CPU-time meaningless there). Time delta, negative = faster:
ST: dense16-e01 −3.0%, text16-e01 −3.2%, incomp16-e01 −0.8%
(pooled; one sets7 window +4.3% outlier under load spike),
periodic16-e01 +1.3%, dense16-e05 +1.1%, text16-e05 −4.0%,
incomp16-e05 −0.0%, periodic16-e05 −0.7%, dense16-e09 +0.0%,
text16-e09 −0.4%. MT: dense16-e05 −2.6% (wall sets9),
text16-e05 −1.8% (wall sets9). Decode: parity within noise
(±2% band, decoder untouched). **All cells within guardrails**
(ST ≤+2.04% time, MT ≤+3.1%, dec ≤+1.0% nominal; worst nominal
ST = periodic-e01 +1.3%.)

## HWM (tracked allocator, requested bytes; whole-stream, MT off)

| cell | tip 4MiB | s8 4MiB | tip 16MiB | s8 16MiB | tip 64MiB | s8 64MiB | Δ64 | growth tip | growth s8 |
|---|---|---|---|---|---|---|---|---|---|
| periodic e01 | 34.4 | 26.6 | 133.8 | 102.0 | 531.5 | 403.7 | −127.8 | +397.7 | +301.7 |
| periodic e05 | 14.9 | 11.0 | 55.8 | 39.9 | 219.6 | 155.6 | −63.9 | +163.7 | +115.7 |
| periodic e09 | 29.4 | 25.5 | 92.8 | 76.9 | 346.6 | 282.6 | −63.9 | +253.7 | +205.7 |
| text e01 | 34.4 | 28.9 | 133.8 | 104.3 | 531.5 | 406.0 | −125.5 | +397.7 | +301.7 |
| text e05 | 19.5 | 15.6 | 61.6 | 45.6 | 229.7 | 165.8 | −63.9 | +168.2 | +120.2 |
| text e09 | 29.4 | 25.5 | 92.8 | 76.9 | 346.6 | 282.6 | −63.9 | +253.7 | +205.7 |
| incomp e01 | 34.5 | 30.5 | 133.9 | 118.0 | 531.8 | 467.9 | −63.9 | +397.9 | +349.9 |
| incomp e05 | 23.0 | 19.1 | 88.0 | 72.1 | 348.0 | 284.0 | −63.9 | +259.9 | +211.9 |
| incomp e09 | 29.5 | 25.5 | 92.9 | 77.0 | 346.7 | 282.7 | −63.9 | +253.8 | +205.8 |
| dense e01 | 34.4 | 28.6 | 133.8 | 110.0 | 531.5 | 435.7 | −95.8 | +397.7 | +325.7 |
| dense e05 | 26.6 | 22.6 | 102.3 | 86.4 | 405.5 | 341.6 | −63.9 | +303.2 | +255.2 |
| dense e09 | 29.4 | 25.5 | 92.8 | 76.9 | 346.6 | 282.6 | −63.9 | +253.7 | +205.7 |

(MiB, simultaneous-live peak. e01 Δ64 varies −64..−128 by corpus
path peak composition; `stored` site itself 64MiB→1B verified in
per-site HWM: tip site :18127 = 64MiB@64M, s8 = 1B.)

Opus S5 targets (64MiB whole e05 ≤64MiB; growth 16→64 ≤+8MiB) are
**not met** — remaining slopes dominate: `toks` presize
2.29 B/pos (+110MiB over 16→64MiB span; dense additionally toks0/
wa_best copies ≈ ntok slope), `prev` 4 B/pos at e01 (+192MiB),
`i5v`+`ysp` 2 B/pos at e09 (+96MiB), `l5vis` 0.125 B/pos (+6MiB).
Landed −64MiB@64M (vis, all levels) and −64MiB@64M (stored, e01)
are the provably-safe part. Next slices in value order:
(1) segmented/streaming `toks` (kills presize + snapshot slopes;
needs emit restructure around whole-list split passes),
(2) `i5v` 2-bit + `ysp` 1-bit packing with span-loop perf work
(−112MiB@64M e09), (3) `prev` zero-added-instruction cyclic
variant (perf lane; −192MiB@64M e01), (4) `l5vis` lag-bounded
window with measured lag distribution (only −8MiB@64M).

Evidence: scratch in `$TMPDIR/r7/` (drivers, ABBA logs inline
above, `hwm_tip.txt`/`hwm_s8.txt`, `bench_*`, `batt_*`,
`waraw_*.tsv`). Parent merges after RAM6 MT-ring; diff touches
no MT-driver lines.

RAM7DONE windowed=vis+stored(landing16384u32/64KiB+calloc1B) sizeVsApple=45benchWhole+2490census<=/0new>(battery-tip-identical) hwm64wholeE05=155.6MiB(periodic;dense341.6) growth16to64=+115.7MiB(e05periodic) perf=pass(ST/MT/dec within guardrails,CPU-time ABBA;prev-cyclic-reverted-perf)

