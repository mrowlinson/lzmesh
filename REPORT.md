# AUDIT — silent-skip census, header-doc map + stale-doc fix, clamp hash-diff,
# bound-overflow + 4GiB edges, oracle-build record (Opus items 17,18,8-residual,10-partial)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/audit/wt/r`, branch
  `lanes/audit` off tip `1e1860c19`. Scratch/TMPDIR (only):
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/audit/tmp-api-tmp/`.
- Commits on this lane: `5692333c3` skip fixes, `0ccfeb8f5` header-doc map +
  chunked-capacity fallback + mapped tests, `09073b989` decode-gate doc/pin,
  this REPORT commit. No merge/push.
- Final gate: `make test BUILDDIR=<scratch>/build-final` exit 0,
  ROOT-TEST-GREEN, 137s: **PASS 2201, FAIL 0, SKIP 0** (XFAIL 4 / XPASS 6 are
  explicit printed known-pending, see §1). Census-subset gate for the one
  encoder code change: current-vs-tip(1e1860c19) **108/108 cells plen+hash
  identical** (§3).

## 1. SKIP AUDIT (item 17)

Method: grep `port/tests/unit/*.c` for `g_skip`, `SKIP`, `access/X_OK`,
`getenv`, fixture `fopen`, `sysconf/mmap` setups, and every early `return`
(without a preceding `t_fail`/`CHECK`); then run the tip suite both ways.

| Condition | Result (before fix) | Silent skips |
|---|---|---|
| Tip `make test BUILDDIR=scratch` (cwd=`port/` for unit bins; CLI at `<scratch>/build-root/port_cli`, neither `./port_cli` nor `../../port_cli` exists) | 2063 PASS, 0 FAIL, 4 XFAIL, 6 XPASS, **1 SKIP line** | `test_m19_cli_cap` Part B: **9 CLI asserts masked green** (enc e05, dec full, dec env-unset, dec small-env prefix, dec env0 1024-fallback, dec giant-1536, dec corrupt→10, enc bare-0→10, enc e02→10). Same defect class as the tip commit message describes (stale env0 expectation was masked here). |
| Main-export-equivalent (`make -C port port_cli`, cwd=`port/` so `./port_cli` present) | `test_m19_cli_cap`: pass=16 fail=0 (Part A 7 + Part B 9) | 0. Part B passes at tip once the binary is found (env0 expectation already fixed at `1e1860c19`). |
| Latent env-absent sites (not triggered on this host, pagesize 16384) | `test_p6_u35acc:t_guard_page` returned silently when `sysconf(_SC_PAGESIZE)<16`; `test_p6_mcopy:mc_guard` returned 0 (caller ignores) on pagesize/mmap/mprotect/geometry/oom setup failure — guard asserts silently skipped if the probe cannot run | 2 latent silent-skip sites, 0 triggered here |
| Loud sites verified not skipping | `test_e00_vectors:load_vec` → `t_fail` on missing fixture; `test_s3_padsim:read_vec` → `t_fail("fixture missing")`; `test_p5_wordload` guard probes `t_fail` on mmap/mprotect failure; `t_xfail` sites print with reason | — |

Explicit non-silent outcomes in tip run (printed and counted, kept as-is):
XFAIL×4 (`test_m32_slots_fixa` ×2 "now COMP outlen=44: promote to comp_pin",
`test_mtf` ×2 multi-block decode pending) and XPASS×6 (`test_e00_vectors` comp
vectors now decode exact). These mask nothing silently.

Fixes (minimal diff, `5692333c3`):

- `test_m19_cli_cap.c`: SKIP-green → **fail-loud** `t_fail("cli edges present",…)`;
  candidate search widened (`./port_cli`, `../../port_cli`, `../build/port_cli`,
  `build/port_cli`, `build-pgo/port_cli`, `../build-pgo/port_cli`, `$LZMESH_PORT_CLI`).
- `port/Makefile`: `unit` now depends on `port_cli` — the canonical runner
  self-provides `./port_cli` (Part-A-style self-provision), so root
  `make test` runs all 9 CLI asserts.
- `test_p6_u35acc.c` / `test_p6_mcopy.c`: probe-setup failures now `t_fail`.

After fix:

| Condition | Result |
|---|---|
| `make test BUILDDIR=scratch` (final gate) | **SKIP=0**, m19-cli-cap pass=16 fail=0, totals above |
| m19 binary run from an empty cwd (no candidate CLI) | `FAIL cli edges present :: no port_cli found …`, exit 1 (verified) |
| m19 binary run from `port/` (CLI present) | pass=16 fail=0, exit 0 (verified) |

**Target met: zero silent skips.** Census before → after: 1 SKIP line /
9 masked asserts (tip condition) → 0 / 0; 2 latent silent setups → fail-loud.

## 2. HEADER-DOC MAP (item 18)

Read `port/include/lzmesh.h` fully; every documented clause mapped to an
asserting test (`file:function`), a probe in this audit, or marked UNMAPPED
with reason. New tests added where cheap are marked ★.

### Stale docs / drift found and fixed

| # | Location | Was | Fix |
|---|---|---|---|
| D1 | `lzmesh.h:34` version comment | "Release version 1.0.5 (2026-11-15)…" while macros read 1.0.6 | Rewritten as 1.0.6 (2026-12-11) per `port/CHANGELOG.md` [1.0.6]: gate pivot (size≤Apple + dual-decode extraction), RAM minimization, MT stitch, exact/strict/stream APIs. Prior 1.0.5 facts retained as history. |
| D2 | `lzmesh.h:5` | "STUB: declarations only… Implementer lanes provide definitions" | "Declarations only; definitions in src/lzmesh_enc.c and src/lzmesh_dec.c" |
| D3 | `lzmesh.h:12` | "buffer API only; no streaming path exists in the format" | "buffer-framed format; streaming encode emits the same framing (decode stays buffer-only)" (+ same two lines in `port/docs/API.md`:3,7 and "in the stub" at API.md:228) |
| D4 | `lzmesh.h:50` | "rename all **five** public symbols" (16 symbols + typedef now) | "rename all public symbols"; missing rename added: `lzmesh_stream_ctx_t` typedef now renames under `LZMESH_API_PREFIX` (link error in the new prefix test exposed it) |
| D5 | Capacity clause vs code | "`dst_capacity >= src_size+6` a valid call **never returns 0**" — **false for chunked path**: 16MiB incompressible at cap n+6 returned 0 at all 4 levels (probe2: retained-mode chunked total n+21 > cap; streaming all-RAW merge unreachable below the mode bound) | Code fix in `lzmesh_encode_dispatch` (chunked tail + cls9 route): decline at cap≥n+6 falls back to whole-stream encode (RAW last resort fits). Header sentence extended to state the fallback. Regression pin ★`test_api_contract:t_cap_never_zero` (incl. the 16MiB cell, r==n+6 + roundtrip). Census-subset vs tip: 0 diffs (§3), make test green. |
| D6 | Decode entry gate undocumented | `lzmesh_decode_impl` returns 0 before touching dst when `src_size` or `dst_capacity` > `0x7FFFFFFF` (dec.c:3820); header said nothing (found via §5: 4GiB+1 stream decode refused instantly; Apple mirrors the gate) | Documented in decode + stream sections; pinned ★`test_api_contract:t_oversize_refuse` decode legs (dstcap/srcsz/strict, canary-untouched). No behavior change. |
| D7 | Chunked-scope wording | "inputs >= 8MiB **are** encoded as independent chunks" — geometry routes some classes whole-stream | "may be encoded… (classes routed whole-stream keep the whole-stream form)" |

Code changed in this section: only D5 (2 fallback sites in `lzmesh_enc.c`,
+21 lines) and D4 typedef macro. Everything else is docs/tests.

### Clause → test map

| ID | Header clause (short) | Asserting test | Status |
|---|---|---|---|
| V1 | Version macros = release | ★`test_api_contract:t_version_macros` (1.0.6 triple+string) | MAPPED (new) |
| V2 | `LZMESH_API_PREFIX` renames all public symbols | ★`test_api_prefix` (white-box both bodies; every renamed symbol exercised incl. typedef) + scratch full prefixed build probe (roundtrip ok) | MAPPED (new) |
| C1 | Levels full-form only; bare/other rejected (enc 0, scratch 0, no masking) | `test_boundary:invalid_sweep/invalid_one`, `test_api_contract:t_encode_rejects/t_scratch_sizes` | MAPPED |
| C2 | scratch NULL or ≥`encode_scratch_size(level)` | `test_roundtrip:scratch_enc_ident_one`, `test_api_contract:t_encode_ex_paths` (compat leg) | MAPPED |
| C3 | Returns bytes written or 0 | pervasive (all roundtrip/boundary tests) | MAPPED |
| C4 | Deterministic bytes | `test_roundtrip` determinism legs, `test_ramapi:t_stream_invariance` (repeat), byte-pin suites | MAPPED |
| C5 | cap == eventual output can still return 0 (working room) | `test_boundary:caps` (tiny caps); audit probe: text16MiB e05/e09 at cap=outlen(84) → 0 | PARTIAL (existential "can"; probe-mapped, no brittle route pin) |
| C6 | Size dst at n+n/8+4096 → capacity-independent bytes | ★`test_api_contract:t_encode_ex_paths` capacity-independent leg; probe2 stdident=1 on 48 cells | MAPPED (new leg) |
| C7 | cap ≥ n+6 never returns 0 (RAW last resort) | ★`test_api_contract:t_cap_never_zero` (was violated chunked, see D5) | MAPPED (new; code fixed) |
| C8 | src_size > 0x7FFFFFFF not encodable (0) | ★`test_api_contract:t_oversize_refuse` (enc/ex/strict, canary) | MAPPED (new) |
| C9 | ≥8MiB chunked geometry (chunk0 stock, later primed) | byte pins at 9–16MiB: `test_api_contract:t_encode_ex_workers/t_scratch_reuse_mt`, `test_ramstagediv`, `test_fork_pool` | MAPPED (output-level) |
| C10 | Bytes identical regardless of workers | `test_api_contract:t_encode_ex_workers` (0,1,2,8 ★+100), `test_ramstagediv:leg_divs` | MAPPED |
| C11 | Chunked: small cap → 0, dst untouched | ★`test_api_contract:t_chunked_cap_refuse` (16MiB random, e01/e05, canary incl. beyond cap) | MAPPED (new) |
| C12 | <8MiB: 0 may leave partial writes; don't read dst after 0 | — | UNMAPPED (permission/warning, no guarantee to assert) |
| C13 | Compat scratch honoured as bounded workspace, fallback internal, bytes = NULL | `test_api_contract:t_encode_ex_paths/t_scratch_reuse_mt`, `test_roundtrip:scratch_enc_ident_one` | MAPPED |
| C14 | Thread-safe concurrent use | `test_concurrency` (8 threads, NULL+sized scratch) | MAPPED |
| C15 | Nested/reentrant unsupported | — | UNMAPPED (unsupported-by-contract; no API callbacks exist to trigger it) |
| C16 | Fork outside encode: pool reinit, byte-identical child | `test_fork_pool:after` | MAPPED |
| C17 | Fork during encode (other thread): next encode must not hang | `test_fork_pool:during` | MAPPED |
| C18 | Stack: encode ~400KB worst; ≥512KB stacks (decode <64KB) | guard-page tests cover page edges, not stack depth | UNMAPPED (measurement claim; needs stack-usage instrumentation, not a cheap unit assert) |
| E1 | `scratch_size_ex` covers all allocations, zero mallocs | `test_ramapi:t_strict_identity` (fallback counter ==0 at query size) | MAPPED |
| E2 | Query returns 0 for invalid level | `test_api_contract:t_scratch_ex` (bad+bare) | MAPPED |
| E3 | Bound calibrated (perfRAM1 classes); denser may exceed → fallback succeeds identical | `test_ramapi:t_strict_exhaustion` (ex escapes >0 on pool cell, still identical) | MAPPED |
| E4 | max_workers=0 default; >8 clamped to 8 | ★`test_api_contract:t_scratch_ex` (q100==q8) + workers leg w=100 | MAPPED (new) |
| E5 | `LZMESH_MT_*` env knobs mirrored by query; forced chunk included | ★`test_ramstagediv:leg_query_env` (forced 256KiB/4MiB differ, restore equal) | MAPPED (new) |
| E6 | `encode_ex` honours scratch iff scap≥query (0 mallocs); else internal | `test_api_contract:t_encode_ex_paths` (null/exact/under bytes); zero-malloc via E1 strict counter | MAPPED |
| E7 | Bytes identical across scratch/workers cases | `test_api_contract:t_encode_ex_paths/t_encode_ex_workers` | MAPPED |
| E8 | encode_ex dst-cap/level rules = encode | bad-level leg in `t_encode_ex_paths`; oversize ★; C7/C11 legs are encode-path | MAPPED |
| E9 | Scratch unspecified on return, reusable immediately, no surviving pointers | `test_api_contract:t_scratch_reuse_mt`, `test_ramapi` reuse-after-error legs | MAPPED |
| E10 | Concurrent distinct-scratch calls (MT mode) | `test_concurrency` sized-scratch mode | MAPPED |
| S1 | Strict: caller scratch is ONLY source | `test_ramapi:t_strict_identity` (fallback==0) | MAPPED |
| S2 | NULL/undersized strict → 0 before dst touched | `test_ramapi:t_strict_undersized` (q−1 canary) + ★oversize legs | MAPPED |
| S3 | Mid-call exhaustion → 0, never mallocs, even over a decline- produced result; grow ×1.5 | `t_strict_exhaustion` grown-retry leg; pre-check leg mapped | PARTIAL — no known witness input exhausts mid-call at q under strict execution (strict sequentializes the cls9 leg, so it fits); trigger UNMAPPED |
| S4 | After mid-call 0 dst may hold partial; after pre-check 0 untouched | pre-check leg in `t_strict_undersized` | PARTIAL (same missing witness as S3) |
| S5 | Strict success bytes = encode_ex NULL | `test_ramapi:t_strict_identity` | MAPPED |
| S6 | Strict scratch reusable incl. after 0 | `test_ramapi:t_strict_undersized` reuse-after-error | MAPPED |
| S7 | Zero mallocs every path; MT pool spawn scoping (max_workers=1 never spawns) | fallback counters in `test_ramapi` legs | PARTIAL — spawn-scoping observable only via pool internals; UNMAPPED |
| S8 | One scratch block per concurrent call; no nested | `test_concurrency` (distinct buffers) | MAPPED (concurrent-distinct); nested = C15 |
| D1 | Decode scratch NULL or ≥`decode_scratch_size()` | `test_api_contract:t_decode_scratch` (65536 pinned in `test_boundary:scratch_exact`) | MAPPED |
| D2 | Non-NULL decode scratch honoured as 65536 workspace, no allocs, bytes identical | ★`test_ramapi:t_decode_strict` decscratch legs (ident + fallback==0) | MAPPED (new) |
| D3 | Returns 0 truncated/invalid, partial prefix may remain | `test_framing` truncation legs, `test_api_contract:t_framing_walker` | MAPPED |
| D4 | Bounds-checked for arbitrary bytes (ASan/UBSan fuzz claim) | guard-page suites (`test_p5_wordload`, `test_p6_*`) + forged-stream suites; fuzz run itself is CHANGELOG evidence, not a unit assert | PARTIAL (evidence claim) |
| D5 | Damaged-stream rejection best-effort (some decode wrong) | — | UNMAPPED (existential permission, by design) |
| D6 | Declared size attacker-controlled (≤2GiB from few bytes); cap walker result | `test_m19_cli_cap:api_cap_one` (ds=1526727168 sizer) | MAPPED |
| D7 | Small dst → returns cap, correct prefix, no error | `test_roundtrip:undersize_one`, `test_m19_cli_cap` cap-api legs (1536/1024/64/1/0) | MAPPED |
| D8 | ★Entry gate >0x7FFFFFFF (found, documented) | ★`test_api_contract:t_oversize_refuse` decode legs | MAPPED (new doc+test) |
| DS1 | decode_strict: NULL/under → 0 untouched; no mallocs | `test_ramapi:t_decode_strict` | MAPPED |
| DS2 | decode_strict success = decode; other rules unchanged | `test_ramapi:t_decode_strict` ident leg | MAPPED |
| DS3 | Strict decode scratch reusable incl. after 0 | `test_ramapi:t_decode_strict` reuse-after-error | MAPPED |
| ST1 | Feed any chunk sizes, incremental emit | `test_ramapi:t_stream_roundtrip/t_stream_invariance` | MAPPED |
| ST2 | Retention bounded by W+segment+staging in ctx; length-independent | ctx_size arg legs in `t_stream_args`; retention growth is internal (white-box struct fields only) | PARTIAL — literal retention bound UNMAPPED black-box |
| ST3 | Seg0 stock, later primed, one final END; decodes ours + Apple | ours: `t_stream_roundtrip`; Apple leg: battery/census evidence (§5 spot: Apple decodes our stream at 256MiB+1, FNV-verified) | PARTIAL (Apple leg external to unit suite) |
| ST4 | Output may exceed whole-stream on far repeats | ★`test_ramapi:t_stream_refusal` (stream 596564 > whole 183354 in probe; asserted >) | MAPPED (new) |
| ST5 | Reach saturates seg+prime ≤~8MiB; larger W no improvement | ★`test_ramapi:t_stream_saturation` (W=8MiB ≡ W=32MiB bytes) | MAPPED (new) |
| ST6 | One ctx driven by one thread at a time; distinct ctxs concurrent | — | UNMAPPED (needs pthread-linked stream test; only concurrency/fork binaries link pthread today) |
| ST7 | ctx_size 0 on bad level/W/flags; 16B alignment | `test_ramapi:t_stream_args` (incl. misaligned init) | MAPPED |
| ST8 | Init accepts larger storage; 1 ok / 0 invalid | ★`t_stream_args` larger-storage leg (init csz+4096) | MAPPED (new) |
| ST9 | update: NULL dst iff cap0; −1/sticky; consumed_out protocol | `t_stream_invariance` small-dst legs; ★`t_stream_args` NULL-dst0 leg (w=0,cons=1) | MAPPED |
| ST10 | Deterministic regardless of feed chunking | `test_ramapi:t_stream_invariance` | MAPPED |
| ST11 | finish drains on repeat; 0 when dst full; 0 after done | `t_stream_args` after-done leg; ★`t_stream_pending` cap0-finish leg | MAPPED (new) |
| ST12 | pending = staged undrained bytes | ★`test_ramapi:t_stream_pending` | MAPPED (new) |
| ST13 | Sticky error code, 0 none | `t_stream_args` STATE leg, `t_stream_refusal` FAR_LOSS leg | MAPPED |
| ST14 | done=1 once final END written | `t_stream_args`, ★pending drain leg | MAPPED |
| W1 | decoded_size walks framing, sums to END, 0 if invalid, framing-only | `test_framing`, `test_api_contract:t_framing_walker`, `t_empty_roundtrip` (sizer==0 valid empty) | MAPPED |
| W2 | Walker reports totals >0x7FFFFFFF (stream totals) | §5 probe (4294967297) — no unit pin (needs >2GiB stream fixture) | PARTIAL (probe-mapped; cheap unit pin would need a forged multi-block walker input — gap accepted) |

UNMAPPED summary (7): C12, C15, C18, D5, S3/S4 trigger, S7 spawn-scoping,
ST2 literal retention, ST6 ctx concurrency. Each is a permission,
unsupported-use, measurement, internal-observability, or missing-witness
clause — none is a silent behavioral gap in the mapped set above. New unit
tests added this lane: `test_api_prefix` (new file) + legs in
`test_api_contract`, `test_ramapi`, `test_ramstagediv` (65+ new asserts;
api_contract 195→227 PASS in its binary).

## 3. CLAMP HASH-DIFF (item 8-residual)

Method: three batch drivers built from `git show` sources in scratch
(driver source identical; only library sources differ): `tip` =
`1e1860c19`, `clamp` = `lanes/ramWorkClamp` (`65c617da7`), `parent` =
`65c617da7^` (`5a8dc4169`). Driver: 10 deterministic shapes × sizes
{1K, 64K, 256K, 2MiB, 9MiB, 16MiB(subset)} × {e05,e09}, MT-default
(`env -i`, no knobs), dst cap n+n/8+65536; prints plen + FNV-1a64 +
djb2-64 + self-decode-ok per cell. **108 cells (54/level)**, all
self-decodes OK in every build.

| Comparison | plen diffs | hash-only diffs | identical |
|---|---|---|---|
| tip vs clamp | **13** | 0 | 95/108 |
| parent vs clamp (clamp commit isolated) | **0** | 0 | 108/108 |
| tip vs parent | 13 (same cells/values) | 0 | 95/108 |
| current-lane vs tip (gate for §2-D5 code change) | 0 | 0 | 108/108 |

The 13 tip-vs-clamp diffs are exactly the tip-vs-parent diffs (shapes 4
periodic-64K, 5 pool, 9 mixed at 2MiB/9MiB/16MiB; e05 diffs=7, e09=6;
e.g. pool@16MiB e05 tip 4262335 vs clamp/parent 11276469). Every diff is
attributable to encoder merges that landed between the clamp base
`5a8dc4169` and tip `1e1860c19` — **not** to the clamp commit, which is
byte-identical to its parent on this subset (consistent with its own
census2-564 claim).

**Merge rule (recorded): any plen/hash diff ⇒ full re-census before
merge.** Tip-vs-clamp diffs exist ⇒ rule triggers: `lanes/ramWorkClamp`
must not merge as-is; port the clamp change onto current tip and re-run
the full census (564 cells, plen+hash vs tip) before merge. The isolated
parent-vs-clamp 0-diff result says the clamp mechanism itself is
byte-neutral; the re-census is about the intervening divergence.

## 4. BOUND OVERFLOW (item 8-residual)

Probe of `lzmesh_encode_scratch_size_ex(n,lv,0)` (scratch, clean env),
required points, all levels. Compat size is n-independent
(E00=323468, E01=1372044, E05=1388428, E09=8728460; decode=65536).

| n | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| 2147483647 (2^31−1) | 2271228392 | 15850849379 | 25981751391 | 9609400341 |
| 2147483648 (2^31) | 2271228394 | 15850849388 | 25981751404 | 9609400346 |
| 4294967295 (2^32−1) | 4542382389 | 31665991861 | 51971672241 | 19209082081 |
| 4294967296 (2^32) | 4542382392 | 31665991870 | 51971672254 | 19209082087 |
| 4294967297 (2^32+1) | 4542382393 | 31665991877 | 51971672265 | 19209082091 |
| 9223372036854775807 (SIZE_MAX/2) | 9223372036854775807 | 9223372036854775807 | 9223372036854775807 | 9223372036854775807 |

**No wrap at any required point**: strictly increasing across the five
overflow edges per level, then saturated at the code cap
`(size_t)-1/2` (= SIZE_MAX/2) for every level and every
max_workers ∈ {0,1,8,100}. Invalid level at SIZE_MAX/2 → 0.
 saturating arithmetic (`lzm_sat_add/mul`, `__int128` scaled terms in
`lzmesh_enc.c`) holds; no code fix needed. Pinned in
`test_api_contract:t_scratch_ex` ★overflow-edge leg (monotonic +
saturates at (size_t)-1/2).

Sweep note (not overflow): a 27-point sweep 1…SIZE_MAX/2 shows two
mid-range dips, both calibrated-bound shape rather than wrap —
E05 at 2MiB+1 (38403344→34214007: the exact-2MiB poolwin+h6 spike term
applies only at cl==2MiB, by construction) and E09 at 8MiB
(190043723→119998329: cls9 geometry switch at the MT threshold changes
modeled simultaneous builds 8→4). The bound is per-shape calibrated
(not a monotone contract; existing `t_scratch_ex` comment already
disclaims monotonicity in the stepwise region). No fix: at the
required overflow points (the item's criterion) the bound is monotone
and saturated. Coverage of the E09 8MiB step rests on the ramBound2
fb=0 gate evidence, not re-measured here.

## 5. 4GiB+1 ENCODE (item 10-partial)

Input generated streaming to a scratch file (no 2 RAM copies): N =
4294967297 (4GiB+1), zeros [0, N−1MiB), xorshift64 random tail 1MiB.
Gen FNV-1a64 `ddda2aa6aae7bbc2`, gen time 6.19s (release harness).

| Leg | Result | Time |
|---|---|---|
| Direct `lzmesh_encode`/`_ex`/`_strict` (mmap src, claimed N) | all return **0, dst untouched** — by contract (>0x7FFFFFFF not encodable, §2-C8; refusal before any src read) | instant |
| Streaming encode (W=32MiB, E05, seg 4MiB, file→file) release | enclen=1076325, FNV `df3351b6f44c35c7` | 5.22s |
| Streaming encode **ASan** full 4GiB+1 | identical enclen/FNV, **no ASan report** | 19.30s (whole run 24.75s) |
| ASan 256MiB+1 spot (same shape, full roundtrip in-process) | clean; enclen/FNV match release spot byte-for-byte | enc 1.44s |
| Our buffer decode of the 4GiB+1 stream | **0 instantly** — dst_capacity >0x7FFFFFFF entry gate (§2-D8) | 0.00s |
| Our decode at cap=0x7FFFFFFF into mmap file | returns cap (silent prefix), all-zero prefix FNV-verified over 2147483647 B | 0.30s |
| `lzmesh_decoded_size` on the stream | 4294967297 (walker sums past the gate) | — |
| Apple decode (`oracle_probe dec e05`, DECODE_SIZE=4294967297) | **exit 10 (codec 0) instantly** — Apple entry-gates the same way | 0.08s |
| Apple decode at DECODE_SIZE=2147483647 | exit 0, 2147483647 B written, all-zero verified | 1.22s |
| Apple encode (4GiB+1 stdin) | **exit 10 instantly** — Apple encode refuses >2GiB-ish identically | 1.20s (read 3.0GiB RSS before refusal path) |
| Full cross-decode at 256MiB+1 (both decoders) | ours: FNV `d100ddb8eae7bbc2` == gen FNV; Apple: exit 0, file FNV identical | ours enc 0.34s / dec 0.04s; Apple dec 0.21s |

**Limit statement**: a >2GiB−1 total stream (producible only via the
streaming encode) cannot be buffer-decoded in one call by either
decoder — both entry-gate dst_capacity >0x7FFFFFFF to 0. Correctness
at 4GiB+1 is therefore: stream-encode verified end-to-end under ASan +
release (identical hashes), prefix-decode verified to the DS_MAX cap
in both decoders, and full cross-decode (ours+Apple) verified at
256MiB+1 with identical FNV. Memory: release whole-run peak RSS
≤67MB for gen+stream phases (decode-prefix leg 2.16GiB for the mmap
destination); ASan full run peak RSS 157MB.

## 6. ORACLE RECORD (item 10-partial)

Local oracle (this machine):

| Fact | Value | Source |
|---|---|---|
| Host OS | macOS 27.2.1 (26B131), arm64 | `sw_vers`, `uname -m` |
| Toolchain | Apple clang 21.0.0 (clang-2100.4.1.1), arm64-apple-darwin27.2.0 | `clang --version` |
| Library | `/usr/lib/libcompression.dylib` [arm64e], **dyld-cache resident** (no on-disk file; `ls` → No such file) | `dyld_info` |
| UUID | 0003DDED-DD4E-3A6E-8F6D-949115215149 | `dyld_info -uuid` |
| Source version | 212.41.1 (LC_SOURCE_VERSION), cur-vers 1.0 | `dyld_info -load_commands` |
| Build version | macOS sdk 27.2, minOS 11.0 | LC_BUILD_VERSION |
| Exports | 57 (incl. `compression_decode_buffer`, scratch queries) | `dyld_info -exports` |
| Harness | `port/tests/battery/oracle_probe.c` built `-O2 -ldl` in scratch, dlopens `/usr/lib/libcompression.dylib` (default; `ORACLE_LIB` override) | §5 legs |

Air leg: **BLOCKED (evidence)**. `easy-ssh --remote prescreen run
"sw_vers; …"` → `error: ssh connection to 'MacBookAir' failed` before
any sync (nothing staged on the Air, nothing to clean). Direct ssh:
resolves to 10.0.2.175:22 then `Operation not permitted` (sandbox
network denial in this session; unsandboxed retry denied — approval
prompts disabled). mDNS ping also fails under sandbox
(`cannot resolve MacBookAir.local`). Last-known Air OS from project
records (`EASY-SSH-NOTE.md`, 2026-09-29): macOS 27.0.1, arm64 — same
major as local, not an oldest-OS machine.

Oldest-OS decode leg: **BLOCKED (evidence)**. Available machines:
local 27.2.1 only (Air unreachable, and 27.0.1 regardless). No
macOS VM tooling found (`lima`/`colima`/`qemu-system-aarch64`/
`prlctl`/`VBoxManage` absent; docker client only). No old-OS decode
evidence is claimed; the leg needs an old-macOS host/VM or an
unsandboxed session that can reach the Air.

## Gates

- `make test BUILDDIR=<scratch>` final: exit 0, ROOT-TEST-GREEN,
  PASS 2201 / FAIL 0 / SKIP 0 (137s).
- Census-subset plen+hash vs tip for the §2-D5 encoder change:
  108/108 identical (§3, current-vs-tip row).
- New/changed tests run individually green during development:
  test_api_contract (227), test_ramapi (546), test_ramstagediv (41),
  test_api_prefix (13), test_m19_cli_cap (16/16 with CLI, exit 1 loud
  without), test_p6_mcopy, test_p6_u35acc.

AUDITDONE skip=1to0 docmapped=57clauses clamp13diffs-parent0 bound_sat=SIZE_MAX/2 4gib_stream_ok_asandelegatedecgate oracle_local_recorded air=BLOCKED-sandbox

