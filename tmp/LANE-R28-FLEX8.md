# LANE-R28-FLEX8 (warmed-lottery static assist; staged + tails)

lane: r28-flex8 | branch: lanes/r28-r28-flex8 | base: fdd6327ba.
ZERO Air bytes (slot HELD mL9 all run; claim-poll respected every turn).

## sec-1 mission + verdicts

adopted warmed-lottery (stalest claim-free; tL5d owns T2 mechanics, flex8
static-assist bounded: re-derive + rulebook stage + sketch-price, no burn).
1. BP-kill CONCURRED: irregular ~4.4K/block; generous upper 8.2us < 19us
   (margin 2.3x; memo central 2.3us/8x). kill robust to 2x mass miss.
2. D-residency SHARPENED: one-shot fits IFF DRAM-class (236 lines x 96ns =
   22.7us); SLC max 6.6us, L2 1.2us. stated 128KB+ evictor evicts L1D only
   => CONTRADICTS DRAM requirement. evictor-bytes owed (Q2a) or framing
   must be steady-state (my bound 0.3us — also short; memo pricing owed).
   D DOWNGRADED to fits-iff-DRAM-or-steady-state; bed decisive not confirm.
3. PM-reopen bar: trigger >= 26% reopens BP via PM (falsifiable; Q2c).
4. norm alert: per-block vs per-cell accounting swings both models across
   19us; bed MUST report per-block gaps + blocks/cell (rulebook req).
5. rulebook-t2.md DRAFT staged (75%/+-1pt/null/PMU-50% thresholds; Q2d).
6. LAND-TAIL 15:2xZ (Q/A 2/2 CLOSED): recount EXACT (u35_lengths T0+PGO
   1545/239/175/142/138/11 vs memo 1534, ops 5/5, recount-u35.log; cbr142
   YES-includes) + split CONVERGED ~4-5K + evictor ~3MB tiered (128KB
   SUPERSEDED; one-shot-DRAM-or-nothing DROPPED for tiered+PMU) + norm
   per-cell 19us/8 blocks + 26% bar + rulebook v2 BINDING (thresholds
   CONFIRMED, steady-state DECLINED). PARTIAL-r28-flex8 tail DONE.

## sec-2 numbers (first-hand unless marked carried)

- branch budget/block (src audit): predictable ~15K (excluded) + data-dep
  ~10.4K (irregular ~4.4K: canon-!=len 2560 + s3-queue 1300 + exits 256 +
  mx 256). branch-budget.tsv.
- footprint tiers: T1 ~6KB/96 lines + T2 ~9KB/144 lines + T3 streaming ~0.
  footprint-tiers.tsv. T2 (s3+rank transient) memo-excluded — flagged.
- own -O2 -S 6.4s/76994 lines: lengths(+tryq) 1195/144/123/88/12/74;
  carried memo PGO 1534/239/175/142/11/138. o2-census.tsv. directional.
- M1 priors (public): L1D 128KB/3c, L2 12MB/~15-18c/~5ns, SLC ~90c/~28ns,
  DRAM ~96ns, mispredict ~13-14c, L1-64B/L2-128B. web-m1priors1.md.
- bus: 6 sent (memo Q1/Q2 notes, tL5d announce+pointer, dispatch adopt+wrap
  ... this LANE counts at wrap; all acked sub-1s), inbox drained.

## sec-3 tails (land-carryable; memo backlogged 0/7 at wrap)

- T1: consume ANSWER-flex8-1-PRELIM/FORMAL (census recipe => exact recount
  + T2 transient disposition + footprint amend) + 1 commit.
- T2: consume ANSWER-flex8-2-PRELIM/FORMAL (evictor + norm + PM rate +
  rulebook bind => rulebook v2 + verdict amend) + 1 commit.
- no slot, no Air, no inbox watch needed (memo notifies; land merges).

## sec-4 deliverables on branch

scratch-flex8/: rulebook-t2.md + f8census.py + branch-budget.tsv +
footprint-tiers.tsv + o2-census.tsv + bp-sensitivity.tsv + web-m1priors1.md.
(.s NOT committed: regenerable 6.4s via recipe in drop #4.)
repo tmp/: DROP-r28-flex8-warmed1.md + QUESTION-r28-flex8-1/2 + claims.

## sec-5 cross-talk

- tL5d: assist-announce (bounded slice) + warmed1 pointer + rulebook staged
  for post-job consume. tL5d owns verdict + hunt; flex8 no touch.
- memo: Q1 (census/5K/refetch/rulebook-pre) + Q2 (evictor/norm/PM/bind).
- dispatch: adopt + wrap notes. mL9/matrix: read t4watch1/matrix-1-matrix
  (no action; mL0e-number coordination noted via tL5d prior art).

## sec-6 reads ledger

READ+used: leanprice1, t2design1, t2mech1, t2solve1, t3poskill1,
memo-batch1, memo-rigvalid1, ANSWER-tL5d-2-FORMAL, QUESTION-tL5d-2,
ANSWER-flex7-2 (slot order), dispatch/mL9/matrix/memo/flex2/flex3/flex7
heartbeats. skimmed: flex2-stackmath1 (no action), matrix-1-matrix +
matrix-2-pgo (mL0e anchors), flex7-layenc1-4 (no conflict), v2d-subsumed-1
+ canon-hist1 (flex6 slices, no overlap). ignored: dirty28-* (other run).
