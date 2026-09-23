CR-1172 gap07b5 W1 trail-bisection NO-FLIP pred-FAIL carrier-single. [MEASURED]
- carrier TEXT(20000)+U256(trail,seed-B5) E05. 12-cells trail60..71 B5-001..012.
- pred nblocks=2 T1≈9500 flip-at-64/65. meas ALL nb=1-COMP T1=total-20060..20071 NO-FLIP.
- enc140..151 linear +1B/trail-B. tok=3 len=8 dist=2 fl=0000 all. lit101..112 +1/trail-B. px122..133 +1/B. avg6653.0 (19959/3) stable. sha-distinct-per-trail.
- key 005-trail64 last-low nb1 T1=20064 enc144 lit105 px126 sha2c1a18d1. 006-trail65 pred-FLIP meas-NO-FLIP nb1 T1=20065 enc145 lit106 px127 sha4079661b.
- verdict threshold-NOT-in-(61,70] on-this-carrier. FAIL recorded-honestly.
- root-cause carrier-single: TEXT(20000) single-block spend~130 <<B0-16384. trail-cost exactly 1B-enc +1-lit per-B (incompressible-tail-as-literals). T1-stable-trivially single. prefix-causal-vacuous.
- NEED multi-block-carrier (U3/S256) for true-bisection. unresolved U-TRAIL-1.
