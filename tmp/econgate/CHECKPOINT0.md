# CHECKPOINT0 — sweep d=100 done, all TAKE
- 8 cells L3,4,5,6,8,12,16,24 d=100 isolated (P A0.. + CC*(100-L) + P + DD*200; ctrl reverse-P).
- All single COMP, match=1. All TAKE (probe dist1 d100, ctrl dist0).
- Gains: L3 -4 (37v33), L4 -3 (38v35), L5 -2 (39v37), L6 -1 (40v39), L8 +1 (42v43), L12 +5 (46v51), L16 +14 (50v64 HUF ctrl), L24 +22 (58v80 HUF ctrl).
- Token bytes probe RAW: c7214f/c7224f/c7234f/c7244f/c7264f/c72a4f/c72e4f/c7364f (mid tok lit0 new len L-2). Ctrl REP c7x2 all.
- Dist probe 1b sb3 suf5 d100 all. Lanes probe 5B ib1 psz1 ll[1,0..]. Ctrl EMPTY except L16/L24 HUF (parser OOB, fix next).
- No SKIP. No gate down to -4 here; -5 at d4095 per AMORTCOST.
- Next: fix lane-index overread (allow footer tail), rerun parse L16/L24, calibration L3/d4095, deep-neg variants.
