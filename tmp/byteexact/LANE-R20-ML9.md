# LANE-R20-ML9 (MIXED-L9 flagship on H9 tip: emit-side map + nparse + T1 cross-talk; HOLD)

branch: lanes/r20-mL9 | base: lanes/lane-4 @b1998617f (enc 3fec8aa3, H9 in tip, 0 R19 ships).
worktree: /Volumes/NVME/lzmesh-cleanroom/waves/wt-r20-mL9 | style: caveman.
verdict: HOLD (no mL9-owned ticket >=5-plausible; stack ceiling ~3-4%; T1-genbit is tL9-owned).

## 0a. WHY HOLD (stack math)
- killed with proof: multi-parse (nparse=1/build all 9 cells, P11/P14 fused; P10 6-parse lead dead), emit double-build (measure builds once into ctx, emit consumes; read + graph), per-block table sharing (bytes change), peek-mixed (memo CLOSE, bedded), S6/sinks (LEAVE stands), tabinit skip (P10 + cold-miss), alloc-fuse (~0.5%, OOM-shape risk).
- remainder ceilings: bestcall micros ~1-2% (hashes minimal 1mul+shift, loads L2-bound per V1) + emit micros ~1% (memo emit1: diffuse 7+ leaves, biggest huf_emit 5.0% delete-everything touches bar with no mechanism) + SIMD span KILLED (memo simd1: 5 structural bars, u64-mul non-native + transfer floor + no scatter + mixed 52% collide) + alloc ~0.5%. sum ~2-3% < +5 bar. no Air burn on sub-bar stacks (bar discipline).
- fresh mechanism T1-genbit (P10 reopened by regime change, net est +2-4%) is tL9-owned; mL9 inherits via shared L9 path if it ships. cross-talk sent (mixed prize 7.2% + L5-shared-r0 reshape risk + mixed-bytes offer). no duplicate build.

## 0. HEADLINE
- shape (H9 tip, mixed-L9, sample 25s/16834): bestcall 68.6% / tabinit-memset 7.2% / huf-build 9.3% (nblocks=3, per-block necessary) / huf-emit 5.2% / h3-probe 2.7% / malloc ~1.5% / dispatch ~1% / getenv 0.03%.
- nparse bed: 1 parse/build all 9 corpus cells (f1-fixpoint not taken on bench corpus); p11_arm returns TRY without want(); pins mL9e=32708/mL1e=34181/mL5e=32799 EXACT.
- h3 bed: nblocks=3 mixed-128k / 5 text-256k, all levels. memo emit1 corroborates (g1 12/16, probe 3/5, huf_emit 5.0%).
- tip.s 76994 lines EXACT (R19 datum pinned). builds warn 0 (tip + 2 beds).
- memo: Q-r20-mL9-1 PRELIM consumed (Q3 CLOSE + Q2 closed + Q1 FORMAL-pending, shapes NONE/HOLD). FORMAL carried at finalize (verdict independent).

## 1. VEHICLES
- none. no lane-tree port/ change (tree == tip 3fec8aa3 verified by md5).

## 2. KILLS (with proof)
- multi-parse/trial-probe: nparse=1 (bed), P11-A/P14-S1 fused long ago (code read 1858-1934 + 1827-1857). P10 follow-up dead.
- emit double-huffman: p16_huf_measure builds g1 tables once, stashes ctx (18132-18144), p16_huf_emit consumes. graph: measure-subtree 1513 vs emit 838 = build vs pack, not double.
- per-block table sharing: block streams differ (li/ti per block); sharing changes bytes. exactness kills.
- peek-mixed: memo DROP-r20-memo-peekmix1 (win 16.76 vs 16.82 text, h1-EMPTY still wins 7.43%, all3-EMPTY check >= savings). CLOSE accepted, leg closed.
- tabinit skip/touched/epoch: P10 stands for skip/touched/epoch (append math + hot-path tax + cold misses); GENBIT variant is new (tL9 T1, not mine).
- S6-second-sink: ANSWER-r19-mL9-2 LEAVE re-read + memo PRELIM Q2 closed. no sub-variant.
- alloc-fuse: ~15 mallocs/encode ~1.5% traffic; fuse saves overhead-only ~0.5% with OOM-shape risk. below bar.

## 3. COMMS
- filed: QUESTION-r20-mL9-1 (day-1 re-file of Q-r19-mL9-3) + notify, DROP-r20-mL9-nparse1/shape1 + notifies, STATUS-r20-mL9 hb1-3, ANNOUNCE, T1 cross-talk (tL9), prelim-consumed notes. all route-field addressed after dispatcher's self-tag footgun note (my ANNOUNCE bounced home, owned).
- consumed: S36, LANE-R19-PARENT/ML9, LANE-R18-ML9, ANSWER-r19-mL9-1/2 FORMAL, ANSWER-r19-mL9-3 + ANSWER-r20-mL9-1 PRELIMs, DROP-r20-memo-peekmix1/emit1/simd1, DROP-r20-tL9-census1, dispatch BUS-UP + acks.
- acks: inbox drained per-turn (all sends routed/acked; no breaches by me). triples in shared ack-log.
- claims: NONE (no PMU, no Air — nothing priced >=5).

## 4. EVIDENCE
- branch tmp/r20mL9/: shape/shape_mL9_emit.txt (59KB sample), beds/nparse_allcells.log + h3_nblocks.log + build-{tip,nparse,h3}.log (warn 0), bytes/pins.txt (enc 3fec8aa3.../dec + tip.s 76994).
- branch mailbox: tmp/queries/QUESTION-r20-mL9-1.md + tmp/hints/drops/DROP-r20-mL9-{nparse1,shape1}.md + tmp/comms/heartbeats/STATUS-r20-mL9.md.
- NVME waves/r20-mL9/bed/ (scratch): tip/nparse/h3 benches + .o/.a + tip.s + dosample.py (wiped at land).

## 5. PERF
- no Air run (bar discipline: no >=5-plausible ticket). local box load ~150, wall timing not decision-grade; all prices via counters + sample ratios + code reads.
- pp: rel-uplift N/A (no vehicle); gap-share N/A (no SEP faster cell). L5-neutrality: moot (no vehicle); T1 risk flagged to owner lane.
- layout gate: NOT run (no ship claim; standing gate awaits future stack).

## 6. VERDICT: HOLD (no vehicle)
- bar: flagship >=5 SEP + 0 SEP-slower anywhere. best-case stack ~2-3% (all unbuilt micros, SIMD dead) < bar. nothing to A/B.
- land: merge NOTHING to port/ (tree == tip). merge LANE + Q + drops + heartbeat + tmp/r20mL9 record only.
- carry (S37 seed): T1-genbit (tL9 ticket; mixed inherits iff shipped L9-gated + L5-neutral) + memo FORMAL Q1 (read-across) + bestcall/emit/alloc micro-stack (~2-3%, needs 2+ fresh points).
- Q status at finalize: QUESTION-r20-mL9-1 PRELIM-answered, FORMAL carried (memo resident till LAND; verdict independent per R19 precedent).
