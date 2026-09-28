# P2-RESEARCH NEON strategy — SIMD opportunities mapped to OUR hotspots

STYLE: caveman. numbers-first. base ce3c3dc5. zero port/ edits (read-only lane;
codec src identical to HOTSPOTS base: `git diff 136a3b2b HEAD -- port/src` empty).
HOTSPOTS = tmp/p1-profile/HOTSPOTS.md, PERF = port/docs/PERF.md (both HEAD).

## 0. verdict (ranked by expected global gain, post-scalar-gate)

| rank | target | hotspot (fun:line, %) | exp gain | difficulty | byte-risk |
|---|---|---|---|---|---|
| N2 | dec match copy 16B fast path | lz_u3_match_copy dec:373, inside replay H4 6-46% | 10-20% dec glob on match-rich; 2-3% alphabet | MED | LOW |
| N1 | match-length extend 16B compare | lzmesh_u37_extend enc:10301, inside slot_best 2.6% e05 | <=2% glob now; grows post-gate (per-call 8-16x) | EASY | ZERO |
| N3 | run-split scans (owned/u19/u27) | lzmesh_u37_owned enc:12870-82, 15.1% e05 | 5-8% e05 glob | MED | MED |
| N5 | hash-table fills | u37_parse inits enc:12073/12077, 5-5.6% | ~0 (verify asm / use memset; do NOT hand-write) | TRIVIAL | ZERO |
| N4 | byte histogram | u35_lengths enc:8263-64, 9.3% e00 | <=2% (n small; DEFER) | HARD | ZERO |
| OUT | bit-IO lanes, Huffman build/decode, package-merge, checksums | H2/H3/H5/H6/H7/H9/H10 | 0 via SIMD (serial/tiny/absent) | — | — |

Gate: N1-N3 pay ZERO until scalar prerequisites land (P2-getenv env-cache,
P2-bitio word bit-IO). SIMD on top of per-bit RMW / getenv-bound paths = no gain.
Byte-risk: ZERO = pure function, output provably identical; LOW = cond-gated
fast path + scalar fallback; MED = predicate feeds byteexact branch, needs
proof + battery tests. No HIGH-risk item proposed.

## 1. oracle gap (SOURCE 1: own black-box timing, this machine)

Method: in-process CLOCK_MONOTONIC timers, -O2, same TSV schema both sides.
Oracle = dlopen /usr/lib/libcompression.dylib (shared-cache resident; no on-disk
file) + compression_encode/decode_buffer (scratch harness
tmp/p2-research/oracle_bench.c, uncommitted scratch). Port = port/bench/bench
(clean env). Corpus = port/bench/corpus (same 3 files as PERF baseline).
7 reps/cell, medians. Host Apple M1 Max, macOS 27.0 26A428, loadavg 300-575
(port ops 100-500ms absorb load noise; oracle ops sub-ms; gaps below are
upper bounds — load-adjusted column uses quieter-box PERF port numbers).

Oracle absolute (MiB/s, median):

| corpus | enc L0/L1/L5/L9 | dec L0/L1/L5/L9 |
|---|---|---|
| text-256k | 1016 / 303 / 230 / 193 | 2315 / 1316 / 1429 / 1323 |
| mixed-128k | 801 / 434 / 335 / 244 | 2155 / 2315 / 2551 / 2315 |
| zeros-64k | 1894 / 4464 / 4464 / 781 | 31250 / 5682 / 5208 / 5208 |

Gap = oracle/port. Same-run (both loaded) / load-adjusted (oracle mine vs PERF):

| cell | text same / adj | mixed same / adj |
|---|---|---|
| enc L0 | 16x / 14x | 54x / 52x |
| enc L1 | 153x / 80x | 105x / 117x |
| enc L5 | 90x / 47x | 147x / 49x |
| enc L9 | 449x / 666x | 961x / 763x |
| dec L0 | 27x / 27x | 25x / 25x |
| dec L1 | 11x / 11x | 43x* / 11x |
| dec L5 | 12x / 11x | 11x / 11x |
| dec L9 | 11x / 11x | 12x / 12x |

\* mixed-L1-dec same-run 43x is load noise on the port side (53 vs PERF 202);
adj 11x agrees with every other L1/L5/L9 dec cell.

