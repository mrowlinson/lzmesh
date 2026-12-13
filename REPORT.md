# EDGES — dst_cap/guard pages, streaming invariance, TSan cold-start, build-matrix hashes (Opus items 7, 9, 14, 15)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/edges/wt/r`, branch
  `lanes/edges` off `1e1860c19`. Scratch/TMPDIR (all harnesses, builds,
  corpus): `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/edges/tmp-api-tmp/`
  (`harness/`: `guard_probe.c`, `stream_probe.c`, `apple_alias.c`,
  coldstart/plain/tsan/asan binaries and `.out` logs, `buildmatrix.tsv`;
  `builds/`: matrix + tip CLIs; `corpus/`: 24 cells).
- Commits (this lane, no merge/push): `edfe7c45a` (item1 overlap fix),
  `f9b4e2151` (item3 TSan fixes + coldstart test),
  `2f24702d2` (durable `test_edges.c`), `21df6e6f3` (test harness
  empty-cell cap fix), plus this report.
- Verdicts: item1 **FAIL→FIXED** (crash/corrupt on scratch overlap;
  dst_cap sweep itself clean). Item2 **PASS/CLEAN** (0 divergences;
  two mapping limits documented). Item3 **FAIL→FIXED** (24 release +
  8 research TSan races). Item4 **PASS** on executable builds
  (x86_64 execution limit documented).

## Item 1 — guard-page dst_cap sweep + scratch cases

Harness (`guard_probe guard`, fork-per-case so a fault is recorded,
not fatal): mmap regions ending at a `PROT_NONE` guard page; dst ends
exactly at the guard (primary mode) or starts at alignment 0..15 with
a checked sentinel past `dst_capacity`; src likewise ending at a
guard in the src-guard subset. 55 cells (20 inputs × levels
e00/e01/e05/e09), caps {0, 1, need−1, need, need+1} where need =
generous-cap encoded length (encode) / decoded size (decode).

- Ours: **1138 cases, faults=0, sentinel violations=0, ret>cap=0,
  contract anomalies=0** (post-fix rerun identical counts).
  Assertions: encode ret==0 at cap 0; ret>0 ⇒ ret≤cap and bytes are
  the reference prefix or a decode-valid alternate form; cap ≥
  src+6 ⇒ ret>0 (header guarantee held on every cell); decode
  ret==min(cap, need) with correct prefix (empty need=0 ⇒ ret 0).
