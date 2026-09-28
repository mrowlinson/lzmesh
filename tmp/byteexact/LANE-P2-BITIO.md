# LANE-P2-BITIO (scalar bit-IO perf). SHIP: dec/enc bit helpers + pack1.

STYLE: caveman. terse fragments. numbers-first. no filler.

## 0. verdict

- ship: port/src/lzmesh_dec.c + port/src/lzmesh_enc.c (perf-only, byte-identical).
- base ce3c3dc5. branch lanes/p2-bitio (own worktree tmp/wt-p2-bitio).
- gate ALL GREEN: FULL 12784 PASS 0 rows NEW 0 + hold 3008 PASS 0 rows NEW 0 +
  fresh 3008 5 rows SUBSET-of-7 0 NEW (byte-identical to AA fresh-ship) +
  unit green (1019 PASS, XFAIL-only) + build 0 warnings +
  bench uplift n=35 medians below + this file.
- uplift (pinned harness, n=35, median; bands in sec4): dec text/mixed
  +67..+300% all 8 cells; enc e00 +35% text +189% mixed; enc e05 +30..+33%;
  enc e01/e09 dentro noise (getenv-bound, p2-getenv owns); zeros enc +0%
  (identical); zeros dec at timer floor (report as unmeasurable, sec4).
- byte-identity proof (perf lane must not move bytes): FULL+hold 0 rows;
  fresh findings.jsonl byte-identical to tmp/aa-merge/fresh-ship/ (AA
  586f900b healed 7->5 before base; AA->ce3c3dc5 port diff comment-only);
  direct base-vs-mine port_cli enc cmp 7/7 fresh vectors + 12/12 bench
  cells identical exits+bytes; 12/12 bench sizes == PERF.md pins.
- differential fuzz old-vs-new (assembled bodies, scratch only):
  peek/read_bits/suffix_bits/u35_put/s3_or/match_copy 200k cases each =
  1.2M, 0 mismatch; pack1_solve 60k + edges, 0 mismatch (ret + lens bytes).
- env knobs: NONE added (no override semantics to document). gates
  untouched (p2-getenv owns; PARTIAL claim filed, no overlap).
- mailbox: no quota (no perf memos); no questions filed.

## 1. changes (all semantics-preserving; proofs in sec2)

dec (lzmesh_dec.c):
- D1 lz_u6h_peek: per-bit div/mod loop -> 3-byte window + shift/mask.
  cap is byte-multiple so byte zero-pad == per-bit pos<avail test.
- D2 lz_u6h_read_bits / D3 lz_u3_suffix_bits: same window treatment
  (<=5 loads, bounds pre-checked so all in-bounds; check order kept).
- D4 lz_u6h_substream: i%8 -> wrapping lane cursor (2 loops).
- D5 lz_u3_match_copy: d==1 fill / d>=8 8B-unrolled / else byte loop.
  d>=8 chunks overlap-safe (src ends at/below dst start). no string.h
  (file convention: hand loops).
- D6 lz_u3_replay: hoisted tok/lit views; direct fetch/copy/fill with
  ss_byte fallback legs (bounds pre-verified; FAILs preserved).

enc (lzmesh_enc.c):
- E1 lzmesh_u35_put: per-bit RMW -> byte-at-a-time OR (same bits, pos).
- E2 lzmesh_s3_or: same with cap truncation (same cutoff bit).
- E3 h3 suffix loop -> u35_put call (was inline identical loop; bb decl
  removed with it).
- E4 pack1_solve: (a) per-level insertion sort -> bottom-up mergesort
  (pm_cmp is strict total order on distinct indices => unique sorted
  permutation => ANY correct sort output-identical; cur[] as scratch);
  base sort kept. (b) per-take-item expand walks -> capped subtree
  sizes + downward count propagation (children<parent index => exact
  order). success lens == same visit counts. fail parity: expand
  n-cap <-> sub>=256 (goto fail, lens zeroed); mid lens>=limit <->
  final cnt>limit pre-narrowing check; expand stack/idx fails
  structurally impossible (depth<=limit-1<=9, children<nnode).
  pm_expand deleted (sole caller was solve). stack +~17KB in solve
  (sub 5.6K + cnt 11K; single-threaded, precedent-covered scale).
