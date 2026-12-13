# timing — worst-case time families, Apple-stream decode, footprint audit, worker byte-hash (Opus items 11, 13, 12, 5-residual)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/timing/wt/r` (`lanes/timing` off `1e1860c19`). Scratch/TMPDIR used for all builds/runs: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/timing/tmp-api-tmp/` ONLY (harnesses + TSVs in `work/` there). No merge/push. No code fix landed (see Item 1 verdict).

- Host: Studio (Apple M5 Max, 18 cpu, arm64, macOS 27.2.1). Load during runs: loadavg 15.7/10.9/8.2 at Item-1 start, 5.6-8.3/8-10 later (other lanes active = natural load, noted per brief). All timing below is ABBA-interleaved so load noise is paired, not absolute-claimed.

- **Air confirmation: BLOCKED.** Claim slot `/Volumes/NVME/lzmesh-cleanroom-ws/tmp/CLAIM-air-slot.md` checked absent (=free) before any Air attempt; creating the claim file is sandbox-denied in this session (write outside writable roots, approval prompts disabled). `easy-ssh status` from a scratch staging dir (`.easy-ssh.conf` host=`meganrowlinson@MacBook-Air.local`, remote_dir=`~/Projects/LZMESH-timing-scratch`, never the ssh alias) failed: `ssh connection … failed`; direct probe: `ssh: Could not resolve hostname macbook-air.local: nodename nor servname provided, or not known` (same failure as perfrebench lane). Escalated retry denied: `unsandboxed execution requires human approval, but approval prompts are disabled`. Nothing was shipped, no remote dir created. **FAIL-candidate Air cells = 0 run.** Staging (th binary + sources + mDNS conf) sits in `tmp-api-tmp/air-stage/` ready for an unsandboxed rerun; exact cell list in §Air.

- **Verdict: Item 1 FAIL** (100/132 cells median ratio >2×, worst 90×) — no fix in scope because every identified fix is byte-changing and cannot be shown gated-safe without a census/battery run (see Item 1). Item 2 ratios reported (worst 2.16×, fib only). Item 3 literal footprint ratio >1.15 on all 10 cells (buffer accounting, §Item 3) with ordering flips vs accounted peak. Item 4 CLEAN (worker-unanimous; 200× stable).


## Method (all items)

- Custom in-process harness `work/th.c` mirrors `batch_driver dual --full` semantics exactly (evidence `perfharness1-src/batch_driver.c`): Apple enc cap `n+64`, port enc cap `n+n/8+4096`, compat scratch `lzmesh_encode_scratch_size(level)` / Apple queried scratch cached per level, decode cap exact `n`. Cross-checked against the real `batch_driver` binary per cell (§Item 1) — magnitudes agree.

- ABBA: 5 rounds/cell, round order alternates `OA`/`AO` (rounds 0-1 = O·A·A·O). One untimed warmup encode per side per cell (also spawns the MT pool before timing). Report = per-round ns (appendices) + medians. FAIL (Item 1) = median(ours)/median(Apple) > 2, or ratio monotonic increasing 4M→16M→64M with 64M/4M > 1.3.

- ST = `LZMESH_MT_DISABLE=1`; MT = env unset (default workers; pool = perf-cores capped 8). Env is read per encode (`lzmesh_mt_env_u64`/`getenv`), switched in-process between calls.

- Families (exact constructions): `zero` all-zero; `per<P>` for prime P in {2,3,17,251,4099,65521} — xorshift tile of length P repeated; `tm` Thue–Morse (popcount parity → `'0'/'1'`); `fib` Fibonacci word (0→01, 1→0); `debruijn` de Bruijn B(4,8) via FKM recursion (65,536-byte cycle, verified: 65,536 distinct cyclic 8-mers) repeated; `poolper` pool-periodic hybrid — 32 fragments × 128KiB, each fragment pure period-61 (own random tile), random fragment order. `inc` (xorshift stream) used in Items 2/4 only.

- cls hunt: `LZMESH_R11_TIME=1` prints `R11CLS lvl cls mean gcd want` per dispatch. `poolper` at e09/MT/16M logs **cls=9** (also `poolper3` variant 16×256KiB/p4099 cls=9; `poolper2` 256×16KiB/p7 cls=0 — not used). `poolper` is the Item-1/4 hybrid.


## Item 1 — worst-case encode time vs Apple (Studio ABBA)

132 cells (11 families × 4/16/64M × e05/e09 × ST/MT), 660 rounds, verify failures: **0** (every cell: our-dec(ours), our-dec(Apple), Apple-dec(ours), Apple-dec(Apple) all byte-equal).

**100/132 cells exceed 2× median.** Worst: `per251 4M e09 MT 90.0×` (ours 16.2ms vs Apple 0.18ms); `fib` e09 ST 68-86× with output 8-11× Apple size; `per65521` e05 16-24× at **every** size (monotonic growth flag, both modes: ST 17.1→20.4→24.3, MT 16.1→23.1→23.9). Full median table follows; every round is in Appendix A.

| fam | MiB | lvl | mode | ours med ms | apple med ms | ratio | plen | alen |
|---|---|---|---|---|---|---|---|---|
| debruijn | 4 | e05 | MT | 33.92 | 6.98 | 4.86 | 266624 | 270529 |
| debruijn | 16 | e05 | MT | 151.09 | 29.95 | 5.05 | 1065210 | 1080810 |
| debruijn | 64 | e05 | MT | 492.66 | 87.08 | 5.66 | 4259493 | 4321872 |
| debruijn | 4 | e05 | ST | 31.61 | 5.70 | 5.55 | 266624 | 270529 |
| debruijn | 16 | e05 | ST | 151.22 | 30.33 | 4.99 | 1065210 | 1080810 |
| debruijn | 64 | e05 | ST | 506.83 | 89.68 | 5.65 | 4259493 | 4321872 |
| debruijn | 4 | e09 | MT | 53.85 | 7.05 | 7.64 | 275571 | 274606 |
| debruijn | 16 | e09 | MT | 169.28 | 25.19 | 6.72 | 1101721 | 1097340 |
| debruijn | 64 | e09 | MT | 640.46 | 95.74 | 6.69 | 4406461 | 4388156 |
| debruijn | 4 | e09 | ST | 42.92 | 6.64 | 6.46 | 275571 | 274606 |
| debruijn | 16 | e09 | ST | 159.03 | 23.93 | 6.65 | 1101721 | 1097340 |
| debruijn | 64 | e09 | ST | 644.04 | 99.41 | 6.48 | 4406461 | 4388156 |
| fib | 4 | e05 | MT | 6.47 | 0.40 | 16.17 | 9364 | 9364 |
| fib | 16 | e05 | MT | 56.15 | 1.28 | 43.83 | 169694 | 33680 |
| fib | 64 | e05 | MT | 203.56 | 4.99 | 40.77 | 775494 | 129899 |
| fib | 4 | e05 | ST | 8.17 | 0.40 | 20.49 | 9364 | 9364 |
| fib | 16 | e05 | ST | 26.10 | 1.39 | 18.72 | 33680 | 33680 |
| fib | 64 | e05 | ST | 101.10 | 5.00 | 20.23 | 129899 | 129899 |
| fib | 4 | e09 | MT | 27.29 | 0.37 | 74.57 | 90097 | 9364 |
| fib | 16 | e09 | MT | 28.63 | 1.37 | 20.88 | 279876 | 33680 |
| fib | 64 | e09 | MT | 92.38 | 5.25 | 17.58 | 1068095 | 129899 |
| fib | 4 | e09 | ST | 30.72 | 0.39 | 79.16 | 90097 | 9364 |
| fib | 16 | e09 | ST | 88.36 | 1.30 | 68.18 | 356206 | 33680 |
| fib | 64 | e09 | ST | 436.18 | 5.06 | 86.22 | 1424566 | 129899 |
| per17 | 4 | e05 | MT | 0.19 | 0.14 | 1.38 | 50 | 50 |
| per17 | 16 | e05 | MT | 5.83 | 0.53 | 11.05 | 50 | 50 |
| per17 | 64 | e05 | MT | 21.05 | 2.18 | 9.65 | 50 | 50 |
| per17 | 4 | e05 | ST | 0.19 | 0.13 | 1.44 | 50 | 50 |
| per17 | 16 | e05 | ST | 0.55 | 0.54 | 1.01 | 50 | 50 |
| per17 | 64 | e05 | ST | 2.27 | 2.83 | 0.80 | 50 | 50 |
| per17 | 4 | e09 | MT | 4.06 | 0.17 | 24.15 | 50 | 50 |
| per17 | 16 | e09 | MT | 4.30 | 0.55 | 7.79 | 50 | 50 |
| per17 | 64 | e09 | MT | 15.25 | 2.32 | 6.57 | 50 | 50 |
| per17 | 4 | e09 | ST | 0.18 | 0.16 | 1.13 | 50 | 50 |
| per17 | 16 | e09 | ST | 0.64 | 0.67 | 0.96 | 50 | 50 |
| per17 | 64 | e09 | ST | 2.16 | 2.94 | 0.73 | 50 | 50 |
| per2 | 4 | e05 | MT | 0.19 | 0.13 | 1.41 | 29 | 29 |
| per2 | 16 | e05 | MT | 5.94 | 0.54 | 11.10 | 29 | 29 |
| per2 | 64 | e05 | MT | 19.77 | 2.29 | 8.62 | 29 | 29 |
| per2 | 4 | e05 | ST | 0.19 | 0.13 | 1.46 | 29 | 29 |
| per2 | 16 | e05 | ST | 0.52 | 0.52 | 1.00 | 29 | 29 |
| per2 | 64 | e05 | ST | 1.78 | 2.19 | 0.81 | 29 | 29 |
| per2 | 4 | e09 | MT | 0.20 | 0.16 | 1.23 | 29 | 29 |
| per2 | 16 | e09 | MT | 4.50 | 0.55 | 8.21 | 29 | 29 |
| per2 | 64 | e09 | MT | 13.50 | 2.23 | 6.04 | 29 | 29 |
| per2 | 4 | e09 | ST | 0.18 | 0.16 | 1.13 | 29 | 29 |
| per2 | 16 | e09 | ST | 0.62 | 0.62 | 1.01 | 29 | 29 |
| per2 | 64 | e09 | ST | 1.72 | 2.17 | 0.79 | 29 | 29 |
| per251 | 4 | e05 | MT | 1.34 | 0.14 | 9.82 | 284 | 284 |
| per251 | 16 | e05 | MT | 6.76 | 0.52 | 12.90 | 284 | 284 |
| per251 | 64 | e05 | MT | 22.16 | 2.31 | 9.57 | 284 | 284 |
| per251 | 4 | e05 | ST | 1.36 | 0.14 | 9.63 | 284 | 284 |
| per251 | 16 | e05 | ST | 6.08 | 0.58 | 10.41 | 284 | 284 |
| per251 | 64 | e05 | ST | 20.73 | 2.11 | 9.81 | 284 | 284 |
| per251 | 4 | e09 | MT | 16.20 | 0.18 | 89.97 | 284 | 284 |
| per251 | 16 | e09 | MT | 5.32 | 0.55 | 9.68 | 284 | 284 |
| per251 | 64 | e09 | MT | 14.51 | 2.19 | 6.61 | 284 | 284 |
| per251 | 4 | e09 | ST | 1.03 | 0.17 | 6.09 | 284 | 284 |
| per251 | 16 | e09 | ST | 3.45 | 0.56 | 6.19 | 284 | 284 |
| per251 | 64 | e09 | ST | 14.46 | 2.15 | 6.73 | 284 | 284 |
| per3 | 4 | e05 | MT | 0.19 | 0.13 | 1.41 | 30 | 30 |
| per3 | 16 | e05 | MT | 6.27 | 0.53 | 11.75 | 30 | 30 |
| per3 | 64 | e05 | MT | 19.86 | 2.08 | 9.53 | 30 | 30 |
| per3 | 4 | e05 | ST | 0.19 | 0.13 | 1.42 | 30 | 30 |
| per3 | 16 | e05 | ST | 0.67 | 0.58 | 1.15 | 30 | 30 |
| per3 | 64 | e05 | ST | 2.18 | 2.81 | 0.78 | 30 | 30 |
| per3 | 4 | e09 | MT | 0.20 | 0.17 | 1.24 | 30 | 30 |
| per3 | 16 | e09 | MT | 3.74 | 0.61 | 6.14 | 30 | 30 |
| per3 | 64 | e09 | MT | 13.00 | 2.31 | 5.64 | 30 | 30 |
| per3 | 4 | e09 | ST | 0.18 | 0.16 | 1.12 | 30 | 30 |
| per3 | 16 | e09 | ST | 0.50 | 0.55 | 0.91 | 30 | 30 |
| per3 | 64 | e09 | ST | 2.13 | 2.36 | 0.90 | 30 | 30 |
| per4099 | 4 | e05 | MT | 1.25 | 0.14 | 8.74 | 4139 | 4139 |
| per4099 | 16 | e05 | MT | 7.59 | 0.53 | 14.27 | 4139 | 4139 |
| per4099 | 64 | e05 | MT | 25.27 | 2.31 | 10.93 | 4139 | 4139 |
| per4099 | 4 | e05 | ST | 1.58 | 0.17 | 9.54 | 4139 | 4139 |
| per4099 | 16 | e05 | ST | 4.74 | 0.53 | 8.96 | 4139 | 4139 |
| per4099 | 64 | e05 | ST | 18.61 | 2.38 | 7.81 | 4139 | 4139 |
| per4099 | 4 | e09 | MT | 1.39 | 0.20 | 7.00 | 4139 | 4139 |
| per4099 | 16 | e09 | MT | 5.65 | 0.57 | 9.96 | 4139 | 4139 |
| per4099 | 64 | e09 | MT | 20.43 | 2.35 | 8.69 | 4139 | 4139 |
| per4099 | 4 | e09 | ST | 1.04 | 0.18 | 5.64 | 4139 | 4139 |
| per4099 | 16 | e09 | ST | 4.66 | 0.64 | 7.28 | 4139 | 4139 |
| per4099 | 64 | e09 | ST | 17.30 | 2.51 | 6.90 | 4139 | 4139 |
| per65521 | 4 | e05 | MT | 3.38 | 0.21 | 16.10 | 65587 | 65587 |
| per65521 | 16 | e05 | MT | 16.84 | 0.73 | 23.13 | 65587 | 65587 |
| per65521 | 64 | e05 | MT | 62.02 | 2.60 | 23.90 | 65587 | 65587 |
| per65521 | 4 | e05 | ST | 3.80 | 0.22 | 17.11 | 65587 | 65587 |
| per65521 | 16 | e05 | ST | 16.16 | 0.79 | 20.40 | 65587 | 65587 |
| per65521 | 64 | e05 | ST | 66.87 | 2.75 | 24.27 | 65587 | 65587 |
| per65521 | 4 | e09 | MT | 1.46 | 0.34 | 4.35 | 65587 | 65587 |
| per65521 | 16 | e09 | MT | 4.62 | 0.77 | 6.04 | 65587 | 65587 |
| per65521 | 64 | e09 | MT | 15.16 | 2.77 | 5.47 | 65587 | 65587 |
| per65521 | 4 | e09 | ST | 1.47 | 0.31 | 4.70 | 65587 | 65587 |
| per65521 | 16 | e09 | ST | 4.24 | 0.71 | 5.99 | 65587 | 65587 |
| per65521 | 64 | e09 | ST | 15.23 | 2.89 | 5.28 | 65587 | 65587 |
| poolper | 4 | e05 | MT | 5.90 | 1.83 | 3.22 | 1397 | 1420 |
| poolper | 16 | e05 | MT | 23.21 | 7.50 | 3.09 | 2677 | 2908 |
| poolper | 64 | e05 | MT | 76.44 | 29.73 | 2.57 | 4254 | 5972 |
| poolper | 4 | e05 | ST | 5.78 | 1.85 | 3.12 | 1397 | 1420 |
| poolper | 16 | e05 | ST | 23.05 | 7.43 | 3.10 | 2677 | 2908 |
| poolper | 64 | e05 | ST | 80.97 | 33.40 | 2.42 | 4254 | 5972 |
| poolper | 4 | e09 | MT | 13.72 | 1.95 | 7.04 | 1418 | 1420 |
| poolper | 16 | e09 | MT | 52.45 | 7.86 | 6.68 | 2892 | 2908 |
| poolper | 64 | e09 | MT | 214.60 | 31.88 | 6.73 | 5949 | 5972 |
| poolper | 4 | e09 | ST | 5.86 | 1.95 | 3.00 | 1397 | 1420 |
| poolper | 16 | e09 | ST | 26.49 | 9.57 | 2.77 | 2677 | 2908 |
| poolper | 64 | e09 | ST | 74.86 | 31.47 | 2.38 | 4254 | 5972 |
| tm | 4 | e05 | MT | 30.12 | 2.76 | 10.92 | 177137 | 177137 |
| tm | 16 | e05 | MT | 24.46 | 12.00 | 2.04 | 668115 | 706257 |
| tm | 64 | e05 | MT | 80.42 | 44.98 | 1.79 | 2596875 | 2822737 |
| tm | 4 | e05 | ST | 26.88 | 2.80 | 9.60 | 177137 | 177137 |
| tm | 16 | e05 | ST | 115.33 | 11.67 | 9.88 | 706257 | 706257 |
| tm | 64 | e05 | ST | 442.02 | 45.56 | 9.70 | 2822737 | 2822737 |
| tm | 4 | e09 | MT | 33.55 | 2.79 | 12.04 | 177137 | 177137 |
| tm | 16 | e09 | MT | 33.01 | 11.96 | 2.76 | 709727 | 706257 |
| tm | 64 | e09 | MT | 120.01 | 44.39 | 2.70 | 2838111 | 2822737 |
| tm | 4 | e09 | ST | 33.42 | 3.07 | 10.90 | 177137 | 177137 |
| tm | 16 | e09 | ST | 130.87 | 11.25 | 11.63 | 706257 | 706257 |
| tm | 64 | e09 | ST | 491.62 | 45.35 | 10.84 | 2822737 | 2822737 |
| zero | 4 | e05 | MT | 0.22 | 0.17 | 1.33 | 27 | 27 |
| zero | 16 | e05 | MT | 6.67 | 0.58 | 11.49 | 27 | 27 |
| zero | 64 | e05 | MT | 20.21 | 2.08 | 9.72 | 27 | 27 |
| zero | 4 | e05 | ST | 0.18 | 0.14 | 1.35 | 27 | 27 |
| zero | 16 | e05 | ST | 0.48 | 0.53 | 0.91 | 27 | 27 |
| zero | 64 | e05 | ST | 1.70 | 2.06 | 0.82 | 27 | 27 |
| zero | 4 | e09 | MT | 0.24 | 0.19 | 1.30 | 27 | 27 |
| zero | 16 | e09 | MT | 11.40 | 0.61 | 18.60 | 27 | 27 |
| zero | 64 | e09 | MT | 12.71 | 2.09 | 6.07 | 27 | 27 |
| zero | 4 | e09 | ST | 0.22 | 0.18 | 1.22 | 27 | 27 |
| zero | 16 | e09 | ST | 0.45 | 0.55 | 0.83 | 27 | 27 |
| zero | 64 | e09 | ST | 2.34 | 2.34 | 1.00 | 27 | 27 |