Readings for SIMD scope:

- dec gap FLAT ~11x across L1/L5/L9 both corpora (L0 ~25x, different path).
  Flat = per-symbol implementation cost, not algorithm: our H2 bit-loop
  (10 iters x div+mod+branches/symbol, dec:937-954) vs Apple's word reader.
  ~11x is exactly what scalar word-IO + existing table decode closes. No SIMD
  needed; none applicable (serial bitpos). Oracle dec 1.3-2.5 GiB/s also says
  Apple's Huffman path is level-independent, like ours (level-free decoder).
- enc L5 47-90x with ZERO getenv (HOTSPOTS H1: e05 getenv 0.2%) = real codec-work
  gap: per-bit RMW emit (u35_put enc:8499, h3 loop enc:15944-66), package-merge
  solves (H3 21.6%), O(n) classifier scans (H8 15.1%). Scalar-first; SIMD only
  N3-relevant after.
- enc L1/L9 80-960x = getenv-bound (H1 86-93%). SIMD irrelevant until P2-getenv.
- enc L0 14-54x = pack1 (48.2%) + bit-emit (40%). Scalar.
- CLI-vs-CLI (text-256k): oracle 0.00-0.03s (timer resolution incl spawn),
  port L9 enc 1.04-1.23s, port L1 enc 0.09-0.10s. Ordering agrees; in-process
  is the evidence (spawn+stdio dominate sub-ms oracle ops — same O5 rationale
  as port/bench/bench.c header).
- Byte-identity: oracle vs port streams BIT-IDENTICAL on text-256k L1+L9
  (sha256 87cb7b.. / 1ce5bf.., both pairs equal; all bench sizes equal except
  mixed L5/L9 off by 2-3B: 32796/32799, 32707/32708). Cross-decode both
  directions byte-identical. Gap = pure implementation efficiency, same work.

Raw: tmp/p2-research/oracle.tsv + port.tsv (168 rows each, 0 failures),
gap.py summarizer; harness oracle_bench.c. All uncommitted scratch (repro sec8).

## 2. industry NEON survey (SOURCE 2: inspected current sources)

Clones (shallow, deleted after survey; TECHNIQUE reference, no code copying):
zlib-ng @1c8474f, libdeflate @92e6a0d (v1.26), zstd @01b7154.
Licenses noted, no code taken: zlib-ng=zlib, libdeflate=MIT, zstd=BSD+GPLv2.

### zlib-ng — arch/arm/ (https://github.com/zlib-ng/zlib-ng/tree/develop/arch/arm)

- compare256_neon.c: match-length via 16B vld1 + veor + 64b-lane check +
  first-diff-byte (ctz). Post-indexed asm on aarch64/clang. DIRECT template
  for N1 (our u37_extend enc:10301-07 is byte-compare loop, same contract:
  pure length function).
- chunkset_neon.c: 16B chunk copy; dist<16 via vdup lanes
  (chunkmemset_1/2/4/8) + permute LUT (perm_idx_lut[dist-3]) for dist 3-15.
  DIRECT template for N2 (our match_copy dec:373-77; our d>=1 incl d==1
  overlap — same shape, NEED the small-d half, not just d>=16).
- slide_hash_neon.c: bulk hash-table slide via vqsub saturating subtract
  (4x u16x4). Template class for N5 (bulk table maintenance, not search).
- adler32_neon.c (+_dotprod), crc32_armv8*.c: checksums. N/A for us (sec5 N9).

### libdeflate — lib/arm/ (https://github.com/ebiggers/libdeflate/tree/master/lib/arm)

- matchfinder_impl.h: NEON ONLY for matchfinder_init (vdup fill) and
  matchfinder_rebase (vqadd saturating add). Match SEARCH itself scalar.
  Confirms N5-class verdict: tables = fills, search = scalar/extend-NEON.
- crc32_impl.h (+crc32_pmull_helpers.h, crc32_pmull_wide.h): crc32 insns +
  pmull fold/combine ladder by CPU caps. adler32_impl.h: NEON adler.
  N/A for us (no checksum pass in our profile).

### zstd — lib/ (https://github.com/facebook/zstd/tree/dev/lib)

