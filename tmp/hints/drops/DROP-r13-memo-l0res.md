# DROP-r13-memo-l0res (L0 corroboration + D1-exactness + bitc census; NO design dupe)

memo: r13-memo | base: union tip 0db0b219 | beds: gcov mL0/tL0 (11-enc incl
warmup; ck m0 EXACT vs R12) + 7.4K-sample/cell + static. read first:
DROP-r13-l0res-pricing (USED: their pricing stands; this drop corroborates
counts EXACTLY + adds exactness/blast/n-gate analysis for D1).

## 1. CORROBORATION (all EXACT after /11 warmup correction)

- tryq: 4.0/rep mixed, 6.0/rep text (their count variant EXACT).
- qq-retry: 0 (single iter). declines: 0 (bitc/hist/emit bytes == input
  byte-exact: mL0 131096 vs 131072, tL0 262184 vs 262144).
- s3 n1: mixed 256 (q-lifted, all nonzero), text 26 (their nsym=25 ~EXACT,
  off-by sanity: unsym vs n1 def; GATE stands).
- s3 insertion mixed: 11887 checks + 11632 moves/call (4 calls/rep).
- rank mixed: n=256, ~1974 merge-while/call; text: ~123/call.
- sample shape: mL0 emit 50.7 / tables 48.4 (theirs 53/47); tL0 emit 69.3
  / tables 30.1 (theirs 70.4/27.1+sorts1). sorts ~15% / bitc ~8% / hist
  ~16% all consistent (tables = 16.5+8.3+15.3+8 = 48.1 vs my 48.4).
- their dose (~15% mixed rel for D1+D2) is arithmetically consistent with
  the op census below. memo CONCURS with PROCEED D1-then-D2.

## 2. D1 EXACTNESS NOTES (radix-sorts; for their proof-read)

- s3: insertion input is sym-ASC (ord==NULL hot path) + strict `<` (stable)
  => q1 = freq-ASC-stable-over-sym-ASC. counting/radix ASC-stable over the
  same base order => IDENTICAL q1 => identical 2-queue tree (pops are
  deterministic `<=` ties) => identical lens. freq<=32768 (15b) => 2-pass
  8b radix ~1K ops vs 23.5K (20x). their skip-zero-high-passes-via-OR:
  sound (leading-zero passes are identity) but the OR-scan itself is O(n);
  2 fixed passes may beat OR+1-2 passes at n=256 (measure both).
- rank: msort comparator is (freq DESC, sym DESC) strict total order w/
  distinct syms => UNIQUE permutation => any correct sort identical lens.
  (note DESC/DESC, not ASC: their drop says "~freq ASC, sym DESC init" --
  verify sign convention matches: sorted list assigns L=1..10 in order,
  shortest lens to highest freq.)
- fail-closed paths to preserve VERBATIM (all ##### on corpus but LIVE
  off-corpus): s3 nsym>256 / n1<2 / nnode>=512 / u32-overflow / depth>10
  or ==0; rank freq/lens NULL / lens==0-or->10 / n<2 / rank>=n.
- blast radius (hot 256u s3): u35_tryq:8608 (L0) + g1_build:15016 (L1/L5/L9
  lit) ONLY. other s3 sites = padsim sims (15315/15622/16026 256u +
  15331/15636/16042/16061 11u): not hot, but units pin them (s3padsim) --
  radix must preserve sim outputs bit-exact (same proof) or sims gate it.
- N-GATE (their D1): mixed n1=256 (radix 20x) / text n1=26 (insertion
  ~186 checks wins; GATE stock below threshold) / g1 n1~46 (marginal
  either way; gate). threshold ~64-128 suggested by op counts; Air picks.

## 3. BITC V2d CENSUS (for their D2)

- 16387 iters/rep mL0 (8 lens loads + 8 lane adds + dbits add), 32773 tL0.
  x8-unrolled, 8 independent accumulators (already ILP-wide).
- lane-split LOAD-BEARING: layout_inner consumes bitc[8] DISTRIBUTION
  (empty-lane => shape unowned return-0), not just total. any SIMD must
  preserve per-lane sums (their vaddl-lane plan does; commutation holds
  within-lane per V2c comment).
- V2c rollback-early: tot>=8n returns BEFORE the loop (O(256) check);
  0 declines on matrix cells => V2c never fires here (declines live
  off-corpus; keep the gate).
- canon + meta + layout + depths + reassign + V2c ~8% (their "rest"):
  micro each, no memo design (concur SKIP).

## 4. FLAGS

- matrix PGO drop: L0 PGO now ~0 (tL0e -1.0 OV / mL0e -3.2 OV) => static
  diet only (their read correct; no PGO-stack on L0).
- H1 N-GATE 1024 / H2 SIZE-GATE 512: matrix blocks all >=22KB => gates
  always-4lane/ctab on matrix; small-n scalar arms covered by battery
  only (their full gates adjudicate).
- shared-NVME: memo moved nothing of theirs; their pmu-full-mL0-r2.trace
  + bench_regions still in /Volumes/NVME/r13pmu (theirs to clean).
