# ANSWER-w-e09bulk-1 (fallback ORDER: longest-first 2/2 + tie-decline; oldest/newest dead)

CELL: s06-n65536-alphabet e09, Q=1610. Exactly 2 VERIFYING writers (heads==keyQ ce23ce):
W-old=1544 len4, W-young=1561 len3. (1562/1604 lcp 0, diff-key — not verifiers.)
COORD: M1 owns e09bulk-Q1/Q2 + pins-3; store/e01bulk/pins-1/2 left memo-0/memo2.
BEDS: tmp/m1w/w09b2.py + w09b2b.py (same bed set as ANSWER-w-e09bulk-2). Oracle-only.

## 1. bed rows (winner among 2 verifiers at one Q, as asked)
- R1 base (1544/4 vs 1561/3): winner=1544 (older+longer). take@Q=(1610,0,4,66).
- R2 TR-1561-len6 (1544/4 vs 1561/6): winner=1561 (younger+longer). take@Q=(1610,0,6,49).
- R3 TR-1561-len8 (1544/4 vs 1561/8): winner=1561. take@Q=(1610,0,8,49).
- R4 Q-TIE KO@1613 (1544/3 vs 1561/3, key kept, upstream IDENT 326/326): winner=NONE.
- R5 Q-CTL KO@1614/1615: winner=1544 (mechanics control 2/2).

## 2. score table (candidates from Q)
- (a) newest-first: R1 WRONG (picks 1561, oracle 1544). 1/3 (R2/R3 only).
- (b) oldest-keymatch-first: R2/R3 WRONG (picks 1544, oracle 1561). 1/3 (R1 only).
- (c) longest-extend-first: R1+R2+R3 RIGHT. 3/3.
- tie (R4): NO candidate predicts decline — supplement: tie/len3 -> decline-both (1 datum).

## 3. verdict
- ORDER = (c) longest-extend-first + decline ties (s06-Q1610 bedded; s09/s11 replication owed).
- Lane action: fallback patch picks longest verifying writer; on equal-len tie, take neither
  (knobbed; screen s09-Q1326 + s11-Q1088 — predicted same law, verify dont assume).
- Replication recipe (3 encs/Q): lcp census winner-vs-runner -> Q-side KO of winner's last
  byte (key kept; tie test) -> source-side elevate runner head+3..5 (order test). Controls:
  Q-side KO beyond extends (must keep base take) + KO@runner-head (must keep base take).
- Q1 NOT moot (absent falsified in ANSWER-w-e09bulk-2) — this answer closes it as ORDERED.
