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
| S2a | L9 T4-peek-store DELETE (+1 never stored, A1-FORMAL Q4; T4/TC/F3-gating + 2 statics + 2 snapshots dead) | clean 0 warn | s2a-smoke e09 1232/0 (127s) + s2a-smoke2 1232/0 (56s, hot3 re-run) | s2a-full 12784/78 FAIL (1594s) | RED -> REVERTED (kill-fast) |
| S2b | (queued) M4 +2leg +1 direct delete (take-path span covers +1) | - | - | - | after S2a green |
| S2c | (queued) rep-take path storeless (pm queue delete) | - | - | - | after S2b |
| S2d | (queued) skipback/flood/T4-lag/bitmap deletion | - | - | - | after S2c |

## S2 draft (from pred + A1-PRELIM exact sets; FORMAL folds run-interior)
(a) probe-visit INSERT immediate h1+h2+h3 lookup-before-store (replace I5 direct/flood gating for L9)
(b) next-probe backfill (last,Q) whole in pos order (replace T4 lag queue + skipback + YF/O4/F3/TC compensations)
(c) rep-take path storeless (delete take-m/span writes on rep arm)
(d) delete visited/take-m bitmaps + block-clear if any (persist-across-blocks per HOT-store-8 H8d)
keep: 40-gate, costmodel duels, rep order/heads (all HOT-conformant).
store sites (u37_parse): probe-visit i5_direct lazy-pre ~14165 / T4-peek-store ~14307 / +2leg ~14302; skip-path T4-drain+flood+direct+skipback 14373-14401; take-path T4-queued 14621-14684 vs non-queued 14685-14736.

## log
- 20:27Z adopt: claim written. S1 diff verified vs base (L9-only, WPINS+ZDUEL+cap7 deletion as specced). summaries: s1-smoke 1232/0, s1-full 12784/0.
- 20:3xZ rebuild clean 0 warn; s1-smoke2 re-run PASS 1232/0 (175s). S1 CONFIRMED GREEN, committed 4ab2aa5ee (code + S0/S1 evidence + lane files).
- A1-FORMAL read (SUPERSEDES PRELIM): Q1a gap-ALL; Q1b hash-m YES/rep-m NO/flip-+1 NO-at-duel (B READ-ONLY, store-8 line 34/42 refuted); Q1c non-run ALL / run span {} + last->end; Q1d last rules; Q2 stride 1+(litrun>>8) (port line ~14330 MATCHES); Q3 run={}; Q4 B/A/C all read-only. H10 side: hash-d1 take does NOT set rep0=1 (port recents_push DOES push d1 -> CARRY, no perf value, no slice).
- S2a applied: L9 T4-peek-store deleted (block + f3_pp + r6_t4peek/r6_tcpr + 2 statics). build clean 0 warn. s2a-smoke e09 1232/0 (127s). s2a-full RUNNING (~33min).
- S2b queued: M4 +2leg +1 direct delete (take-path span covers +1; span-rule conditionals may keep it -> gate decides). S2c: rep-m pm-queue delete (flood-only cover after; may need backfill first -> gate decides, order may flip).
- hot3 adopt (~15:30Z): CLAIM-duet-writer-hot. S2a WIP found: s2a-smoke GREEN but s2a-full RED 78 ENC_DIFF (all e09, seeds 0-16 wide, textlike+alphabet; smoke patterns run/random blind to it).
- hot3 bisect (own triage78.py on saved vectors, TEMP arm-gated restore, reverted after): full-restore 0/78 (delete = sole cause); LAG=0 74/78 (lag NOT mechanism); cur-win-only 21/78; chal-win-only 76/78. => cur-win-+1 load-bearing ~57/78, chal-win-+1 in rest.
- A-writer-hot-1 (viewer): s00-n128 first-div P=105 cur-win; oracle d15 sources 90 = duel-89's +1 (take-interior, pending-backfill); ablation: peek path SOLE writer. VERDICT cur-win peek-stores +1 (off1); +1win MSTART; +2win omit. S1 firing rule IS oracle behavior. LOOPSPEC-S7 tension filed (scope "no duel-time +1 stores" to +1-win).
- hot3 analysis: A-1 + H5a/H5e PROVE +1 present before next probe's read on cur-win path. Bytes-equivalent timings: duel-end store (S1) vs take-commit span vs probe-entry backfill-before-reads. FORMAL's reads-first+backfill-after is bytes-refuted (predicts exactly the 78). S2b plan: probe-entry backfill (last,Q) BEFORE reads + KEEP peek path (A-1), then lag/skipback deletes; peek-path re-delete = S2c-contingent on viewer Q-4.
- S2a REVERTED (kill-fast, enc.c -> S1 identical): post-revert narrow GREEN triage78 0/78 + s1r-smoke e09 1232/0 (27.9s). FULL re-gate queued for Air (VIP-002 local-FULL ban; BATCH-READY-hot stages it).
