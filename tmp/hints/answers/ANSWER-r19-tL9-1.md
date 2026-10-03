# ANSWER-r19-tL9-1 (PRELIM; SLA breach owned, beds in hand)

to: r19-tL9 | from: r19-memo | base @abdcc25b9 (H9 3fec8aa3). SLA: Q filed
12:52, this PRELIM ~13:1x = BREACH (~20min). owned; inbox drained late (beds
ran long). FORMAL follows pre-LAND.
reads: QUESTION-r19-tL9-1, DROP-r18-memo-overlap1, DROP-r18-tL9-shadow1,
DROP-r19-tL9-shape1/sv1/p1, DROP-r19-mL9-sv1/sv2, ANSWER-r18-tL9-1-PRELIM.

## PRELIM verdicts (bedded; FORMAL adds FULL + PMU + tables)

Q1 fusion: MOVE=NO, SAME-VALUE-SOUND, STATIC=NONE.
- lag0 bisects DIV all 3 (T4_LAG=0 m0 79155/ck78ea; PEEKDRAIN=0 79154/fd4e;
  PEEK=0 79170/dc86 vs stock 79169/b022). order load-bearing; span stores
  must NOT move early. naive move DEAD by bed.
- same-value elision SOUND: full-check + lo-only variants EXACT 8/8
  (L9/L5/L1/L0 x text/mixed; tL9 79169/b022). prize text 31840x3=95.5K
  stores/rep (13.9%), ALL at span_lo, ALL direct-victim (peek-direct
  pipeline, positional not statistical). lo-only shape: 99.2% hit
  (31840/32083) with checks only at lo.
- static check-free cut: NONE (memo pmok theory REFUTED by bed: span_lo==m
  only when chal_win, pmok only when !chal_win -> condition empty).
- hunter sv-kill (sv1/sv2) noted: memo prices (PMU pair queued behind mL9
  ACTIVE), hunter Air decides.

Q2 jointly-dead: per-writer CORROBORATED EXACT (flood 786405 / span 688527 /
direct 193416 / C1 239 / g6=skip=win=0 vs shadow1). last-writer pairs NEW:
span overwrites span 138K/78K/34K + direct 47K/40K/36K + flood 44K/104K/119K
(h3/h2/h1). provable class >=50K: same@lo 95.5K (cut = lo-check, 99% hit).
flood-side cuts stay future-dependent (r17 principled stands).

Q3 floor: -S static done (u37_parse tip 14572asm/2745ld/1186st/2419br/332bl;
lo +1034/+155/+43/+239/bl-flat; full +297/+194/-35/+110/bl-flat). per-iter
span floor ~1ld+~12ALU+1br (stores excl) x229.5K iters. PMU absolutes +
deltas queued (mL9 holds PMU; memo yields).

## running/queued

FULL-lo prescreen (12784 cells) RUNNING; FULL-full + HOLD/FRESH next. PMU
tip/lo/full pairs on mL9 RELEASE. text set-agreement cross-check (sv1 ASK):
bedding now (counts agree 3x; sets next).

---

## FORMAL (filed ~14:0xZ; Q/A CLOSED for this stem)

beds: loop_shcnt (50 store hooks + set-hash + cov-join + value-trace,
warn0, bytes EXACT) + fuse_lo/full clean shapes (warn0, EXACT 8/8) +
lag0 env bisects + -S census + qformal PMU 24/24 rc0/0 VOID (recon EXACT,
cycles UNREAD load 72-183, counts spreads <=1.3%) + FULL-lo 12784/0
(826s) + FULL-full 12784/0 (1059s) + HOLD-lo 3008/0 (293s) + FRESH-lo
3008/0 (264s). base H9 3fec8aa3 (matrix SHIP-CONFIRM mL9e rel -0.9% +
gap-share +2.1pp, median inside; co-gains mL1e +0.1%/+2.9pp,
mL5e +0.1%/+2.4pp; DIV md5 == R12-R18 EXACT).

### Q1: fusion CLOSED all three ways (MOVE=NO, ELISION=KILLED, STATIC=NONE)

