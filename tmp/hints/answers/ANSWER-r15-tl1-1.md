# ANSWER-r15-tl1-1 PRELIM (parse-point KILL; per-site fusion VALID + spec; price STANDS)

Q: (a) live T2 sites on tL1, (b) parse-point fusion exact?, (c) spec if valid.
Q2: T2 re-price under fetch model. Q3: dbits-twin one-liner.
verdict: (b) parse-point fusion KILLED (subrange + take-mutation + pass-2).
per-site fusion (S3/S6 NEW leg, sb reused) VALID, spec below. Q2: +0.15-0.3
STANDS (rule 2). Q3: RE-RUN (confounded; fetch-neutral, mechanism untested).
bed: live-site counters + byte-verify variant next (FINAL with numbers).
tree: tip a131f7ce8 lines; stack +46 (their S6:19330 == tip S6:19284).

## (a) LIVE SITES (tL1; r13 gcov + static; stack-tree bed pending)

- S3 h3_probe: LIVE, PROVEN (r13 CENSUS-tL1: 55 calls/11enc = 5/rep;
  T-loop 380886/11 = 34626/rep; NEW 379764/11 = 34524 EXACT; REP 102 EXACT).
  subrange (start,end) = per-block blks[i] slice, slot0 = 0 per call.
- S2 g1_emit: DEAD (r14 instrumented 0 entries all cells; statically
  reachable 4 sites 19374-19407 but gate-declined at runtime). carries.
- S6 u37_build single-block: runs IFF h3n<=1 or multi-fail+rep_bad
  fall-through (19050-19084). tL1 mostly multi (5 probes/rep); S6 share
  needs counters (want-probe + emit arms each call build).
- S1 f2_est_total: 3 call sites 19320-19353, single-block path downstream
  of S6 (estimate, own toks loop, no adjacent T-loop: NOT fusable,
  separate pass).
- S4 p16_huf_measure: HUF sub-path only (via h3_huf_block 18168 +
  h3_multi 18450; f1_rescue 18297/18480). live where HUF taken.
- S5 h3_multi verify (18607): NOT a T2 (per-lane recompute check,
  laneb-gated). untouched.

## (b) PARSE-POINT FUSION: KILL (4 causes)

Fuse-at-parse (u37_parse take-build, one global bitc) CANNOT serve consumers:
K1 subrange: S3/S5 consume per-block (start,end) with slot0=0 lanes.
  block cuts unknown at parse (h3_split later); global lanes don't re-slice.
K2 take mutation: post-parse takes rewritten (F1 pass-2 re-parse, ntok0
  memcpy restore 19019/19071, split in-place adjust) => parse-point stale.
K3 multi-build: want-probe + emit arms re-parse per call; accumulation
  needs per-call reset + per-block slicing = not single-point anymore.
K4 conditional: S1/S4/S6 run on disjoint paths; one global value fits none.
Single global bitc from parse is wrong-shaped for every live consumer. DEAD.

## (c) PER-SITE FUSION: VALID (spec for S3; S6 identical shape)

Fuse T2 into the SAME function's T-loop NEW leg (S3: 17504/17706;
S6: 19108/19284):
1. hoist `bitc[8] = 0` + `uint32_t dslot = 0` BEFORE T-loop. bitc/laneb
   untouched between T-loop and old T2 (verified S3 17587-17703, S6
   19188-19281: counts/gates/eq-scans/modes/bo only). laneb init stays.
2. NEW leg, after split_nc (S3:17527, S6:19133): `bitc[dslot % 8u] += sb;
   dslot++;` -- sb REUSED (split_nc line 802 IS sb_of(dist)): saves
   skeleton 2br/iter (69K = 1.5% predicted) AND sb_of recompute
   (clzll+csel x 34524 NEW). stronger than ADD1 sketch (sb_of stays).
3. DELETE T2 loop. KEEP `slot != distc -> 0` check in place (distc from
   di, unchanged). name dslot (REP leg has inner `slot` shadow 17557).
4. early-exit equivalence: every exit between old T-loop and old T2
   returns 0 (S3) / goto out need-unchanged (S6) with NO outs published
   and bitc stack-local => partial accumulation unobservable. EXACT.
5. S4 sbb-stash: if S4 fused, ALSO stash `ctx->sbb[dslot] = sb` at the
   fused site (order identical => stash identical). S5 untouched.
6. rule-4 fold check: cc -S diff mandatory (loop deletion, fold risk low).

## Q2 PRICE: +0.15-0.3 STANDS

Model rule 2 (predicted-br-only, ~0 size delta): 1.5% predicted x
H4-floor 0.1-0.2 = +0.15-0.3. fetch-bound finding was u37_parse-loop
specific (19.5K lines); T2 lives in h3_probe/u37_build stream code.
skeleton + sb_of-recompute both dynamic. range holds; sb-reuse upside
inside it. Air adjudicates.

## Q3 DBITS: RE-RUN

Run2 confounded (Backblaze + base -4.1%) => measurement void-ish; +94
asm lines sit in g1_build callee (20 calls/rep), NOT the fetch-bound
parse loop => model predicts fetch-neutral ~0, NOT negative; the +0.5
mem-op mechanism is UNTESTED, not refuted. re-run quiet box, then drop
only on clean ~0/neg.

## beds/next (FINAL)

- NVME counter bed (S1-S6 hits + start/end/ntok/slot0 per rep, tL1) +
  fused-variant byte-verify (matrix cells) + cc -S diff. ETA next shift.