- zstd_lazy.c ZSTD_row_getNEONMask (~:1006): 16/32/64-way tag pre-filter via
  vceq + vshrn narrow + mask. Applies ONLY to row-hash matchfinder structure;
  our matchfinder (S2 chains / G6 cascade / rep probes) has no tag-row to
  filter. NOT portable to us; note as structural mismatch.
- huf_decompress.c :1634: aarch64 gets HUF_4X2_4WAY = 4-way INTERLEAVED SCALAR
  decode (manual unroll for ILP), NOT SIMD. Confirms H2/H7 verdict: Huffman
  decode speed comes from multi-stream interleave + table + word bit-reader.
  Our analog: unroll the 8-lane substream loop (dec:1178-85, 2.0-4.7%) scalar.
- zstd_decompress_block.c :1024/:1240: aarch64 = PREFETCH_L1 + scalar 64b
  struct-load hack. Seq decode itself scalar. No NEON in token/replay path.
- xxhash.h: NEON in XXH3 only (checksum class; N/A for us).

### ARM official guides (intrinsic/ISA refs)

- NEON intrinsics ref: https://developer.arm.com/architectures/instruction-sets/intrinsics/
  (also .../instruction-sets/simd-isas/neon/intrinsics)
- Neon Programmer's Guide for Armv8-A:
  https://developer.arm.com/architectures/instruction-sets/simd-isas/neon/neon-programmers-guide-for-armv8-a
- Optimizing C code with Neon intrinsics (ARM doc 102467):
  https://documentation-service.arm.com/static/662f7519f022d5726b45bdc6
