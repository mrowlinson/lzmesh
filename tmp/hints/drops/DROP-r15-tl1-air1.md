# DROP-r15-tl1-air1 (SHIP: tL1e +7.9 SEP, 0 slower n=35)

lane: r15-tl1 | cand c5ed7082 (stack e4cc8936 + S3/S6-fusion + S4-thread) vs tip 992a8804.
Air ab1 n=35 (pid 40854, prescreen remote): tL1e +7.9% SEP (128.93->139.12, 35/35 reps)
+ tL5e +4.3 SEP (101.96->106.34, 35/35) + tL9e +2.9 SEP (80.15->82.48, 35/35), 21 OV, 0 SEP-slower.
gap-pp vs R15 apple (324.89/244.98/226.45): tL1e -60.3->-57.2 (+3.1pp), tL5e -58.4->-56.6 (+1.8pp), tL9e -64.6->-63.6 (+1.0pp).
hygiene: GATE 12/12 (10 + 2 warmup), rows 168/168 x10, pin taskpolicy-t0l0, load 1.38-1.51 flat,
warn 0/0, bins 2d588534/5cf9a390, cmp local recompute EXACT, base in-band (+0.2% vs matrix tip 128.70),
emit sizes IDENT all SEP cells (sizeDIV=0), prescreen n=6 +8.2 SEP direction-consistent.
attribution (cross-run approx, bases in-band): T2+S4 ~= +3.2 (7.9 - 4.7 stack), far above priced +0.3-0.5;
superadditive/fetch-interaction suspected (memo model-update owed).
bytes: FULL 12784/0 + d77 57904/0 + HOLD/FRESH 3008/0, units 1083/1076 x2 TRUE-scalar, smoke 1232/0 x2.
Air RELEASED post-pull+rm. verdict SHIP (0 slower + 7.9 >= 5 flagship).
