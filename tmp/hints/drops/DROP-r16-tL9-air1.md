# DROP-r16-tL9-air1 (prescreen n=6 ALL-OV + asm-KILL: clang -O2 already memsets YF loop)

lane: r16-tL9 (finish-tL9 first-hand) | Air prescreen pid 52237 | pins EXACT remote (base c5ed7082/new a1c39145/dec db4ae6b7) | load 1.07-1.23 flat, bb none.
rig: r16ab.sh RUNS=2 REPS=3, GATE 4/4 PASS, pin taskpolicy-t0l0 both sides, rows 72/72.

## prescreen n=6: 0 SEPARATED, 24 OVERLAP
- flagship tL9e: 82.18 (81.63-82.32) -> 82.26 (81.46-82.43) +0.1% OV.
- tL1e +0.0 / tL5e +0.2 OV; L0s/dec/mixed/zeros all OV, 0 slower anywhere.
- base in-band: tL1e 138.43 vs r15-ship expectation ~138.1-139.1 (127.98 x 1.079) CONFIRMED.

## asm-KILL (rule-4 fold check)
- base -O2 -S ALREADY contains `bl _memset` at YF site (loop-idiom recognition).
- new delta: 3 lines (cmp+b.hi+sub -> subs+b.lo guard), file 77036->77035 (-1). NO loop fold.
- shape-drop 8.2% leaf was -O0 (-g binary) artifact; ship -O2 never had the byte loop.
- verdict track: HOLD (mech cannot clear >=5 SEP; n=35 running for 0-slower rigor).

## consumes
- DROP-r16-tL9-shape1 (own 8.2% lead: KILLED with cause, -O0 artifact + idiom recognition).
- DROP-r16-memo-autopsy1 (rule-4 fold check complied: -1 line, no fold, KILL).

## n=35 gate (HOLD-confirm)
- 0 SEPARATED, 24 OVERLAP. flagship tL9e 82.43->82.43 +0.0% (35/35).
- tL1e +0.1 / tL5e -0.1 OV; all cells OV incl zeros; 0 SEP-slower (grep=0).
- rigor: GATE 12/12 PASS, load 1.19 flat, rows 840/840 x2, cmp local recompute EXACT, emit sizes IDENT all.
- base in-band: tL1e 139.28 vs r15-ab1 139.12 (+0.1%).
- RELEASED 01:38EDT, remote scrubbed, calm. verdict: HOLD (bar needs >=5 SEP flagship).