### Item 1 root-cause probes (R11CLS + batch_driver legs)

- `per251 4M e09 MT` (90×): **cls=9** confirmed by R11CLS. Path: `lzmesh_mt_geometry2` below-threshold e09 branch (2MiB ≤ n < 8MiB) runs `lzmesh_mt_pool_sig` *before* the periodic check; a period-251 stream's sampled 32B windows repeat at ≥1MiB distance, so it classifies pool → cls=9 double-keep-best {whole-stock memo + chunked(1MiB, prime_all=n)} instead of cls=1 periodic whole. ST (whole only) = 6.09×; MT = 90×. At 16M the periodic check fires first (cls=1) and MT drops to 9.68×. Fix shape (NOT landed): periodic short-circuit before pool_sig in the below-threshold e09 branch — byte-changing (route change), needs census/battery gate evidence this lane did not run.

- `poolper` e09 MT (6.7× all sizes): **cls=9 by design** — double-keep-best costs one whole + one chunked encode; ST whole alone is 2.4-3.0×. Output sizes ≈ Apple (2892 vs 2908 @16M). The 2-encode cost is documented in-code; vs Apple-as-single-encode it reads as a >2× time regression on this class.

- `zero`/`per2`/`per3` MT at ≥16M (8-19×) vs ST ≈1.0×: cls=1 (`want=1` stitch) — MT dispatch pays detector + stitch-split work (`lzmesh_mt_periodic`/`long_period` scans) before the whole encode; ST dispatch skips geometry entirely. Absolute excess ≈5-11ms @16M. Batch_driver leg (1 shot): zero16 e05 MT port_enc 6.07ms vs ST 0.75ms, Apple 0.55ms both — same magnitude.

- `fib`: ST e05 output == Apple (plen==alen) yet 19-20× slower — same tokens, ~20× per-token parse cost on this alphabet-2 self-similar shape. e09 ST/MT output 8-11× Apple (parse misses the long matches Apple takes) and 17-86× slower. MT e05 routes cls=2 in geometry but dispatch `stitch_want=1` overrides to the stitch/chunked path (R11CLS `cls=2 want=1`, R11P w=169694 vs whole 33680) → 5× output. Absolute: fib 64M e09 ST ours 436ms vs Apple 5.1ms.

- `per65521` e05 (16→24×, monotonic ↑): cls=2 whole-stream both modes; output == Apple. Growth is ratio-vs-size (Apple template cost ~flat per byte at tile-repeat; ours grows with tile-position inserts). Flagged superlinear per brief definition.

- `tm` e09 ST 10-12× (plen==alen @4M/16M... 64M e09 ST plen 2838111 vs alen 2822737): whole-parse cost on alphabet-2 dense-match shape. `debruijn` 5-7.6× both levels/modes (plen within ±2% of Apple; MT e09 plen > Apple by ~0.4%).


batch_driver cross-check (single-shot legs, corroboration only): fib16 e09 MT port 31.3ms/apple 1.65ms (19×; th median 20.9×), ST 90.3/1.74 (52×; th 68×); per251-4M e09 MT 13.3/0.57 (23×; th 90× — Apple single-shot noisy at 0.2ms scale), ST 2.0/0.57 (3.5×; th 6.1×); zero16 e05 MT 6.07/0.55 (11×; th 11.5×), ST 0.75/0.55 (1.4×; th 0.91×). Every cross-checked cell is >2× in both harnesses except zero16-ST (≈1× both).


**Item 1 verdict: FAIL, no fix landed.** Ratios >2× do not isolate to one gated-safe cause: (a) cls=9 double-encode is a deliberate size-gate design (removing/gating it changes bytes on pool cells); (b) the below-threshold periodic-before-pool reorder changes MT bytes on periodic e09 2-8MiB cells; (c) fib/tm/debruijn/per65521 whole-parse costs need match-finder work with census-wide byte risk. Per brief (fix only if gated-safe), shipping any of these from a measurement lane without the census/battery gate would be unsafe. Recommended owner decisions are listed at the end.


## Item 2 — Apple-stream decode (Studio ABBA) + decoder scratch/footprint

72 cells (12 families incl. `inc` × 4/16/64M × e05/e09), 360 rounds, Apple-produced streams only for the timed decodes (in-process Apple encode, batch_driver-identical caps). All DECVERIFY byte-equal (our-dec(Apple), Apple-dec(Apple), plus both decoders on our stream as sanity).

| fam | MiB | lvl | ours med ms | apple med ms | ratio |
|---|---|---|---|---|---|
| debruijn | 4 | e05 | 2.37 | 1.49 | 1.592 |
| debruijn | 16 | e05 | 11.91 | 8.50 | 1.401 |
| debruijn | 64 | e05 | 37.25 | 23.26 | 1.601 |
| debruijn | 4 | e09 | 2.33 | 1.44 | 1.614 |
| debruijn | 16 | e09 | 9.30 | 5.84 | 1.592 |
| debruijn | 64 | e09 | 37.27 | 23.21 | 1.606 |
| fib | 4 | e05 | 0.47 | 0.22 | 2.085 |
| fib | 16 | e05 | 1.86 | 0.88 | 2.108 |
| fib | 64 | e05 | 7.35 | 3.54 | 2.077 |
| fib | 4 | e09 | 0.47 | 0.22 | 2.085 |
| fib | 16 | e09 | 1.92 | 0.89 | 2.163 |
| fib | 64 | e09 | 7.42 | 3.61 | 2.055 |
| inc | 4 | e05 | 0.06 | 0.06 | 1.000 |
| inc | 16 | e05 | 0.25 | 0.25 | 0.996 |
| inc | 64 | e05 | 1.04 | 1.04 | 1.003 |
| inc | 4 | e09 | 0.06 | 0.06 | 0.968 |
| inc | 16 | e09 | 0.24 | 0.24 | 1.000 |
| inc | 64 | e09 | 1.06 | 1.05 | 1.006 |
| per17 | 4 | e05 | 0.62 | 0.62 | 0.997 |
| per17 | 16 | e05 | 2.51 | 2.46 | 1.017 |
| per17 | 64 | e05 | 10.64 | 10.47 | 1.017 |
| per17 | 4 | e09 | 0.65 | 0.61 | 1.066 |
| per17 | 16 | e09 | 2.49 | 2.62 | 0.952 |
| per17 | 64 | e09 | 10.70 | 10.83 | 0.988 |
| per2 | 4 | e05 | 0.05 | 0.74 | 0.072 |
| per2 | 16 | e05 | 0.23 | 2.60 | 0.087 |
| per2 | 64 | e05 | 0.93 | 10.24 | 0.091 |
| per2 | 4 | e09 | 0.05 | 0.70 | 0.077 |
| per2 | 16 | e09 | 0.23 | 2.62 | 0.088 |
| per2 | 64 | e09 | 0.98 | 10.72 | 0.091 |
| per251 | 4 | e05 | 0.09 | 0.09 | 1.000 |
| per251 | 16 | e05 | 0.38 | 0.37 | 1.003 |
| per251 | 64 | e05 | 1.56 | 1.55 | 1.006 |
| per251 | 4 | e09 | 0.09 | 0.09 | 1.000 |
| per251 | 16 | e09 | 0.38 | 0.38 | 1.011 |
| per251 | 64 | e09 | 1.56 | 1.55 | 1.008 |
| per3 | 4 | e05 | 0.06 | 0.63 | 0.091 |
| per3 | 16 | e05 | 0.23 | 2.48 | 0.091 |
| per3 | 64 | e05 | 1.01 | 9.88 | 0.103 |
| per3 | 4 | e09 | 0.06 | 0.62 | 0.089 |
| per3 | 16 | e09 | 0.22 | 2.48 | 0.090 |
| per3 | 64 | e09 | 0.93 | 9.89 | 0.094 |
| per4099 | 4 | e05 | 0.07 | 0.07 | 1.014 |
| per4099 | 16 | e05 | 0.30 | 0.30 | 0.990 |
| per4099 | 64 | e05 | 1.29 | 1.26 | 1.021 |
| per4099 | 4 | e09 | 0.07 | 0.07 | 1.000 |
| per4099 | 16 | e09 | 0.39 | 0.33 | 1.192 |
| per4099 | 64 | e09 | 1.29 | 1.26 | 1.025 |
| per65521 | 4 | e05 | 0.07 | 0.08 | 0.910 |
| per65521 | 16 | e05 | 0.29 | 0.30 | 0.957 |
| per65521 | 64 | e05 | 1.18 | 1.19 | 0.992 |
| per65521 | 4 | e09 | 0.07 | 0.07 | 1.014 |
| per65521 | 16 | e09 | 0.28 | 0.30 | 0.956 |
| per65521 | 64 | e09 | 1.15 | 1.15 | 0.999 |
| poolper | 4 | e05 | 0.24 | 0.24 | 0.983 |
| poolper | 16 | e05 | 0.94 | 0.94 | 0.994 |
| poolper | 64 | e05 | 3.86 | 3.88 | 0.997 |
| poolper | 4 | e09 | 0.24 | 0.24 | 1.000 |
| poolper | 16 | e09 | 0.94 | 0.96 | 0.977 |
| poolper | 64 | e09 | 3.85 | 3.87 | 0.994 |
| tm | 4 | e05 | 2.77 | 2.00 | 1.381 |
| tm | 16 | e05 | 9.33 | 6.46 | 1.445 |
| tm | 64 | e05 | 36.41 | 25.69 | 1.417 |
| tm | 4 | e09 | 2.29 | 1.62 | 1.412 |
| tm | 16 | e09 | 9.34 | 6.28 | 1.489 |
| tm | 64 | e09 | 37.15 | 25.22 | 1.473 |
| zero | 4 | e05 | 0.05 | 0.76 | 0.066 |
| zero | 16 | e05 | 0.19 | 2.69 | 0.072 |
| zero | 64 | e05 | 0.77 | 11.07 | 0.069 |
| zero | 4 | e09 | 0.05 | 0.76 | 0.065 |
| zero | 16 | e09 | 0.19 | 2.75 | 0.070 |
| zero | 64 | e09 | 0.77 | 10.87 | 0.071 |

Slowest (ours/Apple): fib 16M e09 2.16×; fib 16M e05 2.11×; fib 4M e05 2.09×; fib 4M e09 2.08×; fib 64M e05 2.08×; fib 64M e09 2.05× — all `fib`, ratio flat with size (2.09@4M → 2.08-2.16@64M: linear per-token cost, not superlinear). Next: `debruijn` ~1.6×, `tm` ~1.4-1.5×. Fastest: `zero`/`per2`/`per3` Apple streams decode **~14× faster in ours** (Apple decoder spends ~11ms on a 27-byte zero stream @64M; ours 0.77ms).

Decoder scratch actual use (ws `last_peak` under the 65,536B query scratch, `lzmesh_decode_scratch_size`=65536): Apple streams max **32848B (50.1% of query)**, our streams max **52768B (80.5%)**. Query was never exceeded (all decodes succeeded under exactly-query scratch; strict decode cannot go below query by contract). Per-cell actuals are in Appendix B (`DECSCRATCH` rows of `item2.tsv` summarized in `work/item2_summary.tsv`).

Decoder footprint (one cell/process, `decfoot`, 64M, buffers pre-touched; `phys_footprint` is a process peak/HWM so deltas are decode-attributable new footprint given prior touches):

| fam | lvl | decoder | alen | our actual scratch | phys before | phys after | Δphys | ok |
|---|---|---|---|---|---|---|---|---|
| fib | e05 | ours | 129899 | 16656 | 287MiB | 290MiB | 3063808B | 1 |
| fib | e05 | apple | 129899 | 0 | 287MiB | 287MiB | 0B | 1 |
| debruijn | e05 | ours | 4321872 | 32848 | 135MiB | 140MiB | 5259264B | 1 |
| debruijn | e05 | apple | 4321872 | 0 | 135MiB | 135MiB | 0B | 1 |
| tm | e05 | ours | 2822737 | 22144 | 133MiB | 138MiB | 5259264B | 1 |
| tm | e05 | apple | 2822737 | 0 | 133MiB | 133MiB | 0B | 1 |
| zero | e05 | ours | 27 | 256 | 130MiB | 135MiB | 5259264B | 1 |
| zero | e05 | apple | 27 | 0 | 130MiB | 130MiB | 0B | 1 |
| inc | e05 | ours | 67108870 | 256 | 194MiB | 199MiB | 5259264B | 1 |
| inc | e05 | apple | 67108870 | 0 | 194MiB | 194MiB | 0B | 1 |
| per65521 | e05 | ours | 65587 | 256 | 131MiB | 136MiB | 5259264B | 1 |
| per65521 | e05 | apple | 65587 | 0 | 131MiB | 131MiB | 0B | 1 |
| fib | e09 | ours | 129899 | 16656 | 287MiB | 290MiB | 3063808B | 1 |
| fib | e09 | apple | 129899 | 0 | 287MiB | 287MiB | 0B | 1 |
| debruijn | e09 | ours | 4388156 | 32816 | 142MiB | 147MiB | 5259264B | 1 |
| debruijn | e09 | apple | 4388156 | 0 | 142MiB | 142MiB | 0B | 1 |

Ours decode adds ≤5.26MB phys in these processes (constant 5,259,264B on 5 cells = first-touch of decoder code/arena in a fresh process; fib +3.06MB against an Apple-encode-inflated baseline). Apple decode adds 0 in the same processes (its encode already touched its code paths; fib Apple-encode itself peaks the process at ~288MiB). Decoder-internal allocation is bounded by the ≤64KiB scratch carve on the query-scratch path — no decoder heap growth beyond that was observed (actual ≤52,768B on our streams, ≤32,848B on Apple streams).


**Item 2 verdict:** no FAIL threshold was specified for decode time in the brief; reported ratios: worst ours-slower = fib 2.16× (linear), debruijn 1.6×, tm 1.5×; ours-faster up to 15× (zero/per2/per3). Scratch query (65,536B) covers actual use on every Apple stream with ≥2× headroom. Air ABBA preferred by brief but **blocked** (see header) — Studio ABBA ranges are tight (e.g. fib round ratios span ≤0.3 wide).


## Item 3 — footprint audit, 10 worst ramHWM2 cells

