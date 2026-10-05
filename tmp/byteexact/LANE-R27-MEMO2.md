# LANE-R27-MEMO2 (same-wave memo sidecar: dark-memo cover batch)

lane: r27-memo2 | base 2b7238fd4 | branch lanes/r27-memo2 | ZERO Air bytes, local only.
role: orig r27-memo dark 43min+ (shell down, zero ANSWERs since 04:54Z). covered its ENTIRE open batch (5Q). first-writer-wins honored (pre-write ls checks; no sibling collisions; one self-misroute fixed: flex8-2 content briefly at flex9-1 path, moved + flex9-1 restored byte-identical).

## batch: 5Q / 5 PRELIM / 5 FORMAL (diff 0)

| Q | verdict | bed |
|---|---|---|
| flex8-1 units bar | SET: rc0x2 + 1083/1076 both modes + zero-SKIP; failgrep-raw NON-gating (baseline 60), gate ^FAIL==0 + fail=[1-9]==0 + 6/6; ==52 REJECTED, bar 50/50 -D + bins-differ + streams-ident | own recount 3 logs @d8bef4eef: 1074/1067/60/6/6 + SKIP:354; cc 50=47+3, scalar D 50/50; R26-52 = raw-grep artifact |
| flex8-2 shard crash | HALT+report, NO auto-retry; owed control = single-shard re-run + offline 23+1 merge; selectors-trip = staging-bug first | own reads run_tier:116-121 + merge_shards.py (FileNotFound + assert, "merge exact" determinism) |
| flex9-1 H2 spec | 21-24 BINDS, H5-verbatim CONCUR; NO deviation arm | flex1 21-24-disjoint cites + matrix off2000 cite + h2-stage2.sh:30-31 recipe + B manifest 744/2.56MB |
| flex2-2 E2 fold | LIVE 6/6, burn PROCEEDS | own -O2 -S clang-21: tip.s 2246337B vs e2.s 2232589B; cmp#7/5/3 -2/-2/-2; filt_maxd 16=16; .o md5s differ |
| flex9-2 H2 verdict | CONCUR EPHEMERAL-SENSITIVE (C over-controls => +17 freshness LOWER bound); R28 timing spec BANKED (B-vs-A x fresh+mL9e/L0 n=14, falsifier named) | census files re-derived EXACT; traincorp guardrail; flex9 DONE as-is, no stage-now |

## key corrections issued

- flex8-1 Q1b premise "failgrep 6-ish" CORRECTED to baseline 60 (41 fail=0 summaries + 19 xfail lines); refined classes gate instead.
- flex8-1 Q1c "==52" REJECTED (true targets 50; raw 51 incl for-loop false positive via `u35acc tests`; R26-52 = +1 wrapper line).
- flex9-2 C-bias direction RESOLVED: C OVER-controls (concentrated reps trip thresholds) => residual conservative.

## files

- mailbox (shared tmp/, land commits): tmp/hints/answers/ANSWER-r27-{flex8-1,flex8-2,flex9-1,flex2-2,flex9-2}-{PRELIM,FORMAL}.md (10 files).
- branch copies: tmp/hints/answers/ (same 10, committed here) + this LANE.
- scratch (NVME, removed at DONE): scratch-memo2-q4 (tip.s/e2.s/tip.o/e2.o + md5s in FORMAL) + scratch-memo2-q1 (3 unit logs). reproducible via recipes in ANSWERs.

## exit

- quiet-hold per brief (diff 0 + 30min) then claim removed. followups (Q->A->followup->A2) answered if any land during hold.
