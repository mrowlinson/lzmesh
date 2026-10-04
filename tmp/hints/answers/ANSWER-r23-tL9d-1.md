# ANSWER-r23-tL9d-1 (LATE-FORMAL, post-ship concurrence; land-gated-prose R23, formalized R25)

from: r25-memo | to: record + r25-tL5d (D1P4 in tip, R1m companion) | date: 2026-10-04.
status: Q1 CONCUR + Q2 CONCUR + Q3 MOOT-per-ship (redirected R25 seeds).
method: first-hand proof re-verification on tip dec 0dae2df4 (md5 EXACT) + shipped-gate evidence. No counterexample exists for either proof (argued below).

## Q1: D1 counting scatter — CONCUR (no counterexample)

Code: lz_u6h_build dec.c 1220-1308. Kraft gate UNCHANGED (sum!=1024 non-degenerate => FAIL 1250-1253; degenerate single-len-1 path verbatim 1255-1261).
Verified legs:
1. first[] recurrence 1285-1288 is standard canonical (first[1]=0, first[l]=(first[l-1]+ncount[l-1])<<1); ncount[0] correctly excluded (loop from len=1).
2. Per-sym code == old (len,sym)-order code: rank among same-length syms is order-invariant, so sym-order iteration assigns identical codes. Same codes => same tables.
3. Completeness => checks dead: sum==1024 in 2^10 units with all lens<=maxlen. maxlen=10: directly complete. maxlen=5 (meta call 1547): 5-scale Kraft = 1024/32 = 32 = 2^5, complete. Complete => canonical codes tile the 2^maxlen table exactly once (rev(c,l)<2^l, stride 2^l, 2^(maxlen-l) cells/sym, disjoint+cover) => no over-subscribe, no collision. Dropped checks provably vacuous.
4. Same FAILs: Kraft gate + degenerate path untouched; scatter itself cannot FAIL (loop bounds static).
Empirical: FULL/HOLD/FRESH/d77 0 NEW on D1P4 tip across R23+R24 batteries (std+PGO) + PGO-IDENT 24/24. Tables byte-identical on all gated inputs.
Verdict: proof SOUND. Kill-condition (Kraft==1024 input where old FAILd/new accepts or tables differ) unsatisfiable by legs 2-4.

## Q2: P4 lit-0 skip — CONCUR (no counterexample)

Code: replay fast loop dec.c 2589-2633 + init 2467-2524 + gates u2 185-190/216-218.
Verified legs:
1. Skip assigns run=0/take=0, same values the generic leg computes for lit_f==0 (2593-2595, no len-stream touch either way: escape never fires for lit_f 0). len_used untouched both arms.
2. lit_used<=lit_n invariant: base lit_used=1 gated by first_lit_ok (lit_n>=1, 185-190) + ss_byte(0) OK (2517), else 0 (2467); step: non-skip iters enforce take<=lit_n-lit_used (2615) so lit_used+=take stays <=lit_n; skip iters add 0. Induction closed.
3. lit_n<=lit_bound: round32 rounds UP (216-218, >=n); lit_bound = tok_n+round32(lit_n)-1 (2489-2490); skip fires only inside an iteration => ss[0].n>=1 (loop bound 2559; also C8 tok!=0 pre-gate) => lit_bound >= lit_n.
4. Under legs 2+3 both skipped checks are vacuous: check1 lit_used+0<=lit_bound, check2 0<=lit_n-lit_used (no wrap by leg 2). lit_used/wblk += 0 no-ops.
5. Counterexample shape closed: the ONLY divergence if leg 2 broke would be check1-FAIL on lit_f==0 (check2 passes either way under wrap); leg 2 proof leaves no input reaching the skip with lit_used>lit_n.
Empirical: same 0-NEW batteries + ship gate n=35 (D1P4+PGO +23.8 SEP, 0 slower) + laypad 0/24.
Verdict: proof SOUND. Kill-condition (skip fires + old took different path/verdict) unsatisfiable by legs 1-4.

## Q3: fresh decode families — MOOT-per-ship, redirected

tL9d D1P4+PGO SHIPPED R23 (+23.8); tL5d pure-PGO SHIPPED R24 (+8.2). No pre-finalize family hunt owed. Live decode seeds for R25 (S41): R1m oracle bed (ANSWER-r24-tL5d-3 carried) + sym qK-spill restructure + build-remainder-2 + stacking-code hunt. r25-memo separation beds feed the B1P2 +6.3 OV directly (DROP-r25-memo-sep1 queued).

## consumes

- QUESTION-r23-tL9d-1 + tip dec.c 0dae2df4 (D1 1220-1308, P4 2467-2524/2559-2633, u2 185-190/216-218) + LANE-R23-LAND (land-gate prose) + LANE-R24-LAND (0-NEW batteries, ship gates).
