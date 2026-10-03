# DROP-r16-tL9-bytes1 (YF-MEMSET a1c39145 bytes-IDENT: FULL+d77+HOLD/FRESH+units+smoke)

lane: r16-tL9 (finish-tL9 first-hand) | base c5ed7082 -> new a1c39145 | dec db4ae6b7 untouched.
rig: prescreen_full.py (r15-tl1 verbatim, NVME) base-vs-new, jobs 8; battery vs oracle_probe; make unit x2.

## bytes (all DIV/FAIL 0)
- FULL 17/off0 e00,e01,e05,e09: 12784/0 div, 79.2s.
- direct77 77/off0: 57904/0 div, 446.8s. NEW=0.
- HOLD 4/off17: 3008/0 div, 14.0s. FRESH 4/off21: 3008/0 div, 14.7s.
- units default: rc 0, 1076 PASS / 6 XFAIL / 0 FAIL / 0 SKIP, PASS-lines IDENTICAL R15-s4.
- units TRUE-scalar (clean rebuild LZMESH_SCALAR=1, scalar cc lines, make all for cli-cap): rc 0, 1076/6/0/0 IDENTICAL.
- smoke vs oracle_probe: default 1232/0 PASS (56.5s) + scalar 1232/0 PASS.
- builds: port_cli pair 0 warnings (new 91213adf, base d4f2d13a); sanity roundtrip OK + base-ident sample.

## consumes
- DROP-r16-tL9-shape1 (own; YF 8.2% lead now bytes-proven).
- r15-tl1 prescreen_full.py + offsets (FULL 17/off0, HOLD 4/off17, FRESH 4/off21) + units canonical 1076/6.