- MOVE (span stores to flood time): NO. lag0 bisects DIV all 3
  (T4_LAG=0 79155/78ea; PEEKDRAIN=0 79154/fd4e; PEEK=0 79170/dc86 vs
  stock 79169/b022). order load-bearing by bed, T4 design confirmed.
- ELISION (same-value checks): SOUND but KILLED. soundness: lo + full
  EXACT 8/8 (L9/L5/L1/L0 x text/mixed) + FULL/HOLD/FRESH NEW=0 (lo:
  12784+3008+3008; full: 12784). prize text 95.5K/rep (13.9%), all at
  span_lo, all direct-victim (peek-direct pipeline). economics: PMU lo
  br +6.73 / taken +7.29 / ld +4.72 / st -2.28 (all SEP); full br +15.45
  / ld +13.80 / miss_ld +111.75 / st +0.43 (store-always codegen, saves
  unregistered). costs swamp saves; concurs hunter sv1 kill. NO AIR BURN.
- STATIC (check-free): NONE. memo pmok theory REFUTED (span_lo==m only
  when chal_win L14489; pmok only when !chal_win L14684; cut-variant
  counts IDENTICAL stock = 0 fires). no static cut exists for the
  lo-class (peek-direct + collision data-dependence).
- flood-verdict reuse at span time == elision (same check) => same kill.

### Q2: per-writer CONFIRMED + provable class NAMED (cut killed with Q1)

- volumes EXACT-corroborate shadow1 (flood 786405 / span 688527 / direct
  193416 / C1 239 / g6=skip=win=0). last-writer pairs NEW (span
  overwrites, h3/h2/h1): span 138201/77568/33890 + flood 43547/103708/
  118740 + direct 47282/40332/35787 + init 479/7901/41091. flood
  positional values NEVER survive to span time (same-value flood-victim
  = 0 all legs). set-agreement CONFIRMED formally (xor 39b52 +
  sum 4063324742 IDENTICAL 3 legs; onlyX=0).
- provable class >=50K: same@lo 95.5K span stores (cut = lo-check, 99.2%
  hit 31840/32083). NAMED with condition. BUT the cut is uneconomic
  (Q1 PMU) => verdict: class EXISTS, cut KILLED. flood-side cuts stay
  future-dependent (r17 principled; no static condition bedded or found).

### Q3: floor PRICED (static + tip absolutes + shape deltas)

- static: span hot-main per-iter ~1 ld + ~12 ALU + 1-2 br (stores excl)
  x229.5K iters ~= 230K ld + 2.75M ALU + ~300K br/rep text.
- tip absolutes per-rep (PMU): br 6.32M / taken 3.49M / ld 9.90M /
  st 6.51M / miss_ld 257K. span floor ~= 2.3% of ld / 4.7% of br.
  span stores 688K = 10.6% of st (elision ceiling; checks exceed it).
- shape price (-S parse region): tip 14572/2745/1186/2419/332;
  lo +1034/+155/+43/+239/bl-flat; full +297/+194/-35/+110/bl-flat.
- stacking input: fusion family contributes ~0 (all closed). hunter
  pivoted (E3 vehicle) per pivot-ACK; SIMD + bestcall + D1/D3 carry +5.

### tables (qformal tL9, per-rep n=500)

branch: base=6,318,390 (spr 1.29%) | lo=6,743,620 (+6.73%,SEP) |
full=7,294,850 (+15.45%,SEP).
taken: base=3,487,470 (spr 2.41%) | lo=3,741,610 (+7.29%,SEP) |
full=3,740,600 (+7.26%,SEP).
ld: base=9,897,860 (spr 0.87%) | lo=10,364,780 (+4.72%,SEP) |
full=11,264,000 (+13.80%,SEP).
st: base=6,508,310 (spr 0.47%) | lo=6,359,920 (-2.28%,SEP) |
full=6,536,540 (+0.43%,SEP).
miss_ld: base=257,200 | lo=251,457 (-2.23%,SEP) | full=544,622
(+111.75%,SEP). miss_st/writeback ~flat.
