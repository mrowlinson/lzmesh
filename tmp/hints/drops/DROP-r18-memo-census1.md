# DROP-r18-memo-census1 (D20-tip static census: 8 drain sites all L1-dead + outline candidates)

memo: r18-memo | tip c9f8cefd / dec db4ae6b7 / bank 0e5d9667 md5 EXACT.
recon EXACT: mL1 34181/bf3f1c4320bf0ed9, tL1 82232/dd24e9e2c828b230 (=R17),
tL9 79169 (=gate1). loop_tip warn0, lzpack rebuilt selftest PASS.

## asm census (cc -O2 -S, 77070 lines)

u37_parse: 19288 asm / ld 2087 / st 1790 / br 1352 / bl 332.
YF helper r17_yf_mark: 43 asm / ld 0 / st 5 / br 2 / bl 0 (leaf, tail).
k2_drain + t4_drain: NO asm symbols (fully inlined into parse).
only outline bl inside parse = YF helper 1x (rest libcalls: getenv/fprintf/atol...).

## 8 drain sites (C line / call / guard / live-on)

S1 14077 k2 guard level==5 -> L5-only.
S2 14091 t4 guard level==9&&t4lag&&t4pd (+D20 prefetch inner) -> L9-only.
S3 14287 k2 guard level==5&&!chal&&repbest&&j3win -> L5-only.
S4 14328 k2 guard L1-else + level==5 -> L5-only (L1 early arm skips).
S5 14334 t4 guard level==9&&t4lag -> L9-only.
S6 14435 k2 guard level==5&&(!rep||ins!=m) -> L5-only.
S7 14573 t4 guard i5_on(=L9)&&t4lag + !rep -> L9-only.
S8 14703 k2 guard level==5 (trailing flush) -> L5-only.
L1: ALL 8 dead (5 L5-only + 3 L9-only). R16 dcalls=0 re-proved static on D20.
S4 comment = existing L1-early-arm precedent (skip dead L5/L9 arms).

## outline-helper candidates (hunt support)

(a) outline drain bodies noinline (YF precedent: parse +8 bl, bodies leave 19K fn).
(b) guard reformulations (early-skip vs trailing-&&) PMU-gated L1+L5.
(c) L1-specialized parse (generalize S4: skip ALL dead arms for L1).
-S price of (a) next (stub-body variant delta = footprint ceiling) as census2.
gcov arc-census bed (jointly-dead rig) building; validation next.

## consumes

DROP-r18-tL9-shape1 (dynamic L9 shape; this static census complements:
their drain 18.8% = S2/S5/S7 bodies LIVE on L9, dead here on L1).
