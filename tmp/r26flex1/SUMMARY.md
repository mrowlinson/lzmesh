# flex1 R26 (helping r26-mL9; N=1 DONE)
- base 3acc740e6, zero src delta. local only, Air never.
- runscan-port VOID (concur memo-erratum1 + mL9-rsvoid1; own union-verify
  102/104 + 2 explained, all in tip since R18 H9-sink b9071ad5e).
- tip-verify: pins EXACT + units 1076/6/6/0 rc0 x2 + smoke 1232/0 x2 +
  hold 3008/0 x2 + fresh 3008/5-known NEW 0 x2 (oracle-vs-port) +
  -S enc 234360/58590/1022 + dec 21928/5482/40 EXACT. full/d77 skipped
  with cause (tip == land tip).
- cell-weights: text 75% decode time; tL9d saves 14us vs tL5d 9us;
  stack-code delta +3.2/+1.3pts; tL9d OV from base run3 +11% excursion.
- drops: DROP-r26-flex1-tipverify1 + DROP-r26-flex1-cellweights1.
- evidence: NVME waves/r26-flex1/ (logs, summaries, cellweights.py,
  union diffs, oracle_probe build).
- footgun: port `make clean` rm-rf's TRACKED port/results/* (restored
  via git checkout; status 0 lines after).
