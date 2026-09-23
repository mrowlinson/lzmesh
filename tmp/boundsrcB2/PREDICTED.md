# PREDICTED — boundsrc-B2 strict-< edges (disk-first, before any run)
Style: terse fragments. Wall: clean-room. Predictions committed BEFORE measurements.
Table maxD=[0,0,0,4096,65536,1048576,0x80000000]. Predicate TAKE ⟺ d < maxD[min(len,6)].
Method: black-box Apple encoder ONLY via TARGET_DYLIB dlopen harness. AB-repeat base + P/Q plants.
TAKE ⟺ e_plant < e_control (plant saves ≥1B vs broken-second-plant control, same N).

| # | L | D | min(L,6) | bound | d<bound? | PREDICTED |
|---|---|---|---|---|---|---|
| 1 | 3 | 4095 | 3 | 4096 | 4095<4096 T | TAKE |
| 2 | 3 | 4096 | 3 | 4096 | 4096<4096 F (strict-< edge) | SKIP |
| 3 | 4 | 65535 | 4 | 65536 | 65535<65536 T | TAKE |
| 4 | 4 | 65536 | 4 | 65536 | 65536<65536 F | SKIP |
| 5 | 5 | 1048575 | 5 | 1048576 | 1048575<1048576 T | TAKE |
| 6 | 5 | 1048576 | 5 | 1048576 | 1048576<1048576 F | SKIP |
| 7 | 6 | 67108864 (2^26) | 6 | 2147483648 (0x80000000) | 67108864<2147483648 T | TAKE |
| 8 | 8 | 268435456 (2^28) | 6 | 2147483648 | 268435456<2147483648 T | TAKE |

Pairs: (1,2)=L3 edge 4096; (3,4)=L4 edge 65536; (5,6)=L5 edge 1048576; (7,8)=idx6 unbounded arm.
Strict-< exact: SKIP cells are d==bound (not bound+1). TAKE cells are d==bound-1 (pairs) or deep-inside (7,8).
Committed: before harness build/run. No measurements above. See BOUNDSRC_B2.md for PREDICTED vs MEASURED.