One fresh process per cell (`work/foot.c`, meas.c-identical shapes/seeds): allocate src(n) + dst(n+n/8+4096) + query scratch `q=lzmesh_encode_scratch_size_ex(n,level,workers)`, touch all, baseline `task_info(TASK_VM_INFO).phys_footprint`, poll phys_footprint every 1ms during `lzmesh_encode_ex(q-exact scratch)`, record poll peak, accounted peak A_q = `lzmesh_internal_ws_last_peak()`, fallback delta. A_huge = ramHWM2 ws peak (huge-scratch meas recipe) for the same cell. fb=0 on every cell (query scratch sufficed, no fallback).

| cell | mode | q MiB | A_huge MiB (ramHWM2) | A_q MiB (foot) | phys peak MiB | phys/A_huge | phys/q | Δphys over baseline | Δ/A_huge | fb |
|---|---|---|---|---|---|---|---|---|---|---|
| mixedNR-64M-e05-s111 | ST | 766.8 | 637.74 | 766.77 | 909.8 | 1.427 | 1.186 | 5406720B | 0.008 | 0 |
| mixed-64M-e05-s0 | ST | 766.8 | 534.87 | 534.87 | 909.8 | 1.701 | 1.186 | 5390336B | 0.010 | 0 |
| mixedNR-64M-e09-s0 | ST | 295.4 | 271.53 | 271.53 | 438.1 | 1.613 | 1.483 | 5406720B | 0.019 | 0 |
| pool-64M-e09-s0 | MTw8 | 336.2 | 238.57 | 240.07 | 500.2 | 2.097 | 1.488 | 27574320B | 0.110 | 0 |
| words-64M-e01-s0 | ST | 505.4 | 212.11 | 212.11 | 648.2 | 3.056 | 1.283 | 5390336B | 0.024 | 0 |
| words-64M-e09-s0 | ST | 295.4 | 186.61 | 186.61 | 438.1 | 2.348 | 1.483 | 5390336B | 0.028 | 0 |
| words-64M-e05-s0 | ST | 766.8 | 175.94 | 175.94 | 909.7 | 5.171 | 1.186 | 5390336B | 0.029 | 0 |
| pool-16M-e09-s111 | MT | 284.4 | 175.03 | 174.53 | 346.3 | 1.978 | 1.218 | 27574320B | 0.150 | 0 |
| mixedNR-16M-e05-s0 | ST | 185.8 | 158.64 | 163.79 | 226.5 | 1.428 | 1.219 | 5406720B | 0.033 | 0 |
| pool-16M-e09-s0 | MT | 284.4 | 151.04 | 150.79 | 346.2 | 2.292 | 1.217 | 27476016B | 0.173 | 0 |

**Prominent finding (per brief thresholds): literal `phys_peak / A_huge` > 1.15 on all 10 cells (1.43-5.17×), and phys ordering ≠ accounted ordering.** Decomposition shows this is caller-buffer accounting, not hidden library allocation:

- phys baseline (before encode, src+dst+q pre-touched) already sits at 904.6MiB on the 64M-e05 cells; poll peak adds only **+5.40MB** (5,390,336-5,406,720B) on ST cells (first-touch encoder code/arena) and +27.6MB on MT pool cells (worker stacks) — Δ/A_huge ≤ 0.18 everywhere (max pool16-e09-s0 0.173). fb=0 everywhere.

- phys tracks **q**, not A: all three 64M-e05 cells (q=766.8MiB) peak at 909.8MiB phys whether A_huge is 637.7, 534.9 or 175.9MiB. Hence ordering flips: by A_huge the order is mixedNR64e05 > mixed64e05 > mixedNR64e09 > pool64e09 > words64e01 > words64e09 > words64e05 > pool16e09s111 > mixedNR16e05 > pool16e09s0; by phys it is {64M-e05 trio} > words64e01 > pool64e09 > {mixedNR64e09, words64e09} > {pool16e09 ×2} > mixedNR16e05. Shipped RAM claims (ramHWM2/ramBound2) are query-bound claims q ≥ A and hold (fb=0); a caller budgeting *process* footprint must budget q + src + dst, not A.

- Caveat: this harness pre-touches the whole q scratch + dst cap, so measured phys is an upper bound on resident footprint vs a lazy caller (untouched surplus scratch pages `(q−A_q)` need not fault in). Subtracting `(q−A_q)` and untouched dst tail `(cap−enclen)` gives a lazy-resident estimate still > A_huge on the small-A cells (words64e05: phys_adj ≈ 909.8 − (766.8−175.9) − 54.1 ≈ 265MiB vs A_huge 175.9) because src+dst dominate.

- Capacity-dependent peak (corroborated by re-running evidence `meas`): on `mixedNR-64M-e05-s111` (the envelope binding cell) A_q under exact-q scratch = **804,015,580B = q exactly**, vs A_huge 668,723,648B under huge scratch (+20.2%); `mixedNR-16M-e05` shows +3.2% (171,748,048 vs 166,342,400). enclen/identical bytes both ways (meas ident=1, fb_q=0). The ws `last_peak` under a tight scratch saturates on this churn path — footprint-wise the caller scratch is fully touched on this cell, which the phys numbers above already include.


**Item 3 verdict:** no hidden allocation beyond accounted+baseline buffers (Δ/A ≤ 0.18, fb=0), but the literal >1.15 and ordering-flip flags both fire and are reported prominently above: **process phys_footprint is ordered by the query bound q, not by actual accounted peak A** — shipped claims remain true as *library-allocation* bounds, not as process-footprint predictions.


## Item 4 — worker byte-hash (port_cli stdout sha256)

`port_cli` built in scratch (`work/port_cli`). 14 cells × configs {`LZMESH_MT_WORKERS`=1,2,3,4,6,8, default(unset), ST-disable}: **worker configs (W1-W8+DEF) unanimous sha256 on all 14 cells.** ST-disable differs on exactly the 4 MT-routed geometry cells (tm16e05, fib16e09, poolper16e09 cls=9, pool16e09) — ST whole-stream bytes legitimately differ from MT chunked/cls9 bytes there (same lengths class, different parse geometry; workers never change geometry). inc16 ST==MT (chunked RAW merge is byte-identical to whole on incompressible input).

| cell | len bytes (MT) | sha256[:12] (all workers) | ST len | ST sha[:12] | workers unanimous | ST==MT |
|---|---|---|---|---|---|---|
| inc16e05 | 16777222 | 8f200f3fd707 | 16777222 | 8f200f3fd707 | True | True |
| inc16e09 | 16777222 | 8f200f3fd707 | 16777222 | 8f200f3fd707 | True | True |
| zero16e09 | 27 | 158a60c01c79 | 27 | 158a60c01c79 | True | True |
| per65521_16e05 | 65587 | 3acf7a02fd52 | 65587 | 3acf7a02fd52 | True | True |
| per251_4e09 | 284 | 774fc7291d63 | 284 | 774fc7291d63 | True | True |
| tm16e05 | 668115 | e1d971df0b8a | 706257 | 3664b62216a8 | True | False |
| fib16e09 | 279876 | bf2e2a845741 | 356206 | b61e43962dcd | True | False |
| debruijn16e05 | 1065210 | cff7870489c7 | 1065210 | cff7870489c7 | True | True |
| poolper16e09 | 2892 | fbec38994698 | 2677 | 8a3576a004e5 | True | False |
| poolper16e05 | 2677 | 8a3576a004e5 | 2677 | 8a3576a004e5 | True | True |
| words16e05 | 4699725 | 6f55ea234c70 | 4699725 | 6f55ea234c70 | True | True |
| mixed16e05 | 6066132 | 3916ce02dd2c | 6066132 | 3916ce02dd2c | True | True |
| runs16e09 | 102765 | 47a33cddcfb1 | 102765 | 47a33cddcfb1 | True | True |
| pool16e09 | 532099 | 5bc7baa712c5 | 528559 | 2a37a88b4286 | True | False |

200× repeat MT-default encode under natural load (Studio loadavg 5.9/8.0/7.8 at start; other lanes running):

| cell | runs | unique sha256 | sha256[:16] | elapsed |
|---|---|---|---|---|
| inc16e05 | 200 | 1 | 8f200f3fd707343f | 20.8s |
| poolper16e09 | 200 | 1 | fbec3899469823b2 | 28.4s |
| mixed16e05 | 200 | 1 | 3916ce02dd2cb36e | 322.8s |

Repeat hashes match the matrix DEF hashes for the same cells (inc16e05 `8f200f3fd707…`, poolper16e09 `fbec38994698…`). **Item 4 verdict: CLEAN** — no worker-count divergence, no repeat divergence under load; nothing to root-cause or fix. ST-vs-MT byte differences above are geometry, not nondeterminism (each is stable across all worker counts and 200 repeats).


## Air confirmation — BLOCKED (stations ready)

Cells that would have been confirmed on quiet Air (FAIL candidates + decode extremes): enc fib64-e09-ST, fib16-e05-MT, per251-4M-e09-MT, per65521-64M-e05-ST, poolper16-e09-MT, zero16-e05-MT, tm16-e09-ST, debruijn16-e09-ST; dec fib64-e05, fib16-e09, debruijn64-e05, tm64-e09, zero64-e05 (5 rounds ABBA each, same `th` binary). Rerun from an unsandboxed session: `cd tmp-api-tmp/air-stage && ~/.easy-ssh/easy-ssh submit "./th enc fib 64 9 0 5"` etc. (staging conf already pins mDNS host + scratch remote_dir; claim slot must be re-checked/created by that session). Studio evidence stands in the meantime: 5-round ABBA ranges are tight (worst-cell round-ratio ranges e.g. fib64-e09-ST [77,88], per65521-64M-e05-ST [14,25]) and batch_driver legs corroborate magnitudes (§Item 1).


## Recommended owner decisions (no code changed in this lane)

1. **fib-class parse cost (Item 1, worst ratios):** Fibonacci-word-like alphabet-2 self-similar inputs take a slow whole-parse (e05: same bytes 20× slower; e09: 10× output). Needs a match-finder investigation lane (why long fib-distance matches are missed at e09) — census-gated, not a timing-lane fix.

2. **Small-e09 cls=9 pre-empt (per251 4M e09 MT 90×):** consider periodic-before-pool ordering in the below-threshold e09 geometry branch; byte-changing on periodic e09 2-8MiB MT cells → needs census2-style gate before shipping.

3. **MT detector/stitch overhead on trivial periodic (zero/per2/per3 ≥16M MT 8-19× vs ST ~1×):** cls=1 `want=1` stitch path pays ms-scale detector work before a ~0.5ms whole encode. APBA-worthy follow-up if MT-trivial-input latency matters.

4. **cls=9 double-encode time cost is inherent** (size-gate design): poolper-class MT time ≈ whole+chunked by construction. If time parity on pool shapes is required, that is a design trade, not a bug.

5. **Footprint communication (Item 3):** shipped RAM bounds are library-allocation bounds; process footprint follows q. Docs already state query semantics — consider stating the src+dst+q process budget explicitly.


## Reproduction (scratch)

```
W=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/timing/tmp-api-tmp/work
cc -O2 -std=c11 -Wall -Wextra -Iport/include -o $W/th $W/th.c port/src/lzmesh_enc.c port/src/lzmesh_dec.c -ldl -lpthread
cc -O2 -std=c11 -Wall -Wextra -Iport/include -o $W/foot $W/foot.c port/src/lzmesh_enc.c port/src/lzmesh_dec.c -lpthread
cc -O2 -std=c11 -Wall -Wextra -Iport/include -o $W/decfoot $W/decfoot.c port/src/lzmesh_enc.c port/src/lzmesh_dec.c -ldl -lpthread
cc -O2 -std=c11 -Wall -Wextra -Iport/include -o $W/port_cli port/src/port_cli.c port/src/lzmesh_enc.c port/src/lzmesh_dec.c -lpthread
sh $W/run_item1.sh zero per2 per3 per17 per251 per4099 per65521 tm fib debruijn poolper
sh $W/run_item2.sh
sh $W/run_item3.sh
python3 $W/item4.py matrix; python3 $W/item4.py repeat200
```


## Appendix A — Item 1 raw rounds (th enc ABBA; ours_ns / apple_ns per round)

