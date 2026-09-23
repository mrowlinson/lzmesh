# ROUND4-FLUSH3 — M12 62881 proof (07:05 EDT)

Emission LIVE, roundtrip FAIL (fail-closed both sides). M17 grounds reproduced on merged binary. M12 OPEN.
- port enc 62881 e00 → 53B rc=0 (2-blk, ds1=31441 even-split as u16 predicts); oracle → 79B 3-blk.
- leg1 port-dec-port53: rc=10 0B SELF-REFUSED. leg2 oracle-dec-port53: rc=10 0B. leg3 port-dec-oracle79: rc=0 62881B EXACT (decoder eats oracle multi → defect emit-side). leg4 62880: 27B self PASS + oracle PASS (control).
- Zero bytes on refuses, no misdecode anywhere.
- General 62881 e01/e05/e09: 27B single COMP, self PASS + oracle PASS (ceiling N/A, litc=1).
- L0 65535: 53B, same fail-closed both sides (defect covers full (62880,65535]); 65536/100000: port RAW (65542/100006B, U10-CNT frozen), all legs PASS (legal RAW).
- L0 32768: port 27B single vs oracle 53B 2-blk, all legs PASS (single still accepted).
- U15 pins HOLD: aaba100-e05 28B vs oracle 29B (1B G8 delta as M18), aaba400 (g4neg) 32B vs 33B, aaba100-e01 28B vs 29B — all self PASS + oracle-accepts.

Next: full COMP corpus (179 cells) + EXP cap-sweep + oracle cross-checks.
