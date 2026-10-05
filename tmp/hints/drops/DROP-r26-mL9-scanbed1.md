# DROP-r26-mL9-scanbed1 (runs14 residual micro KILLED: inner first-diff cold 98.8% len-1; h3 FULL-counter bed launched)

lane: r26-mL9 | local box, ZERO Air bytes. counts only (wall untrusted).

## scan bed (scratch scanbed.c, stock loop verbatim, bench corpus whole-input)

- text-256k: outer 21846 (NBCAP) inner 319. mixed-128k: outer 21846 (NBCAP)
  inner 14381. zeros-64k: outer 1 inner 65235.
- run histogram: len-1 43172 (98.8%) / len 2-7 497 / len 8+ 24. nbcap 2/3.
- verdict: inner first-diff byte loop COLD (real inputs are len-1 runs;
  only zeros/long-runs iterate). word/NEON first-diff micro = DEAD (no mass).
  outer loop minimal (store+add+cmp). residual 2.3% structural. KILLED.
- caveat: whole-input calls; real p11 calls are per-block-slices (distribution
  same family; inner-cold conclusion robust).

## h3 bed (launched bg)

- counter CLI (scratch mk_h3count.py, COUNT-IDENT byte-identical, warn0):
  iters + arm1/2/3 + seacut L1/L5/L9 + yf per pid-TSV.
- smoke: mixed e09 iters 5822 a1=2 a2=a3=0 (bench-consistent).
- FULL tier (12784 cells) RUNNING bg -> decides arm-cut (needs FULL+d77+fresh
  0-fire) vs factoring (LIVE-SLIM, bytes-proven).

## consumes

- DROP-r26-memo-runscan-erratum1 (residual angle, killed) + DROP-r25-memo-h3micro1
  (bed spec) + DROP-r26-flex1-tipverify1 (void-concur, 3rd confirm).