```
fam	mib	level	mode	round	order	ours_ns	apple_ns	ratio	plen	alen
debruijn	4	e05	MT	0	OA	33379000	6112000	5.461	266624	270529
debruijn	4	e05	MT	1	AO	35677000	6086000	5.862	266624	270529
debruijn	4	e05	MT	2	OA	33349000	6978000	4.779	266624	270529
debruijn	4	e05	MT	3	AO	33920000	7194000	4.715	266624	270529
debruijn	4	e05	MT	4	OA	37973000	8013000	4.739	266624	270529
debruijn	16	e05	MT	0	OA	150175000	29884000	5.025	1065210	1080810
debruijn	16	e05	MT	1	AO	153490000	30546000	5.025	1065210	1080810
debruijn	16	e05	MT	2	OA	151087000	29945000	5.045	1065210	1080810
debruijn	16	e05	MT	3	AO	156043000	30204000	5.166	1065210	1080810
debruijn	16	e05	MT	4	OA	142844000	25351000	5.635	1065210	1080810
debruijn	64	e05	MT	0	OA	490648000	86601000	5.666	4259493	4321872
debruijn	64	e05	MT	1	AO	492664000	87000000	5.663	4259493	4321872
debruijn	64	e05	MT	2	OA	494705000	87238000	5.671	4259493	4321872
debruijn	64	e05	MT	3	AO	491048000	87076000	5.639	4259493	4321872
debruijn	64	e05	MT	4	OA	499105000	90357000	5.524	4259493	4321872
debruijn	4	e05	ST	0	OA	32965000	5930000	5.559	266624	270529
debruijn	4	e05	ST	1	AO	31613000	7444000	4.247	266624	270529
debruijn	4	e05	ST	2	OA	35839000	5521000	6.491	266624	270529
debruijn	4	e05	ST	3	AO	31427000	5459000	5.757	266624	270529
debruijn	4	e05	ST	4	OA	30864000	5698000	5.417	266624	270529
debruijn	16	e05	ST	0	OA	130536000	27282000	4.785	1065210	1080810
debruijn	16	e05	ST	1	AO	137062000	30330000	4.519	1065210	1080810
debruijn	16	e05	ST	2	OA	151216000	32326000	4.678	1065210	1080810
debruijn	16	e05	ST	3	AO	151290000	29731000	5.089	1065210	1080810
debruijn	16	e05	ST	4	OA	153706000	31731000	4.844	1065210	1080810
debruijn	64	e05	ST	0	OA	506832000	90874000	5.577	4259493	4321872
debruijn	64	e05	ST	1	AO	523559000	89679000	5.838	4259493	4321872
debruijn	64	e05	ST	2	OA	540663000	88097000	6.137	4259493	4321872
debruijn	64	e05	ST	3	AO	501652000	91341000	5.492	4259493	4321872
debruijn	64	e05	ST	4	OA	490739000	88127000	5.569	4259493	4321872
debruijn	4	e09	MT	0	OA	59669000	8191000	7.285	275571	274606
debruijn	4	e09	MT	1	AO	53850000	8161000	6.598	275571	274606
debruijn	4	e09	MT	2	OA	55705000	6205000	8.977	275571	274606
debruijn	4	e09	MT	3	AO	46882000	7046000	6.654	275571	274606
debruijn	4	e09	MT	4	OA	45588000	6006000	7.590	275571	274606
debruijn	16	e09	MT	0	OA	166607000	26210000	6.357	1101721	1097340
debruijn	16	e09	MT	1	AO	167987000	24051000	6.985	1101721	1097340
debruijn	16	e09	MT	2	OA	185797000	28466000	6.527	1101721	1097340
debruijn	16	e09	MT	3	AO	169279000	25190000	6.720	1101721	1097340
debruijn	16	e09	MT	4	OA	181415000	23430000	7.743	1101721	1097340
debruijn	64	e09	MT	0	OA	732896000	113848000	6.437	4406461	4388156
debruijn	64	e09	MT	1	AO	787474000	113273000	6.952	4406461	4388156
debruijn	64	e09	MT	2	OA	625301000	94575000	6.612	4406461	4388156
debruijn	64	e09	MT	3	AO	630646000	94212000	6.694	4406461	4388156
debruijn	64	e09	MT	4	OA	640461000	95743000	6.689	4406461	4388156
debruijn	4	e09	ST	0	OA	44227000	8257000	5.356	275571	274606
debruijn	4	e09	ST	1	AO	40748000	7909000	5.152	275571	274606
debruijn	4	e09	ST	2	OA	42922000	6645000	6.459	275571	274606
debruijn	4	e09	ST	3	AO	47471000	6309000	7.524	275571	274606
debruijn	4	e09	ST	4	OA	42435000	6614000	6.416	275571	274606
debruijn	16	e09	ST	0	OA	154018000	23929000	6.436	1101721	1097340
debruijn	16	e09	ST	1	AO	166690000	25312000	6.585	1101721	1097340
debruijn	16	e09	ST	2	OA	159034000	23293000	6.828	1101721	1097340
debruijn	16	e09	ST	3	AO	155296000	23204000	6.693	1101721	1097340
debruijn	16	e09	ST	4	OA	159533000	25873000	6.166	1101721	1097340
debruijn	64	e09	ST	0	OA	644044000	103808000	6.204	4406461	4388156
debruijn	64	e09	ST	1	AO	651796000	99409000	6.557	4406461	4388156
debruijn	64	e09	ST	2	OA	626433000	93530000	6.698	4406461	4388156
debruijn	64	e09	ST	3	AO	631908000	93212000	6.779	4406461	4388156
debruijn	64	e09	ST	4	OA	646333000	107021000	6.039	4406461	4388156
fib	4	e05	MT	0	OA	5877000	325000	18.083	9364	9364
fib	4	e05	MT	1	AO	5989000	332000	18.039	9364	9364
fib	4	e05	MT	2	OA	6469000	462000	14.002	9364	9364
fib	4	e05	MT	3	AO	7734000	400000	19.335	9364	9364
fib	4	e05	MT	4	OA	7554000	442000	17.090	9364	9364
fib	16	e05	MT	0	OA	56972000	1274000	44.719	169694	33680
fib	16	e05	MT	1	AO	55361000	1257000	44.042	169694	33680
fib	16	e05	MT	2	OA	57904000	1289000	44.922	169694	33680
fib	16	e05	MT	3	AO	55087000	1339000	41.140	169694	33680
fib	16	e05	MT	4	OA	56149000	1281000	43.832	169694	33680
fib	64	e05	MT	0	OA	203565000	4853000	41.946	775494	129899
fib	64	e05	MT	1	AO	205214000	4869000	42.147	775494	129899
fib	64	e05	MT	2	OA	203261000	4993000	40.709	775494	129899
fib	64	e05	MT	3	AO	206067000	5083000	40.540	775494	129899
fib	64	e05	MT	4	OA	203489000	5065000	40.176	775494	129899
fib	4	e05	ST	0	OA	6334000	330000	19.194	9364	9364
fib	4	e05	ST	1	AO	17970000	335000	53.642	9364	9364
fib	4	e05	ST	2	OA	8887000	435000	20.430	9364	9364
fib	4	e05	ST	3	AO	8174000	399000	20.486	9364	9364
fib	4	e05	ST	4	OA	6412000	401000	15.990	9364	9364
fib	16	e05	ST	0	OA	27410000	1442000	19.008	33680	33680
fib	16	e05	ST	1	AO	26100000	1394000	18.723	33680	33680
fib	16	e05	ST	2	OA	25474000	1292000	19.717	33680	33680
fib	16	e05	ST	3	AO	25750000	1636000	15.740	33680	33680
fib	16	e05	ST	4	OA	26102000	1314000	19.865	33680	33680
fib	64	e05	ST	0	OA	99941000	5176000	19.309	129899	129899
fib	64	e05	ST	1	AO	103672000	5092000	20.360	129899	129899
fib	64	e05	ST	2	OA	101098000	4979000	20.305	129899	129899
fib	64	e05	ST	3	AO	99378000	4949000	20.080	129899	129899
fib	64	e05	ST	4	OA	102057000	4998000	20.420	129899	129899
fib	4	e09	MT	0	OA	26816000	395000	67.889	90097	9364
fib	4	e09	MT	1	AO	26091000	384000	67.945	90097	9364
fib	4	e09	MT	2	OA	28108000	357000	78.734	90097	9364
fib	4	e09	MT	3	AO	27294000	366000	74.574	90097	9364
fib	4	e09	MT	4	OA	27449000	363000	75.617	90097	9364
fib	16	e09	MT	0	OA	26873000	1562000	17.204	279876	33680
fib	16	e09	MT	1	AO	28626000	1555000	18.409	279876	33680
fib	16	e09	MT	2	OA	29556000	1371000	21.558	279876	33680
fib	16	e09	MT	3	AO	27154000	1300000	20.888	279876	33680
fib	16	e09	MT	4	OA	28877000	1359000	21.249	279876	33680
fib	64	e09	MT	0	OA	92560000	5021000	18.435	1068095	129899
fib	64	e09	MT	1	AO	90456000	5122000	17.660	1068095	129899
fib	64	e09	MT	2	OA	92375000	5376000	17.183	1068095	129899
fib	64	e09	MT	3	AO	93976000	5254000	17.887	1068095	129899
fib	64	e09	MT	4	OA	88827000	6123000	14.507	1068095	129899
fib	4	e09	ST	0	OA	29679000	366000	81.090	90097	9364
fib	4	e09	ST	1	AO	28404000	388000	73.206	90097	9364
fib	4	e09	ST	2	OA	31149000	365000	85.340	90097	9364
fib	4	e09	ST	3	AO	34634000	509000	68.043	90097	9364
fib	4	e09	ST	4	OA	30716000	394000	77.959	90097	9364
fib	16	e09	ST	0	OA	92044000	1290000	71.352	356206	33680
fib	16	e09	ST	1	AO	86538000	1296000	66.773	356206	33680
fib	16	e09	ST	2	OA	90876000	1328000	68.431	356206	33680
fib	16	e09	ST	3	AO	88360000	1281000	68.977	356206	33680
fib	16	e09	ST	4	OA	86599000	1320000	65.605	356206	33680
fib	64	e09	ST	0	OA	413351000	5027000	82.226	1424566	129899
fib	64	e09	ST	1	AO	464532000	5363000	86.618	1424566	129899
fib	64	e09	ST	2	OA	437331000	4955000	88.261	1424566	129899
fib	64	e09	ST	3	AO	436179000	5670000	76.928	1424566	129899
fib	64	e09	ST	4	OA	420162000	5059000	83.052	1424566	129899
per17	4	e05	MT	0	OA	195000	138000	1.413	50	50
per17	4	e05	MT	1	AO	192000	135000	1.422	50	50
per17	4	e05	MT	2	OA	188000	145000	1.297	50	50
per17	4	e05	MT	3	AO	190000	149000	1.275	50	50
per17	4	e05	MT	4	OA	188000	133000	1.414	50	50
per17	16	e05	MT	0	OA	5825000	543000	10.727	50	50
per17	16	e05	MT	1	AO	5831000	542000	10.758	50	50
per17	16	e05	MT	2	OA	5617000	522000	10.761	50	50
per17	16	e05	MT	3	AO	6392000	520000	12.292	50	50
per17	16	e05	MT	4	OA	5397000	527000	10.241	50	50
per17	64	e05	MT	0	OA	20916000	2113000	9.899	50	50
per17	64	e05	MT	1	AO	20127000	2073000	9.709	50	50
per17	64	e05	MT	2	OA	22807000	2180000	10.462	50	50
per17	64	e05	MT	3	AO	21047000	2185000	9.632	50	50
per17	64	e05	MT	4	OA	29741000	2337000	12.726	50	50
per17	4	e05	ST	0	OA	198000	159000	1.245	50	50
per17	4	e05	ST	1	AO	190000	134000	1.418	50	50
per17	4	e05	ST	2	OA	193000	135000	1.430	50	50
per17	4	e05	ST	3	AO	198000	134000	1.478	50	50
per17	4	e05	ST	4	OA	188000	134000	1.403	50	50
per17	16	e05	ST	0	OA	529000	541000	0.978	50	50
per17	16	e05	ST	1	AO	545000	524000	1.040	50	50
per17	16	e05	ST	2	OA	557000	564000	0.988	50	50
per17	16	e05	ST	3	AO	734000	586000	1.253	50	50
per17	16	e05	ST	4	OA	518000	529000	0.979	50	50
per17	64	e05	ST	0	OA	2240000	2858000	0.784	50	50
per17	64	e05	ST	1	AO	2271000	2415000	0.940	50	50
per17	64	e05	ST	2	OA	2439000	3863000	0.631	50	50
per17	64	e05	ST	3	AO	2222000	2438000	0.911	50	50
per17	64	e05	ST	4	OA	2876000	2835000	1.014	50	50
per17	4	e09	MT	0	OA	3618000	168000	21.536	50	50
per17	4	e09	MT	1	AO	3842000	162000	23.716	50	50
per17	4	e09	MT	2	OA	4058000	206000	19.699	50	50
per17	4	e09	MT	3	AO	4576000	184000	24.870	50	50
per17	4	e09	MT	4	OA	4094000	167000	24.515	50	50
per17	16	e09	MT	0	OA	4302000	622000	6.916	50	50
per17	16	e09	MT	1	AO	4509000	629000	7.169	50	50
per17	16	e09	MT	2	OA	3807000	552000	6.897	50	50
per17	16	e09	MT	3	AO	3785000	544000	6.958	50	50
per17	16	e09	MT	4	OA	4725000	552000	8.560	50	50
per17	64	e09	MT	0	OA	16947000	2341000	7.239	50	50
per17	64	e09	MT	1	AO	16483000	2333000	7.065	50	50
per17	64	e09	MT	2	OA	14788000	2321000	6.371	50	50
per17	64	e09	MT	3	AO	15251000	2284000	6.677	50	50
per17	64	e09	MT	4	OA	14214000	2097000	6.778	50	50
per17	4	e09	ST	0	OA	188000	167000	1.126	50	50
per17	4	e09	ST	1	AO	185000	162000	1.142	50	50
per17	4	e09	ST	2	OA	183000	163000	1.123	50	50
per17	4	e09	ST	3	AO	184000	169000	1.089	50	50
per17	4	e09	ST	4	OA	256000	162000	1.580	50	50
per17	16	e09	ST	0	OA	520000	706000	0.737	50	50
per17	16	e09	ST	1	AO	647000	623000	1.039	50	50
per17	16	e09	ST	2	OA	647000	620000	1.044	50	50
per17	16	e09	ST	3	AO	642000	763000	0.841	50	50
per17	16	e09	ST	4	OA	637000	666000	0.956	50	50
per17	64	e09	ST	0	OA	1970000	2945000	0.669	50	50
per17	64	e09	ST	1	AO	2157000	2369000	0.911	50	50
per17	64	e09	ST	2	OA	2881000	2955000	0.975	50	50
per17	64	e09	ST	3	AO	2147000	2389000	0.899	50	50
per17	64	e09	ST	4	OA	2851000	3019000	0.944	50	50
per2	4	e05	MT	0	OA	194000	135000	1.437	29	29
per2	4	e05	MT	1	AO	188000	134000	1.403	29	29
per2	4	e05	MT	2	OA	188000	133000	1.414	29	29
per2	4	e05	MT	3	AO	187000	132000	1.417	29	29
per2	4	e05	MT	4	OA	187000	133000	1.406	29	29
per2	16	e05	MT	0	OA	5940000	535000	11.103	29	29
per2	16	e05	MT	1	AO	5714000	522000	10.946	29	29
per2	16	e05	MT	2	OA	5672000	522000	10.866	29	29
per2	16	e05	MT	3	AO	6685000	580000	11.526	29	29
per2	16	e05	MT	4	OA	5977000	582000	10.270	29	29
per2	64	e05	MT	0	OA	19767000	2077000	9.517	29	29
per2	64	e05	MT	1	AO	19261000	2050000	9.396	29	29
per2	64	e05	MT	2	OA	19958000	2297000	8.689	29	29
per2	64	e05	MT	3	AO	19626000	2293000	8.559	29	29
per2	64	e05	MT	4	OA	21693000	2369000	9.157	29	29
per2	4	e05	ST	0	OA	194000	137000	1.416	29	29
per2	4	e05	ST	1	AO	189000	132000	1.432	29	29
per2	4	e05	ST	2	OA	187000	133000	1.406	29	29
per2	4	e05	ST	3	AO	196000	133000	1.474	29	29
per2	4	e05	ST	4	OA	200000	133000	1.504	29	29
per2	16	e05	ST	0	OA	512000	516000	0.992	29	29
per2	16	e05	ST	1	AO	524000	522000	1.004	29	29
per2	16	e05	ST	2	OA	522000	521000	1.002	29	29
per2	16	e05	ST	3	AO	521000	524000	0.994	29	29
per2	16	e05	ST	4	OA	508000	513000	0.990	29	29
per2	64	e05	ST	0	OA	2201000	2193000	1.004	29	29
per2	64	e05	ST	1	AO	1779000	2127000	0.836	29	29
per2	64	e05	ST	2	OA	1785000	2162000	0.826	29	29
per2	64	e05	ST	3	AO	1765000	2303000	0.766	29	29
per2	64	e05	ST	4	OA	1785000	2368000	0.754	29	29
per2	4	e09	MT	0	OA	200000	165000	1.212	29	29
per2	4	e09	MT	1	AO	196000	160000	1.225	29	29
per2	4	e09	MT	2	OA	196000	160000	1.225	29	29
per2	4	e09	MT	3	AO	194000	160000	1.212	29	29
per2	4	e09	MT	4	OA	194000	160000	1.212	29	29
per2	16	e09	MT	0	OA	4446000	557000	7.982	29	29
per2	16	e09	MT	1	AO	4500000	554000	8.123	29	29
per2	16	e09	MT	2	OA	8082000	548000	14.748	29	29
per2	16	e09	MT	3	AO	4755000	546000	8.709	29	29
per2	16	e09	MT	4	OA	3634000	548000	6.631	29	29
per2	64	e09	MT	0	OA	13498000	2119000	6.370	29	29
per2	64	e09	MT	1	AO	15168000	2103000	7.213	29	29
per2	64	e09	MT	2	OA	15687000	2233000	7.025	29	29
per2	64	e09	MT	3	AO	12718000	2409000	5.279	29	29
per2	64	e09	MT	4	OA	12755000	2276000	5.604	29	29
per2	4	e09	ST	0	OA	184000	165000	1.115	29	29
per2	4	e09	ST	1	AO	182000	161000	1.130	29	29
per2	4	e09	ST	2	OA	181000	161000	1.124	29	29
per2	4	e09	ST	3	AO	181000	160000	1.131	29	29
per2	4	e09	ST	4	OA	184000	160000	1.150	29	29
per2	16	e09	ST	0	OA	629000	618000	1.018	29	29
per2	16	e09	ST	1	AO	619000	614000	1.008	29	29
per2	16	e09	ST	2	OA	619000	617000	1.003	29	29
per2	16	e09	ST	3	AO	629000	615000	1.023	29	29
per2	16	e09	ST	4	OA	622000	621000	1.002	29	29
per2	64	e09	ST	0	OA	2152000	2998000	0.718	29	29
per2	64	e09	ST	1	AO	2055000	2332000	0.881	29	29
per2	64	e09	ST	2	OA	1719000	2175000	0.790	29	29
per2	64	e09	ST	3	AO	1722000	2104000	0.818	29	29
per2	64	e09	ST	4	OA	1703000	2122000	0.803	29	29
per251	4	e05	MT	0	OA	1413000	139000	10.165	284	284
per251	4	e05	MT	1	AO	1378000	136000	10.132	284	284
per251	4	e05	MT	2	OA	1340000	140000	9.571	284	284
per251	4	e05	MT	3	AO	1345000	135000	9.963	284	284
per251	4	e05	MT	4	OA	1342000	137000	9.796	284	284
per251	16	e05	MT	0	OA	6594000	523000	12.608	284	284
per251	16	e05	MT	1	AO	6757000	522000	12.944	284	284
per251	16	e05	MT	2	OA	7146000	524000	13.637	284	284
per251	16	e05	MT	3	AO	6513000	568000	11.467	284	284
per251	16	e05	MT	4	OA	6958000	731000	9.518	284	284
per251	64	e05	MT	0	OA	21434000	2078000	10.315	284	284
per251	64	e05	MT	1	AO	22845000	2428000	9.409	284	284
per251	64	e05	MT	2	OA	22156000	2345000	9.448	284	284
per251	64	e05	MT	3	AO	21274000	2314000	9.194	284	284
per251	64	e05	MT	4	OA	22702000	2308000	9.836	284	284
per251	4	e05	ST	0	OA	1405000	141000	9.965	284	284
per251	4	e05	ST	1	AO	1358000	142000	9.563	284	284
per251	4	e05	ST	2	OA	1360000	140000	9.714	284	284
per251	4	e05	ST	3	AO	1353000	147000	9.204	284	284
per251	4	e05	ST	4	OA	1348000	141000	9.560	284	284
per251	16	e05	ST	0	OA	6113000	682000	8.963	284	284
per251	16	e05	ST	1	AO	6082000	589000	10.326	284	284
per251	16	e05	ST	2	OA	6052000	526000	11.506	284	284
per251	16	e05	ST	3	AO	5124000	543000	9.436	284	284
per251	16	e05	ST	4	OA	6093000	584000	10.433	284	284
per251	64	e05	ST	0	OA	23062000	2097000	10.998	284	284
per251	64	e05	ST	1	AO	20367000	2173000	9.373	284	284
per251	64	e05	ST	2	OA	20035000	2113000	9.482	284	284
per251	64	e05	ST	3	AO	20733000	2075000	9.992	284	284
per251	64	e05	ST	4	OA	23815000	2749000	8.663	284	284
per251	4	e09	MT	0	OA	10373000	171000	60.661	284	284
per251	4	e09	MT	1	AO	12172000	165000	73.770	284	284
per251	4	e09	MT	2	OA	16463000	420000	39.198	284	284
per251	4	e09	MT	3	AO	18337000	190000	96.511	284	284
per251	4	e09	MT	4	OA	16195000	180000	89.972	284	284
per251	16	e09	MT	0	OA	5382000	553000	9.732	284	284
per251	16	e09	MT	1	AO	5322000	548000	9.712	284	284
per251	16	e09	MT	2	OA	5498000	550000	9.996	284	284
per251	16	e09	MT	3	AO	4376000	549000	7.971	284	284
per251	16	e09	MT	4	OA	4572000	563000	8.121	284	284
per251	64	e09	MT	0	OA	17015000	2335000	7.287	284	284
per251	64	e09	MT	1	AO	14439000	2334000	6.186	284	284
per251	64	e09	MT	2	OA	14511000	2092000	6.936	284	284
per251	64	e09	MT	3	AO	15440000	2195000	7.034	284	284
per251	64	e09	MT	4	OA	14509000	2115000	6.860	284	284
per251	4	e09	ST	0	OA	1033000	170000	6.076	284	284
per251	4	e09	ST	1	AO	1029000	169000	6.089	284	284
per251	4	e09	ST	2	OA	1003000	168000	5.970	284	284
per251	4	e09	ST	3	AO	1020000	165000	6.182	284	284
per251	4	e09	ST	4	OA	1037000	172000	6.029	284	284
per251	16	e09	ST	0	OA	3550000	562000	6.317	284	284
per251	16	e09	ST	1	AO	3446000	593000	5.811	284	284
per251	16	e09	ST	2	OA	3396000	552000	6.152	284	284
per251	16	e09	ST	3	AO	3420000	547000	6.252	284	284
per251	16	e09	ST	4	OA	3449000	557000	6.192	284	284
per251	64	e09	ST	0	OA	15671000	2149000	7.292	284	284
per251	64	e09	ST	1	AO	13483000	2147000	6.280	284	284
per251	64	e09	ST	2	OA	13631000	2118000	6.436	284	284
per251	64	e09	ST	3	AO	14457000	2155000	6.709	284	284
per251	64	e09	ST	4	OA	17034000	2886000	5.902	284	284
per3	4	e05	MT	0	OA	197000	141000	1.397	30	30
per3	4	e05	MT	1	AO	191000	133000	1.436	30	30
per3	4	e05	MT	2	OA	188000	134000	1.403	30	30
per3	4	e05	MT	3	AO	187000	133000	1.406	30	30
per3	4	e05	MT	4	OA	188000	133000	1.414	30	30
per3	16	e05	MT	0	OA	6141000	573000	10.717	30	30
per3	16	e05	MT	1	AO	6720000	519000	12.948	30	30
per3	16	e05	MT	2	OA	6272000	534000	11.745	30	30
per3	16	e05	MT	3	AO	6759000	531000	12.729	30	30
per3	16	e05	MT	4	OA	6153000	581000	10.590	30	30
per3	64	e05	MT	0	OA	19686000	2291000	8.593	30	30
per3	64	e05	MT	1	AO	19863000	2084000	9.531	30	30
per3	64	e05	MT	2	OA	19861000	2096000	9.476	30	30
per3	64	e05	MT	3	AO	20017000	2085000	9.600	30	30
per3	64	e05	MT	4	OA	20075000	2073000	9.684	30	30
per3	4	e05	ST	0	OA	193000	156000	1.237	30	30
per3	4	e05	ST	1	AO	188000	132000	1.424	30	30
per3	4	e05	ST	2	OA	190000	132000	1.439	30	30
per3	4	e05	ST	3	AO	188000	132000	1.424	30	30
per3	4	e05	ST	4	OA	187000	131000	1.427	30	30
per3	16	e05	ST	0	OA	702000	581000	1.208	30	30
per3	16	e05	ST	1	AO	665000	717000	0.927	30	30
per3	16	e05	ST	2	OA	671000	580000	1.157	30	30
per3	16	e05	ST	3	AO	670000	576000	1.163	30	30
per3	16	e05	ST	4	OA	648000	702000	0.923	30	30
per3	64	e05	ST	0	OA	2180000	2811000	0.776	30	30
per3	64	e05	ST	1	AO	2155000	2866000	0.752	30	30
per3	64	e05	ST	2	OA	2892000	2863000	1.010	30	30
per3	64	e05	ST	3	AO	2160000	2293000	0.942	30	30
per3	64	e05	ST	4	OA	2864000	2721000	1.053	30	30
per3	4	e09	MT	0	OA	204000	181000	1.127	30	30
per3	4	e09	MT	1	AO	204000	163000	1.252	30	30
per3	4	e09	MT	2	OA	197000	164000	1.201	30	30
per3	4	e09	MT	3	AO	204000	165000	1.236	30	30
per3	4	e09	MT	4	OA	200000	180000	1.111	30	30
per3	16	e09	MT	0	OA	3879000	571000	6.793	30	30
per3	16	e09	MT	1	AO	3697000	542000	6.821	30	30
per3	16	e09	MT	2	OA	4891000	612000	7.992	30	30
per3	16	e09	MT	3	AO	3741000	620000	6.034	30	30
per3	16	e09	MT	4	OA	3517000	609000	5.775	30	30
per3	64	e09	MT	0	OA	14385000	2592000	5.550	30	30
per3	64	e09	MT	1	AO	14604000	2124000	6.876	30	30
per3	64	e09	MT	2	OA	12452000	2227000	5.591	30	30
per3	64	e09	MT	3	AO	12611000	2379000	5.301	30	30
per3	64	e09	MT	4	OA	12997000	2306000	5.636	30	30
per3	4	e09	ST	0	OA	182000	181000	1.006	30	30
per3	4	e09	ST	1	AO	186000	160000	1.163	30	30
per3	4	e09	ST	2	OA	180000	159000	1.132	30	30
per3	4	e09	ST	3	AO	180000	160000	1.125	30	30
per3	4	e09	ST	4	OA	180000	165000	1.091	30	30
per3	16	e09	ST	0	OA	500000	550000	0.909	30	30
per3	16	e09	ST	1	AO	494000	541000	0.913	30	30
per3	16	e09	ST	2	OA	496000	542000	0.915	30	30
per3	16	e09	ST	3	AO	508000	552000	0.920	30	30
per3	16	e09	ST	4	OA	516000	553000	0.933	30	30
per3	64	e09	ST	0	OA	1767000	2135000	0.828	30	30
per3	64	e09	ST	1	AO	1988000	2084000	0.954	30	30
per3	64	e09	ST	2	OA	2735000	2916000	0.938	30	30
per3	64	e09	ST	3	AO	2126000	2357000	0.902	30	30
per3	64	e09	ST	4	OA	2784000	2434000	1.144	30	30
per4099	4	e05	MT	0	OA	1274000	151000	8.437	4139	4139
per4099	4	e05	MT	1	AO	1252000	142000	8.817	4139	4139
per4099	4	e05	MT	2	OA	1244000	145000	8.579	4139	4139
per4099	4	e05	MT	3	AO	1250000	143000	8.741	4139	4139
per4099	4	e05	MT	4	OA	1239000	142000	8.725	4139	4139
per4099	16	e05	MT	0	OA	7594000	531000	14.301	4139	4139
per4099	16	e05	MT	1	AO	6973000	528000	13.206	4139	4139
per4099	16	e05	MT	2	OA	7250000	532000	13.628	4139	4139
per4099	16	e05	MT	3	AO	7671000	544000	14.101	4139	4139
per4099	16	e05	MT	4	OA	8111000	532000	15.246	4139	4139
per4099	64	e05	MT	0	OA	26179000	2312000	11.323	4139	4139
per4099	64	e05	MT	1	AO	26478000	2363000	11.205	4139	4139
per4099	64	e05	MT	2	OA	24244000	2122000	11.425	4139	4139
per4099	64	e05	MT	3	AO	25271000	2085000	12.120	4139	4139
per4099	64	e05	MT	4	OA	25231000	2687000	9.390	4139	4139
per4099	4	e05	ST	0	OA	1614000	170000	9.494	4139	4139
per4099	4	e05	ST	1	AO	1578000	164000	9.622	4139	4139
per4099	4	e05	ST	2	OA	1584000	166000	9.542	4139	4139
per4099	4	e05	ST	3	AO	1604000	165000	9.721	4139	4139
per4099	4	e05	ST	4	OA	1553000	173000	8.977	4139	4139
per4099	16	e05	ST	0	OA	4740000	553000	8.571	4139	4139
per4099	16	e05	ST	1	AO	4633000	529000	8.758	4139	4139
per4099	16	e05	ST	2	OA	4699000	559000	8.406	4139	4139
per4099	16	e05	ST	3	AO	5402000	519000	10.408	4139	4139
per4099	16	e05	ST	4	OA	5804000	527000	11.013	4139	4139
per4099	64	e05	ST	0	OA	17680000	2148000	8.231	4139	4139
per4099	64	e05	ST	1	AO	19349000	2114000	9.153	4139	4139
per4099	64	e05	ST	2	OA	18027000	2851000	6.323	4139	4139
per4099	64	e05	ST	3	AO	20867000	2384000	8.753	4139	4139
per4099	64	e05	ST	4	OA	18610000	3939000	4.725	4139	4139
per4099	4	e09	MT	0	OA	1393000	204000	6.828	4139	4139
per4099	4	e09	MT	1	AO	1402000	197000	7.117	4139	4139
per4099	4	e09	MT	2	OA	1368000	199000	6.874	4139	4139
per4099	4	e09	MT	3	AO	1393000	191000	7.293	4139	4139
per4099	4	e09	MT	4	OA	1372000	205000	6.693	4139	4139
per4099	16	e09	MT	0	OA	6190000	645000	9.597	4139	4139
per4099	16	e09	MT	1	AO	5318000	582000	9.137	4139	4139
per4099	16	e09	MT	2	OA	5567000	564000	9.871	4139	4139
per4099	16	e09	MT	3	AO	5762000	553000	10.420	4139	4139
per4099	16	e09	MT	4	OA	5649000	567000	9.963	4139	4139
per4099	64	e09	MT	0	OA	20433000	2389000	8.553	4139	4139
per4099	64	e09	MT	1	AO	21571000	2350000	9.179	4139	4139
per4099	64	e09	MT	2	OA	19154000	2167000	8.839	4139	4139
per4099	64	e09	MT	3	AO	20339000	2135000	9.526	4139	4139
per4099	64	e09	MT	4	OA	21162000	2493000	8.489	4139	4139
per4099	4	e09	ST	0	OA	1048000	185000	5.665	4139	4139
per4099	4	e09	ST	1	AO	1034000	171000	6.047	4139	4139
per4099	4	e09	ST	2	OA	1130000	186000	6.075	4139	4139
per4099	4	e09	ST	3	AO	1043000	171000	6.099	4139	4139
per4099	4	e09	ST	4	OA	1018000	237000	4.295	4139	4139
per4099	16	e09	ST	0	OA	4738000	1282000	3.696	4139	4139
per4099	16	e09	ST	1	AO	4659000	633000	7.360	4139	4139
per4099	16	e09	ST	2	OA	4739000	1249000	3.794	4139	4139
per4099	16	e09	ST	3	AO	4625000	640000	7.227	4139	4139
per4099	16	e09	ST	4	OA	3676000	565000	6.506	4139	4139
per4099	64	e09	ST	0	OA	17568000	2183000	8.048	4139	4139
per4099	64	e09	ST	1	AO	17297000	2533000	6.829	4139	4139
per4099	64	e09	ST	2	OA	16084000	2507000	6.416	4139	4139
per4099	64	e09	ST	3	AO	17915000	2330000	7.689	4139	4139
per4099	64	e09	ST	4	OA	17201000	3172000	5.423	4139	4139
per65521	4	e05	MT	0	OA	3449000	232000	14.866	65587	65587
per65521	4	e05	MT	1	AO	3340000	200000	16.700	65587	65587
per65521	4	e05	MT	2	OA	3318000	210000	15.800	65587	65587
per65521	4	e05	MT	3	AO	3382000	196000	17.255	65587	65587
per65521	4	e05	MT	4	OA	3429000	214000	16.023	65587	65587
per65521	16	e05	MT	0	OA	16024000	917000	17.474	65587	65587
per65521	16	e05	MT	1	AO	16019000	689000	23.250	65587	65587
per65521	16	e05	MT	2	OA	16839000	943000	17.857	65587	65587
per65521	16	e05	MT	3	AO	17118000	728000	23.514	65587	65587
per65521	16	e05	MT	4	OA	17521000	675000	25.957	65587	65587
per65521	64	e05	MT	0	OA	58832000	2595000	22.671	65587	65587
per65521	64	e05	MT	1	AO	63278000	2483000	25.484	65587	65587
per65521	64	e05	MT	2	OA	57829000	2682000	21.562	65587	65587
per65521	64	e05	MT	3	AO	65261000	2710000	24.082	65587	65587
per65521	64	e05	MT	4	OA	62018000	2554000	24.283	65587	65587
per65521	4	e05	ST	0	OA	3493000	222000	15.734	65587	65587
per65521	4	e05	ST	1	AO	3456000	208000	16.615	65587	65587
per65521	4	e05	ST	2	OA	3909000	399000	9.797	65587	65587
per65521	4	e05	ST	3	AO	4406000	272000	16.199	65587	65587
per65521	4	e05	ST	4	OA	3798000	218000	17.422	65587	65587
per65521	16	e05	ST	0	OA	16815000	745000	22.570	65587	65587
per65521	16	e05	ST	1	AO	13573000	678000	20.019	65587	65587
per65521	16	e05	ST	2	OA	16207000	863000	18.780	65587	65587
per65521	16	e05	ST	3	AO	16128000	792000	20.364	65587	65587
per65521	16	e05	ST	4	OA	16158000	867000	18.637	65587	65587
per65521	64	e05	ST	0	OA	62482000	2755000	22.679	65587	65587
per65521	64	e05	ST	1	AO	66866000	2665000	25.090	65587	65587
per65521	64	e05	ST	2	OA	68145000	3305000	20.619	65587	65587
per65521	64	e05	ST	3	AO	70312000	5179000	13.576	65587	65587
per65521	64	e05	ST	4	OA	66133000	2602000	25.416	65587	65587
per65521	4	e09	MT	0	OA	1289000	398000	3.239	65587	65587
per65521	4	e09	MT	1	AO	1297000	475000	2.731	65587	65587
per65521	4	e09	MT	2	OA	1507000	330000	4.567	65587	65587
per65521	4	e09	MT	3	AO	1487000	293000	5.075	65587	65587
per65521	4	e09	MT	4	OA	1461000	336000	4.348	65587	65587
per65521	16	e09	MT	0	OA	5173000	944000	5.480	65587	65587
per65521	16	e09	MT	1	AO	4619000	765000	6.038	65587	65587
per65521	16	e09	MT	2	OA	4420000	898000	4.922	65587	65587
per65521	16	e09	MT	3	AO	4666000	732000	6.374	65587	65587
per65521	16	e09	MT	4	OA	3892000	674000	5.774	65587	65587
per65521	64	e09	MT	0	OA	16192000	3079000	5.259	65587	65587
per65521	64	e09	MT	1	AO	15156000	3135000	4.834	65587	65587
per65521	64	e09	MT	2	OA	15816000	2769000	5.712	65587	65587
per65521	64	e09	MT	3	AO	14863000	2628000	5.656	65587	65587
per65521	64	e09	MT	4	OA	14266000	2764000	5.161	65587	65587
per65521	4	e09	ST	0	OA	1472000	313000	4.703	65587	65587
per65521	4	e09	ST	1	AO	1504000	319000	4.715	65587	65587
per65521	4	e09	ST	2	OA	1503000	468000	3.212	65587	65587
per65521	4	e09	ST	3	AO	1234000	250000	4.936	65587	65587
per65521	4	e09	ST	4	OA	1442000	264000	5.462	65587	65587
per65521	16	e09	ST	0	OA	4591000	1366000	3.361	65587	65587
per65521	16	e09	ST	1	AO	3395000	707000	4.802	65587	65587
per65521	16	e09	ST	2	OA	3707000	700000	5.296	65587	65587
per65521	16	e09	ST	3	AO	4376000	789000	5.546	65587	65587
per65521	16	e09	ST	4	OA	4235000	693000	6.111	65587	65587
per65521	64	e09	ST	0	OA	14254000	2643000	5.393	65587	65587
per65521	64	e09	ST	1	AO	15233000	2755000	5.529	65587	65587
per65521	64	e09	ST	2	OA	15397000	3275000	4.701	65587	65587
per65521	64	e09	ST	3	AO	14080000	3120000	4.513	65587	65587
per65521	64	e09	ST	4	OA	15649000	2887000	5.421	65587	65587
poolper	4	e05	MT	0	OA	5807000	1826000	3.180	1397	1420
poolper	4	e05	MT	1	AO	5898000	1820000	3.241	1397	1420
poolper	4	e05	MT	2	OA	6542000	2565000	2.550	1397	1420
poolper	4	e05	MT	3	AO	6402000	2514000	2.547	1397	1420
poolper	4	e05	MT	4	OA	5801000	1829000	3.172	1397	1420
poolper	16	e05	MT	0	OA	23263000	7783000	2.989	2677	2908
poolper	16	e05	MT	1	AO	22973000	7501000	3.063	2677	2908
poolper	16	e05	MT	2	OA	23018000	7389000	3.115	2677	2908
poolper	16	e05	MT	3	AO	23211000	7412000	3.132	2677	2908
poolper	16	e05	MT	4	OA	26858000	9417000	2.852	2677	2908
poolper	64	e05	MT	0	OA	77071000	29777000	2.588	4254	5972
poolper	64	e05	MT	1	AO	75805000	29735000	2.549	4254	5972
poolper	64	e05	MT	2	OA	76443000	29690000	2.575	4254	5972
poolper	64	e05	MT	3	AO	76487000	33660000	2.272	4254	5972
poolper	64	e05	MT	4	OA	74604000	29610000	2.520	4254	5972
poolper	4	e05	ST	0	OA	5750000	1883000	3.054	1397	1420
poolper	4	e05	ST	1	AO	5879000	1827000	3.218	1397	1420
poolper	4	e05	ST	2	OA	5774000	1854000	3.114	1397	1420
poolper	4	e05	ST	3	AO	5789000	2339000	2.475	1397	1420
poolper	4	e05	ST	4	OA	5776000	1821000	3.172	1397	1420
poolper	16	e05	ST	0	OA	22560000	7419000	3.041	2677	2908
poolper	16	e05	ST	1	AO	22981000	7407000	3.103	2677	2908
poolper	16	e05	ST	2	OA	23484000	7430000	3.161	2677	2908
poolper	16	e05	ST	3	AO	23049000	7469000	3.086	2677	2908
poolper	16	e05	ST	4	OA	23243000	7431000	3.128	2677	2908
poolper	64	e05	ST	0	OA	80110000	32109000	2.495	4254	5972
poolper	64	e05	ST	1	AO	84266000	33404000	2.523	4254	5972
poolper	64	e05	ST	2	OA	83313000	36903000	2.258	4254	5972
poolper	64	e05	ST	3	AO	80970000	36016000	2.248	4254	5972
poolper	64	e05	ST	4	OA	77522000	30310000	2.558	4254	5972
poolper	4	e09	MT	0	OA	13849000	1950000	7.102	1418	1420
poolper	4	e09	MT	1	AO	13700000	1936000	7.076	1418	1420
poolper	4	e09	MT	2	OA	13749000	1951000	7.047	1418	1420
poolper	4	e09	MT	3	AO	13720000	1936000	7.087	1418	1420
poolper	4	e09	MT	4	OA	13696000	1951000	7.020	1418	1420
poolper	16	e09	MT	0	OA	52664000	7857000	6.703	2892	2908
poolper	16	e09	MT	1	AO	53504000	7816000	6.845	2892	2908
poolper	16	e09	MT	2	OA	52449000	7865000	6.669	2892	2908
poolper	16	e09	MT	3	AO	50322000	7840000	6.419	2892	2908
poolper	16	e09	MT	4	OA	51477000	7870000	6.541	2892	2908
poolper	64	e09	MT	0	OA	200562000	31876000	6.292	5949	5972
poolper	64	e09	MT	1	AO	202853000	31745000	6.390	5949	5972
poolper	64	e09	MT	2	OA	214600000	32132000	6.679	5949	5972
poolper	64	e09	MT	3	AO	222118000	31799000	6.985	5949	5972
poolper	64	e09	MT	4	OA	225675000	33995000	6.638	5949	5972
poolper	4	e09	ST	0	OA	5919000	1950000	3.035	1397	1420
poolper	4	e09	ST	1	AO	5859000	1942000	3.017	1397	1420
poolper	4	e09	ST	2	OA	5964000	1952000	3.055	1397	1420
poolper	4	e09	ST	3	AO	5835000	1944000	3.002	1397	1420
poolper	4	e09	ST	4	OA	5858000	1954000	2.998	1397	1420
poolper	16	e09	ST	0	OA	25122000	8288000	3.031	2677	2908
poolper	16	e09	ST	1	AO	26490000	9569000	2.768	2677	2908
poolper	16	e09	ST	2	OA	30390000	10223000	2.973	2677	2908
poolper	16	e09	ST	3	AO	27159000	10495000	2.588	2677	2908
poolper	16	e09	ST	4	OA	25302000	7947000	3.184	2677	2908
poolper	64	e09	ST	0	OA	74667000	31534000	2.368	4254	5972
poolper	64	e09	ST	1	AO	74529000	31411000	2.373	4254	5972
poolper	64	e09	ST	2	OA	75898000	31469000	2.412	4254	5972
poolper	64	e09	ST	3	AO	74997000	31515000	2.380	4254	5972
poolper	64	e09	ST	4	OA	74865000	31434000	2.382	4254	5972
tm	4	e05	MT	0	OA	30368000	3026000	10.036	177137	177137
tm	4	e05	MT	1	AO	28404000	3057000	9.291	177137	177137
tm	4	e05	MT	2	OA	30118000	2668000	11.289	177137	177137
tm	4	e05	MT	3	AO	30377000	2690000	11.293	177137	177137
tm	4	e05	MT	4	OA	29460000	2759000	10.678	177137	177137
tm	16	e05	MT	0	OA	24111000	11997000	2.010	668115	706257
tm	16	e05	MT	1	AO	24483000	12044000	2.033	668115	706257
tm	16	e05	MT	2	OA	25663000	10724000	2.393	668115	706257
tm	16	e05	MT	3	AO	23918000	12040000	1.987	668115	706257
tm	16	e05	MT	4	OA	24461000	11699000	2.091	668115	706257
tm	64	e05	MT	0	OA	80417000	43870000	1.833	2596875	2822737
tm	64	e05	MT	1	AO	81525000	45651000	1.786	2596875	2822737
tm	64	e05	MT	2	OA	80130000	44125000	1.816	2596875	2822737
tm	64	e05	MT	3	AO	81280000	46010000	1.767	2596875	2822737
tm	64	e05	MT	4	OA	78853000	44979000	1.753	2596875	2822737
tm	4	e05	ST	0	OA	26883000	2801000	9.598	177137	177137
tm	4	e05	ST	1	AO	30316000	2695000	11.249	177137	177137
tm	4	e05	ST	2	OA	28712000	3004000	9.558	177137	177137
tm	4	e05	ST	3	AO	26609000	3000000	8.870	177137	177137
tm	4	e05	ST	4	OA	25112000	2683000	9.360	177137	177137
tm	16	e05	ST	0	OA	116141000	10756000	10.798	706257	706257
tm	16	e05	ST	1	AO	112999000	11672000	9.681	706257	706257
tm	16	e05	ST	2	OA	115335000	11931000	9.667	706257	706257
tm	16	e05	ST	3	AO	125979000	12072000	10.436	706257	706257
tm	16	e05	ST	4	OA	115200000	10857000	10.611	706257	706257
tm	64	e05	ST	0	OA	446570000	45564000	9.801	2822737	2822737
tm	64	e05	ST	1	AO	439911000	44685000	9.845	2822737	2822737
tm	64	e05	ST	2	OA	442024000	44282000	9.982	2822737	2822737
tm	64	e05	ST	3	AO	462548000	45589000	10.146	2822737	2822737
tm	64	e05	ST	4	OA	439995000	52151000	8.437	2822737	2822737
tm	4	e09	MT	0	OA	32030000	3103000	10.322	177137	177137
tm	4	e09	MT	1	AO	37193000	3062000	12.147	177137	177137
tm	4	e09	MT	2	OA	36160000	2735000	13.221	177137	177137
tm	4	e09	MT	3	AO	33547000	2787000	12.037	177137	177137
tm	4	e09	MT	4	OA	32286000	2748000	11.749	177137	177137
tm	16	e09	MT	0	OA	33009000	10698000	3.086	709727	706257
tm	16	e09	MT	1	AO	31200000	12103000	2.578	709727	706257
tm	16	e09	MT	2	OA	32213000	11194000	2.878	709727	706257
tm	16	e09	MT	3	AO	34910000	12137000	2.876	709727	706257
tm	16	e09	MT	4	OA	34033000	11956000	2.847	709727	706257
tm	64	e09	MT	0	OA	120011000	43626000	2.751	2838111	2822737
tm	64	e09	MT	1	AO	121613000	45471000	2.675	2838111	2822737
tm	64	e09	MT	2	OA	114707000	41872000	2.739	2838111	2822737
tm	64	e09	MT	3	AO	115470000	44393000	2.601	2838111	2822737
tm	64	e09	MT	4	OA	122091000	50950000	2.396	2838111	2822737
tm	4	e09	ST	0	OA	31680000	3078000	10.292	177137	177137
tm	4	e09	ST	1	AO	33733000	3067000	10.999	177137	177137
tm	4	e09	ST	2	OA	33418000	3054000	10.942	177137	177137
tm	4	e09	ST	3	AO	32323000	3052000	10.591	177137	177137
tm	4	e09	ST	4	OA	35786000	3072000	11.649	177137	177137
tm	16	e09	ST	0	OA	142074000	11996000	11.843	706257	706257
tm	16	e09	ST	1	AO	134550000	11272000	11.937	706257	706257
tm	16	e09	ST	2	OA	128294000	11249000	11.405	706257	706257
tm	16	e09	ST	3	AO	129397000	11243000	11.509	706257	706257
tm	16	e09	ST	4	OA	130870000	11028000	11.867	706257	706257
tm	64	e09	ST	0	OA	482357000	43020000	11.212	2822737	2822737
tm	64	e09	ST	1	AO	484886000	44999000	10.775	2822737	2822737
tm	64	e09	ST	2	OA	491616000	48165000	10.207	2822737	2822737
tm	64	e09	ST	3	AO	504455000	45355000	11.122	2822737	2822737
tm	64	e09	ST	4	OA	504938000	46502000	10.858	2822737	2822737
zero	4	e05	MT	0	OA	177000	205000	0.863	27	27
zero	4	e05	MT	1	AO	228000	295000	0.773	27	27
zero	4	e05	MT	2	OA	224000	149000	1.503	27	27
zero	4	e05	MT	3	AO	222000	150000	1.480	27	27
zero	4	e05	MT	4	OA	241000	169000	1.426	27	27
zero	16	e05	MT	0	OA	6674000	581000	11.487	27	27
zero	16	e05	MT	1	AO	7502000	689000	10.888	27	27
zero	16	e05	MT	2	OA	6532000	520000	12.562	27	27
zero	16	e05	MT	3	AO	6409000	512000	12.518	27	27
zero	16	e05	MT	4	OA	6812000	581000	11.725	27	27
zero	64	e05	MT	0	OA	21266000	2302000	9.238	27	27
zero	64	e05	MT	1	AO	18977000	2302000	8.244	27	27
zero	64	e05	MT	2	OA	20212000	2058000	9.821	27	27
zero	64	e05	MT	3	AO	20468000	2080000	9.840	27	27
zero	64	e05	MT	4	OA	18773000	2075000	9.047	27	27
zero	4	e05	ST	0	OA	191000	141000	1.355	27	27
zero	4	e05	ST	1	AO	185000	133000	1.391	27	27
zero	4	e05	ST	2	OA	188000	133000	1.414	27	27
zero	4	e05	ST	3	AO	183000	137000	1.336	27	27
zero	4	e05	ST	4	OA	185000	140000	1.321	27	27
zero	16	e05	ST	0	OA	481000	544000	0.884	27	27
zero	16	e05	ST	1	AO	520000	553000	0.940	27	27
zero	16	e05	ST	2	OA	519000	526000	0.987	27	27
zero	16	e05	ST	3	AO	467000	526000	0.888	27	27
zero	16	e05	ST	4	OA	471000	520000	0.906	27	27
zero	64	e05	ST	0	OA	1791000	2048000	0.875	27	27
zero	64	e05	ST	1	AO	1724000	2035000	0.847	27	27
zero	64	e05	ST	2	OA	1696000	2061000	0.823	27	27
zero	64	e05	ST	3	AO	1695000	2056000	0.824	27	27
zero	64	e05	ST	4	OA	1660000	2421000	0.686	27	27
zero	4	e09	MT	0	OA	287000	294000	0.976	27	27
zero	4	e09	MT	1	AO	243000	189000	1.286	27	27
zero	4	e09	MT	2	OA	244000	186000	1.312	27	27
zero	4	e09	MT	3	AO	263000	184000	1.429	27	27
zero	4	e09	MT	4	OA	243000	187000	1.299	27	27
zero	16	e09	MT	0	OA	13313000	785000	16.959	27	27
zero	16	e09	MT	1	AO	4305000	615000	7.000	27	27
zero	16	e09	MT	2	OA	7206000	613000	11.755	27	27
zero	16	e09	MT	3	AO	11403000	610000	18.693	27	27
zero	16	e09	MT	4	OA	11637000	564000	20.633	27	27
zero	64	e09	MT	0	OA	12706000	2084000	6.097	27	27
zero	64	e09	MT	1	AO	12478000	2102000	5.936	27	27
zero	64	e09	MT	2	OA	13285000	2465000	5.389	27	27
zero	64	e09	MT	3	AO	13833000	2094000	6.606	27	27
zero	64	e09	MT	4	OA	12664000	2081000	6.086	27	27
zero	4	e09	ST	0	OA	224000	283000	0.792	27	27
zero	4	e09	ST	1	AO	221000	182000	1.214	27	27
zero	4	e09	ST	2	OA	219000	179000	1.223	27	27
zero	4	e09	ST	3	AO	220000	180000	1.222	27	27
zero	4	e09	ST	4	OA	219000	178000	1.230	27	27
zero	16	e09	ST	0	OA	448000	635000	0.706	27	27
zero	16	e09	ST	1	AO	506000	541000	0.935	27	27
zero	16	e09	ST	2	OA	445000	542000	0.821	27	27
zero	16	e09	ST	3	AO	452000	550000	0.822	27	27
zero	16	e09	ST	4	OA	489000	546000	0.896	27	27
zero	64	e09	ST	0	OA	2337000	2933000	0.797	27	27
zero	64	e09	ST	1	AO	2408000	2330000	1.033	27	27
zero	64	e09	ST	2	OA	2832000	2967000	0.954	27	27
zero	64	e09	ST	3	AO	2062000	2336000	0.883	27	27
zero	64	e09	ST	4	OA	1576000	2114000	0.746	27	27
```


