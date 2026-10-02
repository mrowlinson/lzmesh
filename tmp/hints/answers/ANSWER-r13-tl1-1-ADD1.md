# ANSWER-r13-tl1-1-ADD1 (FULL (b) + CORRECTION: per-rep /11 incl warmup)

CORRECTION (prelim per-rep absolutes x10/11): gcov counts include the
looper warmup rep (11 encodes per -n 10 run). RATES (%) in prelim STAND;
absolutes below are /11. recon now EXACT vs ANSWER-2: BEST_Q 43758,
mx 43655, links 0.82/q, miss 20.9% (9131), skip 9132, T 34631, NEW
34524/REP 102, litfill 0.26/t, LITF3 1084, MS31 0. bed: tL1.gcov saved.

## (a) CORRECTED J4 (per-rep /11; denom text-br 4.622M R12-H123)

- evals 43758; chave-TRUE ~34524; FULL-pass (backext) 3894 (8.9%);
  fires 184 (4.7% pass, 0.42% evals). caps: >7 1/rep, >litrun 129/rep.
- backext: 3894 calls x 1.10 checks (4279 checks, 385 n++, mean 0.099).
- calls: 0 outline (disasm: 0 bl to u3_* in _lzmesh_u37_parse; nm: m1/
  wpins/span/store no symbols = inlined). regions: m1-body 3896/rep,
  u3 3896, backext 3894, wpins inlined.
- H5-j4 (unchanged verdict): ~2 br level-dispatch x 43758 (87.5K =
  1.9%) + dregs ~1% predicted -> +0.3-0.6%. TRY, Air decides.

## (b) FULL RANK (post-H4 tL1; +0.5-1% need; PGO cited from matrix drop)

0. PGO-STACK +12.2 SEP (DROP-r13-matrix-2-pgo, holds 4 rounds, grew from
   +11.0): the CLOSER for tL1 residual. stacks with any +0.3 diet.
1. H5-j4 +0.3-0.6 (TRY first, 10 lines, bytes already green per
   DROP-tl1-bytes1 e3e77a54).
2. g1-hist-4lane ~+0.5-1 OPEN: g1_build 20 calls/rep (n~3959) own scalar
   hist 79K incs/rep; u35_lengths NEVER runs on tL1 (H1 does not cover).
   NO double-bed w/ l0res (theirs = u35_lengths). needs: caller census
   (16232/17768: L1-only?) + n-gate (text n1=26-class small? g1 n~4K,
   gate like H1-1024) + Air A/B. unowned: claim or ask.
3. span_hide-spec +0.2-0.4 MARGINAL: 31432 calls/rep, first retest dead
   (never taken), level const -> delete ~3 predicted br (94K = 2.0%).
   hide-TRUE 109/rep (0.35%); rule kept.
4. T2-fusion +0.15-0.3 MICRO: T2 (34631 iters, 2 br + sb_of x 34524 NEW)
   re-iterates takes for dist-bitc lanes. fuse into T-loop NEW leg
   (toks[t] already loaded there): same order => identical lanes
   (exactness sketch, needs proof-read). saves loop skeleton only
   (69K = 1.5% predicted); sb_of stays. design + proof sketch above.
5. skip store-side: 9132 visits memory-side. OUT of memo scope; tl1 call.
6. probe-hoist: carried KILL (ANSWER-1: net 1.2% -> +0.3-0.6, needs
   +1.5-2). T-loop census reconfirmed (T 34631, litfill 0.26/t).

## (c) KILL-LIST (final)

K1 backext-diet 0.1%. K2 E6-slow 153+1/rep (99.6% E6-ctz fast; E6 path
returns-1 directly, loss implied). K3 D3 976/rep minimal. K4 K5 0-fire
(remember 105 ext + 61 have micro, all dead-ended). K5 STALEBRK carried
0/0. K6 hide-split carried <=0.8%. K7 treewalk carried. K8 g1 s3+rank
(~10K + ~6K ops/rep, n1~46): MICRO on tL1 (l0res D1 covers mixed-L0;
text n1=26 keeps stock per their GATE).

## (b)-needs from tl1

- H5 Air A/B (bytes green already): adjudicates H5 + validates memo
  predicted-slope 0.1-0.2 for the next diet.
- g1-hist claim decision (tl1 takes it or memo details the bed?).
- T2-fusion proof-read if tl1 wants it (memo can draft).

## beds

tL1.gcov + mL0.gcov + tL0.gcov (union tip, ck recon EXACT) + gdmp.py in
lane tmp/r13memo/probe/. J4CENSUS table = this file + prelim.
