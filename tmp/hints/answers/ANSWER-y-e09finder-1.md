# ANSWER-y-e09finder-1 (no-cover pair = port-shadow underfire, NOT duel; asymmetric KO split)

BASE lanes/lane-4 @ c64ea926. PB tmp/wt-y-s07small/port/port_cli (p2397 verified;
s13 takes via takedec3-fallback, M1-dec assert bypassed). BEDS tmp/m1y/y3x_duel.py
(+ inline Q346 lift-scan). ZERO port/src.

## verdict (both no-cover cells)

No duel exists. Pattern = PORT-SHADOW-DECLINE at oQ + sequential consumption.
Oracle serves oQ; port declines oQ (shadow) and serves Q+k. Discriminant sought in
ask2 is unneeded: no ranking happens, only ordered serve + one-sided shadow.

## s07-n4095 fd#15 (oQ346 d77 S269 vs pQ347 d109 S238)

- Base: o@346 (346,23,3,77), o@347 None (consumed by 346-take span); b@346 None,
  b@347 (347,24,3,109). Atlas SOLE both Qs. Takes-before SAME t14 (320,11,3,283).
- KO@So269 2/2: oracle loses @346 AND TAKES p-shape @347 (347,24,3,109) EXACT.
  => oracle SEES 347 (see-and-reject while 346 servable: duel/order loss, oracle-side).
- KO@Sp238 2/2: port loses @347, takes @346 NEVER. => port BLIND to 346 (decline
  persists unopposed: NOT duel-loss, shadow/decline class).
- Port lift-scan KO@[0,346): 9/346 = 11,12,13 / 228,229,230 / 264,265,266.
  Value-indep 5/5 all, lcp0 all, reveal (346,23,3,77) EXACT => PORT-SLOT-SHADOW.
- TR note: 346 = L4-soft class (L4 TAKE, ANSWER-y-s07small-1), softer than 1263.

## s13-n65535 fd#225 (oQ1881 d226 S1655 vs pQ1884 d1058 S826)

- Takes-before SAME t220-224 (1860/1864/1869/1872/1876). o takes @1881 (run2)
  then @1884 (run0); port 5-lit cover then @1884 (run5). Atlas SOLE both Qs.
- KO@So1655 2/2: oracle loses @1881, takes @1884 run0->5 = p-shape EXACT.
  => oracle sees 1884 (serves it on base too, post-1881).
- KO@Sp826 2/2: port loses @1884, takes @1881 NEVER. => port blind to 1881,
  same asymmetric signature as s07 #15.
- Port lift-scan @1881 NOT run (1881 encodes; same bed as Q346, offered to memo-1
  or lane). Predicted: lcp0 cluster(s) revealing (1881,2,3,226).

## ask-by-ask

1. KO arms: table above. Oracle SEES port-Q both cells (takes it when rival dead /
   always). Port BLIND to oQ both cells (never takes unopposed). Duel-term bed:
   only oracle-side 347-decline is duel-loss; both port-side oQ-declines are shadow.
2. Discriminant: none (no contest). Observable rule: port slot-shadow at oQ
   (lift-provable); oracle consumes in Q order. Per-cell split not needed for
   no-cover pair (2/2 same signature).
3. Port Q+k take: oracle EMITS it (347 under KO@So; 1884 always) => reorder/consume,
   never rejected. Takes traces +-5: printed in bed log (t14-15 s07; t220-227 s13).

## open (memo-1 / lane)

- Cover-pair cells (s12 +1, s03 +4, s04 +2): port take spanning oQ => different
  frame (cover-vs-duel); unbedded here. s13-1881 lift-scan predicted above.
