# LANE-W-E09BULK (wave-W): e09 bulk — query-walk FALSIFIED, lack-theory bedded

Base lanes/lane-4 @ ea59f563. Full 22->22 NEW 0, holdout 8=8 NEW 0.
Ship: NOTHING (patch parked default-off). Deliverable = 5 falsifications
with beds + 2 mailbox questions + bedding tool (W9TAKE/QTRACE).

## Consumed
- A-v-e09bulk-1 (M2T KEYMATCH): S-key/Y-diff 10/10, s06-Y1604 STORED
  (read @2481 via REP), keymatch-priority query direction. Drove the walk.
- A-v-e09bulk-2 (M2T KEYCUT): KEY cuts 20/21, T1 dead, s04 span-mediated
  (DP-domain), no-younger class = keymatch-priority. Drove narrow scope.
- W1/W2 answers (e01-domain): not applicable. My Q1/Q2 open, no answers yet.

## Built (port/src/lzmesh_enc.c, L9-only, default LZMESH_W9_QPICK=0 stock)
- Per-pos h3 writer chain (qlink, calloc n, recorded in i5 direct/span/
  flood; freed all L9 exits; K2 L5-gated exits untouched, qlink NULL).
- slot_best h3 leg: youngest present+in-range+diff => newest-first
  verify-skip walk; first verifier wins iff loss_ok (E4 kept); traces
  W9TAKE (fallback takes) + W9Q (slot/young/winner/depth at QTRACE pos).

## Falsifications (beds tmp/wt-w-e09bulk/tmp/w*.py + traces)
F1 newest-first verify-skip walk: agree 16/1392 s09, 0/10 s06, 5/185 s11
  (wgate.py vs oracle takes). s06-1610 picks 1561-len3, oracle 1544-len4.
F2 no (youngclass,depth,len) gate: every TAKE-W cell carries LIT-killers
  (s09 len4-depth1: W10 LIT25; s11 len4-depth1: W4 LIT2; s06 zero TAKE-W).
F3 young-age gate: s06-local split (6 vs >=10) killed cross-cell
  (s09-Y age 228, s11-Y age 527).
F4 blanket T4 knobs: PEEKDRAIN0/LAG0 move s06 firstdiv EARLIER (t80/t143
  vs t326); U3IMM0/TC0 no-op at t326 (wbis.py).
F5 walk-vs-absent: KO-Y leaves oracle take UNCHANGED at 3/3 CLASS Qs
  (s06-1610, s09-1326, s11-1088; wko.py) — young unread, but KO cannot
  separate walk-past from absent (both fit). Decisive bed filed as Q2.

## Redirect for next lane
- Lack-theory: port OVER-STORES vs oracle (chain has phantom verifiers;
  9 s06 overfire sites incl 4 true lit-queries 64/195/614/2431). Fix is
  STORE-side (which writers oracle lacks at CLASS Q), not query-side.
- s06-1610 chain 1604(D)->1562(D)->1561(D)->1544: all betweeners are
  T4-drain-replayed span; suspect drain TIMING (I4-FIX-B analog for L9:
  oracle flushes later than port's NEW-take/peek drains). T-COMB bit1
  (INT1) cannot cover s06-Y (INT4) nor middles (INT2/3 = must-store roles).
- Await ANSWER-w-e09bulk-2 (1561-transplant: visible+walk vs absent).

## Gates
- make -C port -j4: 0 warnings. make -C port unit: fail=0 (all suites).
- Battery full 4sel (seeds 17 off 0) + holdout (seeds 4 off 17), default
  env: findings IDENT to base-22/8 (sort-diff clean). NEW = 0/0.
- Beds: wcensus2.py (div inventory), wcell.py (14-cell screen),
  wko.py (KO-Y), wbis.py (knob bisect), wdisc.py/wgate.py (gate census).