## Appendix B — Item 2 raw rounds (th dec ABBA on Apple streams)

```
fam	mib	level	round	order	ours_decode_ns	apple_decode_ns	ratio
debruijn	4	e05	0	OA	2333000	1561000	1.495
debruijn	4	e05	1	AO	2449000	1448000	1.691
debruijn	4	e05	2	OA	2330000	1543000	1.510
debruijn	4	e05	3	AO	2649000	1486000	1.783
debruijn	4	e05	4	OA	2366000	1409000	1.679
debruijn	16	e05	0	OA	12084000	8501000	1.421
debruijn	16	e05	1	AO	12073000	8526000	1.416
debruijn	16	e05	2	OA	11907000	8510000	1.399
debruijn	16	e05	3	AO	11523000	8405000	1.371
debruijn	16	e05	4	OA	11414000	8228000	1.387
debruijn	64	e05	0	OA	36037000	23506000	1.533
debruijn	64	e05	1	AO	38169000	23261000	1.641
debruijn	64	e05	2	OA	47148000	25166000	1.873
debruijn	64	e05	3	AO	37247000	23193000	1.606
debruijn	64	e05	4	OA	35450000	22392000	1.583
debruijn	4	e09	0	OA	2328000	1448000	1.608
debruijn	4	e09	1	AO	2354000	1439000	1.636
debruijn	4	e09	2	OA	2281000	1457000	1.566
debruijn	4	e09	3	AO	2347000	1442000	1.628
debruijn	4	e09	4	OA	2300000	1441000	1.596
debruijn	16	e09	0	OA	9467000	5779000	1.638
debruijn	16	e09	1	AO	9335000	5999000	1.556
debruijn	16	e09	2	OA	9082000	5842000	1.555
debruijn	16	e09	3	AO	9302000	5780000	1.609
debruijn	16	e09	4	OA	9303000	5964000	1.560
debruijn	64	e09	0	OA	37265000	23148000	1.610
debruijn	64	e09	1	AO	37584000	23494000	1.600
debruijn	64	e09	2	OA	38665000	23360000	1.655
debruijn	64	e09	3	AO	37183000	23207000	1.602
debruijn	64	e09	4	OA	36746000	23045000	1.595
fib	4	e05	0	OA	443000	238000	1.861
fib	4	e05	1	AO	465000	223000	2.085
fib	4	e05	2	OA	448000	221000	2.027
fib	4	e05	3	AO	469000	220000	2.132
fib	4	e05	4	OA	467000	231000	2.022
fib	16	e05	0	OA	1898000	882000	2.152
fib	16	e05	1	AO	1871000	943000	1.984
fib	16	e05	2	OA	1857000	881000	2.108
fib	16	e05	3	AO	1769000	875000	2.022
fib	16	e05	4	OA	1762000	876000	2.011
fib	64	e05	0	OA	7318000	3601000	2.032
fib	64	e05	1	AO	7501000	3555000	2.110
fib	64	e05	2	OA	7601000	3540000	2.147
fib	64	e05	3	AO	7352000	3535000	2.080
fib	64	e05	4	OA	7349000	3537000	2.078
fib	4	e09	0	OA	474000	224000	2.116
fib	4	e09	1	AO	463000	229000	2.022
fib	4	e09	2	OA	434000	222000	1.955
fib	4	e09	3	AO	467000	226000	2.066
fib	4	e09	4	OA	467000	224000	2.085
fib	16	e09	0	OA	1923000	884000	2.175
fib	16	e09	1	AO	1850000	886000	2.088
fib	16	e09	2	OA	1916000	886000	2.163
fib	16	e09	3	AO	1817000	883000	2.058
fib	16	e09	4	OA	2138000	901000	2.373
fib	64	e09	0	OA	7416000	3635000	2.040
fib	64	e09	1	AO	7478000	3599000	2.078
fib	64	e09	2	OA	7411000	3616000	2.050
fib	64	e09	3	AO	7330000	3609000	2.031
fib	64	e09	4	OA	7467000	3595000	2.077
inc	4	e05	0	OA	65000	65000	1.000
inc	4	e05	1	AO	64000	60000	1.067
inc	4	e05	2	OA	60000	64000	0.938
inc	4	e05	3	AO	61000	61000	1.000
inc	4	e05	4	OA	61000	60000	1.017
inc	16	e05	0	OA	259000	257000	1.008
inc	16	e05	1	AO	252000	247000	1.020
inc	16	e05	2	OA	259000	255000	1.016
inc	16	e05	3	AO	250000	248000	1.008
inc	16	e05	4	OA	246000	253000	0.972
inc	64	e05	0	OA	1057000	1058000	0.999
inc	64	e05	1	AO	1141000	1037000	1.100
inc	64	e05	2	OA	1043000	1055000	0.989
inc	64	e05	3	AO	1045000	1042000	1.003
inc	64	e05	4	OA	1044000	1042000	1.002
inc	4	e09	0	OA	65000	62000	1.048
inc	4	e09	1	AO	62000	62000	1.000
inc	4	e09	2	OA	60000	62000	0.968
inc	4	e09	3	AO	60000	60000	1.000
inc	4	e09	4	OA	60000	62000	0.968
inc	16	e09	0	OA	253000	241000	1.050
inc	16	e09	1	AO	245000	248000	0.988
inc	16	e09	2	OA	243000	245000	0.992
inc	16	e09	3	AO	249000	245000	1.016
inc	16	e09	4	OA	243000	249000	0.976
inc	64	e09	0	OA	1057000	1055000	1.002
inc	64	e09	1	AO	1051000	1051000	1.000
inc	64	e09	2	OA	1050000	1028000	1.021
inc	64	e09	3	AO	1063000	1089000	0.976
inc	64	e09	4	OA	1084000	1046000	1.036
per17	4	e05	0	OA	620000	611000	1.015
per17	4	e05	1	AO	617000	692000	0.892
per17	4	e05	2	OA	622000	619000	1.005
per17	4	e05	3	AO	610000	759000	0.804
per17	4	e05	4	OA	603000	604000	0.998
per17	16	e05	0	OA	2463000	2451000	1.005
per17	16	e05	1	AO	2597000	2465000	1.054
per17	16	e05	2	OA	2506000	2455000	1.021
per17	16	e05	3	AO	2546000	2470000	1.031
per17	16	e05	4	OA	2486000	2567000	0.968
per17	64	e05	0	OA	10385000	10433000	0.995
per17	64	e05	1	AO	10882000	10704000	1.017
per17	64	e05	2	OA	10551000	10672000	0.989
per17	64	e05	3	AO	10728000	10467000	1.025
per17	64	e05	4	OA	10641000	10132000	1.050
per17	4	e09	0	OA	650000	751000	0.866
per17	4	e09	1	AO	752000	715000	1.052
per17	4	e09	2	OA	610000	610000	1.000
per17	4	e09	3	AO	619000	609000	1.016
per17	4	e09	4	OA	764000	604000	1.265
per17	16	e09	0	OA	2441000	2664000	0.916
per17	16	e09	1	AO	2485000	2883000	0.862
per17	16	e09	2	OA	2624000	2478000	1.059
per17	16	e09	3	AO	2570000	2416000	1.064
per17	16	e09	4	OA	2492000	2617000	0.952
per17	64	e09	0	OA	10924000	11055000	0.988
per17	64	e09	1	AO	10438000	10471000	0.997
per17	64	e09	2	OA	10640000	10710000	0.993
per17	64	e09	3	AO	10852000	10828000	1.002
per17	64	e09	4	OA	10695000	11380000	0.940
per2	4	e05	0	OA	52000	740000	0.070
per2	4	e05	1	AO	62000	608000	0.102
per2	4	e05	2	OA	53000	753000	0.070
per2	4	e05	3	AO	53000	765000	0.069
per2	4	e05	4	OA	52000	722000	0.072
per2	16	e05	0	OA	238000	2659000	0.090
per2	16	e05	1	AO	222000	2578000	0.086
per2	16	e05	2	OA	226000	2648000	0.085
per2	16	e05	3	AO	217000	2427000	0.089
per2	16	e05	4	OA	225000	2600000	0.087
per2	64	e05	0	OA	933000	10141000	0.092
per2	64	e05	1	AO	930000	9872000	0.094
per2	64	e05	2	OA	928000	10237000	0.091
per2	64	e05	3	AO	950000	11138000	0.085
per2	64	e05	4	OA	1043000	10832000	0.096
per2	4	e09	0	OA	58000	740000	0.078
per2	4	e09	1	AO	54000	606000	0.089
per2	4	e09	2	OA	52000	702000	0.074
per2	4	e09	3	AO	52000	613000	0.085
per2	4	e09	4	OA	54000	756000	0.071
per2	16	e09	0	OA	228000	2761000	0.083
per2	16	e09	1	AO	232000	2710000	0.086
per2	16	e09	2	OA	245000	2622000	0.093
per2	16	e09	3	AO	225000	2439000	0.092
per2	16	e09	4	OA	236000	2457000	0.096
per2	64	e09	0	OA	935000	10243000	0.091
per2	64	e09	1	AO	970000	10721000	0.090
per2	64	e09	2	OA	992000	10379000	0.096
per2	64	e09	3	AO	1019000	10819000	0.094
per2	64	e09	4	OA	978000	10957000	0.089
per251	4	e05	0	OA	94000	93000	1.011
per251	4	e05	1	AO	93000	94000	0.989
per251	4	e05	2	OA	93000	93000	1.000
per251	4	e05	3	AO	94000	115000	0.817
per251	4	e05	4	OA	93000	93000	1.000
per251	16	e05	0	OA	374000	380000	0.984
per251	16	e05	1	AO	375000	381000	0.984
per251	16	e05	2	OA	378000	373000	1.013
per251	16	e05	3	AO	373000	374000	0.997
per251	16	e05	4	OA	379000	374000	1.013
per251	64	e05	0	OA	1560000	1570000	0.994
per251	64	e05	1	AO	1549000	1561000	0.992
per251	64	e05	2	OA	1557000	1538000	1.012
per251	64	e05	3	AO	1548000	1547000	1.001
per251	64	e05	4	OA	1561000	1540000	1.014
per251	4	e09	0	OA	94000	93000	1.011
per251	4	e09	1	AO	93000	93000	1.000
per251	4	e09	2	OA	94000	95000	0.989
per251	4	e09	3	AO	94000	94000	1.000
per251	4	e09	4	OA	133000	133000	1.000
per251	16	e09	0	OA	381000	375000	1.016
per251	16	e09	1	AO	374000	379000	0.987
per251	16	e09	2	OA	379000	375000	1.011
per251	16	e09	3	AO	379000	374000	1.013
per251	16	e09	4	OA	375000	382000	0.982
per251	64	e09	0	OA	1557000	1546000	1.007
per251	64	e09	1	AO	1588000	1543000	1.029
per251	64	e09	2	OA	1558000	1562000	0.997
per251	64	e09	3	AO	1586000	1546000	1.026
per251	64	e09	4	OA	1552000	1524000	1.018
per3	4	e05	0	OA	57000	627000	0.091
per3	4	e05	1	AO	54000	623000	0.087
per3	4	e05	2	OA	60000	630000	0.095
per3	4	e05	3	AO	56000	630000	0.089
per3	4	e05	4	OA	58000	621000	0.093
per3	16	e05	0	OA	226000	2486000	0.091
per3	16	e05	1	AO	227000	2455000	0.092
per3	16	e05	2	OA	234000	4362000	0.054
per3	16	e05	3	AO	227000	2447000	0.093
per3	16	e05	4	OA	233000	2481000	0.094
per3	64	e05	0	OA	929000	9852000	0.094
per3	64	e05	1	AO	1000000	10517000	0.095
per3	64	e05	2	OA	1014000	9879000	0.103
per3	64	e05	3	AO	1100000	11725000	0.094
per3	64	e05	4	OA	1107000	9835000	0.113
per3	4	e09	0	OA	55000	631000	0.087
per3	4	e09	1	AO	55000	621000	0.089
per3	4	e09	2	OA	62000	626000	0.099
per3	4	e09	3	AO	54000	616000	0.088
per3	4	e09	4	OA	64000	618000	0.104
per3	16	e09	0	OA	224000	3441000	0.065
per3	16	e09	1	AO	222000	2460000	0.090
per3	16	e09	2	OA	223000	2492000	0.089
per3	16	e09	3	AO	222000	2447000	0.091
per3	16	e09	4	OA	237000	2475000	0.096
per3	64	e09	0	OA	1075000	9889000	0.109
per3	64	e09	1	AO	927000	9942000	0.093
per3	64	e09	2	OA	921000	9821000	0.094
per3	64	e09	3	AO	967000	9806000	0.099
per3	64	e09	4	OA	925000	10826000	0.085
per4099	4	e05	0	OA	75000	75000	1.000
per4099	4	e05	1	AO	73000	73000	1.000
per4099	4	e05	2	OA	75000	73000	1.027
per4099	4	e05	3	AO	75000	79000	0.949
per4099	4	e05	4	OA	75000	74000	1.014
per4099	16	e05	0	OA	297000	290000	1.024
per4099	16	e05	1	AO	296000	301000	0.983
per4099	16	e05	2	OA	295000	296000	0.997
per4099	16	e05	3	AO	293000	299000	0.980
per4099	16	e05	4	OA	299000	300000	0.997
per4099	64	e05	0	OA	1506000	1250000	1.205
per4099	64	e05	1	AO	1308000	1263000	1.036
per4099	64	e05	2	OA	1186000	1221000	0.971
per4099	64	e05	3	AO	1287000	1276000	1.009
per4099	64	e05	4	OA	1288000	1262000	1.021
per4099	4	e09	0	OA	74000	75000	0.987
per4099	4	e09	1	AO	73000	72000	1.014
per4099	4	e09	2	OA	75000	74000	1.014
per4099	4	e09	3	AO	75000	79000	0.949
per4099	4	e09	4	OA	75000	75000	1.000
per4099	16	e09	0	OA	391000	418000	0.935
per4099	16	e09	1	AO	429000	499000	0.860
per4099	16	e09	2	OA	393000	328000	1.198
per4099	16	e09	3	AO	320000	323000	0.991
per4099	16	e09	4	OA	311000	323000	0.963
per4099	64	e09	0	OA	1307000	1260000	1.037
per4099	64	e09	1	AO	1292000	1236000	1.045
per4099	64	e09	2	OA	1322000	1306000	1.012
per4099	64	e09	3	AO	1248000	1252000	0.997
per4099	64	e09	4	OA	1271000	1402000	0.907
per65521	4	e05	0	OA	72000	79000	0.911
per65521	4	e05	1	AO	71000	78000	0.910
per65521	4	e05	2	OA	71000	78000	0.910
per65521	4	e05	3	AO	71000	78000	0.910
per65521	4	e05	4	OA	70000	80000	0.875
per65521	16	e05	0	OA	283000	283000	1.000
per65521	16	e05	1	AO	281000	299000	0.940
per65521	16	e05	2	OA	286000	334000	0.856
per65521	16	e05	3	AO	298000	317000	0.940
per65521	16	e05	4	OA	303000	293000	1.034
per65521	64	e05	0	OA	1183000	1206000	0.981
per65521	64	e05	1	AO	1195000	1201000	0.995
per65521	64	e05	2	OA	1181000	1165000	1.014
per65521	64	e05	3	AO	1171000	1157000	1.012
per65521	64	e05	4	OA	1205000	1192000	1.011
per65521	4	e09	0	OA	72000	72000	1.000
per65521	4	e09	1	AO	72000	71000	1.014
per65521	4	e09	2	OA	71000	78000	0.910
per65521	4	e09	3	AO	72000	71000	1.014
per65521	4	e09	4	OA	70000	71000	0.986
per65521	16	e09	0	OA	284000	282000	1.007
per65521	16	e09	1	AO	282000	300000	0.940
per65521	16	e09	2	OA	292000	297000	0.983
per65521	16	e09	3	AO	297000	299000	0.993
per65521	16	e09	4	OA	281000	284000	0.989
per65521	64	e09	0	OA	1144000	1153000	0.992
per65521	64	e09	1	AO	1152000	1145000	1.006
per65521	64	e09	2	OA	1144000	1154000	0.991
per65521	64	e09	3	AO	1152000	1165000	0.989
per65521	64	e09	4	OA	1155000	1137000	1.016
poolper	4	e05	0	OA	236000	238000	0.992
poolper	4	e05	1	AO	237000	241000	0.983
poolper	4	e05	2	OA	234000	236000	0.992
poolper	4	e05	3	AO	236000	240000	0.983
poolper	4	e05	4	OA	234000	264000	0.886
poolper	16	e05	0	OA	935000	940000	0.995
poolper	16	e05	1	AO	941000	960000	0.980
poolper	16	e05	2	OA	933000	936000	0.997
poolper	16	e05	3	AO	944000	943000	1.001
poolper	16	e05	4	OA	933000	941000	0.991
poolper	64	e05	0	OA	3876000	3962000	0.978
poolper	64	e05	1	AO	3825000	3877000	0.987
poolper	64	e05	2	OA	3864000	3841000	1.006
poolper	64	e05	3	AO	3810000	3928000	0.970
poolper	64	e05	4	OA	3929000	3836000	1.024
poolper	4	e09	0	OA	237000	243000	0.975
poolper	4	e09	1	AO	237000	237000	1.000
poolper	4	e09	2	OA	251000	237000	1.059
poolper	4	e09	3	AO	241000	237000	1.017
poolper	4	e09	4	OA	235000	237000	0.992
poolper	16	e09	0	OA	936000	948000	0.987
poolper	16	e09	1	AO	935000	939000	0.996
poolper	16	e09	2	OA	935000	1000000	0.935
poolper	16	e09	3	AO	959000	1008000	0.951
poolper	16	e09	4	OA	955000	958000	0.997
poolper	64	e09	0	OA	3868000	3874000	0.998
poolper	64	e09	1	AO	3820000	3836000	0.996
poolper	64	e09	2	OA	3829000	3886000	0.985
poolper	64	e09	3	AO	3881000	3854000	1.007
poolper	64	e09	4	OA	3850000	3951000	0.974
tm	4	e05	0	OA	2767000	2021000	1.369
tm	4	e05	1	AO	2787000	2001000	1.393
tm	4	e05	2	OA	2781000	2004000	1.388
tm	4	e05	3	AO	2762000	1998000	1.382
tm	4	e05	4	OA	2764000	2018000	1.370
tm	16	e05	0	OA	9456000	6624000	1.428
tm	16	e05	1	AO	9341000	6507000	1.436
tm	16	e05	2	OA	9329000	6457000	1.445
tm	16	e05	3	AO	9276000	6329000	1.466
tm	16	e05	4	OA	9279000	6391000	1.452
tm	64	e05	0	OA	36503000	25660000	1.423
tm	64	e05	1	AO	36405000	25549000	1.425
tm	64	e05	2	OA	36243000	25689000	1.411
tm	64	e05	3	AO	36888000	25856000	1.427
tm	64	e05	4	OA	36326000	25867000	1.404
tm	4	e09	0	OA	2327000	1622000	1.435
tm	4	e09	1	AO	2290000	1625000	1.409
tm	4	e09	2	OA	2289000	1629000	1.405
tm	4	e09	3	AO	2291000	1618000	1.416
tm	4	e09	4	OA	2301000	1601000	1.437
tm	16	e09	0	OA	9342000	6264000	1.491
tm	16	e09	1	AO	9335000	6342000	1.472
tm	16	e09	2	OA	9425000	6222000	1.515
tm	16	e09	3	AO	9354000	6276000	1.490
tm	16	e09	4	OA	9233000	6436000	1.435
tm	64	e09	0	OA	37045000	25221000	1.469
tm	64	e09	1	AO	37040000	25222000	1.469
tm	64	e09	2	OA	37154000	25349000	1.466
tm	64	e09	3	AO	37234000	25203000	1.477
tm	64	e09	4	OA	37235000	25317000	1.471
zero	4	e05	0	OA	50000	764000	0.065
zero	4	e05	1	AO	49000	760000	0.064
zero	4	e05	2	OA	52000	762000	0.068
zero	4	e05	3	AO	50000	700000	0.071
zero	4	e05	4	OA	54000	626000	0.086
zero	16	e05	0	OA	192000	2687000	0.071
zero	16	e05	1	AO	193000	2895000	0.067
zero	16	e05	2	OA	191000	2709000	0.071
zero	16	e05	3	AO	194000	2438000	0.080
zero	16	e05	4	OA	199000	2434000	0.082
zero	64	e05	0	OA	825000	11071000	0.075
zero	64	e05	1	AO	769000	11504000	0.067
zero	64	e05	2	OA	761000	10962000	0.069
zero	64	e05	3	AO	764000	11426000	0.067
zero	64	e05	4	OA	765000	10200000	0.075
zero	4	e09	0	OA	49000	757000	0.065
zero	4	e09	1	AO	49000	750000	0.065
zero	4	e09	2	OA	49000	751000	0.065
zero	4	e09	3	AO	49000	757000	0.065
zero	4	e09	4	OA	49000	756000	0.065
zero	16	e09	0	OA	192000	2746000	0.070
zero	16	e09	1	AO	194000	2725000	0.071
zero	16	e09	2	OA	193000	2749000	0.070
zero	16	e09	3	AO	193000	2866000	0.067
zero	16	e09	4	OA	192000	2981000	0.064
zero	64	e09	0	OA	772000	10761000	0.072
zero	64	e09	1	AO	773000	10330000	0.075
zero	64	e09	2	OA	768000	11109000	0.069
zero	64	e09	3	AO	772000	10867000	0.071
zero	64	e09	4	OA	771000	10877000	0.071
```