- Apple analogue (`guard_probe aguard`, dlopen libcompression,
  `compression_{en,de}code_buffer`): 526 cases, faults=0. Mapping:
  Apple algorithm values 0xE00/0xE01/0xE05/0xE09 passed straight
  through (public enum names only 0xE05; the library accepts the
  level values, battery precedent). Scratch sizes happen to match
  ours exactly (e05 enc 1388428 B, dec 65536 B).
  - Decode return classes: **identical ours-vs-Apple on every shared
    case (0 diffs)**, incl. silent-prefix caps.
  - Encode at cap==need: ours returns need on 38/51 cells, **0 on 10
    cells** (text64k e01/e05/e09, text256k e05/e09, per256k
    e01/e05/e09, per1m e05), Apple returns need on 51/51. Ours also
    returns 0 at need+1 on the same 10. This is the header-documented
    working-room behavior ("a capacity equal to the eventual output
    size can still return 0"); not a fault/overrun, left as designed
    and now quantified in the header. Apple need == ours on 33/55
    cells; 22 cells differ in encoded length (known residual byte
    divergences, ours shorter on the sampled cells — outside edges
    scope, sizes only affect the cap classes, which were computed
    per-side).
  - Cap-dependent alternate forms: on 3 dense cells ours returns a
    shorter decode-valid stream (e.g. 16538 B vs need 19644 B) at
    cap need−1/need where Apple returns 0/need. Contract-allowed
    (header promises capacity-independent bytes only at the generous
    sizing); bytes verified decode-equal in-child.
- Scratch sweep (`guard_probe scratch`, scratch ending at guard,
  sentinel past scap): **510 cases, faults=0, anomalies=0** over
  6 shapes — strict at exactly `lzmesh_encode_scratch_size_ex`,
  strict query−1 (ret 0, dst untouched verified bytewise), ex at
  query/query−1, legacy compat sizes, decode 65536, strict decode,
  each exact-size case at unaligned offsets 1..15. Unaligned results:
  ex/legacy/decode all succeed byte-identically (workspace pads to
  16 internally, malloc fallback covers the pad); strict-encode
  exact-q unaligned also succeeded byte-identically on all 90 sampled
  cases; the only ret=0 records are the empty-input strict-decode
  cases where success and refusal both read 0 (vacuous). Two
  contract-breach probes (legacy scratch 1 byte under the promised
  size, i.e. caller breaking the "at least size" contract) succeeded
  without fault on sampled shapes because peak use stays under the
  size — recorded as contract-trust behavior, **not** tested-as-pass.
- Alias probe (`guard_probe alias` + `apple_alias`, pre-fix):
  encode `src==dst`: OK on text shapes, **CORRUPT on rand64k and
  1-byte inputs** (ret>0, decoded bytes ≠ src) — Apple libcompression
  shows the identical classes (text OK, rand CORRUPT, 1B CORRUPT,
  `scratch==dst` enc CORRUPT, dec `src==dst` REFUSED). Ours diverged
  only by being worse: **legacy encode with scratch==dst crashed**
  (child signal, no report), strict/ex with scratch==src returned
  corrupt bytes, decode `src==dst` cleanly refused (0).
  Fix `edfe7c45a`: all five buffer entries (legacy/ex/strict encode,
  decode, strict decode) return 0 before touching dst when the
  scratch range overlaps src or dst; stream update/finish fail
  `ERR_ARG` when dst/src overlap the ctx or each other. Header now
  states the overlap contract (scratch overlap ⇒ 0; src/dst overlap
  undefined as in libcompression). Post-fix alias rerun: faults=0,
  refused=8, ok=12, corrupt=2 (the two documented-undefined
  encode `src==dst` shapes).

## Item 2 — streaming feed invariance

Harness (`stream_probe`): bounded-window streaming encode,
10 cells (text/rand/dense/zeros/periodic/pool/ramp, 256KiB–4MiB,
W ∈ {256KiB, 1MiB, 4MiB}, levels e00/e01/e05/e09), feed patterns
{1B, 4093B, seeded-random, all-at-once} × out-buffers {1B, 4KiB,
1MiB}; 1B feed on the three ≤300KiB cells (runtime bound, stated).

- **99 pattern runs (89 non-reference combos): byte-identical across
  every pattern, diverges=0, errors=0.** Output is a pure function of
  (level, W, input bytes), as the header promises.
- Cross-decode 30/30: Apple buffer decoder decodes our streaming
  output 10/10; our buffer decoder decodes our streaming output
  10/10; our buffer decoder decodes Apple buffer output 10/10.
- Size gate (stream / ours-buffer / Apple-buffer bytes):
  text300k 45570/45378/45682; text1m 158200/157596/158428;
  per300k-2m W256KiB 366777/183424/194461 (ratio 2.000 — the
  documented far-loss shape beyond the window; the opt-in
  `REFUSE_FAR_LOSS` flag exists for it), W1MiB 194205/183424/194461
  (1.059); rand1m 1048587/1048582/1048582; pool4m
  2778274/2772573/2854538; dense256k 77773/77773/78308;
  zeros1m 547/491/491; ramp1m 321/289/289. Stream/ours-buffer ratio
  range 1.0000–1.9996 (only the beyond-window periodic cell above
  1.12).
- Mapping limits (both verified empirically, per brief):
  - **No Apple LZMESH streaming exists.** SDK `compression.h`:
    `COMPRESSION_LZMESH = 0xE05 // buffer API only`. Runtime probe:
    `compression_stream_init(ENCODE, alg)` returns −1 (ERROR) for
    0xE05/0xE00/0xE01/0xE09; controls LZ4 (0x100) and LZMA (0x306)
    init+process succeed. Size/cross-decode gates therefore use the
    Apple buffer API, as the brief prescribes for this case.
  - **No our-side streaming decoder exists** (no declaration in
    `lzmesh.h`, no symbol in the lib — only the 7 stream-encode
    symbols), so "streaming decoder with 1B feeds" has no analogue;
    the buffer decoder (the only decoder) is the cross-decode path
    used above. The header already scopes streaming to encode-only,
    so there is nothing to fix here.
- Stream ctx-overlap refusals (post-`edfe7c45a`): update dst-in-ctx,
  update src-in-ctx, update src==dst, finish dst-in-ctx — **4/4
  return (size_t)−1 with ERR_ARG**.

## Item 3 — TSan cold-start

Committed harness `port/tests/unit/test_edges_coldstart.c` (+ Makefile
pthread rule, `f9b4e2151`): main makes **no codec call** before
spawning; 8 threads rendezvous (generation barrier — Darwin has no
`pthread_barrier`) so first calls race lazy init; 200 iterations per
thread rotating 4 levels × 8 shapes × 4 scratch modes (NULL, compat,
ex-exact, strict-exact) with encode+decode roundtrips and
cross-thread FNV determinism, streaming roundtrips every 25th
iteration on distinct ctxs, then a second rendezvous and one 9MiB
chunked (MT pool) encode+decode per thread. Checks=3280.

- Pre-fix, release build (`-fsanitize=thread`, whole lib+harness):
  **24 data-race warnings, 0 functional failures.** Every race was a
  plain-stat `+=`/`++` on encoder stat counters written by all
  encoding threads (and MT pool workers):
  `lzmesh_incsnap_stat_save_bytes` (14 reports),
  `lzmesh_snapstat_saved_bytes`, `lzmesh_incsnap_stat_evict_bytes`,
  `lzmesh_incsnap_stat_evict_blocks`, `lzmesh_snapstat_skip_bytes`.
  Root cause: counters increment unconditionally on hot paths (only
  the snapstat *print* is gated by `LZMESH_SNAPSTAT`), and the
  associated env once-init statics (`lzmesh_snapstat_on`,
  `lzmesh_incsnap_esc2_on`, `lzmesh_incsnap_budget`) were plain.
  Research build additionally flagged 8 races on gate lazy-init
  pairs (`lzmesh_f1_on`, `lzmesh_p3_scalar_on`, `lzmesh_pr3_huf_on`,
  `lzmesh_yf_svisg_on`).
- Fix `f9b4e2151`: counters → relaxed `__atomic_add_fetch`/loads
  (the file's existing ws-counter pattern; counts stay exact
  single-threaded and feed no encode decision); once-inits →
  `_Atomic` acquire/release (CCD-U7 pattern) for snapstat/incsnap
  and, in research code, all `LZ_GATE_BODY_*` macro bodies plus
  `lzmesh_p3_scalar_on`, `lzmesh_mxdeep_cap`,
  `lzmesh_mxadapt_cfg` (CAS-claim + publish), `lzmesh_u5_g1_margin`,
  `lzmesh_wstore_*`, `lzmesh_wpins_s2dbg_at`, `lzmesh_veb_tc`,
  `lzmesh_f1_tmlen`, `lzmesh_u3_imm_k`. Release else-arms compile to
  the same constants, so release bytes cannot change (proven by the
  census gate below).
- Post-fix: **release TSan 0 warnings exit 0; research TSan
  0 warnings exit 0** (3280 checks pass both). No TLS/shared-workspace
  race was found beyond the counters/inits (TLS memos and the MT pool
  claim atomics are clean under the same harness).

## Item 4 — build-matrix hashes

Builds from the WT (`port_cli`, enc stdout | sha256): `-O0`, `-O2`,
`-O3`, `-O2 -DLZMESH_SCALAR=1`, and `-O2 -arch x86_64` — all compile
with exit 0 and empty warning logs. Corpus: 24 cells (empty…2MiB
text/rand/zeros/periodic/dense/ramp/sparse/pool + the 3 pinned bench
corpus files) × levels e05/e09.

- Executable builds: **192 runs (24×2×4), hash mismatches=0** —
  (exit, length, sha256) identical across O0/O2/O3/scalar on every
  cell. Roundtrip through each build's own `dec`: 184/184 nonempty
  cells byte-equal; the empty cell decodes to empty stdout with exit
  10 on all builds (the CLI's known empty-output/refusal ambiguity,
  unanimous across builds). No UB/path-split divergence found;
  scalar (forced) == NEON paths byte-for-byte here.
- x86_64: clang produced a Mach-O x86_64 binary, but it **cannot
  execute on this host** — no Rosetta (`arch -x86_64` → "Bad CPU type
  in executable"), no qemu. Outputs are therefore unverified by
  execution; the intermediate evidence is that x86_64 runs the scalar
  paths and scalar==NEON on all 192 arm64 runs. Per-build gate need:
  run this matrix on an x86_64 host (or with Rosetta installed)
  before claiming x86_64 byte-identity; nothing in the executable
  builds contradicts it.

## Gates (all green)

- **Census-subset plen vs tip**: tip `1e1860c19` rebuilt in scratch;
  24 cells × e00/e01/e05/e09 = **96 runs, plen+hash diffs=0** vs the
  final tree. (Census harness itself lives in lane evidence, not the
  repo; this is the same port_cli plen/hash comparison on the subset
  corpus.)
- **`make test BUILDDIR=<scratch>`**: exit 0, `ROOT-TEST-GREEN`,
  0 FAIL lines. Includes the new `test_edges` (6 pass) and
  `test_edges_coldstart` (3280 checks); neighbours:
  api_contract 158 pass, ramapi 502 pass, concurrency 1184 checks.
- **Sanitizer spot**: ASan+UBSan (`-fno-sanitize-recover=all`) builds
  of `test_edges`, `test_edges_coldstart`, `test_api_contract`,
  `test_ramapi` — all exit 0, no reports (after `21df6e6f3`, which
  fixed a SIZE_MAX wrap in the new test's own empty-cell cap; the
  codec was clean). TSan evidence under item 3.
- Guard/scratch/streaming harnesses in scratch were rerun on the
  final sources where the item's fix touched their paths (item1
  sweeps post-`edfe7c45a`; TSan binaries rebuilt post-`f9b4e2151`).

## Fixes landed / documented residuals

Fixed: scratch-overlap crash/corruption → clean refusal at all
entries (`edfe7c45a`, +header contract); 24+8 TSan races → atomic
counters/inits (`f9b4e2151`). Documented, not changed (contract or
missing-API limits, evidence above): encode return-0 at exact-need
capacity on 10/51 cells vs Apple's always-need; cap-dependent valid
alternate encodings on dense shapes; src/dst overlap undefined
(Apple-matching); no Apple LZMESH streaming and no our-side
streaming decoder exist to gate against; x86_64 outputs
compile-verified only on this host. No merge/push performed.
