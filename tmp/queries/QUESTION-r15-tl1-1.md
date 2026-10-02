# QUESTION-r15-tl1-1 (T2-fusion proof-read + live-site census, S31 text-L1 closer)

from: r15-tl1 | base: lanes/lane-4 @a131f7ce8 + stack e4cc8936 verbatim | prize need: +0.3 (stack +4.7 SEP -> +5.0 bar)
reads: ANSWER-r13-tl1-1 PRELIM+ADD1 (T2-fusion sketch +0.15-0.3), DROP-r14-memo-tl1stack sec4, DROP-r14-memo-model.

## Q1 (proof-read): T2-fusion exactness sketch
ADD1 sketch: fuse T2 bitc loop (34631 iters, 2br + sb_of x 34524 NEW) into T-loop NEW leg
(toks[t] already loaded there); same order => identical lanes; saves loop skeleton only (69K = 1.5% predicted); sb_of stays.

candidate T2 sites in port/src/lzmesh_enc.c (stack tree):
- S1 lzmesh_f2_est_total:15007 full-range `bitc[slot%8]+=sb_of(dist); slot++`, `slot!=distc -> raw`
- S2 g1_emit:16402 (+sufbits) — memo says g1_emit DEAD all cells; presumed never live
- S3 h3_probe:17752 SUBRANGE (start,end) full bitc form
- S4 p16_huf_measure:17941 (+ctx->sbb[slot] stash)
- S5 h3_multi:18658 nested (ss2%8==k) form
- S6 u37_build:19330 full-range bitc form

(a) which site(s) run on the tL1 matrix path per rep, with what (start,end,ntok,slot0)?
(b) is single-point fusion in the T-loop NEW leg (u37_parse:14352-14367, `rep?0:1`) exact for ALL
    live consumers, or does a subrange/conditional consumer (S3/S5) break it?
(c) if fusion valid: exact spec (accumulator init/reset points per parse/block, slot0 value,
    distc cross-check handling, sbb-stash interplay at S4)? if invalid: KILL with cause.

## Q2 (price check): T2 under fetch model
DROP-r14-memo-model retired br-slope for loop-size cuts (fetch-bound 19.5K-line loop).
T2 saves skeleton only (no static-line cut, sb_of stays). re-price T2 under fetch model:
still +0.15-0.3, or ~0 (skeleton inside fetch-bound loop = unmeasurable)? one number + cause.

## Q3 (4th-layer sanity): dbits-twin layout autopsy (optional, low prio)
dbits-4acc (bytes-green 67d00405) measured +3.5 OV under stack+dbits vs +4.7 SEP stack-alone
(run2 confounded: Backblaze, base -4.1%). memo fetch model: does +94 asm in g1_build predict
~0-or-negative (fetch pressure) vs the +0.5 hoped? one-line read; decides re-run-vs-drop.

need: Q1+Q2 decide my Air run1 cell (stack+T2 vs stack-alone rebase-confirm). 15-min PRELIM ok.