## Appendix C — Item 3 + decoder-footprint raw rows

```
FROW	mixedNR	64	5	0	111	804015580	804015580	0	35635897	948536376	953943096	953926712	948633600	954417152	1
FROW	mixed	64	5	0	0	804015580	560847056	0	26098771	948552760	953943096	953926712	948649984	954548224	1
FROW	mixedNR	64	9	0	0	309708659	284716112	0	34542875	453984976	459391696	459375312	454328320	460111872	1
FROW	pool	64	9	8	0	352559525	251736768	0	2079311	496894720	524469040	524452656	497221632	525139968	1
FROW	words	64	1	0	0	529930108	222417488	0	19458693	674317176	679707512	679691128	674545664	680280064	1
FROW	words	64	9	0	0	309708659	195679280	0	18660392	453984976	459375312	459358928	454328320	460095488	1
FROW	words	64	5	0	0	804015580	184489664	0	18806074	948536376	953926712	953910328	948633600	954335232	1
FROW	pool	16	9	0	111	298222433	183006560	0	533210	335528584	363102904	363086520	335937536	363855872	1
FROW	mixedNR	16	5	0	0	194876810	171748048	0	8782461	232096320	237503040	237486656	232538112	238305280	1
FROW	pool	16	9	8	0	298222433	158112848	0	533180	335544968	363020984	363102904	335953920	363872256	1
DFOOT	fib	64	e05	ours	alen=129899	our_query=65536	our_actual=16656	apple_query=65536	phys0=301925024	phys1=304988832	res0=302317568	res1=305414144	ok=1
DFOOT	fib	64	e05	apple	alen=129899	our_query=65536	our_actual=0	apple_query=65536	phys0=301925024	phys1=301925024	res0=302317568	res1=302317568	ok=1
DFOOT	debruijn	64	e05	ours	alen=4321872	our_query=65536	our_actual=32848	apple_query=65536	phys0=141640232	phys1=146899496	res0=142114816	res1=147439616	ok=1
DFOOT	debruijn	64	e05	apple	alen=4321872	our_query=65536	our_actual=0	apple_query=65536	phys0=141640232	phys1=141640232	res0=142114816	res1=142114816	ok=1
DFOOT	tm	64	e05	ours	alen=2822737	our_query=65536	our_actual=22144	apple_query=65536	phys0=140116496	phys1=145375760	res0=140607488	res1=145899520	ok=1
DFOOT	tm	64	e05	apple	alen=2822737	our_query=65536	our_actual=0	apple_query=65536	phys0=140116496	phys1=140116496	res0=140607488	res1=140607488	ok=1
DFOOT	zero	64	e05	ours	alen=27	our_query=65536	our_actual=256	apple_query=65536	phys0=137298448	phys1=142557712	res0=137789440	res1=143065088	ok=1
DFOOT	zero	64	e05	apple	alen=27	our_query=65536	our_actual=0	apple_query=65536	phys0=137314832	phys1=137314832	res0=137805824	res1=137805824	ok=1
DFOOT	inc	64	e05	ours	alen=67108870	our_query=65536	our_actual=256	apple_query=65536	phys0=204423720	phys1=209682984	res0=204898304	res1=210157568	ok=1
DFOOT	inc	64	e05	apple	alen=67108870	our_query=65536	our_actual=0	apple_query=65536	phys0=204423720	phys1=204423720	res0=204898304	res1=204898304	ok=1
DFOOT	per65521	64	e05	ours	alen=65587	our_query=65536	our_actual=256	apple_query=65536	phys0=137396776	phys1=142656040	res0=137871360	res1=143147008	ok=1
DFOOT	per65521	64	e05	apple	alen=65587	our_query=65536	our_actual=0	apple_query=65536	phys0=137396776	phys1=137396776	res0=137871360	res1=137871360	ok=1
DFOOT	fib	64	e09	ours	alen=129899	our_query=65536	our_actual=16656	apple_query=65536	phys0=301761184	phys1=304824992	res0=302153728	res1=305250304	ok=1
DFOOT	fib	64	e09	apple	alen=129899	our_query=65536	our_actual=0	apple_query=65536	phys0=301761184	phys1=301761184	res0=302153728	res1=302153728	ok=1
DFOOT	debruijn	64	e09	ours	alen=4388156	our_query=65536	our_actual=32816	apple_query=65536	phys0=149062184	phys1=154321448	res0=149536768	res1=154861568	ok=1
DFOOT	debruijn	64	e09	apple	alen=4388156	our_query=65536	our_actual=0	apple_query=65536	phys0=149062184	phys1=149062184	res0=149536768	res1=149536768	ok=1
```


