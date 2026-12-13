# archcov — x86-ifdef audit (item 11) + decoder uncovered-branch itemization

Base tip `085e180cb` (lanes/archcov). Scratch/TMPDIR:
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/archcov/tmp-api-tmp/`
only; no installs (SIMDe present via Homebrew but not needed, see §1).
No codec source change: `git diff 085e180cb HEAD -- port/src
port/include` is empty. Commits: `6ed8ca9bd` (replay driver + corpus
+ regression test), this REPORT.

## 1. Item 11 — arch-ifdef census: ZERO x86 lines, CLEAN

Census over `port/src` (lzmesh_dec.c 4067 lines, lzmesh_enc.c 43482,
port_cli.c 255; 47804 total) plus extended patterns over
`port/include`, `port/fuzz`, `port/bench`, `port/tests`:

| pattern | lines in port/src | lines in rest of port/ |
|---|---|---|
| `__x86_64__` / `__i386__` / `_M_X64` / `_M_IX86` / `__amd64__` | 0 | 0 |
| `__SSE__` / `__SSE2/3/SSSE3/SSE4` / `__AVX` | 0 | 0 |
| `immintrin.h` / `emmintrin.h` / `tmmintrin.h` / `smmintrin.h` / `x86intrin.h` | 0 | 0 |
| `_mm*` intrinsics / `__m128` / `__m256` types | 0 | 0 |

Full preprocessor inventory of `port/src` (for the record): dec.c has
9 `#if` + 6 `#ifdef`; enc.c 78 `#if` + 14 `#ifndef` + 1 `#ifdef` —
every arch-relevant guard is one of:

- `__ARM_NEON` (dec.c:96 include guard, 3 lines; enc.c 9 sites,
  400 lines union: 41-42, 6334-6343, 18003-18138, 18168-18170,
  18210-18277, 21633-21715, 27359-27380, 27420-27467, 28102-28103,
  28107-28132). Every NEON block has a scalar fallback in the `#else`
  leg; `-DLZMESH_SCALAR=1` forces scalar at compile time, and off
  `__ARM_NEON` the build defaults to scalar (dec.c:92-100 comment).
  NEON intrinsic lines: 39 (dec.c 1, enc.c 38).
- `__APPLE__` (enc.c: 37-38 sysctl include, 3577-3591, 3606-3607;
  non-Apple legs exist).
- `__BYTE_ORDER__` little/big-endian legs (dec.c 122/131/1372/1488/
  1551; enc.c 732/745) — portable, both legs value-identical.
- `LZMESH_SCALAR` / `LZMESH_RESEARCH` feature gates (not arch).

**SIMDe/execution: not needed and not attempted.** Zero x86-guarded
lines means there is no x86 TU to force-compile. SIMDe is present on
this machine (`brew --prefix simde` → `/opt/homebrew/opt/simde`),
but nothing was fetched or installed. As the scalar-equivalence
half of the item-11 matrix pattern, current-tip vs tip vs
`-DLZMESH_SCALAR=1` builds were compared on 24 cells (12 inputs ×
e05/e09: empty, 1B, zeros-100K, rand-64K, text-200K, sa4-256K,
per251-130K, inc-300K, farrep, runs, sparse-1M, small-257):
plen and sha256 identical in 24/24 cells (`same=True` every row),
decode roundtrips clean except the empty-input CLI quirk below.
The decoder NEON-off outcome (`lz_u3_neon_ok()==0`, dec.c:688) is
additionally covered under a `-DLZMESH_ENABLE_RESEARCH=1` replay
with `LZMESH_SCALAR=1` (False:387 at 688:49; §3 residual A-config).

## 2. Decoder coverage — method and campaign

Same method as encfuzz2 (profile replay + trace-pc-guard feedback),
driver now committed as `port/fuzz/lzmesh_dec_replay.c`. Profile
build: clang `-O1 -fprofile-instr-generate -fcoverage-mapping`
(dec.c + enc.c + replay driver), merged with llvm-profdata,
measured with llvm-cov report/show on `lzmesh_dec.c` (2686 branches,
64 functions at this tip; encfuzz2 measured 2682 at its tip).

Corpus evolution (all ASan+UBSan for fuzz/sweep legs, 0 reports):

