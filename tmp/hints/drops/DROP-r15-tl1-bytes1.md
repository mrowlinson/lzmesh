# DROP-r15-tl1-bytes1 (stack+T2+S4 bytes green, trigger-proven)

lane: r15-tl1 | base tip a131f7ce8 (enc 992a8804) | cand c5ed7082 (stack e4cc8936 + S3/S6-fusion + S4-thread).
bytes vs tip: FULL 12784/0 + d77 57904/0 + HOLD 3008/0 + FRESH 3008/0 (e00,e01,e05,e09).
units 1083/1076 rc=0 0FAIL noSKIP m19-16 x2 (default + TRUE-scalar clean rebuild, scalar cc lines present).
smoke 1232/0 PASS x2 (default + scalar, oracle_probe). warn 0/0 all builds. dec untouched db4ae6b7.
fold-check: T2 asm -172 lines REAL (76922 vs 77094); S4 +114 (77036, branch+loops); net -58 vs stack.
S4 memo-path trigger-proven (instrumented temp bin): text 5/5, mixed 3/3 (e01,e05,e09).
layer splits: T2-alone 37851069 FULL 12784/0 vs stack; S4 12784/0 vs T2.
next: Air prescreen->n=35 gate (tl1 NEXT after matrix RELEASE).
