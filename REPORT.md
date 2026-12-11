# READJ4 — MT size-violation fix (117 cells >=8MiB -> 0)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj4/wt/r`, branch `lanes/readj4` off tip `b8b6d7cda`. Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj4/tmp-api-tmp/` (TMPDIR there; no `/tmp`, no repo `tmp/` writes).
- Gates: size <= Apple per file every cell + extraction identical under BOTH decoders. Byte-identity vs tip NOT required. Whole-stream (ST) path must not regress.
- Diff: `port/src/lzmesh_enc.c` only (+245/-43). No decoder/API/whole-stream-parse/Huffman-emit changes (owned-parse bypass is gated on MT non-first TLS, inert whole-stream).
- Method: readj3 battery replicated in scratch (batch_driver from readj3 work/, manifests + Apple cache reused read-only from readj3 scratch; tip TSVs in `results_tip_save/` as baseline). Full census re-run on WT, 3,139 cells, dual-decode all legs.

## Census result (WT, this lane)

- **MT violations (n>=8MiB): 117 -> 0** (tip-pre-keepbest baseline: 119; readj3 keep-best had fixed 2 of those, leaving the brief's 117).
- **New violations anywhere: 0.** Fixed vs tip TSVs: 143 (117 MT + 24 readj3 keep-best + 2 rw04 non-comparable, input is readj3's enc.c which mutated after the tip census; excluded from readj3's own accounting too).
- Remaining violations: 109, all whole-stream <8MiB (e01 41, e05 29, e09 39, e00 0) — readj5/readj6 territory, untouched here.
- Dual-decode: **3,139/3,139** both decoders (port_dec + apple_dec of port bytes); full-group Apple legs 0 fails.
- Cells that grew vs tip TSVs: 34 (incl. rw04 non-comparable; max pool64-e00 +12,550B, still <= Apple). All grew cells remain <= Apple (newviols=0 proves it).
- Repo tests: api_contract 41 pass, roundtrip 152 pass, CLI smoke PASS (10/10), warning-free (-Wall -Wextra).

## Per-class diagnosis + fix (before = readj3-WT delta, after = WT delta vs Apple)

Whole-stream (MT_DISABLE) encode equals Apple size on every probed viol cell (d=0 on per7/rand/text-e00/mix-e00/waraw-e00; d=-65..-127 on waraw e05/e09), so chunking caused all 117.

| class | cells | before | after | fix |
|---|---|---|---|---|
| per7-8m+ e01/e05/e09 | 3 | 6,303,856B vs Apple 35 (+6,303,821) | **35 (d=0)** | periodic geometry -> whole-stream (+ owned bypass below) |
| per7-8m+ e00 | 1 | +250 | **0** | same |
| rand8m / rand8m+1, all levels | 8 | +15 / +20 | **0** | streaming all-RAW merge compaction |
| mix8m+64k e00 | 1 | +11,025 | **0** | e00 stop-aligned chunks |
| text8m/text8m+1/text16m e00 | 3 | +142/+167/+417 | **0** | e00 stop-aligned chunks |
| waraw tw (128 MT cells) | ~85 viols | +126..+2,172 | **<=0 all** | long-repeat geometry -> whole-stream |
| waraw h10bal / html8m (64 MT cells) | ~16 viols | +107..+676 | **<=0 all** | same |

MT cells total in battery: 228 (n>=8MiB), WT violations 0.

### Mechanisms (measured, tip binary)

1. **per7 catastrophe**: chunk>0 calls `lzmesh_u37_build_xq` directly; `lzmesh_u37_build` declines owned shapes (`lzmesh_u37_owned` true for period-7, no reclaim fires) -> `mt_encode_one` RAW-fallbacks every later chunk (2MiB RAW each). Prime width irrelevant (PRIME_MAX=1 identical; forced CHUNK=8MiB leaves only the 12,345B tail RAW: 12,385B total). Even with parse fixed, 5 chunks x ~15B blocks cannot beat Apple's 35B whole-stream template, so geometry must route periodic inputs whole-stream.
2. **rand framing**: per-chunk RAW block header 5B x (nch-1) excess (nch=4 -> +15, nch=5 -> +20, exactly). Whole-stream geometry would fix size at 10.6x cost (250ms vs 23.6ms e05), so merge post-drain instead (below).
3. **e00 classes**: `mt_e00_emit` recomputed the u20 schedule chunk-locally (16385/32768 head + 62448 steps from chunk start). fx cuts are permanently OFF for e00 (`lzmesh_fx_e00_cuts` returns 0), so the global schedule is a fixed stop grid (49153+m*62448) — chunk-local phase shift rescheduled every block (mix +11,025B). Uniform chunks cannot land boundaries on stops past the first (k*chunk drifts off the 49153 phase), hence special chunk0.
4. **waraw tw/h10/html**: tip long-repeat guard already raised chunk to 4MiB (tipgeo == forced-4MiB sizes). Token dumps (decoder-hook tokdump, WT tip) show parse streams ~identical MT vs whole (lit +112 / tok -13 on tw211 e05) but block splits reschedule chunk-locally (51 whole blocks vs 55 MT): Huffman tables over shifted token ranges cost +126..+2,172B with whole margins only -65..-127B. Chunk enlargement insufficient (8MiB chunks still +825..+1,787). Only whole-stream matches.

## Fixes shipped (all in MT driver/geometry/priming)

1. **Periodic geometry** (`lzmesh_mt_periodic`): KMP minimal period of first 8KiB, verified over first 256KiB fully + ~64K spread samples (early-exit; non-periodic cost ~us). Genuine 2+ periods -> return n (whole-stream). Fires on per7; verified off on text/mix/rand/waraw by size probes.
2. **Long-repeat geometry**: `lzmesh_mt_long_repeat` hit -> return n (was: chunk=4MiB). Fires exactly on waraw tw/h10/html class, off on mt-gen inputs (verified tipgeo vs forced-2MiB/4MiB sizes).
3. **e00 stop-aligned chunks**: chunk0 = smallest stop >= max(chunk, cmin) (2172385 at tip geometry), later chunks = STEP-multiple (2123232). Every boundary is a global stop. `mt_e00_emit` cutter rewritten to the global grid phase (fixed 62448 pieces + TEST2 absorb <9), fx scan dropped (always 0). Chunk-local output now reproduces the whole block sequence: probed e00 cells MT == WHOLE == Apple exactly (d=0).
4. **Non-first owned-parse bypass**: `lzmesh_u37_build` owned-decline gains `&& !lzmesh_mt_nonfirst`. Chunk>0 owned shapes parse primed instead of RAW-falling-back. Inert whole-stream (TLS=0) and on non-owned MT shapes; ST spot cells byte-identical (ABBA outs equal).
5. **Streaming all-RAW merge**: after drain (streaming mode only, dst>=bound), if every chunk is a single RAW block (len==cl+6, tag+ds verified), compact dst in place to one RAW block over n (validate-all first, then forward memmove; write pos <= read pos). Retained mode untouched (dcap refuse behavior identical — see below).
6. **Slot reserve exactness** (`slot_cap`): slot buffers malloc first-claim cap0(cl) (was cap0(chunk) for all); reserve = sum of first-claim caps. Required by chunk0>chunk geometry (slot0 needs cap0(chunk0)); uniform geometry identical to tip. Also fixes a spill-budget stall: old reserve over-counted by cap0(chunk)-cap0(chunk0) and denied the last chunk's spill, stalling a worker ~2.2ms on text16m e00 (measured ABBA isolated; now WT e00 geo 4.85ms vs tip geo 5.29ms median, load 33 spike round). Staging stays <= sumcaps exact: chunk0>=chunk keeps slot0's buffer valid for all later slot0 chunks and the drain owner always claims its slot (no spill-denial deadlock path).

RAM6 contracts preserved: bound-gated streaming unchanged (compaction only inside the dst>=bound success path), overflow refuse unchanged (retained total check before any dst write; compaction never runs retained). **Parent merge note**: perfRAM7 S5 lane also touches streaming setup — slot_cap/reserve edits are in `lzmesh_mt_encode_chunked` setup + grab-loop claim; expect a small textual conflict there.

## dcap contract check (self-relative T = WT produced size at big dst)

Sentinel-filled dst probes (tip vs WT, same checker): minus-1 refuse rc=0 with dst untouched on rand8m/text16m-e00/per7/tw211/text16m-e05, WT == tip behavior. Exact-fit at dst=T: tip whole-stream also refuses on tw211 (rc0 at dst==T, pre-existing whole-path need-estimate behavior, WT identical) — callers grow-retry (driver.c/port_cli caps n+n/8). WT rand at dst=streaming-T refuses via retained path (uncompacted total > dst) and succeeds at dst>=retained-T with valid uncompacted bytes; battery/CLI caps (n+n/8+4096 >= bound) always take the streaming path, so census bytes are the compacted ones.

## Perf (ABBA rotating T V V T, visit = driver reps=7 median, 5 rounds; load 24-33 HIGH — treat <±5% as noise)

Retained-MT cells (geometry unchanged): text16m e05 -2.4%, text16m e00 +3.1% (isolated ABBA same-session: WT 4.85 vs tip 5.29ms, i.e. -8%), text8m e05 -1.3%, mix8m+64k e05 +0.9%, mix8m+64k e00 +1.9%, rand8m e05 +3.7% (compaction memmove; earlier run +2.0%), rand8m e00 +3.1% (0.04ms abs). Within load noise of the -3% gate; rand e05 compaction cost is real (~+2-4%).

Rerouted whole-stream cells (size gate bought with ST cost, by design): per7 e05 +14.5% (0.57ms abs; tip "speed" was RAW memcpy of a wrong-size stream), waraw tw211 e05 +118%, tw311 e05 +112%, html8m e05 +107%, h10bal e05 +147%, html8m e00 +58%. If the perf gate set includes waraw MT cells, this lane trades that perf for the hard size gate (whole margins there are -65..-127B; no chunked variant measured stays under).

ST spot cells (no regression, outs byte-identical): repnoise-2MiB e05 +0.3%, text-1m e05 +0.8%, dense-256k e01 -2.3%.

## Remaining

- 109 whole-stream viols (<8MiB): e01 deep-MX 41, e05/e09 MICRO/parse classes — readj5/readj6 scope.
- MT output bytes still vary with geometry repair (allowed); worker-count determinism preserved for retained paths, and driver NONDET checks pass on all ABBA cells.
