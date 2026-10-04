# DROP-r23-mL9-gates1 (M23 rebuild EXACT + units x2 1076/6/0 + smoke 1232/0 + oracle pin + matrix-3 tool verified EXACT; M23B1P2 vehicle staged)

lane: r23-mL9 | base 9a4c6fc0c enc 3fec8aa3. rig: NVME waves/r23-mL9/veh/ (bins+gates). box load 130-180 (wall untrusted, bytes only).

## M23 banked re-verify (be2b624b, R22 patchers verbatim)

- rebuild EXACT: tip + mk_micro2 + mk_micro3 = be2b624b7815ac626915669b86d9489c (== staged R22 enc-new.c).
- builds rc0 warn0: oracle + cli-tip + cli-m23 + cli-m23-scalar (-DLZMESH_SCALAR=TRUE).
- IDENT 24/24: M23 + scalar both IDENT to tip on 12 cells (3 corpus x e00/e01/e05/e09).
- oracle rebuilt: vecs=24 sha=1e627ce5 == R21/R22 pin EXACT.
- units x2 (in-tree port_cli built first per standing note): default 1076P/0S/0F (+6 XFAIL/+6 XPASS) + scalar 1076P/0S/0F (+6/+6), rc0 x47 x2. R22 "1076/6/0" := PASS/XFAIL/FAIL under my tally (SKIP-line count 0 with CLI fixture; 1 without).
- smoke1232 default: 1232/0 PASS (60.9s). scalar + HOLD + FRESH running; FULL + d77 queued (M23 long-pole may yield to final-vehicle battery — see below).
- -S (size -m enc.o __text + otool census, method filed): text 234360>234352 (-8); whole-file histogram -1 cbz -1 mov (M2 branch delete); u37_parse -1 mov, u37_build IDENTICAL; bl 1022=1022 (M3 call-target-only confirmed).

## matrix-3 methodology ADOPTED (bench-warmup k=7 WITHDRAWN)

- DROP-r23-matrix-3-methodology declares R23-onward standard: uniform drop-rep1 analysis (droprep1.py + verbatim cmp.py), standard alongside, R21/R22 stand. I adopt for collection+analysis+ship-math (memo Q1 narrowed, k=7 withdrawn for comparability).
- tool verified first-hand on R22 PGO TSVs (lanes/r22-matrix 8429d258d): drop-0 cmp byte-IDENTICAL; drop-1 mL9e +SEP +3.8 (113.90 (112.51-114.78) vs 118.26 (116.59-119.39), margin 1.81) EXACT, 8 SEP/16 OV EXACT.
- bench.c row order verified first-hand (reps r=0..N-1 sequential per cell): first-row-per-cell == rep1 both sides.

## M23B1P2 vehicle staged (ship candidate base, enc 408c6642)

- = banked tL9 07700a11 (B1+P2+M3tL9) + R22-M2 patch (asserted 1/1). carries: M2 (put_huff n==0) + M3 (i5ts) + B1 (toks0-COW, mixed-L9 116KB censused by tL9 => ~0.1 mixed) + P2 (probe guards, memo-PROVEN-dead code-invariant => transfers).
- why: tL9 R22 prescreen measured mL9e +5.3 SEP n=6 (111.81 (109.89-113.38) > 117.76 (114.63-118.37), margin 1.25) on B1P2M3+PGO standard-rig; my vehicle adds M2 (~0.1-0.2, disjoint). gate n=35 decides.
- bytes gating next (IDENT + -S + units x2 + smoke x2 + HOLD/FRESH/FULL + d77 on 408c6642 + PGO variant).
- burn plan: prescreen n=6 tip-vs-M23B1P2+PGO (std rig, std+drop1 analysis) => gate n=35 iff >=5-plausible. queued behind matrix via dispatcher.

## consumes

- R22 patchers + staged enc-new.c | DROP-r23-matrix-3-methodology + droprep1.py (r23-matrix branch) | DROP-r23-memo-climb1 (hygiene case) | DROP-r22-tL9-stack1/verdict1 (B1 census + mL9e +5.3) + banked f468e4249 enc-stack.c | ANSWER-r22-tL9-1-Q2 (P2 proofs) | cmp.py q() verbatim.