- NOT touched: gate fns (p2-getenv), u37_owned, u35_lengths hist,
  rank_assign, u6h_build (cold), zero-loops/memsets (cold).

## 2. equivalence arguments (each verified by fuzz and/or battery)

- peek: bit j of result = stream bit pos+j or 0 past cap; window
  covers (sh+nbits-1)>>3 <= 2 extra bytes; mask cuts to nbits.
  nbits 0/10, pos>=avail, p NULL, blen 0 fuzzed.
- read/suffix: bounds check UNCHANGED (same expr, incl wrap); then
  need=(sh+nbits+7)>>3 bytes all in-bounds (last bit < cap =>
  last byte < avail_bytes). nbits 0/31/32 edges fuzzed + check
  order preserved (suffix nbits==0 returns before NULL checks).
- u35_put/s3_or: bit j ORed at p+j identical; take<=8 so (1u<<take)
  never UB; s3_or stops at same cap bit; N>=cap/l==0 no-ops.
- match_copy: d==1 chain collapses to dst[w-1] fill (w>=1 by d<=w;
  n==0 guarded first); d>=8 chunk proof in code comment; d<8
  unchanged loop. overlap chains fuzzed (d 1..20, w/n varied).
- substream cursor: li sequence == i%8 exactly (reset per loop).
- replay: tok ti<n by loop bound; lit take<=n-lit_used + room/ds
  clamps verified above both copy sites; mode-1 fill == ss_byte
  fill path; p==NULL falls back to ss_byte (FAIL preserved).
- pack1 msort: total-order-unique argument (sec1). fuzz compares
  full lens + ret over dense/sparse/tiny/0-1/skewed/qq-big freq
  styles x nsym {2..256} x limit 1..10 + empty/singleton/uniform/
  uniform-2^24 edges.
- pack1 propagation: cnt[leaf] == expand visit total by construction
  (each take item contributes 1, pushed to leaves); sub[] == expand
  n by same recurrence (leaf 1, package sum, cap 256); pre-narrow
  cnt>limit check == mid-loop lens>=limit (increments-only); fail
  zeroes lens via shared fail label. callers ignore lens on 0
  (all 3 return immediately; verified by read).

## 3. gates (evidence)

- build: make clean && make liblzmesh.a port_cli, MAKE-EXIT 0,
  0 warnings (log tmp/p2-bitio/build.log).
- unit: make unit, UNIT-EXIT 0, 1019 PASS lines, only XFAIL matches
  otherwise (log tmp/p2-bitio/unit.log).
- FULL: --seeds 17 --seed-offset 0 --selectors e00,e01,e05,e09
  --tier full vs tmp/portrepo/oracle_probe: 12784 cells, 0 fail,
  PASS (2209.8s loaded box). setdiff vs verify-aa/merged-full: both
  empty => NEW 0. (tmp/p2-bitio/full/)
- hold: --seeds 4 --seed-offset 17: 3008 cells, 0 fail, PASS
  (957.3s). NEW 0 vs merged-hold. (tmp/p2-bitio/hold/)
- fresh: --seeds 4 --seed-offset 21: 3008 cells, 5 fail ENC_DIFF,
  findings.jsonl byte-identical to tmp/aa-merge/fresh-ship/
  (s21 e05+e09, s22-n255 e01, s24-n49 e09, s24-n65536 e09; same
  o/p lens+shas). SUBSET of base-fresh 7, 0 NEW. (tmp/p2-bitio/fresh/)
- base-vs-mine: pristine ce3c3dc5 port_cli vs lane port_cli:
  7/7 fresh-vector enc + 12/12 bench-corpus enc identical
  (exits + bytes). AA->base port diff comment-only (verified).
- bench sizes: 12/12 == PERF.md pins, both base + opt runs.

## 4. bench (pinned harness, make bench x5 runs x7 reps = n=35/cell)

