# PRED_W2 — locked before run
Basis: S5.7.d (hb=floor(log2(size+1))+5, clamp E01/E05=18, E09=21), S5.4.b (spend), 03§7.8 (22-gate at E05).

2a hash-steps (W2S1..S8; pairs below/above step, rand-a8 same seed; observable = block-0 bytes differ?):
- P1: E01 2047/2048 → block-0 bytes DIFFER (hb 16→17).
- P2: E01 4095/4096 → DIFFER (hb 17→18).
- P3: E01 8191/8192 → DIFFER-or-IDENT? hb hits clamp 18 at 8191 (k=13→18); 8192 hb=min(14+5,18)=18 same → predict IDENTICAL block-0 (both hb18). (If differ → clamp model wrong.)
- P4: E01 16383/16384 → IDENTICAL (clamped, no step).
- P5: all 8 MOK walk-exact.

2b estimator (W2E1..E6; spend = litc+lc+tc+5*dc from b0 footer; budget b0=16384):
- P6: |spend − 16384| ≤ 16 on all 6 (terminator + stop-rule slack).
- P7: E00 cell spend − ds == 6 exactly (lc5+tc1, dc0) → ds=16385 (replicates W1M6b0).
- P8: E01b0 ds >> 16384 on compressible (spend is encoded-est, not raw).

2c fresh-22 (W2F1..F6; E01 pure run n=18,20,21,22,24,26):
- P9: n=18,20,21 → single RAW, elen = n+6 (24,26,27).
- P10: n=22,24,26 → single COMP, elen ≤ 30, modes no-H (RAW/REPEAT), tc=1.
- P11: gate exactly between 21 and 22 (matches E05 gate → gate is level-independent).