- Cortex-A76 SW Optimization Guide: https://developer.arm.com/documentation/pjdoc466751330-7215/latest/
  (A78: https://developer.arm.com/documentation/102160/latest/)
- Used for: base-NEON op availability (vld1/veor/vceq/vshrn/vtbl/vdup all
  baseline ARMv8-A, no dotprod/crypto needed for N1-N3). No tuning numbers
  taken (guides target Cortex, we ship Apple Silicon; numbers come from sec1).

## 3. Apple-published LZMESH material (SOURCE 3: exhausted, thin as expected)

- SDK header (INSPECTED):
  /Applications/Xcode.app/.../MacOSX.sdk/usr/include/compression.h :46-50, :132.
  `COMPRESSION_LZMESH = 0xE05 // buffer API only, macOS 27.0, iOS 27.0`.
  "faster than, and generally compresses better than zlib. It is slower than
  LZ4 and does not compress as well as LZMA." No format docs, no level docs,
  no tuning info. Only 0xE05 is published (our 0xE00/0xE01/0xE09 selectors are
  black-box battery discoveries, not Apple-published).
- https://developer.apple.com/documentation/compression — API ref index page
  (fetch: JS shell, no LZMESH internals). Nothing beyond the header.
- libcompression closed-source; no Apple format/perf whitepaper found. No man
  page (`man compression`: none). Exhaustion claim: header + docs page + WWDC
  (sec4) is the complete Apple-published surface as of 2026-09-28.
- Consistent with sec1: oracle L5 text 230 MiB/s enc / 1.4 GiB/s dec sits
  between zlib and LZ4-class speeds, matching the header's hierarchy claim.

## 4. WWDC background (SOURCE 4: rationale only, no tuning)

- WWDC 2015 session 712, "Low Energy, High Performance: Compression and
  Accelerate" (title via https://github.com/need2edit/wwdc-journal/blob/HEAD/analysis-2015/concurrency-performance-energy.md;
  slides archived at https://web.archive.org/web/20160418165830/http://devstreaming.apple.com/videos/wwdc/2015/7125ovmdf36/712/712_low_energy_high_performance_compression_and_accelerate.pdf).
- Pre-Silicon (2015, A-series/Intel era), LZFSE-era Compression framework.
  Rationale-level only: energy-efficient codec selection on Apple platforms.
  ZERO tuning content applicable to M-series NEON; no numbers taken from it.

## 5. ranked opportunities (detail)

### N2 (rank 1): decode match copy — 16B vector fast path

- Hotspot: lz_u3_match_copy port/src/lzmesh_dec.c:373-377 (byte loop
  `dst[w+i]=dst[w+i-d]`, overlap-legal), inside lz_u3_replay H4
  (dec:1556-1710): 6-7% alphabet, 35% textlike, 46% sparse.
- Technique: zlib-ng chunkset_neon pattern (sec2): 16B vld1/vst1 for d>=16;
  d<16 via vdup-per-size (1/2/4/8) + vtbl permute for 3-15, scalar tail.
  Our contract adds d==1..15 overlap + exact-n (no overrun: replay bounds).
- Gain: copy fraction of replay est ~1/2 on match-rich (textlike/sparse);
  16B path ~4-8x vs byte loop -> 10-20% global dec on textlike/sparse,
  ~2-3% on alphabet (replay 6%). Largest NEON prize available.
- Difficulty MED (small-d overlap proof + no-overrun tails). Byte-risk LOW:
  d>=16-only first cut + scalar fallback = zero behavioral delta; small-d
  dup is deterministic periodic fill, exhaustive-testable over d=1..15.
- Note: memmove already 1.8% under sparse (HOTSPOTS H4) — some copies routed
  there; N2 subsumes by staying in-codec (no call overhead, exact bounds).

### N1 (rank 2): match-length extend — 16B compare + ctz

- Hotspot: lzmesh_u37_extend port/src/lzmesh_enc.c:10301-10307
  (`while src[pos+len]==src[q+len] len++`), via u37_slot_best (2.6% e05)
  + rep/hash probe legs; also S2 MX chains (e01, getenv-masked now).
- Technique: zlib-ng compare256_neon pattern: 16B veor, 64b lanes, ctz first
  diff; cap at 256B/iter not needed (loop to max). Pure function.
- Gain: per-call 8-16x on long matches; global <=2% NOW (matchfinding buried
  under getenv+bitio), grows post-gate when probe/extend dominate. Easiest.
- Difficulty EASY. Byte-risk ZERO (length identical by construction; same
  (pos,q,max) -> same len; needs only bound-exactness incl size-pos edge).
- Build FIRST despite rank 2 (cheapest, de-risks NEON plumbing/verify flow).

### N3 (rank 3): run-split scans — 16B adjacent-compare

- Hotspot: lzmesh_u37_owned run loop enc:12870-12882 (15.1% e05 self) +
  lzmesh_u19_runs (u19_want 2.7% e05) + u27_layout run-tokenize (2.6% e05).
- Technique: 16B veor(src[i..i+15], src[i+1..i+16]) + vceq-zero + mask to find
  run boundaries; runs/maxr reduce scalar from boundary list; seen[256]
  scatter stays scalar (or deferred: collect boundary bytes, then scalar).
- Gain: run-split ~1/2 of owned self -> 5-8% e05 global; u19/u27 similar
  shape, smaller. Difficulty MED (reduction must match: runs/fresh/maxr
  exact). Byte-risk MED: predicate feeds byteexact own/parse branches —
  requires proof (pure function of bytes) + full battery before/after.
- Cheaper alternative (scalar, try first): fuse owned scan into an existing
  O(n) pass (parse/hist) per HOTSPOTS H8 note, or skip when block small.

### N5: table fills — verify, do NOT hand-vectorize

- Hotspot: u37_parse inits enc:12073 (qlink[size]) + enc:12077 (big[1<<hb]),
  5-5.6% self (e01/e05/e09).
- libdeflate matchfinder_init_neon = vdup fill = what cc -O2 already emits
  for scalar fill loops (and memset). Action: check asm once; if scalar,
  switch to memset. Expected gain ~0 either way (already memory-bound).
- Difficulty TRIVIAL. Byte-risk ZERO.

### N4 (defer): byte histogram

- Hotspot: u35_lengths freq loop enc:8263-8264 (9.3% e00 self) + g1_build
  hist (3.9% e05 self).
- NEON histogram needs privatized banks (4-16x256 counters) + reduce; n is
  64K-1M here so scalar 4-bank interleave likely captures most. Est <=2%
  global even if perfect. DEFER until post-gate re-profile shows it.
- Difficulty HARD. Byte-risk ZERO (counts identical).

### OUT (explicitly not recommended)

- N6 bit-IO (u35_put enc:8499, u6h_peek dec:937, suffix_bits dec:1481,
  s3_or enc:13409; H2/H5/H6/H7/H10): bitpos-serial + lane interleave i&7.
  Industry: NOBODY vectorizes bit-IO (zstd: scalar 4-way interleave instead).
  Fix = word accumulator (P2-bitio lane), scalar.
- N7 Huffman build/decode (u6h_build dec:991 3.0% sparse; decode_sym H2):
  scatter + table+bitpos. Scalar (zstd HUF_4X2_4WAY analog = unroll our
  8-lane loop dec:1178-85, scalar ILP).
- N8 package-merge (pack1_solve enc:6690; 48.2% e00 / 21.6% e05): n<=256 x
  <=10 levels, data-dependent order. Scalar (fewer solves, counting sort).
- N9 checksums: no checksum pass in our profile; the biggest NEON wins in
  zlib-ng/libdeflate/zstd(XXH3) have no counterpart here.

## 6. sequencing + gates

1. P2-getenv (env-cache) + P2-bitio (word bit-IO) FIRST. No NEON before both
   (NEON is unmeasurable under 86-93% getenv / per-bit RMW).
2. Re-profile (HOTSPOTS method). If matchfinding/copy/scans surface as
   projected: N1 (1 small diff, zero risk) -> N2 d>=16 cut -> N2 small-d ->
   N3. N5 = asm check anytime (10 min). N4 only if re-profile demands.
3. Each NEON diff: scalar fallback retained (runtime or build switch),
   before/after battery + bench, byteexact gate green. Delete nothing scalar.
4. Success criterion for a P3 NEON wave: >=5% global on at least one
  hotspot-bound cell (dec textlike/sparse for N2; e05 for N3) with zero
   byteexact regressions. Else NO-PROGRESS: stop vectorizing, scalar wins only.

## 7. machine / ISA facts (measured, this box)

- Apple M1 Max, 10 cores, macOS 27.0 26A428 (Apple clang 21.0.0).
- sysctl: AdvSIMD=1, FEAT_CRC32=1, FEAT_DotProd=1, FEAT_PMULL=1, FEAT_AES=1,
  FEAT_SHA256/512=1. N1-N3 need BASE NEON only (vld1/veor/vceq/vshrn/vtbl/
  vdup/vst1) — no crypto/dotprod dependency, portable to all ARMv8-A.
- Ship flags `cc -O2 -std=c11 -Wall -Wextra` (port/Makefile): arm_neon.h
  compiles clean; __ARM_FEATURE_CRYPTO=1 + __ARM_FEATURE_DOTPROD=1 already
  defined (Apple clang default -mcpu). NO build change needed for NEON.

## 8. repro (fresh worktree, black-box only)

```
git checkout lanes/p2-research
make -C port liblzmesh.a port_cli bench            # ship flags, no src edits
cc -O2 -std=c11 -Wall -o tmp/p2-research/oracle_bench tmp/p2-research/oracle_bench.c  # scratch, see note
./oracle_bench -n 7 port/bench/corpus/*.bin > oracle.tsv   # Apple, in-process
./port/bench/bench -n 7 port/bench/corpus/*.bin > port.tsv # port, in-process
python3 tmp/p2-research/gap.py oracle.tsv port.tsv         # NOT committed; see note
```

NOTE: oracle_bench.c + gap.py + TSVs live as UNCOMMITTED scratch in the lane
worktree (tmp/ is gitignored; brief commits the memo only). Method mirrors
port/bench/bench.c (committed) + port/tests/battery/oracle_probe.c (committed)
exactly: same corpus, same schema, same roundtrip/determinism gates.

## 9. APPLIED-HINTS

- none (black-box timing + public codec sources + Apple-published docs only).

## 10. provenance

- date: 2026-09-28. lane lanes/p2-research @ ce3c3dc5 (docs-only; port/ untouched).
- oracle: /usr/lib/libcompression.dylib via dlopen (shared-cache resident,
  macOS 27.0 26A428). port: ce3c3dc5 ship flags, clean env, 0 bench failures.
- industry sources: zlib-ng @1c8474f, libdeflate @92e6a0d, zstd @01b7154
  (shallow clones, inspected files listed sec2, deleted after survey).
- FORBID compliance: no disassembly/decompilation, no third-party LZMESH
  teardowns read, no patents read. LZMESH knowledge used: battery CLI bytes
  (own runs) + Apple-published header/docs + WWDC title-level background.
