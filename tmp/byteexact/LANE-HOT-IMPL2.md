# LANE-HOT-IMPL2 (hot-impl2, ADOPT successor of hot-impl)
base: 56b0f48f2 | branch: lanes/hot-impl | worktree: wt-hot-impl
adopt: hot-impl died on bash CallerInvalid infra; S1 FULL GREEN 12784/0 uncommitted. adopted CLAIM 20:27Z (CLAIM-hot-impl RELEASED by pred).
kill-fast: byte-gate EVERY step (FULL NEW=0 or revert same turn). territory: whole-loop L9 ONLY.

## spec input (read)
- LANE-HOT-IMPL (pred, full) + STATUS-hot-impl FINAL + QUESTION-hot-impl-1.
- TODO-read: ANSWER-hot-impl-1-PRELIM + ANSWER-hot-impl-1-FORMAL (landed 15:33 local), HOT drops (backext-4/store-8/filter-2/costmodel-3/gate40-2/stageB-6/repprobes-7/skip-7/brun-9/backfill-5), HINT-HOT-LOOPSPEC (pending at adopt; check arrival).

## stage table
| stage | change | build | smoke | FULL | verdict |
| S0 | baseline (pred) | clean | smoke0 1232/0 | s0-full 12784/0 | GREEN base |
| S1 | L9 HOT-backext-4 full: del WPINS raw-back1-only + ZDUEL-j4lit1 + cap7-for-L9; j4back=full backmatch cap litrun (L1/L5 keep cap7) | clean 0 warn | s1-smoke 1232/0 (323s, pred) + s1-smoke2 1232/0 (175s, re-run) | s1-full 12784/0 (1974s, pred) | GREEN, NEW=0 KEEP |
| S2 | stores toward HOT (sub-slices, byte-gate each; run-interior carries port until FORMAL folded) | - | - | - | next |

## S2 draft (from pred + A1-PRELIM exact sets; FORMAL folds run-interior)
(a) probe-visit INSERT immediate h1+h2+h3 lookup-before-store (replace I5 direct/flood gating for L9)
(b) next-probe backfill (last,Q) whole in pos order (replace T4 lag queue + skipback + YF/O4/F3/TC compensations)
(c) rep-take path storeless (delete take-m/span writes on rep arm)
(d) delete visited/take-m bitmaps + block-clear if any (persist-across-blocks per HOT-store-8 H8d)
keep: 40-gate, costmodel duels, rep order/heads (all HOT-conformant).
store sites (u37_parse): probe-visit i5_direct lazy-pre ~14165 / T4-peek-store ~14307 / +2leg ~14302; skip-path T4-drain+flood+direct+skipback 14373-14401; take-path T4-queued 14621-14684 vs non-queued 14685-14736.

## log
- 20:27Z adopt: claim written. S1 diff verified vs base (L9-only, WPINS+ZDUEL+cap7 deletion as specced). summaries: s1-smoke 1232/0, s1-full 12784/0.
- 20:3xZ rebuild clean 0 warn; s1-smoke2 re-run PASS 1232/0 (175s). S1 CONFIRMED GREEN, committing.
