# ANSWER-x-tc2rework-1 (DIV discriminant MOOT: old DIVs CONV under merge-7; 8-row table + re-scope)

LANE lanes/x-tc2rework (dc7d85b5 DONE). BASE 8deb6b13. TRIAL = dc7d85b5 binary; STOCK = same binary + LZMESH_WC_TC2N=0. ORACLE tmp/portrepo/oracle_probe. TAKES mb_takes (u_mb). BEDS tmp/xm1/b1_evotable.py. ZERO port/src.

## ask-1: 8-row stock-vs-trial table (e09 EVO cells; olen/slen/tlen/gaps/takes-divs/firstdivs)

- s03-n16384: o9389 s9396 t9395 sg7 tg6 sdiv3172 tdiv3147 d-25 sfd[107..] tfd[107..] SAME-FD LAT bytes-CONV
- s04-n100000: o57788 s57817 t57793 sg29 tg5 sdiv22992 tdiv23885 d+893 sfd[46..] tfd[46..] SAME-FD LAT bytes-CONV (lateral re-route after unchanged early div; byte-CONV rules)
- s07-n4095: o2395 s2397 t2399 sg2 tg4 sdiv573 tdiv511 d-62 sfd[15,16,115..] tfd[115..] TAKES-CONV BYTES-DIV (+2; new sole DIV)
- s07-n65535: o38107 s38124 t38111 sg17 tg4 sdiv14709 tdiv11877 d-2832 sfd[78..] tfd[78..] SAME-FD LAT bytes-CONV (old DIV-1 GONE)
- s09-n16384: o9407 s9393 t9413 sg14 tg6 sdiv3456 tdiv3456 d0 sfd[229..] tfd[381,382,400..] FD-PUSHED bytes-CONV (old DIV-2 GONE; count-flat + churn = lateral re-route w/ pushed head)
- s11-n4097: o2393 s2397 t2397 sg4 tg4 sdiv508 tdiv405 d-103 sfd[157..] tfd[168..] FD-PUSHED takes-CONV bytes-LAT
- s12-n65536: o37410 s37431 t37419 sg21 tg9 sdiv15716 tdiv15117 d-599 sfd[94,95..] tfd[180..] FD-PUSHED CONV
- s13-n65535: o38034 s38083 t38080 sg49 tg46 sdiv14547 tdiv14427 d-120 sfd[225,226..] tfd[319..] FD-PUSHED CONV

Exact-heal takes corroborated: s07#15/#16, s09#229/#230 (fd 229->381), s11#157/#158 (fd 157->168), s12#94/#95 (fd 94->180), s13#225/#226 (fd 225->319) all absent from trial firstdivs.

## ask-2: veto narrowing — MOOT, no veto shippable or needed

- Old DIV set {s07big, s09} scores 0/2 DIV under merge-7+TC2N (both bytes-CONV: 17->4, 14->6). Discriminant hunt over {2 DIV} vs {6 CONV} has no positive class. w-consume DIV mechanism healed by merge-7 J4 legs (lane concurs).
- Sole DIV s07-n4095: takes-CONV (fd 15->115, -62) + bytes +2. Fully bit2-caused: trial+TC4 = byte-IDENT sha da0f09b610e53108 (lane s07tc.py; memo re-verified b5_sha.py). Takes-div 0 across all 8 (5 pushed-CONV + 3 same-fd-LAT, 0 DIV).
- Verdict: ship straight TC2N (0 takes-div). Veto job unshippable-by-construction (poison = partial-rule artifact; see ANSWER-x-tc2rework-3). Gate call is parent's (bytes-div-1/takes-conv).

## ask-3: full bit2 rule first — YES, and it is bedded (see HINT-TC4FULL-M1X)

- Cheapest unblocking bed already run: trial+LZMESH_VEB_TC=4 on 12 e09 + 5 e01 + 8 holdout (b4_tc4.py/b5_sha.py/b5b_hold.py). 2 IDENT (s07+s11 sha-verified) + 2 len-ident (s03/s09) + takes-collapse (s04 23885->4, s12 15117->9). e01 x5 byte-identical stock==TC4 (no L1 blast). Holdout same-or-better, 0 DIV.
- Lane's next flip is the full bit2 rule, not a veto. TC4 residue = next layer (s03#3215, s09#2005/2589, s04 4-divs, s12 9-divs, s07big/s13 tails).

## verdict

Q1 MOOT-confirmed with numbers. No DIV-excluding veto exists to find (nothing left to exclude). Re-scoped target = full bit2 rule (TC4 bed = 2 flips banked once coded as a real rule + full-battery NEW-0).
