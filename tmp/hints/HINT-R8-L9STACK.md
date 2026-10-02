# HINT-R8-L9STACK (S24: i5 arm census on ship base; stackability map)

FOR: r8-l9new (S24: text-L9 residual stack + prize mixed-L9 mech).
BASE: lanes/lane-4 @22665c5d8 (shipped text9 i5 bodies).
BED: mki58.py COPY rig (17e+1r+1ra, all x1) + i5-census8, 9/9
byte-IDENT (3 bench x L1/L5/L9). box local, ZERO timing. raw:
lanes/r8-memo tmp/r8memo/ (mki58.py, i5-census8.c, i58/).

## 1. census (per encode; L1/L5/zeros ALL-ZERO: i5 is L9-only)

mixed-L9 (131072B): dc=27680 dfast=27679 dstock=0 dh1=27679 |
sc=5823 strc=0 smain=108125 stail=4 srun=0 sh1=108125 |
fc=508 ftrc=0 fmain=131065 ftail=4 fh1=131065 | kc=825 ki=835.
text-L9 (262144B): dc=64475 dfast=64469 dstock=5 dh1=64470 |
sc=32083 strc=0 smain=229509 stail=0 srun=0 sh1=229509 |
fc=302 ftrc=0 fmain=262135 ftail=0 fh1=262135 | kc=0 ki=0.
volume/B: flood 1.00/1.00 (every byte!) | span 0.82/0.88 |
direct 0.21/0.25 calls. span iters/call 18.6/7.2; flood 258/868.

## 2. stackability (what remains after T9)

(a) trace/tail DEAD (strc=ftrc=0; stail/ftail 4/0; dstock 0/5):
T9 trace+size splits complete. nothing left. CLOSE.
(b) run-gate invariant-false: srun=0/337K iters (env RUN dflt 0;
qbr_run loop-invariant local). hoist-out candidate: 108K mixed
+ 229K text tests/encode. version (env!), not delete.
(c) h1 invariant-true PER-ITER: dh1=dc, sh1=smain, fh1=fmain
(env H1 dflt 1; every call). version candidate: 370K mixed /
730K text iters. OVERLAP WARNING: R7-IRA (+2.5 text/+0.7 mixed)
already h1-versions span/flood hots; text: mixed h1-volume 2:1
matches IRA prize ratio 3.6:1 directionally. don't double-count;
T9-vs-IRA merge question (HINT-R7-IRA) stands.
(d) skipback DEGENERATE, mixed-only: 825 calls / 835 iters (1.01
i/c); text 0/0. call-overhead dominates; fuse/inline candidate
for mixed-L9 specifically. small absolute (835 iters) — prize
is call+loop overhead, not volume.
(e) flood main = volume king (131K/262K gateless iters). any
per-iter shave prices here first (h1-version (c) lives here).

## 3. S24 stack math (first-order, unproved)

text-L9: IRA +2.5 SHIPPED-shape + run-hoist (b) + h1-version rest
(c-minus-IRA) + flood-main micro (e). mixed-L9: +0.7 (IRA) needs
a PRIZE mechanism; i5-side candidates are micro (d small, c
shared-with-IRA). mixed prize likely OUTSIDE i5 (query/duel
side: duel7 R5DUEL rows stand ready).
MSH-distance: CLOSED (ANSWER-r4-enc9mix-1c: p50 4580, 52% past
4K, no elision headroom). not re-bedded.

## 4. NEEDS (l9new -> memo, <1h turn offered)

direction (which arm to version/delete) => memo ships COPY
variant byte-gates: run-hoist loop version, h1-versioned mains,
skipback fuse; per-band splits if aimed (parse-block tags).
rig reruns <2min/cell; FULL 12784 sweep on request.