---
Fixes landed: **none** (Item 1 FAILs are not gated-safe to fix from a measurement lane; Items 2-4 need no fix). Air confirmation blocked by sandbox networking (above). DONE = numbers in this REPORT.

---

# fixmtdet — MT detector/stitch overhead on trivial-periodic inputs (zero/per2/per3 MT 8-19x vs ST ~1x)

Lane `lanes/fixmtdet` off `f79fe76d2`. Code commit `0d59f3a04`; this section is the follow-up REPORT commit. No merge/push. Scratch/TMPDIR used throughout: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixmtdet/tmp-api-tmp/` (harness `work/probe.c`, logs `work/gate2-*.log`, census `census2/` + `work/census-*.tsv`; probe/batch drivers built from tip sources for baseline and from fixed sources for after).

## Root cause (correction to the Item1 hypothesis)

Item1 (evidence/lane-reports/timing-REPORT.md §Item1) attributed the zero/per2/per3 MT excess to "detector + stitch-split work before the whole encode". Profiling on this lane (in-process probe, `LZMESH_R11_TIME=1` phase timers, 16MiB e05) shows the detector is a minor cost and there is no wasted whole encode: stitch succeeds (`fail=0`, `w=27`) and never falls back.

Cost breakdown, zero16 e05 MT (5.3-5.5ms total; ST whole 0.49ms; Apple 0.53ms):

| phase | ms | note |
|---|---|---|
| `lzmesh_mt_periodic` (geometry2 cls=1 leg) | <0.2 | 8KiB KMP + 256KiB full verify + ~64K spread samples; bounded by ST total 0.49ms which re-pays it in the `encode_whole` pool guard |
| `lzmesh_mt_long_period_info` | 0.00 | NOT paid on cls=1: geometry2 returns at the periodic check (R11CLS `mean=0 gcd=0`) |
| `lzmesh_r10_period_est` (dispatch, chunk0 adapt) | 0.07-0.11 | long-period twin scan paid only to size chunk0 (`per=4194303`) |
| stitch chunk parses (7 chunks, 8 workers) | 2.4-2.8 wall | `R11T parse=2.78`; non-first u37 parses have no template shortcut |
| stitch serial walk + extension | 0.42 | `ext=0.17/1call` (one 11.5MB extension), `valid=0.25` |
| stitch h3 split+measure | 2.50 (zero) / 12.05 (per2) / 10.06 (per3) | `R11T split+meas`; serial candidate measure rounds over a 1-token merged stream (`nm=1 h3n=1`) |

Excess ≈ stitch parse+split (whole template emits the same 1-token stream in ~0.5ms). Detector total <0.3ms of the 5-17ms excess at 16MiB.

## Fix (`0d59f3a04`, `port/src/lzmesh_enc.c` only)

- `lzmesh_mt_periodic_p` core returns the verified minimal period; bool `lzmesh_mt_periodic` wrapper unchanged for existing callers (encode_whole guard).
- `lzmesh_mt_geometry2` threads period out (`per_out`, sole caller updated; NULL-safe).
- Dispatch cls=1 leg: when `1<=per<=64` (run arm per=1, u12 template 2..8, u18 template 9..64 — the whole-stream template arms) AND the input is exactly periodic (`memcmp(src+per, src, n-per)==0`, the `lzmesh_period_range` predicate), `stitch_want` stays 0 → whole-stream encode (also skips `r10_period_est`). All other cls=1 inputs keep stitch and tip bytes exactly. e00 untouched (leg already level-gated); `LZMESH_MT_STITCH=1` force path untouched; below-threshold routing untouched (2-8MiB periodic e09 cells never reach this leg).

Exactness is load-bearing, proven by counterexample on tip: sampled-periodic but impure inputs take cls=1 stitch and their stitch bytes differ from whole bytes — splice per7@16M e05 MT 48B vs whole/Apple 49B; hidden-flip per7 MT 128B vs whole/Apple 103B; hidden-flip per251 MT 453B vs whole 423B vs Apple 384B. Post-fix these four cells are hash-identical to tip stitch (90606393…/48, 01e533f1…/128, 7197c0d6…/453, 7faf2dc4…/37). Exact-periodic identity sweep on tip (MT stitch vs ST whole, byte hash + length): p in {1,2,3,4,5,6,7,8,9,12,16,32,33,64,128,251,1024,4096} x seeds x {8,16,64}MiB x e01/e05/e09 — 60/60 cells in the multi-seed sweep, all remaining cells likewise identical, lengths == Apple throughout.

## Gate 2 — ABBA 5 rounds, zero/per2/per3/per251 @16M/64M e05/e09 (in-process probe, medians, ms)

Baseline absolutes on this run are below timing-REPORT's (quieter machine); before/after below are interleaved in one session each.

| cell | MT before | MT after | ST | Apple | after/ST | after/Apple | excess vs ST |
|---|---|---|---|---|---|---|---|
| zero 16 e05 | 5.20 | 0.90 | 0.44 | 0.53 | 2.07 | 1.72 | 0.47 |
| zero 16 e09 | 3.48 | 0.90 | 0.45 | 0.55 | 1.98 | 1.64 | 0.44 |
| zero 64 e05 | 18.07 | 3.10 | 1.56 | 2.18 | 1.99 | 1.42 | 1.54 |
| zero 64 e09 | 12.22 | 3.00 | 1.38 | 2.13 | 2.17 | 1.41 | 1.62 |
| per2 16 e05 | 17.73 | 0.95 | 0.49 | 0.52 | 1.95 | 1.83 | 0.46 |
| per2 16 e09 | 13.13 | 0.93 | 0.47 | 0.54 | 2.00 | 1.73 | 0.47 |
| per2 64 e05 | 59.70 | 3.19 | 1.60 | 2.05 | 2.00 | 1.56 | 1.59 |
| per2 64 e09 | 50.40 | 3.14 | 1.56 | 2.05 | 2.02 | 1.54 | 1.59 |
| per3 16 e05 | 14.43 | 0.96 | 0.49 | 0.47 | 1.97 | 1.84 | 0.47 |
| per3 16 e09 | 10.65 | 0.94 | 0.47 | 0.54 | 2.01 | 1.75 | 0.47 |
| per3 64 e05 | 49.86 | 3.23 | 1.58 | 2.05 | 2.04 | 1.58 | 1.64 |
| per3 64 e09 | 40.33 | 3.13 | 1.57 | 2.07 | 1.99 | 1.52 | 1.56 |
| per251 16 e05 | 5.78 | 5.31 | 4.48 | 0.52 | 1.18 | 10.15 | 0.83 |
| per251 16 e09 | 3.71 | 3.43 | 2.89 | 0.56 | 1.19 | 6.17 | 0.54 |
| per251 64 e05 | 19.80 | 19.73 | 17.83 | 2.28 | 1.11 | 8.66 | 1.90 |
| per251 64 e09 | 12.47 | 12.74 | 11.40 | 2.07 | 1.12 | 6.16 | 1.34 |

Target met for zero/per2/per3: @16M excess 0.44-0.47ms (<1ms) and ratio vs Apple 1.64-1.84 (<2x); @64M ratio vs Apple 1.41-1.58 (<2x), excess 1.5-1.6ms (exact memcmp + detector re-pay inside whole guard; linear in n). MT bytes baseline==fixed==ST and length==Apple on 16/16 cells. per251 unchanged by design (per>64 keeps stitch; its ~6-10x vs Apple is pre-existing whole-parse cost, MT≈ST, not detector/stitch excess).

## Gate 1 — census2 (adapted ROOT→scratch, batch_driver from evidence perfharness1-src, dual --full)

141 inputs (generated kinds + 25 unit vectors) x e00/e01/e05/e09 = 564 cells, run against tip-built and fixed-built drivers. Both: `viols=0 dualfail=0 fullfail=0 breaks=0`. Fixed vs tip plen diffs: **0** (raw TSV diff = SUMMARY wall-time line only). Includes the 2-8MiB periodic e09 watch-out cells (per7 @4MiB/8MiB-1/8MiB/8MiB+1, e09): plen identical. No byte-changing cells; no diffs to enumerate.

## Gate 3 — make test + ASan

`make test BUILDDIR=<scratch>/build-test` → `ROOT-TEST-GREEN` (port unit suite + CLI smoke all PASS; in-tree port test artifacts cleaned after, tracked `port/results/` restored — `make -C port clean` removes it, noted for future lanes). ASan spot (probe built `-fsanitize=address`): zero16 e05 MT (fixed path), per2-16M e09 MT, per64-8M e05 (threshold edge), splice-per7 impure (stitch kept), `LZMESH_MT_STITCH=1` zero16 e05 (force path) — all clean, hashes match optimized builds.

## Residuals / honest notes

- per251-class MT latency vs Apple (~6-10x) is whole-parse cost shared with ST; out of this lane's scope (brief families zero/per2/per3 fixed).
- Exact-tiny memcmp is O(n) SIMD scan (~0.45ms @16M of the remaining excess); impure tiny-per inputs pay memcmp-to-first-mismatch before stitch (splice pays to the splice point; measured splice per2 MT 8.7→8.9ms noise band).
- Query/scratch bound unchanged: fix only removes a stitch attempt on cells already modeled whole-branch-max; unit suite (incl. query tests) green.

