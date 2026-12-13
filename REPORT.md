# DSMAX — DS_MAX crafted-header parity (item 2), overlap-refusal parity (item 11), bound-saturation parity + expansion hill-climb (item 12)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/dsmax/wt/r`, branch
  `lanes/dsmax` off `2e243bed8`. Scratch:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/dsmax/tmp-api-tmp/`
  (`work/`: probe source + `matrix.tsv`/`matrix2.tsv`, `bounds.txt`,
  `climb.log`, tip/final libs; sources in `port/src`, tests in
  `port/tests/unit`).
- Harness: fork-isolated probe (`work/dsmax_probe.c`) linked against
  ours and `dlopen("/usr/lib/libcompression.dylib")` Apple
  (`compression_encode_buffer`/`compression_decode_buffer`, selector
  `0xE05` for matrix rows). Per case per lib a child runs one call
  with `dst` prefilled `0xA5` (512B window; guard-page cases use a
  128B window ending at `PROT_NONE`), reports return + sentinel-diff
  bitmap/hash over a pipe; parent records faults by signal. PASS
  (item 2): returns equal AND ours writes ⊆ Apple writes.

## Result (numbers first)

- Item 2: **24/24 cases return-equal; writes equal on 23, strict
  subset on 1** (truncated-RAW pin below). No wrap acceptance.
  Gate decomposition pinned identically in both libs (below).
- Item 11: adjacent + zero-len rows **return-equal with identical
  write bitmaps** on every entry. Scratch-overlap rows: ours
  refuses 0 untouched (documented protection; Apple proceeds under
  `__restrict` UB). One non-UB mismatch found and **fixed**: zero
  `dst_capacity` carved workspace over scratch in ours (commit
  `34c98000b`); post-fix rows match Apple exactly (ret 0, 0 writes).
- Item 12: compat scratch sizes **bit-identical** to Apple at
  E00/E01/E05/E09 (323468 / 1372044 / 1388428 / 8728460; decode
  65536). `_ex` monotone + saturates at `SIZE_MAX/2` on the brief's
  n-sequence at all levels/workers. **0 bound violations** in the
  expansion hill-climb (max plen/n reported per cell below);
  `plen_ours <= plen_apple` on every climbed best input.
- Gates: census-subset plen tip==final on 12/12 cells; `make test`
  ROOT-TEST-GREEN (incl. new `test_dsmax` 28/28; 6 cap0 pins fail
  on tip); ASan+UBSan spot clean.

## Item 2 — DS_MAX crafted headers (decode unless noted)

Streams are headers-only/truncated-payload crafted framing (RAW:
tag+u32 ds+payload-present; COMP: tag+u32 ds+bo9/fo9+10B zero body).
`w` = sentinel-diff byte count in dst window.

| case | ours ret/w | Apple ret/w | verdict |
|---|---|---|---|
| RAW ds=0x7FFFFFFF cap64 pay64 | 64/64 | 64/64 | PASS eq (prefix; gate is `>MAX`) |
| RAW ds=0x7FFFFFFF cap32 pay64 | 32/32 | 32/32 | PASS eq |
| RAW ds=0x80000000 cap64 | 0/0 | 0/0 | PASS (per-chunk reject) |
| RAW ds=0xFFFFFFFF cap64 | 0/0 | 0/0 | PASS |
| RAW ds=1000 cap64 | 64/64 | 64/64 | PASS eq |
| COMP ds=0x7FFFFFFF cap64 | 0/0 | 0/0 | PASS (replay reject, both) |
| COMP ds=0x80000000 cap64 | 0/0 | 0/0 | PASS |
| COMP ds=0xFFFFFFFF cap64 | 0/0 | 0/0 | PASS |
| COMP 2x ds=MAX cap64 | 0/0 | 0/0 | PASS |
| COMP 3x ds=MAX cap64 | 0/0 | 0/0 | PASS |
| COMP sum=2^32+16 cap64 | 0/0 | 0/0 | PASS (no sum gate) |
| COMP sum=2^32-16 cap64 | 0/0 | 0/0 | PASS |
| RAW2 MAX+MAX trunc64 cap64 | 64/64 | 64/64 | PASS eq (cap-stop chunk 1) |
| RAW2 sum=2^32-16 trunc64 | 64/64 | 64/64 | PASS eq |
| RAW ds=0 | 0/0 | 0/0 | PASS |
| RAW ds=100 pay10 trunc cap64 | 0/0 | 0/10 | PASS-subset; pin WRITE-ON-TRUNC* |
| guard dst_cap=0x7FFFFFFF (valid 16B stream) | 16/16 | 16/16 | PASS eq (entry gate `>MAX`) |
| guard dst_cap=0x80000000 | 0/0 | 0/0 | PASS (entry reject untouched) |
| guard dst_cap=SIZE_MAX | 0/0 | 0/0 | PASS |
| guard src_size=0x80000000 (real 22B) | 0/0 | 0/0 | PASS |
| guard src_size=SIZE_MAX | 0/0 | 0/0 | PASS |
| encode claim n=0x80000000 (real 64B guard) | 0/0 | 0/0 | PASS |
| encode claim n=SIZE_MAX | 0/0 | 0/0 | PASS |
| encode claim n=2^32+1 | 0/0 | 0/0 | PASS |

\* WRITE-ON-TRUNC pin: on a truncated RAW payload Apple copies the
available prefix (10B) into dst before returning 0; ours checks the
needed prefix is present and rejects with dst untouched. Returns
equal; ours writes ⊆ Apple writes, so item-2 PASS holds. Documented
divergence, no fix (changing error-path writes is out of this item's
MUST-FIX scope; header already permits partial prefixes on failure).

`lzmesh_decoded_size` (ours-only; Apple exposes no walker), same
crafted streams:

| stream | value | note |
|---|---|---|
| RAW ds=16 valid | 16 | |
| RAW ds=MAX pay64 trunc | 0 | payload-present check |
| COMP ds=MAX | 2147483647 | exact |
| COMP 2xMAX | 4294967294 | exact, >DS_MAX reported |
| COMP sum 2^32+16 | 4294967312 | no 32-bit wrap |
| COMP sum 2^32-16 | 4294967280 | exact |
| COMP 1000xMAX (19001B stream) | 2147483647000 | ~2^41 exact |
| COMP ds=MAX+1 | 0 | per-chunk gate |

**Gate pinning (which total is gated):** three distinct gates, all
32-bit `> 0x7FFFFFFF` (strict), identical in ours and Apple where
comparable — (1) entry: `src_size` and `dst_capacity` each vs
DS_MAX, reject 0 before dst touched (guard rows above; ours
`lzmesh_decode_impl` in `../port/src/lzmesh_dec.c`); (2) per-block:
declared `ds==0 || ds>DS_MAX` rejects (RAW rows pin the boundary
exactly; COMP zero-body rows reject in replay on both libs so the
boundary is pinned via RAW + shared code shape);
(3) **no sum gate**: decode cap-stops at `dst_capacity` (multi-chunk
sums past DS_MAX/2^32 behave as prefix copies in both libs), and the
walker accumulates in checked 64-bit `size_t` (overflow → 0; a
2^64 sum is unreachable: entry gate caps `src_size`, and per-chunk
gate + minimum block sizes cap the chunk count far below the
2^33 chunks a wrap would need). No wrap acceptance anywhere; no
MUST-FIX in item 2. Header wording corrected to state this
decomposition (`34c98000b`).

## Item 11 — overlap parity matrix

Geometry: arena placement; `eq` scratch==other start, `ov1`
scratch starts at other's last byte, `adj` scratch starts at other
end, `in` scratch starts 8B inside other, `zero` other length 0 with
scratch==other, `null` scratch NULL (or dst NULL for srcXdst rows).
Entries: enc-legacy/ex/ex-under/strict, dec-legacy/strict (strict
and ex-under have no Apple analogue — ours-only pins). Scratch
ranges use each lib's implied size (ours compat/`scap`; Apple
queried size). `w` = sentinel diffs in the dst window.

Scratch∩src and scratch∩dst (decode rows use a 60B-class encoded
stream as src):

| case | ours ret/w | Apple ret/w | verdict |
|---|---|---|---|
| enc_leg scrXsrc eq | 0/0 | 60/60 | REFUSE-pin (Apple under __restrict UB) |
| enc_leg scrXsrc ov1 | 0/0 | 60/60 | REFUSE-pin |
| enc_leg scrXsrc adj | 60/60 | 60/60 | PARITY eq bitmap |
| enc_leg scrXsrc in | 0/0 | 60/60 | REFUSE-pin |
| enc_leg scrXsrc zero | 1/1 | 1/1 | PARITY (empty encode) |
| enc_leg scrXsrc null | 60/60 | 60/60 | PARITY |
| enc_leg scrXdst eq | 0/0 | 6/288 | REFUSE-pin (Apple garbage ret) |
| enc_leg scrXdst ov1 | 0/0 | 60/60 | REFUSE-pin |
| enc_leg scrXdst adj | 60/60 | 60/60 | PARITY eq |
| enc_leg scrXdst in | 0/0 | 60/320 | REFUSE-pin |
| enc_leg scrXdst zero (cap0) | 0/176 → 0/0 post-fix | 0/0 | **FIXED** (`34c98000b`) |
| enc_leg scrXdst null | 60/60 | 60/60 | PARITY |
| enc_ex scrXsrc eq | 0/0 | 60/60 | REFUSE-pin |
| enc_ex scrXsrc adj | 60/60 | 60/60 | PARITY eq |
| enc_ex scrXsrc in | 0/0 | 60/60 | REFUSE-pin |
| enc_ex-under scrXsrc eq | 60/60 | n/a | ignored-scratch pin* |
| enc_ex-under scrXdst adj | 60/60 | n/a | ignored-scratch pin |
| enc_strict scrXsrc eq/ov1 | 0/0 | n/a | REFUSE-pin |
| enc_strict scrXsrc adj | 60/60 | n/a | accept-pin |
| enc_strict scrXsrc zero | 1/1 | n/a | accept-pin |
| enc_strict scrXdst eq | 0/0 | n/a | REFUSE-pin |
| enc_strict scrXdst adj | 60/60 | n/a | accept-pin |
| dec_leg scrXsrc eq | 0/0 | 0/1 | REFUSE-pin (ret eq, SUB) |
| dec_leg scrXsrc ov1 | 0/0 | 64/64 | REFUSE-pin |
| dec_leg scrXsrc adj | 64/64 | 64/64 | PARITY eq |
| dec_leg scrXsrc zero | 0/0 | 0/0 | PARITY |
| dec_leg scrXdst eq | 0/0 | 0/160 | REFUSE-pin (ret eq, SUB) |
| dec_leg scrXdst ov1 | 0/0 | 64/64 | REFUSE-pin |
| dec_leg scrXdst adj | 64/64 | 64/64 | PARITY eq |
| dec_leg scrXdst zero (cap0) | 0/176 → 0/0 post-fix | 0/0 | **FIXED** |
| dec_strict scrXsrc eq / scrXdst eq | 0/0 | n/a | REFUSE-pin |
| dec_strict scrXsrc adj | 64/64 | n/a | accept-pin |

\* The first probe build misrouted entry 5 as decode (encoded the
encoded stream, ret 66); corrected probe shows ret 60 with bitmap
identical to legacy/exact (undersized scratch ignored wholesale,
bytes == NULL-scratch call, per header contract).

src∩dst (in-place; documented UB both sides — parity recorded,
not required):

| case | ours ret/w | Apple ret/w | verdict |
|---|---|---|---|
| enc eq / ov1 / adj / in | 60/60-64 | 60/60-64 | PARITY (identical bitmaps) |
| enc zero (n=0, dst==src) | 1/1 | 1/1 | PARITY |
| enc dst NULL cap512 | 0/0 | FAULT SIGSEGV | PIN (pre-documented) |
| dec eq / ov1 / in | 0/64 | 0/64 | PARITY (same bitmap) |
| dec adj | 64/64 | 64/64 | PARITY eq |
| dec zero | 0/0 | 0/0 | PARITY |
| dec dst NULL cap512 | 0/0 | FAULT SIGSEGV | PIN |

Overflow-refusal rows (ours-only; fake/wrapped ranges must refuse
before any deref):

| case | ours ret/w | verdict |
|---|---|---|
| dec_strict scratch@SIZE_MAX-32 scap=65536 (wraps) | 0/0 | refuse-pin |
| enc_strict dst_cap=SIZE_MAX claim | 0/0 | refuse-pin |
| enc_leg dst_cap=SIZE_MAX claim + real scratch | 0/0 | refuse-pin |
| dec_strict dst_cap=SIZE_MAX claim | 0/0 | refuse-pin |
| enc_ex-under dst_cap=SIZE_MAX claim | 60/60 | ignored-scratch (no range check by design; writes stay in real dst) |

Streaming (ours-only; no Apple analogue):

| case | ours | verdict |
|---|---|---|
| update dst∈ctx / src∈ctx / dst∩src ov1 / finish dst∈ctx | -1, ERR_ARG(2), w0 | refuse-pin |
| update dst∩src adjacent | accept, consumed=64 | accept-pin |
| update dst==src zero-len src | accept, consumed=0 | accept-pin |
| update clean | accept, consumed=16 | control |

**ptr+len overflow audit:** both refusal helpers
(`lzm_ranges_overlap` in `../port/src/lzmesh_enc.c`,
`lz_ranges_overlap` in `../port/src/lzmesh_dec.c`) convert to
`uintptr_t`, add lengths, and treat a wrapped end (`ae<as` or
`be<bs`) as overlap (refuse). No raw pointer arithmetic in any
refusal comparison; streaming reuses the same helper. Rows above
exercise wrapped scratch pointers and wrapped dst_cap claims on
strict + legacy entries — all refuse 0 untouched. No fix needed.

**Decisions pinned:** (1) adjacent and zero-length ranges never
overlap (already the helper semantics; now regression-pinned in
`test_dsmax.c`). (2) Scratch-overlap refusal stays ours-only
protection: Apple proceeds under its `__restrict` contract
(sometimes with garbage output); ours writes ∅ ⊆ Apple's in every
refusal row. (3) Zero `dst_capacity` now returns 0 before scratch
activation on all five entries (was: legacy/strict carved the
workspace over a scratch==dst buffer). (4) src∩dst remains
documented UB; observed parity recorded above.

## Item 12 — bound parity + saturation + expansion search

API mapping (from the SDK `compression.h`): Apple exposes only
level-keyed scratch queries
(`compression_encode_scratch_buffer_size(algo)`,
`compression_decode_scratch_buffer_size(algo)`) — no n-dependent
bound and no output-size bound. Ours analogues:
`lzmesh_encode_scratch_size(level)` ↔ Apple encode query (decoded
analogue: ours is level-less `lzmesh_decode_scratch_size(void)`);
`lzmesh_encode_scratch_size_ex(n, level, workers)` has **no Apple
analogue** (ours-only extension, pinned by monotonicity +
no-wrap + saturation assertions below). There is likewise no
Apple output-bound query; the output sizing rule asserted in the
climb is the documented header rule `n + n/8 + 4096`.

Compat/query parity (bit-for-bit):

| selector | ours enc scratch | Apple enc scratch | Apple dec scratch | ours dec scratch |
|---|---|---|---|---|
| 0xE00 | 323468 | 323468 | 65536 | 65536 (level-less) |
| 0xE01 | 1372044 | 1372044 | 65536 | 65536 |
| 0xE05 | 1388428 | 1388428 | 65536 | 65536 |
| 0xE09 | 8728460 | 8728460 | 65536 | 65536 |
| 0/1/5/9, 0xE02, -1 | 0 | 0 | 0 | 65536 (no selector arg) |

`_ex` ours-only pins (workers 0/1/8 all checked; table shows w=0):
monotonic non-decreasing over the brief sequence at every
level/worker; saturates at exactly `SIZE_MAX/2` =
9223372036854775807 for n ∈ {SIZE_MAX/2, SIZE_MAX-1, SIZE_MAX};
never wraps to a small value (max over the sequence == the
saturation value in all 12 level×worker series).

| n | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| 0 | 4096 | 4096 | 4096 | 4096 |
| 1 | 1407985 | 1416423 | 9373242 | 9980753 |
| 65536 | 1407985 | 10273708 | 10273708 | 10273708 |
| 2^31-1 | 2271228392 | 15850849379 | 25981751391 | 9609400341 |
| 2^31 | 2271228394 | 15850849388 | 25981751404 | 9609400346 |
| 2^32 | 4542382392 | 31665991870 | 51971672254 | 19209082087 |
| 2^32+1 | 4542382393 | 31665991877 | 51971672265 | 19209082091 |
| SIZE_MAX/2 | 9223372036854775807 | 9223372036854775807 | 9223372036854775807 | 9223372036854775807 |
| SIZE_MAX-1 | 9223372036854775807 | 9223372036854775807 | 9223372036854775807 | 9223372036854775807 |
| SIZE_MAX | 9223372036854775807 | 9223372036854775807 | 9223372036854775807 | 9223372036854775807 |

(The identical E01/E05/E09 values at 65536 are the small-input
keep-best max-of-levels term, not a copy defect.)

Saturation decision: Apple has no n-input query, so there is no
Apple saturation convention to match; ours saturates at
`SIZE_MAX/2` (not `SIZE_MAX`, not 0) via the `lzm_sat_*` helpers.
Pinned here + in `test_api_contract.c` (edge list extended to
SIZE_MAX-1/SIZE_MAX) and now documented in `lzmesh.h`. No code
change needed (incl. the `lzm_chunked_bound` `(n+chunk-1)` term:
at n=SIZE_MAX the saturating staging term dominates and the
result stays `SIZE_MAX/2` — verified empirically above).

Expansion hill-climb: seeds = uniform random, alphabet-4 random,
word text, periodic-64KiB+1% flips, zero/random blocks; mutations
(byte flips, slice copies, run fills), keep-if-larger, 4005 evals
per main-run cell; the six top-up cells ran at a 65s-per-invocation
budget (260s wall total, ≤420s), truncated only by that budget at
1337–4005 evals per cell (see note + `climb_top2.log`).
Asserted every eval: `plen <= n + n/8 + 4096` (documented sizing
rule). Result: **viol=0 on every eval**; the maximizer at every
cell is uniform-random input at plen = n+6 (single RAW block +
END; mutations never beat pure random, seedkind=0 everywhere);
Apple plen on ours' best input equals ours exactly at every cell.

| n | levels | ours_best | Apple best-input | plen/n |
|---|---|---|---|---|
| 262143 | E00/E01/E05/E09 | 262149 | 262149 | 1.00002 |
| 262144 | E00/E01/E05/E09 | 262150 | 262150 | 1.00002 |
| 262145 | E00/E01/E05/E09 | 262151 | 262151 | 1.00002 |
| 2097151 | E00/E01/E05/E09 | 2097157 | 2097157 | 1.00000 |
| 2097152 | E00/E01/E05/E09 | 2097158 | 2097158 | 1.00000 |
| 2097153 | E00/E01/E05/E09 top-up | 2097159 | 2097159 | 1.00000 |

Note: the first climb run (tip binary, heap caps >> plen) covered
18/24 cells inside its 900s budget; a top-up on the final tree
(`climb_top2.log`, seed 0xD5AA as main) covers the remaining 6
cells — 2097152 E05/E09 (1768/2983 evals) and 2097153 E00/E01/E05/E09
(4005/4005/1337/3553 evals) — all viol=0, seedkind=0, best n+6.
The cap0 fix cannot affect climb plen (all climb calls use
cap0=false capacities n+n/8+1MiB); census-subset plen identity
(below) proves it.

## Fix shipped (commit `34c98000b`)

Zero `dst_capacity` returns 0 before workspace activation in
`lzmesh_encode`, `lzmesh_encode_ex`, `lzmesh_encode_strict`
(`port/src/lzmesh_enc.c`) and `lzmesh_decode`,
`lzmesh_decode_strict` (`port/src/lzmesh_dec.c`). Return values
unchanged (already 0); only the scratch side effect is removed,
matching Apple (ret 0, buffer untouched). `port/include/lzmesh.h`
documents the zero-cap rule, the DS_MAX gate decomposition, and
`_ex` saturation. Regression pins: new `port/tests/unit/test_dsmax.c`
(28 checks, incl. 6 cap0 checks that fail on tip) and the extended
overflow-edge list in `port/tests/unit/test_api_contract.c`.
No encoder/decoder byte changes for any nonzero-capacity call.
No bound-term changes (no bound violation found).

## Gates (final tree `34c98000b`)

- Census-subset plen vs tip (`port_cli enc`, bench corpus):
  **12/12 identical** (mixed-128k: 87874/32703/32703/32703;
  text-256k: 138250/81816/79250/78734; zeros-64k: 79/27/27/27 for
  e00/e01/e05/e09). Bound-only documentation + cap0-only code
  change: zero plen drift, as required.
- `make test` (root, `BUILDDIR` in scratch): **ROOT-TEST-GREEN**,
  rc=0, 0 FAIL lines across the 70-file unit suite incl.
  test_dsmax 28/28 and CLI smoke.
- ASan+UBSan spot: `test_dsmax` rebuilt with
  `-fsanitize=address,undefined -fno-sanitize-recover=all`
  (lib sources in-binary): **28/28 pass, rc=0, no reports**.
- Matrix diff tip→final (probe rerun): exactly 2 rows change
  (enc/dec scrXdst_zero: 176 scratch-carve writes → 0), all other
  139 rows identical.

## Files changed

- `port/src/lzmesh_enc.c`, `port/src/lzmesh_dec.c`: cap0 early
  returns (5 entries).
- `port/include/lzmesh.h`: zero-cap rule, DS_MAX decomposition,
  `_ex` saturation docs.
- `port/tests/unit/test_dsmax.c` (new), `port/tests/unit/test_api_contract.c`
  (edge list).
- This `REPORT.md`. Probe/harness/results stay in scratch
  (`work/matrix.tsv`, `matrix2.tsv`, `bounds.txt`, `climb.log`,
  `climb_top.log`, `climb_top2.log`, `dsmax_probe.c`).

DSMAXDONE item2=parity24/24 item11=parity+cap0fix item12=boundparity+climb0viol gates=census12/12+maketest+ASan
