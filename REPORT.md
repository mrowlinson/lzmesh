# perfRAM8b — segmented SNAPSHOT storage (flat parse preserved): LANDED candidate

Branch `lanes/perfRAM8b` off tip `78d01e73f`, WT `lane-scratch/perfram8b/wt/r`.
One file changed: `port/src/lzmesh_enc.c` (+570/−94).

## Verdict

Snapshot-only segmentation **passes all gates**: byte-identical 63,916
cell-checks vs tip, dense ST e05 wins (−1.2%/−1.9%), MT dense64 within
gate, snapshot-retained RAM on dense64 152.9MiB → ~0.04MiB. Unlike
RAM8 (parse-side segmentation, +5% dense ST), parse toks stays the
exact tip flat array; only `toks0`/`wa_best` snapshots are segmented.

## Design (deviation from brief conversion shape, measured)

Brief offered convert-at-snapshot (memcpy chunks) or dual-write.
Implemented stronger form: **zero-copy aliased conversion**.

- `lzmesh_snap_t`: descriptor of 4096-entry (64KiB) chunk slots over
  the flat main array. Capture (`toks0`, wa_best-from-main) aliases
  chunks in place — no bytes copied. wa_best-from-toks0 shares beside
  descriptor (refcounted owned segments, RAM8 machinery pattern).
- First retroactive write to a chunk copies that 64KiB chunk out to a
  refcounted owned segment shared by all live snapshots aliasing it:
  hooks are (a) `tk_set_*` touch (h3_split sea / wa_forced_split /
  h3_multi L9 / p23_eval_sea / build tail — range-checked, rare),
  (b) `detach_all` before main-toks reparse (fixpoint, r10, tiled
  rollback sites), (c) `detach_range_for` before the 8 memcpy-restore
  sites into main toks (h3 memo restore, toks_bak×2, r10×3, spendfix
  adoption), (d) detach-all inside `toks_ensure` before realloc of
  the aliased base. Invariant: aliased chunk bytes in flat always
  equal snapshot bytes. COW malloc failure aborts (no decline path).
- Readers: emit_score/spendfix/cp2 materialize chunkwise (same byte
  volume as tip memcpy); `p15_p0_fire_snap`, gap walks, and
  `spend_cuts_snap` (cp2 site) walk chunks with pointer-bump cursors.
  h3_split/h3_multi/emit on main toks read flat exactly as tip.
- Per-append crossing hooks were tried and **removed**: the branch at
  6 `tk_init` sites cost ~+5–7% (dense16 ablation 0.934×) via
  call-clobber/register pressure even inlined. Detach-all at reparse
  starts makes initial parse tip-identical. Dual-write not pursued
  (alias strictly dominates it: zero stores added).
- r10_snap/toks_bak/cp2/spendfix-cur stay flat tip copies (single-use
  materializations; no retained sharing available).
- TLS registry per build thread; `out:` cleanup releases any residue.
  `LZMESH_SNAPSTAT=1` env prints detach/saved/owned-peak counters.

Snapshot traffic measured at tip first (instrumented dbg build):
dense16 e05 toks0 copy 40.2MB×1, zero split mutations; dense64
160.6MB×1, zero mutations; wa103/mixed4 fire spendfix + wa_best
captures + emit scores. Alias design detach copies on those cells:
dense/text **0 chunks**; wa103 41 chunks/2.55MB vs 3.35MB saved;
mixed4 28 chunks/1.82MB vs 2.27MB saved. Detach volume is bounded by
tip copy volume on every cell (each chunk copied at most once).

## Gate (a) byte-identical vs tip — PASS

In-process dump harness (tip vs new lib, size+FNV hash+roundtrip):

| Set | Cells | Result |
|---|---|---|
| battery full tier 77 seeds ×188 inputs ×4 sel + 7 big inputs (dense/periodic/text16+64, wa103, mixed4; ≥8MiB ⇒ MT path) | 57,932 | 0 diffs, 0 rt fails |
| webarchive-raw/webarchive/large tiers, 16 seeds (incl. 12MiB wrraw, MT) | 2,368 | 0 diffs |
| p27-forced subset (`LZMESH_P27_FORCE=1`, 904 files; force verified live) | 3,616 | 0 diffs |
| **Total** | **63,916** | |

ASan+UBSan: 1,034 runs (inputs + sampled corpus, e01/e05) + p27-force
spots (mixed4/wa103/wrraw1): 0 reports.

## Gate (b) perf ABBA — PASS

Method: dual-dylib in-process paired reps (alternating order), both
slot orders run and median-of-medians reported; ≥21 reps/order.
Box load 16–22 during runs (paired design cancels drift; slot-order
bias observed ±1–3%, averaged out).

| Cell | Δ new vs tip | Gate |
|---|---|---|
| ST dense16 e05 (w=1) | **−1.24%** | ≥−2% PASS |
| ST dense64 e05 (w=1) | **−1.91%** | ≥−2% PASS |
| MT dense64 e05 (w=0) | +1.23% (repeat run −2.84%) | ≥−3% PASS |
| MT dense16 e05 | −1.22% | — |
| MT dense64 e01 | +3.10% (orders −0.4/+6.6, noisy) | reported |
| ST text16 e05 | −0.34% | parity PASS |
| ST periodic16 e05 | −0.11% | parity PASS |
| ST wa103 e05 (snapshot-heavy) | **−1.49%** | win PASS |
| ST mixed4 e05 (non-gate) | +2.91% (both orders agree) | reported |

## Gate (c) HWM snapshot-retained — PASS

maxRSS via `/usr/bin/time -l` on port_cli (incl. equal I/O buffers):

| Cell | Tip | New | Δ |
|---|---|---|---|
| dense64 e05 | 604.7MiB | 397.4MiB | −207.3MiB |
| dense16 e05 | 146.4MiB | 108.1MiB | −38.4MiB |
| periodic64 e05 | 77.4MiB | 77.4MiB | 0 (presize-dominated; out of scope) |

Per-site retained (dense64 e05): toks0 152.9MiB → ~0.04MiB descriptor
(owned_peak=0, detach_chunks=0); wa_best n/a (not wa103); spendfix
nx/cur n/a on this cell (fires on wa103-class: cur materializes from
shared snap segments chunkwise, same bytes as tip).

## Gate (d) tests — PASS

`make test` (scratch BUILDDIR): ROOT-TEST-GREEN. `make -C port unit`:
rc=0, all pass.

## Gate (e) conversion cost vs copies saved — PASS

Conversion is zero-copy (alias); detach copies ≤ tip snapshot copies
on every measured cell (dense/text: 0 vs 40–153MiB saved). Not
rejected; line continues.

## Notes

- Presize RAM (dense64 main 146MiB) untouched — snapshot-only scope.
  RAM8's presize win requires parse-side segmentation (perf-rejected).
- mixed4 ST +2.91% is the one negative non-gate cell; wa103.bin
  (the wa103-class gate cell) wins −1.49%.
- This REPORT.md replaces tip's ccdupdec report in this branch
  (lane-report slot per brief); ccdupdec content remains in git history.

RAM8BDONE verdict=landed snapcopy=153MiB-dense64-copy-eliminated(0-detach) hwmSnapDense64=0.04MiB(tip152.9) byteident=63916 perf=PASS-ST-dense-wins-MT-within-gate
