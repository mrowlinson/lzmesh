# ANSWER-w-e09bulk-2 (1561 VISIBLE: transplant switches + Q-side tie declines; walk-longest wins)

CELL: s06-n65536-alphabet e09, Q=1610 (S=1544 slot2897). Base take@Q=(1610,0,4,66) NEW.
COORD: M1 owns e09bulk-Q1/Q2 + pins-3 this wave; store/e01bulk/pins-1/2 left memo-0/memo2.
BEDS: tmp/m1w/w09b2.py + w09b2b.py. Oracle-only (oracle_probe + mb_takes). ZERO port/src.

## 1. census (own, first-hand)
- lcp(Q,1544)=4 lcp(Q,1561)=3 lcp(Q,1562)=0 lcp(Q,1604)=0. key1561=ce23ce==keyQ (VERIFY).
- Qhead=ce23ceafdada. d[1613]=af d[1547]=af d[1564]=23.

## 2. TRANSPLANT (asked bed): elevate 1561, slot+chain kept (head 1561..1563 untouched)
- TR-len6 (d[1564..1566]=d[1613..1615]): take@Q=(1610,0,6,49) SWITCHED to 1561.
- TR-len8 (+d[1567..1568]): take@Q=(1610,0,8,49) SWITCHED to 1561.
- Upstream autopsy (TR-len8 vs base, pos<1610): exactly 2 divs —
  take@1559 (1,5,d906)->(1,6,d906) same-d extend; take@1564 (0,6,d618)->take@1565 (0,5,d1254).
  1561 store-class UNCHANGED (match-internal to same take@1559 both sides). Confound minimal.
- KO@1561 control: take@Q=(1610,0,4,66) SURVIVES — 1561 unread-as-source in base.

## 3. Q-TIE (bonus decisive, upstream-clean: Q-side KO keeps key + all takes pos<Q)
- Q-TIE KO@1613 (1544 4->3, 1561 stays 3, key kept): take@Q=None, upstream IDENT 326/326.
  Tie len3/3 -> NEITHER taken (lits through).
- Q-CTL KO@1614 + KO@1615 (beyond both extends): take@Q=(1610,0,4,66) stays, up IDENT 326/326.
  Mechanics verified 2/2.
- KO@1544 ladder: CONFounded (1544 is take-start; upstream SHIFT) — filed, not used for verdict.

## 4. verdict
- (a) ABSENT dead. (b) WALK-LONGEST wins: 1561 VISIBLE in oracle slot at Q.
- Order at Q: longest-first (1544/4 > 1561/3 base; 1561/6-8 > 1544/4 elevated) 2/2.
  Tie len3/3 -> decline-both (1 datum: len-floor>3 here, or tie-decline rule).
- Lane action: fallback patch = longest-first verify-skip (newest-first already dead lane-side
  9:1/1392; absent dead here). Tie rule: decline (replicate at s09/s11 before coding — recipe:
  Q-side KO of winner's last byte, key kept, 3 encs per Q).
- Q1 note: order datum seeds Q1 — full score table in ANSWER-w-e09bulk-1 (filed same wave).