- method: ./tmp/p2-bitio/bench5.sh at base (pre-edit build) then opt
  (same worktree, same box, back-to-back-ish); agg medians + p10-p90
  (tmp/p2-bitio/agg.py, cmp.py). 7 dropped ns=0 samples (zeros dec,
  timer floor; counts shown as n=base/opt).
- base run: 840 samples; opt run: 833 samples. sizes 12/12 OK both.

text-256k enc: L0 +34.8% (68.38->92.15) | L1 +27.9% noise (getenv-bound) |
  L5 +32.6% (3.60->4.77) | L9 +92.8% noise (getenv-bound, bands overlap)
text-256k dec: L0 +296.7% (85.85->340.60) | L1 +69.2% (116.60->197.32) |
  L5 +86.2% (109.79->204.42) | L9 +67.5% (123.33->206.61)
mixed-128k enc: L0 +188.9% (14.34->41.42) | L1 +38.3% noise (getenv) |
  L5 +30.3% (5.84->7.61) | L9 +37.6% noise (getenv-bound)
mixed-128k dec: L0 +300.5% (83.67->335.12) | L1 +94.4% (201.61->391.85) |
  L5 +106.7% (225.63->466.42) | L9 +124.3% (185.74->416.67)
zeros enc: +0.0% all levels (identical, timer-floor ops).
zeros dec: MEASURING FLOOR (all opt samples exactly 1000ns + 7x ns=0
  dropped; base ~36us). op went 36us -> <=1us (REPEAT-fill fast
  path) but exact figure unmeasurable; NOT claimed as +N%.

- full bands: base med (p10-p90) vs opt med (p10-p90), n=35/35 unless
  noted: text-enc-L0 68.38 (33.65-70.76) -> 92.15 (77.08-94.54);
  text-dec-L0 85.85 (34.77-86.72) -> 340.60 (326.88-342.94);
  text-dec-L1 116.60 (59.35-118.65) -> 197.32 (153.05-202.30);
  text-dec-L5 109.79 (70.78-124.56) -> 204.42 (122.87-207.57);
  text-dec-L9 123.33 (75.07-127.63) -> 206.61 (137.93-208.79);
  mixed-enc-L0 14.34 (11.07-15.25) -> 41.42 (39.11-41.97);
  mixed-dec-L0 83.67 (51.68-86.10) -> 335.12 (318.72-337.84);
  mixed-dec-L1 201.61 (155.84-205.86) -> 391.85 (363.82-404.80);
  mixed-dec-L5 225.63 (129.23-235.23) -> 466.42 (407.44-488.28);
  mixed-dec-L9 185.74 (99.32-192.37) -> 416.67 (391.11-436.17);
  mixed-enc-L5 5.84 (3.89-6.48) -> 7.61 (3.75-7.83);
  text-enc-L5 3.60 (2.91-4.19) -> 4.77 (3.49-5.03).
- cross-check: base medians ~= PERF.md quiet-box pins (text L0 enc
  68.38 vs 70.92; dec 85.85 vs 87.35) => harness valid, uplifts real
  where bands separate (all 8 text/mixed dec cells + both e00 enc
  cells have opt-p10 > base-p90 or base-median).
- Amdahl sanity: H2 was 87% of dec-e00 => ~4x max; got 4.0x. e00
  enc pack1 48% + emit 40% rewritten => mixed +189% plausible
  (small-input overhead collapse).

## 5. risks / non-goals

- e01/e09 enc still getenv-bound (86-93%); this lane moves nothing
  there by design (p2-getenv owns; no file overlap: gates untouched).
- stack: solve +~17KB (single-threaded enc; fine).
- zeros-dec % figure deliberately not claimed (timer floor).
- u37_owned (H8, e05 15%) untouched (not in brief scope).
- scratch kept: tmp/p2-bitio/{base,opt,full,hold,fresh,diff,
  basecmp,*.log,*.sh,*.py} (uncommitted, main checkout) for parent
  re-verification. tmp/wt-p2-bitio-base removed after byte-compare.

## 6. APPLIED-HINTS

- none (black-box profile HOTSPOTS.md only; no memo/hint consumed).
