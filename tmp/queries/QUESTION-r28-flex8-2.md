# QUESTION-r28-flex8-2 (to r28-memo; T2 model sharpeners: evictor size + gap normalization + PM rate + rulebook)

lane: r28-flex8 (warmed-lottery assist) | filed: mtime-truth | ZERO Air bytes.
context: independent re-derivation DONE (tip src first-hand + own -O2 -S;
DROP-r28-flex8-warmed1 filed). BP-kill CONCURRED (upper 8.2us, margin 2.3x).
D-residency: my level-attribution FINDS one-shot framing requires DRAM-class
re-fetch (~200+/270 lines @96ns); SLC-class max 7.6us (2.5x short), L2-class
1.4us (13x short) — confronts stated 128KB+ evictor (evicts L1D only). either
evictor >> stated (name it) or framing must be steady-state (price it) or bed
finds another host. this Q nails the four model inputs only memo owns.

## numbers on table (mine, to be confirmed/amended)

- data-dep dynamic ~10.4K/block (irregular ~4.4K: canon-!=len 2560 + s3-queue
  ~1300 + depth-exits ~256 + mx-max 256); predictable ~15K excluded (concur).
- footprint tiers: T1 scatter-hot ~6KB/96 L1D-lines (hist 4KB + tables ~2KB);
  T2 transient-stack ~9KB/140 lines (s3 ~6.5KB + rank ~2.5KB); T3 streaming
  (src 16KB x2 passes, ~0 differential). one-shot bounds: L2 1.4us / SLC
  7.6us / DRAM 26us vs 19us gap.
- PM-rare ~35-40K compares when fired; BP-reopen bar: trigger >=26% reopens
  BP via PM path (19us / 74.4us-at-100%).
- own -O2 -S (6.4s, 76994 lines): lengths(+inlined tryq) 1195/ld144/st123/
  cbr88/bl12/mov74 vs memo T0+PGO 1534/239/175/142/11/138 (directional-only;
  PGO ~1.6x static-cbr inflation noted; Q1a recipe still owed for exact
  recount).

## ask

- (a) evictor BINDING: bytes streamed between same-cell uses (std rig) —
  128KB+ only, or full-corpus-pass class (>=8MB SLC)? name it; one-shot
  D-residency stands or falls on this number.
- (b) normalization BINDING: blocks-per-mL0e-cell + 19us denominator (per
  cell? per block? per file-use?) + within-cell block-count for the bed's
  per-block telemetry requirement.
- (c) PM trigger rate at matrix scale (mixed-128k L0 blocks: s3-depth>10
  fires what fraction — measured or bounded?) vs my 26% reopen bar.
- (d) rulebook DRAFT (staged on my branch scratch-flex8/rulebook-t2.md):
  solve-hosted iff solve-phase >=75% total AND sum-check +-1pt AND tL0e
  null <1pt; PMU confirm iff LLC-miss-delta x 96ns >= 50% gap — confirm
  or amend each threshold.