| stage | branches | missed | lines | regions |
|---|---|---|---|---|
| seed replay (624 valid + 8 streaming, v1 driver) | 72.67% (1952/2686) | 734 | 85.14% | 78.76% |
| + feedback round 1 (6×300s, 7,978,287 execs) | 81.61% | 494 | 94.20% | 83.82% |
| + feedback round 2 (6×300s, 5,896,758 execs) | 83.28% | 449 | 94.29% | 84.64% |
| + deterministic sweep (7,204,378 execs: every truncation + 5-value single-byte flips over ≤4KiB seeds) | 84.51% | 416 | 94.38% | 85.06% |
| + targeted crafts (§3) + room>ds driver call | 85.48% (full 13,124-file scratch campaign) | 390 | 94.77% | 85.28% |
| **committed corpus (411 files, guard-minimized + force-added crafts)** | **85.29% (2291/2686)** | **395** | **94.77%** | **85.09%** |

Feedback totals: 13,875,045 mutational execs + 7,204,378 sweep
execs ≈ 21.08M, 0 sanitizer reports (one crash in the first 20s
smoke was a mutator memcpy-overlap in the scratch driver itself,
fixed with memmove; not codec). Reproduced from the committed
corpus + committed driver: 85.29% (rebuilt and re-measured).

Streaming (class C source): there is no streaming decode TU —
decode is buffer-only (`lzmesh.h:13`); streaming exists for encode
only. Class-C seeds are streaming-*encode* outputs (8 files: 1-byte
feeds at W=256KiB e01/e05, W=32MiB, segment feeds) plus the driver's
every-prefix truncations (decoded_size at every length ≤8KiB,
decode at every 7th length ≤1KiB), which cover the segment/framing
walker paths a 1-byte-feed decode would take. No class-C branch
remains uncovered.

## 3. Bucket table — every uncovered branch itemized

Bucketing unit: distinct source branch sites from
`llvm-cov show --show-branches=count` (579 distinct sites, 1102
annotations; llvm-cov's summary counts per-instantiation outcomes,
hence 395 summary-missed vs 131 distinct-site outcomes below — every
summary-missed branch is an instantiation of a listed site).
Baseline distinct uncovered was 334 outcomes (311 sites); 203
outcomes were closed by seeds in this lane, all class B/C.

| class | distinct sites | distinct outcomes | status |
|---|---|---|---|
| A unreachable/defensive | 126 | 131 | justified below |
| B error-path reachable from crafted input | 0 | 0 | all hit by seeds |
| C streaming-only state | 0 | 0 | all hit by streaming seeds + prefixes |

Class-B sites closed during the lane (representative): COMP header
ds=0/ds>MAX/bo<9 (dec.c:3884,3887,4042), impl/walker DS_MAX entry
gates + overlap wraps (3820,3821,3923,3929,3941,3978,3997), footer
counts/modes rejects, b1_gate legs (870 lit-mode2, 873 dist-mode2,
883 tok-mode≠0, 899 br_len<3, 904 tok&7==7, 912 L-field FF leg),
c13 d==0 via sb29-wrap dist symbol (328), suffix-bit overruns
(2869,3673), eq lit clamp (2524), match-len wrap leg (2397), decode
pos≥cap operand (1361:22), grouped lit-escape C16 (GRP_SLOT),
grouped match-escape C16 (2589), eq CAPLEG stop (2607), margin
lane-false operands (2798,2799,2801,3112,3113,3115,3328), RAW
ds>DS_MAX (3855,4019), exact-end/no-END and END+trailing framing.

All 126 residual sites are class A, grouped by justification
(sites / outcomes):

1. Internal NULL/argument guards, single-caller stack invariants —
   50 sites / 50 outcomes (193, 224, 746-747, 767, 860, 964,
   1131-1141, 1295-1297, 1361:9, 1400, 1455:9, 1636, 1673, 2145,
   2420-2433 partially, 3032-3034, 3214-3216, 3665, 3923:9). Every
   caller passes stack/array pointers or lanes_parse-built lanes
   (p = bs+starts[k] ≤ bs+payload < bs+bs_len = bs_end, non-NULL).
2. Earlier-gate preconditions — 20 / 20 (228, 254F, 298F, 810, 867,
   885, 899:33, 1185, 1310, 1817, 2148, 2164-2165, 2208, 2258,
   3235, 3827). modes_ok (count0-RAW, reserved modes) runs before
   fetch/b1 in comp_block; impl C4/C5/C6 (bo≥9, bo≤fo, fo<ds) run
   before comp_block (hence b1 ds<4 and fetch bo<9/fo<bo dead);
   counts_ok C8 runs before scratch_ok (tok==0); lanes_parse's own
   cumulative checks precede starts_ok; scatter's sum≠1024 leg
   precedes kraft1024_ok; first_lit_ok precedes the pre-emit read.
