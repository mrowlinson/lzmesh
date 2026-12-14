# invar2 — B3 invariance rerun ≥16MiB, B4 parallel-scan determinism, B8 16MiB monotonicity

Base tip `509218121` (Merge pmine; fast-forwarded from `ccf08c78d` on
`lanes/invar2` per BRIEF2. pmine diff = REPORT + meas-only py, no encoder
change — `git diff --stat ccf08c78d 509218121` = 4 files, 0 codec).
Scratch (harness+generators+evidence):
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/invar2/tmp-api-tmp/work/`
(`src/inv2.c` modes workers/caps/prefill/farseq/pert/prefixcaps/tsancmp/
stream4g/walksize/plenall; `src/gen.c`; perturbed encoder copy
`src/enc_pert.c` via `src/mkpert.py` — diff vs `port/src/lzmesh_enc.c`
is only seg-entry usleep/yield + loop yield + `LZMESH_B4_SEG` override,
11 diff lines; binaries `bin/inv2-rel|inv2-pert|inv2-tsan|inv2-asan|
plen-rel`; evidence `ev/*.tsv|log|*-analysis.txt`).

**Verdict: all items CLEAN. No codec divergence found, no fix applied**
(`git diff HEAD -- port/src port/include` = 0 lines at final).
Three scratch-harness/analyzer bugs were found and fixed in scratch
only (caps plen-row routing, prefix plenmap key, stream4g RNG word
carry — each initially masqueraded as a codec failure; details per item).

Corpus: synthetic sizes 16777215/16777216/16777217/67108864 ×
{rand, text, per4096, poolper} + tie/straddle 20971520 + nearraw×3.
Real inputs: manifest corpus paths in `FRESHHOLD-MANIFEST.tsv` /
`HOLDOUT2-MANIFEST.tsv` do not exist in this environment (checked);
used local real Mach-O from the same Xcode tree the manifests point to:
`real-xcresulttool.bin` = whole `/Applications/Xcode.app/.../usr/bin/
xcresulttool`, 22433824 B, sha256 `092c62e5…24071f7`;
`real-clang24m.bin` = first 25165824 B of toolchain `clang` (119M),
sha256 `194003c3…1fff9`. Census-subset: 18-file regenerable subset
(`subset/`, mirrors `scaling/gen_subset.py` shapes), 72 cells.

## B3 — invariance rerun at post-fixlarge tip

### Workers {default(0),1,4,8,10} — CLEAN (72 cells, 360 encodes)

`inv2 workers` at bound cap, levels {e00,e01,e05,e09}, roundtrip on
every encode. sha256+plen identical across all 5 worker settings in
every cell (`WORKERS cells=72 fails=0`, rc=0). Canonical (w0) plen:

| file | e00 | e01 | e05 | e09 |
|---|---|---|---|---|
| rand-16777215 | 16777221 | 16777221 | 16777221 | 16777221 |
| rand-16777216 | 16777222 | 16777222 | 16777222 | 16777222 |
| rand-16777217 | 16777223 | 16777223 | 16777223 | 16777223 |
| rand-67108864 | 67108870 | 67108870 | 67108870 | 67108870 |
| text-16777215 | 8670761 | 4086701 | 3974750 | 3964193 |
| text-16777216 | 8670761 | 4086701 | 3974750 | 3964193 |
| text-16777217 | 8670762 | 4086697 | 3974745 | 3964189 |
| text-67108864 | 34685026 | 16346343 | 15905015 | 15861676 |
| per4096-16777215 | 16767549 | 4139 | 4139 | 4139 |
| per4096-16777216 | 16767550 | 4139 | 4139 | 4139 |
| per4096-16777217 | 16767551 | 4139 | 4139 | 4139 |
| per4096-67108864 | 67070027 | 4139 | 4139 | 4139 |
| poolper-16777215 | 16777221 | 486642 | 486642 | 486671 |
| poolper-16777216 | 16777222 | 482574 | 482574 | 482574 |
| poolper-16777217 | 16777223 | 478503 | 478503 | 478503 |
| poolper-67108864 | 67108870 | 541126 | 541126 | 541126 |
| real-xcresulttool (22433824 B) | 15979120 | 5357983 | 4754294 | 4754294 |
| real-clang24m (25165824 B) | 20954847 | 11169574 | 9612042 | 9612042 |

### Caps {plen-1, plen, plen+1, bound} — CLEAN (72 cells)

`inv2 caps` (canary guard past cap on every row). At cap ∈
{plen, plen+1, bound}: canonical bytes + roundtrip in 72/72 cells
(`CAPS cells=72 fails=0`), guard breaches 0. At plen-1: 71/72 clean
0 (dst untouched), 1 valid smaller-leg success:
`text-16777215 e05 cap=3974749 ret=3964193 rt=1` — sha
`7ce280e4…cc65` is byte-identical to the same input's e09 canonical
encode (verified against its plen row). This is the documented
below-plen class (header: byte-identity vs bound guaranteed only for
cap ≥ canonical plen); roundtrip valid, no divergence.

### Prefill {00, FF} — CLEAN (168 rows)

`inv2 prefill`: exact-query scratch prefilled 0x00/0xFF, levels
{e01,e05,e09}, `encode_ex` + `encode_strict` + decoder (prefilled
scratch and dst), on the 12 synthetic 16MiB±1 files + both reals.
`PREFILL rows=144 fails=0` (synthetic) + `rows=24 fails=0` (reals):
every ret/sha identical to the NULL-scratch reference, strict at
exact query succeeded everywhere (real scrq 304–317 MB), decoder
roundtrips all ok.

### TSan w8 subset — CLEAN

`inv2-tsan tsancmp` on straddle-20971520 (cls8), text-16777216 (cls3),
poolper-16777216 (cls7): sequential w1 refs, then 4 caller threads ×
6 cells (e05/e09) at w8. **183.8s, rc=0, 0 ThreadSanitizer reports**
(`TSAN_OPTIONS=halt_on_error=1:exitcode=99`), `TSANDONE fails=0`,
all 24 thread cells byte-identical to w1 refs (refs match the release
workers hashes above).

### 4GiB+1 streaming — CLEAN (release leg + ASan spot)

`inv2 stream4g` W=1048576, total=4294967297 (4GiB+1 zeros + 1MiB+1
random tail), e05:

| feed | outlen | sha256 | err/done |
|---|---|---|---|
| 1048576 | 1269722 | de4145ef…d7684 | 0/1 |
| 65536 | 1269722 | de4145ef…d7684 | 0/1 |
| 1048577 (odd, after harness RNG-carry fix) | 1269722 | de4145ef…d7684 | 0/1 |

Saved 1MiB-feed stream: `walksize` decoded=4294967297 (== total),
file sha256 == reported hash. First odd-feed run differed
(sha 569ee7a5…, same outlen) — root-caused to the harness: its random
tail discarded partial RNG words at chunk ends, so the *input*
differed by feed. After carrying RNG state across chunks in the
harness, all feeds hash-identical. ASan/UBSan spot at total
67108865 (64MiB+1): ASan hash == release hash
(`e143bc5f…95c35`), 0 sanitizer reports — 4GiB leg is release-only
by the brief's allowance, with ASan proven on the same pattern here
and in the merged invariance lane. ASan census-subset plenall:
72/72 identical to release, 0 reports.

## B4 — parallel far-repeat scan determinism under perturbation — CLEAN

Code fact (inspected): `lzmesh_mt_far_repeat` (port/src/lzmesh_enc.c)
collects per-segment sampled hits in worker threads, joins all
threads, then merges segments **sequentially in segment-index order**
into the run/verdict state machine (same transition rules as
`_seq`). The reduction therefore cannot depend on thread completion
order; `maxlag` is a max over the same ordered event stream. No
schedule-dependent winner exists by construction — legs below prove
it empirically under injected perturbation.

Engagement (LZMESH_R11_TIME route probe): straddle e01/e05/e09 =
cls8, real-xcresulttool e05 = cls8, real-clang24m e01/e05 = cls8 —
cls8 is assigned only from `lzmesh_mt_far_repeat` verdict 1
(lzmesh_enc.c:4942), so the parallel scan (n ≥ 8MiB) genuinely ran.
rand-16777216 e05 = cls0 fallthrough: scan ran, verdict 0.
tie-20971520 e05 = cls7 (pool detector preempts; far_repeat not
called — control row only, stated honestly).

### Farseq sweep (perturbed build) — `FARSEQ cells=8 fails=0`

`inv2-pert farseq` per cell: sequential ref (LZMESH_FXL_FARSEQ=1),
parallel default, and forced segment counts {1,2,3,4,5,8}
(LZMESH_B4_SEG, scratch copy only). All 8 settings byte-identical
in every cell:

| cell | plen | cell | plen |
|---|---|---|---|
| rand-16777216 e05 | 16777222 | straddle-20971520 e05 | 20931908 |
| real-clang24m e01 | 11169574 | straddle-20971520 e09 | 20931908 |
| real-clang24m e05 | 9612042 | straddle-20971520 e01 | 20935748 |
| real-xcresulttool e05 | 4754294 | tie-20971520 e05 (cls7 ctrl) | 20802373 |

Straddle copies are centred on the 8-partition boundaries, so the
seg sweep also varies which segment owns each repeat hit.

### Perturbation ×1000 (injected usleep/yield in scan workers) — mism=0

`inv2-pert pert <file> e05 1000 8` (seg-entry counter-varied
usleep ≤2ms + sched_yield, loop yields every 64KiB positions):

| file (route) | iters | mism | plen | wall |
|---|---|---|---|---|
| rand-16777216 (cls0, verdict 0) | 1000 | 0 | 16777222 | 29.9s |
| straddle-20971520 (cls8) | 1000 | 0 | 20931908 | 198.7s |
| real-clang24m (cls8) | 1000 | 0 | 9612042 | 577.3s |

sha256 identical every iteration in all legs (0 PERTFAIL rows);
hashes equal the release workers/farseq canonical hashes. No fix
needed; no deterministic-reduction change made.

## B8 — 16MiB threshold monotonicity — CLEAN

`inv2 prefixcaps <16777217 file> 16777215 16777216 16777217 -- e01
e05 e09`: per (file, n, level) bound plen + caps {plen-1, plen,
bound} with guard canary and roundtrip. Encode prefixes are exact
(`src[0..n)` of one file). Combined verdict:
`CAPS cells=45 fails=0`, `PREFIX groups=45 capfails=0 mono_fails=0`
rc=0 — i.e. whenever the plen-cap encode at n succeeds canonical,
the same holds at n−1 (and plen−1 is clean-zero or a valid smaller
leg, below). No threshold-crossing non-monotonicity at 16MiB±1.

| file | n | e01 | e05 | e09 |
|---|---|---|---|---|
| rand-16777217 | 16777215 | 16777221 | 16777221 | 16777221 |
| rand-16777217 | 16777216 | 16777222 | 16777222 | 16777222 |
| rand-16777217 | 16777217 | 16777223 | 16777223 | 16777223 |
| text-16777217 | 16777215 | 4086701 | 3974750 | 3964193 |
| text-16777217 | 16777216 | 4086701 | 3974750 | 3964193 |
| text-16777217 | 16777217 | 4086697 | 3974745 | 3964189 |
| per4096-16777217 | 16777215–16777217 | 4139 | 4139 | 4139 |
| poolper-16777217 | 16777215 | 478498 | 478498 | 478498 |
| poolper-16777217 | 16777216 | 478497 | 478497 | 478497 |
| poolper-16777217 | 16777217 | 478503 | 478503 | 478503 |
| b8-nearraw-16777217 | 16777215 | 16776378 | 16777013 | 16776988 |
| b8-nearraw-16777217 | 16777216 | 16776379 | 16777014 | 16776989 |
| b8-nearraw-16777217 | 16777217 | 16776385 | 16777020 | 16776995 |

plen-1 outcomes across the 45 groups: 44 clean 0 (dst untouched,
guard ok), 1 smaller-leg success — `text@n=16777215 e05
ret=3964193 rt=1`, byte-identical to that prefix's e09 canonical
(same documented class as B3 caps). No invalid success anywhere.

Near-raw tight-cap cells (≥16MiB, routes2 rule at new sizes):
`inv2 caps` on b8-nearraw{64,16,256}-16777217 (zero-run per 64KiB
chunk = 64/16/256) × {e00,e01,e05,e09} — `CAPS cells=12 fails=0`:
plen ∈ {16777223 (raw-form lanes), 16776385, 16777020, 16776995,
16732143, 16724995, 16768695}; every plen-1 row is clean 0 with
dst untouched (touched=0) and guard=1. No smaller-leg admission
triggered on near-raw shapes (their canonical form is already the
RAW/near-raw floor); no partial or invalid tight-cap success.

## Gates

| gate | result |
|---|---|
| census-subset plen tip vs final (72 cells, `plen-rel`, subset/) | **diffs=0** (`cmp` identical; tip baseline taken before any lane edit, final rerun after) |
| census2 viols | bed not present in this WT (prior lanes note same); **no codec change in this lane** (`git diff` port/src+include = 0), so tip census status (fixlarge/tsan2 merges: viols=0) is unchanged by construction |
| `make test` (scratch tree copy, WT kept clean) | **GREEN rc=0**, `ROOT-TEST-GREEN`, 2m37.7s; FAIL grep hits = 4 XFAIL + `0 FAIL` lines only; includes `tsan_mt: pass=4` |
| TSan spot | B3 tsancmp w8 clean (above) |
| ASan/UBSan spot | subset plenall diffs=0 vs release; stream64MiB+1 hash-equal; 0 reports |
| codec diff vs tip `509218121` | 0 lines (REPORT.md only) |

Scratch analyzer fixes (evidence tooling only, no WT change):
`analyze.py check_caps` routed plen-kind cap rows as plen-info rows
(all-72-cells false FAIL `plen:missing`); `check_prefix` plenmap key
used the level field as n (crash after correct verdicts). Both fixed
in scratch and reruns are the numbers above.

## Commits

- `cb60c7a5b` invar2: skeleton REPORT.
- This REPORT (final). No merge/push.
