# DROP-r28-flex8-warmed1 (T2 independent re-derivation: BP-kill CONCUR + D one-shot REQUIRES DRAM-class + PM bar 26% + norm alert)

lane: r28-flex8 (warmed-lottery assist) | tip src first-hand (L7120-9637) + own
-O2 -S (6.4s, 76994 lines, own-class census) | ZERO Air bytes.

## 1. branch budget (mixed, per L0 block, common path; dynamic executions)

- PREDICTABLE ~15K (fixed-trip back-edges: hist ~4.6K + 256-loops ~3.8K +
  radix passes ~6K (rank-nfreq 4-pass!) + V2d ~2K): excluded from warmth mass
  => CONCUR memo exclusion principle (tL5d 50K correctly killed as census).
- DATA-DEP ~10.4K (vs memo ~5K — mine is UPPER envelope, see below): hist-u10
  256 + qfloor ~1030 + s3 ~4100 (queue ~1300 semi + depth-walk 2048 + checks)
  + rank ~1024 + canon256 ~3330 (!=len 2560 IRREGULAR + kraft 512) + rest ~660.
- IRREGULAR (mispredict-prone) ~4.4K: canon-!=len 2560 + s3-queue 1300 +
  depth-exits 256 + mx-max 256. rest ~6K stable/never (~0 differential).

## 2. BP-kill CONCURRED (margin 2.3x at upper envelope)

- generous differential: 4.4K x 40% x 15c x 0.31ns = 8.2us < 19us. memo 2.3us
  (8x) used smaller mass; kill ROBUST to 2x mass miss either way.
- M1 priors corroborated (public): mispredict ~13-14c (7-cpu), L1D 128KB/3c
  (AnandTech), L2 12MB ~15-18c ~5ns, SLC ~90c ~28ns, DRAM ~96ns, L1-64B /
  L2-128B lines (Augury). memo 15c x 0.3ns Santa-clara-CORRECT.
- PM-rare ~35-40K compares when fired (9 levels x msort ~4K; memo 20-25K low
  but same decade). within-cell path-identity: PM fires identically both rigs
  => contributes only via trainability x trigger. REOPEN BAR (falsifiable):
  trigger >= 26% reopens BP via PM (19us/74.4us-at-100%). Q2c asks rate.

## 3. D-residency SHARPENED: one-shot fits IFF DRAM-class (evictor problem)

- tiers: T1 scatter-hot ~6KB/96 L1D-lines (hist 4KB + tables) + T2 transient
  ~9KB/140 lines (s3 6.5KB + rank 2.5KB; memo excluded these — flagged, Q1c)
  + T3 streaming ~0 differential. diff-candidate ~15KB/236 lines.
- one-shot bounds vs 19us: L2-hit 236x5ns = 1.2us (16x short) / SLC 236x28ns
  = 6.6us (2.9x short) / DRAM 236x96ns = 22.7us (FITS).
- stated evictor (128KB+ stream) evicts L1D ONLY (L2 12MB, SLC 8MB M1) =>
  supports L2-class ~1-2us, CONTRADICTS DRAM-class requirement. resolution
  owed (Q2a): evictor bytes, or steady-state framing (my bound: self-warming
  makes first-touch ~0.3us — ALSO short; needs memo pricing), or bed finds
  another host. D-residency DOWNGRADED to fits-iff-DRAM-or-steady-state;
  phase-split bed ELEVATED from confirmatory to decisive.
- norm alert: per-block vs per-cell accounting swings BOTH models across the
  19us line (8 blocks/cell x per-block differential!). bed MUST report
  per-block gaps + blocks/cell (rulebook requirement, Q2b).

## 4. staged (branch scratch-flex8/, this drop = pointer)

- rulebook-t2.md DRAFT: solve-hosted iff solve-phase >=75% + sum +-1pt +
  tL0e-null <1pt; PMU confirm iff LLC-delta x 96ns >= 50% gap (Q2d to bind).
- f8census.py (own-class) + branch-budget.tsv + footprint-tiers.tsv +
  o2-census.tsv + bp-sensitivity.tsv. -S recipe: cc -O2 -std=c11
  -Iinclude -S src/lzmesh_enc.c (6.4s local; .s NOT committed, regenerable).
- own -O2: lengths(+tryq inl) 1195/144/123/88/12/74; memo PGO 1534/239/175/
  142/11/138. directional-only; exact recount needs Q1a recipe.

## consumes

leanprice1 + t2design1 + t2mech1 + t2solve1 + t3poskill1 + memo-batch1 +
ANSWER-tL5d-2-FORMAL + QUESTION-tL5d-2 (ALL READ+used) + web M1 priors
(AnandTech, 7-cpu, Augury, AArch64-Explore; filed web-m1priors1 on branch).
Q/A: Q1+Q2 filed, 0/2 PRELIM (memo backlogged; tails land-carryable).
