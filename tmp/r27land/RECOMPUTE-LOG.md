# RECOMPUTE-LOG r27-land2 (every number re-derived first-hand)

tool: port/bench/cmp.py + droprep1.py (in-tree) + tmp/matrix-r27/recompute27.py
(md5 1c2551f3, verbatim R5/R7/R9-R26) + checker reasoning. method: run tool on
committed TSV dirs, byte-compare vs committed outputs.

## tL5d timing (13/13 EXACT + 1 land-derived)

| # | recompute | result |
|---|---|---|
| 1 | cmp.py ab-gate/ab-stack -> cmp-stack.txt | IDENTICAL |
| 2 | cmp.py ab-gate/ab-stackW -> cmp-stackW.txt | IDENTICAL |
| 3 | cmp.py ab-gate/ab-stack-d1 -> cmp-stack-drop1.txt | IDENTICAL |
| 4 | cmp.py ab-gate/ab-stackW-d1 -> cmp-stackW-drop1.txt | IDENTICAL |
| 5 | cmp.py ab/ab-stack-d1 -> cmp-stack-d1.txt (prescreen std) | IDENTICAL |
| 6 | cmp.py ab/ab-stack-d1-d1 -> cmp-stack-d1-drop1.txt (pre drop-1) | IDENTICAL |
| 7 | cmp.py ab-laypad/ab-laystd -> cmp-laystd.txt | IDENTICAL |
| 8 | cmp.py ab-laypad/ab-laystd-d1 -> cmp-laystd-drop1.txt | IDENTICAL |
| 9 | cmp.py ab-laypad/ab-laypgo -> cmp-laypgo.txt | IDENTICAL |
| 10 | cmp.py ab-laypad2/ab-layship-std -> cmp-layship-std.txt | IDENTICAL |
| 11 | cmp.py ab-laypad2/ab-layship-std-d1 -> -drop1.txt | IDENTICAL |
| 12 | cmp.py ab-laypad2/ab-layship-pgo -> cmp-layship-pgo.txt | IDENTICAL |
| 13 | cmp.py ab-laypad2/ab-layship-pgo-d1 -> -drop1.txt | IDENTICAL |
| 14 | cmp.py ab-laypad/ab-laypgo-d1 -> LAND-derived (committed file = droprep1 1-line stub; hunter r27ab-laypad.sh L120 pipes droprep1 NOT cmp.py). land result: 7 opt-faster SEP / 0 slower, consistent with hunter claim | DERIVED-CONSISTENT |

flagships (from IDENTICAL cmps): gate std tL0d +20.1 SEP / mL0d +17.9 SEP;
gate drop-1 tL0d +20.1 / mL0d +17.3; L2a +19.5 / L2b +20.1; L2 drop-1s
+20.3/+20.1; laystd 0/24; laypgo tL0d +0.0 EXACT (1572.33=1572.33).
0-slower: primary clean; 3x SEP-slower ALL text-L0-ENC (stack-drop1 -1.2,
stackW-drop1 -0.8, stackW-std -1.0) = PGO-inherited lean, flagged not veto.
pp gate-primary: 263.43/827.85 = +31.8pp; 225.47/1052.18 = +21.4pp.

## matrix/PGO (3/3 EXACT)

| # | recompute | result |
|---|---|---|
| 15 | recompute27.py ev (via matrix-ev symlink) -> recompute-out.txt | IDENTICAL |
| 16 | recompute27.py pgo-shim (bbase=port,bnew=apple) -> recompute-pgo-out.txt | IDENTICAL |
| 17 | cmp.py gated-pgoab -> cmp-pgo.txt | IDENTICAL |

PGO verdicts 6/18 re-read; DIV md5 5d68b09c re-read (== R12-R27 claim).

## pins (md5 first-hand)

merged enc 3fec8aa3 / dec 5a147a81 / cli f3f961f5; union regen 3860c43c
(flex7 == flex9, byte-identical); E2 197de69e (flex4 == mL9); vehpgo
9a00a685 (gate == bytes); dec-tip 0dae2df4 == BASE port/src (pre-ship).

## hunter bytes (committed logs, first-hand counts)

tL5d units rerun: 1083/1076/0/0 x2 (SKIP=0 both). tipbase NEW-HOLD/FRESH/d77
empty (0 NEW). smoke summaries re-read at pull-compare time.

## LAND-RERUN (Air batch pid 91606 + smoke-fix 38731, merged tree, capped 4G/2cpu, oracle-gate 24/24 first)

- units x2: 1083-anywhere/1076-linestart/0 FAIL/SKIP=0/failN=0/XFAIL=6/XPASS=6
  BOTH modes (TRUE-scalar full rebuilds, port_cli first; FORMIN-1 bar; exit 0).
- smoke x2: 4928/0 PASS x2 (x4sel; 1232/0 per-selector equiv). NOTE: land script
  v1 gated cells==1232 (single-selector) and HALTed on correct 4928/0 (land
  script bug, owned); smoke-fix submit re-ran both smokes with cells==4928
  gate, exit 0. scripts: r27ab-land.sh (committed) + smoke one-liner (this log).
- tiers std+PGO x4: FULL 12784/0 + HOLD 3008/3 + FRESH 3008/8 + d77 57904/90
  BOTH arms, buckets all-ENC_DIFF. NEW=0 MIS=0 vs tL5d vehicle bytes (8/8
  cell-ID sets equal) + findings.jsonl BYTE-IDENTICAL vs tipbase tip sets
  (HOLD/FRESH/d77) + FULL empty-identical. zero dec-side (decode-only ship).
- PGO-IDENT 24/24 (12 enc + 12 dec) + builds warn0 std/sca (PGO warn2 =
  profile-stale known class).
- profdata: land pin b9059d59 (merged-tree train). tL5d pin 9a00a685 was
  vehicle-path correct; land proved path mechanism first-hand (local retrain
  from port/src = b9059d59 == Air EXACT; from bench/air/r27tL5d/dec-d1.c =
  9a00a685 == tL5d EXACT). (h) MET with land-supplied pin (R23 precedent).
