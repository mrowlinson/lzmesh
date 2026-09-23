# errcodes checkpoint 4
- run-host-03 done
- T-OVER1 valid+00 oversize ret10000 (trailing after END ignored even oversize)
- T-OVER2/3 END->00/FE oversize ret0 chg10000 (full-write-then-reject, S4.8.a)
- T-OVER4 valid+ff oversize ret10000 (extra END ignored)
- ENC-SWEEP 0..28: cap0-8 untouched, cap9-11 staged 9/10/11 tag00, cap12-15 stuck11, cap16-25 stuck16 tag00, cap26 prefix01, cap27 ok, cap28 tail bb
- RAW-NOEND ret0 chg1 (partial) vs COMPRESSED-NOEND chg0 (C7 pre-check)
- next: write ERRCODES.md + final report