3. Replay dispatch-order / margin-pairing invariants — 30 / 35
   (2533, 2730, 2748, 2795, 2873, 2906, 3259-3262, 3320, 3339, 3407,
   3436, 3498-3501, 3534-3623, 3651, 3683). tok_p/lit_p/dist_p are
   NULL exactly for REPEAT modes (fetch invariant), so the ptr legs
   are dead behind the mode checks; margin_ok⇒mleft≥1 and
   margin_ok==0⇒mleft==0 by paired assignments; the grouped-mdead
   operand is behind the mdead==0 outer guard; suffix_bits calls
   are preceded by sb≠0, lane-nonnull and spos+sb≤lane_cbits.
4. Table/arithmetic invariants — 8 / 8 (791, 1267, 1389, 1393,
   1405, 1464F, 1642). Lane-index byte_idx < index_size by the
   index_size formula at ib≤23; scatter tail loop unreachable
   (q0<step and 4·step∣1024); decode_sym_fast byte legs behind the
   pos<cap_bits entry gate and the else-leg recheck; len==0/>maxlen
   impossible under a Kraft-complete scatter; budget m2<m always
   true at call-site constants (maxlen∈{5,10}, margin∈{4,8} ⇒
   8·margin+1−maxlen ≥ 23); meta header reads (33 bits) always fit
   lane0 (cap ≥ 40 bits by region_ok).
5. Loop/accumulation invariants — 5 / 5 (346, 415, 512F, 2220,
   2433). Token loops exit ti==tok_count by construction; rep
   callers pass sel≤3; mc_tail r≥4⇒d≥4 at both callers (d27_dbl
   r=d, d≥8 bulk path); fetch off≤br_len by accumulation;
   suffix_bits cap check behind the callers' identical check.
6. Config / host-width / defensive — 13 / 13 (553, 688F, 2263,
   2289, 2320, 2424, 3238, 3923:35, 3984, 4002, 4026, 4058,
   1455:53). 688: neon_ok()==0 exists only in RESEARCH builds
   (release stub returns 1; covered False:387 under RESEARCH+
   LZMESH_SCALAR=1 replay). 4026/4058: total cannot overflow a
   64-bit size_t (≤2^31/6 blocks × ds≤2^31 ≈ 7.7e17 < 2^64).
   4002: preceding RAW/COMP length checks guarantee pos<src_size.
   553: precondition assert (n≥d at the d27_dbl caller).
   3923:35: an is const 65536 / scap≥65536-gated. 3984: strict-ws
   failure impossible at full scratch by the scratch_ok ceiling
   (header comment, dec.c:3969). 2320/2424/2289: caller guards
   (escape-only / sb≠0-only / fetch-set p). 2263: allocation
   failure only. 1455:53: budget calls always follow bounded reads
   leaving start<cap_bits. 3238: impl cap-stop gives room≥1.

## 4. Seeds, tests, fixes

- `port/fuzz/lzmesh_dec_replay.c` (new): committed replay driver.
- `port/fuzz/corpus/` (new, 411 files, 4.2MB): valid + streaming +
  targeted crafts + hand-built streams + guard-minimized fuzz finds
  (§2 table; generation classes in `corpus/README.md`).
- `port/tests/unit/test_archcov_dec.c` (new, 65 checks): hand-stream
  builder pins (valid, grouped lit/match C16 rejects, CAPLEG stop,
  margin-false decodes), API-edge pins (oversize gates, NULL/wrap
  overlaps, strict overlap), 45 corpus return-value pins at fixed
  1MiB cap. Runs in `make test` (wildcard).
- Fixes: none — no codec defect found. 21.08M ASan/UBSan fuzz/sweep
  execs and all crafted rejects behaved per spec (ret 0, no OOB).

## 5. Gates

- Census-subset plen vs tip: codec diff vs `085e180cb` is empty;
  24-cell matrix (tip vs current vs scalar, e05/e09) plen+sha256
  identical 24/24 (§1). Empty-input decode returns 0-length success
  via API on all three builds; the CLI exits 10 on it (decode
  return 0) identically on tip — pre-existing, not a regression.
- `make test`: ROOT-TEST-GREEN (incl. new test_archcov_dec, 65 pass).
- ASan spot: test_archcov_dec under ASan+UBSan 65 pass 0 fail;
  replay driver under ASan+UBSan over the full committed corpus
  rc=0; feedback/sweep campaigns ASan+UBSan clean (§2).

No merge/push.
