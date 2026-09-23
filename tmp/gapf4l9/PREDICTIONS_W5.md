# GAPF4L9 wave-5 predictions (10 cells, pred-before-meas)
CK0-W5: this file BEFORE any wave-5 probe. Standing: L9 len>=5 H0-closed; len4-P>=3; len3-P>=1.

## sb pre-check (verify in run log)
- far20000 sb11 (W4 ✓). far9000000: v9000007 f23 sb20 (8388608<=v<16777216 ✓).
- far20000000 sb21 (W4 ✓). far40000000: v40000007 f25 sb22 (33554432<=v<67108864 ✓).

## Cells (m = H0-margin = 4Dlen-(Dsb+4); short-SKIP iff m > P)
| id | L | far_d(sb) | near | Dsb | m | firm pred | lvl | role |
|---|---|---|---|---|---|---|---|---|
| L9-41 | 4 | 9000000(20) | 8(0) | -20 | 4 | OPEN (P4=3 SKIP / P4>3 TAKE) | 9 | len4 m4 |
| L9-42 | 4 | 20000000(21) | 8(0) | -21 | 5 | OPEN (P4<5 SKIP / P4>=5 TAKE) | 9 | len4 m5 |
| L9-43 | 4 | 40000000(22) | 8(0) | -22 | 6 | OPEN (P4<6 SKIP / P4>=6 TAKE) | 9 | len4 m6 |
| L9-44 | 3 | 40000000(22) | 8(0) | -22 | 2 | OPEN (P3=1 SKIP / P3>=2 TAKE) | 9 | len3 m2 |
| L9-45 | 4 | 20000000(21) | 10(1) | -20 | 4 | =L9-41 (sb-only; else absolute-d effect) | 9 | len4 m4 abs-variant |
| L9-46 | 5 | 9000000(20) | 8(0) | -20 | 8 | SKIP (H0; len5 unpenalized huge-delta) | 9 | len5 huge-D guard |
| L9-47 | 6 | 9000000(20) | 8(0) | -20 | 12 | SKIP (H0) | 9 | len6 huge-D guard |
| L9-48 | 7 | 40000000(22) | 8(0) | -22 | 18 | SKIP (adequate; 40M finder guard) | 9 | finder control for 43/44 |
| L9-49 | 4 | 20000(11) | 8(0) | -11 | -5 | TAKE (deep STAY) | 9 | len4 small-far sanity |
| L9-50 | 4 | 20000(11) | 8(0) | -11 | L5: -12>3 F | TAKE (E05 control) | 5 | E05 len4 control |

## Decision table (len4-P from 41/42/43)
- 41 SKIP => P4=3 EXACT (m3 TAKE + m4 SKIP). 41 TAKE + 42 SKIP => P4=4. 42 TAKE + 43 SKIP => P4=5.
- 41/42/43 all TAKE => P4>=6 (narrowed; uniform-big-P hypothesis: same P as L5? untestable beyond m6 feasibly).
- 45 != 41 => absolute-distance effect (sb-form wrong; STOP, report).
- 44 SKIP => P3=1 (len3-P below len4-P?! surprising, report). 44 TAKE => P3>=2 (uniform-ish).
- 48 NOT-SKIP => 40M finder limit (43/44 TAKE unscorable for cost; verdict from 41/42 only).
- 46/47 SKIP (else huge-D anomaly; STOP). 49/50 TAKE (else small-far anomaly).

## lldb (Apple TEXT only, no disasm)
- br compression_encode_buffer, run probe E09 cell, p/x $x5, expect 0xe09. Transcript to logs/lldb_e09.txt.
