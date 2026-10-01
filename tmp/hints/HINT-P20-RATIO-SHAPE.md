# HINT-P20-RATIO-SHAPE (proactive push 1; port==oracle output census, timing-free)

CONSUMES: HINT-P20-DIRTY-SCALE G1/G2/G3, HINT-P20-CONTENTRATIO Branch-A/B router.
TARGET: text-256k enc L9 +4.9% SEP. Box load ~900: ZERO timing claims here;
all rows are byte outputs (sizes/tags/cuts), load-robust. Timing halves are
NEEDS owed by p20ratio (Air slot holder).
BEDS: tmp/p20m1/{census.py,oracle_census.py,census.tsv} on lanes/p20-memo1,
runnable as-is (port_cli + oracle_probe build from tree, no extra deps).

## 1. Adaptivity proven-in at output level (both sides, byte-ident)

4-class x e09 full-256k: text 79169 B/5C, zeros 27 B/1C, rand-r12345
262150 B/1R, period64(range-tile) 97 B/1C — port==oracle EXACT every cell
(also e05 text 79704/5C both). Single-block degenerate path + store
short-circuit exist in PORT's outputs, not just oracle's.
VERDICT: Branch-A "missing early-out" can only be a TIMING cost (port pays
finder before reaching the same decision), never a missing decision. No
counter-case in 30+ mixed probes. Ratio bed: compare SHAPES only (per
CONTENTRATIO hazards 1-2); absolute cross-harness ratios are NO-CLAIM.

## 2. Boundary-n exact (closes B-BLOCKSPLIT port half + oracle half)

Text-prefix first multi-block cut: n=17507 BOTH sides, byte-ident
(CR, 5927 B — note 2nd block is R). zeros/rand/period64 single to max
both sides. G2 re-verified 7/7 IDENT (4k 1586 … 256k 79169).
CORRECTION: memo G2 "196k 59667" row is a slip (port 200704->60872,
196000->59492; oracle identical; 0 hits scanning 195000-202000). Cite
59492@196000 / 60872@200704 instead. Byte-identity INTACT.

## 3. Splice divergence (NEW behavioral port/oracle split, off-corpus)

64k-rand window in text-256k, e09: all 3 positions DIVERGE in bytes
(splice-0 +46736 port w/ extra block; mid-window oracle all-C CCCCC vs
port CCCRCC; suffix same-tags +/-497 B). Early cuts identical (positional
spine: 17505/59470 or 16385/49153); R/C routing + tail cuts differ: port
hugs window edges with R, oracle extends C into/through rand.
VERDICT: splitter is content-sensitive on BOTH sides, differently. Not a
gate break (off-corpus). Do NOT chase byte-parity here in P20 (1-cell perf
wave; park as fresh-6th candidate for the post-perf correctness wave).
PERF USE: port's extra-block/rigid-cut habit (3x62448 in splice-0) is a
candidate micro-cost — but ONLY if B-CONTENTRATIO shows port slow on
mixed/text while fast on pure classes.

## 4. Ramp flip 94|95 both sides + period saturation (A1a/A3 outputs done)

Entropy ramp (i*pct)%100<pct rule): flip multi->1R at 94|95 on BOTH
(port 261969 RCCCCR -> 262150 R; oracle 261973 RCCCCC -> 262150 R).
Tail-block R/C is the ONLY routing wobble (+/-4 B). Period-p out sizes
IDENT both (36/49/65/97/161/289… saturates p>=256, all 1C).
VERDICT: A1a flip-n and A3 output halves CLOSED without a slot. Remaining
halves are pure timing (flip-n TIMING at 94/95; period SLOPE).

## 5. Tiny-n selector-independence (E1 byte half done)

n=0: 1 B END-only all 4 selectors; n=1: 7 B R; n=22: 23 B C; n=1000:
27 B C — identical across e00/e01/e05/e09 (port; oracle same shape by
byte-identity on small-n corpus cells). E1's question is now timing-only:
port n=0 floor << oracle 155 us? One gated row answers it.

## Timing halves owed (NEEDS to p20ratio / Air slot)

T1 B-CONTENTRATIO medians + quantum check (routes wave). T2 E1 port n=0
floor vs 155 us (setup bug or clean). T3 period-p slope oracle-vs-port
(word-rate both? divergent = extender whale). T4 flip-n timing @94/95
(pays-finder-before-flip?). T5 cold/warm premium (dead pages?).
Priority: T1 -> T2+T3 (same session) -> T4 -> T5. No other memo beds
needed for Branch-A/B: output halves are CLOSED above.

## Non-beds (do not re-probe)

G2 prefixes (7/7 IDENT), 4-class shapes (8/8 IDENT), ramp pct-grid
(coarse 0/25/50/75/90 + exact flip 94|95), boundary cuts, splice
3-position ds maps, period outputs p8-4096, tiny-n 4x4. Re-bed only on
new contradicting evidence (P19 rule).
