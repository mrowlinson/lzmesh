# DROP-r26-matrix-1-matrix (fresh hold-tip RANKED 23/1 n=70; top-6 identical; SHIP-CONFIRM tL5d EXACT + tL9d; HOLD reconfirm B1B2a/V0)

lane: r26-matrix | base 3acc740e6 (R25 all-HOLD). Air n=70 exit 0, 618s, gates all green (TREE-PIN, BUILD rc0/warn0, ORACLE-GATE-24/24, quiet try-0 1.18, 264/264 gate PASS, 0 voids, pin uniform, WARMUP 24+2, raw-warmup absent).
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (verbatim recompute + checker pair). DIV datalines md5 5d68b09c == R12-R25.

## gaps (hunter anchors, R26 apple medians)

- rank: mL9e -62.0 (#1) / tL9e -61.3 (#2) / mL5e -59.9 (#3) / mL1e -59.5 (#4) / tL1e -57.7 (#5) / tL5e -56.9 (#6). top-6 order IDENTICAL to R25.
- anchors: mL9e 296.21 / tL9e 226.86 / mL1e 461.25 / mL5e 350.14 / tL1e 325.10 / tL5e 245.82 / tL5d 1524.39 / tL9d 1543.21.
- verdicts 23 SEP / 1 OV (zL0d floor n=63/70; R25 n=64/70). 0 flips. 19 Apple-faster / 4 port-faster.
- noise (all Apple-side, port UNMOVED): zL9e -12.0pp (apple 905.80->939.90, port identical); zL5e -2.3pp (apple quantized 5008.01->5208.33); else <=0.9pp.

## confirms (rel-pts + gap-share pp)

- SHIP-CONFIRM tL5d (R24 +8.2): PGO arm 896.06 (841.75-922.85) vs gate 896.06 (842.89-924.56): median EXACT inside, rel +0.0 / +0.0pp. CONFIRMED.
- SHIP-CONFIRM tL9d (R23 +23.8 code): tip 825.08 (803.86-836.12) vs R25 818.33 (778.33-836.12): rel +0.8 / +0.4pp, inside. CONFIRMED.
- HOLD B1B2a: tip +0.3 / +0.2pp UNMOVED; banked 925.93 (862.07-950.57, +3.3 OV) above band. STANDS.
- HOLD V0-warmed: tip 112.56 (107.30-114.06) vs R25 112.01 (107.28-113.96): rel +0.5 / +0.2pp; banked 119.39 (117.48-120.33, +4.7 SEP) above band. STANDS.
- stability 24/24 UNMOVED (rels -0.6%/+1.3%, all inside+overlap). L5-neutral HELD 8th round (tL5e +0.2 / mL5e -0.1 / tL5d +0.3 / mL5d +1.3, all UNMOVED).
- matrix drop-1: 0 flips (23/1 both, zL0d n=53/60).

## bytes (gate arm tip-vs-tip; d77 shards still running at drop time, LANE carries final)

- FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 ALL PASS. forensics: FULL 12784/0; HOLD 3008/3 + FRESH 3008/8 byte-IDENTICAL to R25 (md5 28e88582/c67cba34, concur flex8).
- units x2 1076/6/6/0/0 rc0 (scalar TRUE: bins differ, streams identical 823aa981). smoke x2 1232/0 PASS.
- -S: enc 234360/58590/1022, u37 14572/2627, dec 21928/5482/40 (== R23-R25). layout-perturb N/A (no ship claim).

## consumes

- RANKING-R25 + LANE-R25-MATRIX + LANE-R25-LAND (priors) + DROP-r25-tL5d-verdict1 (banked 925.93) + DROP-r25-mL9-b1reg (banked 119.39) + RULING-PGO-SHIP + RULING-L0-DROP1-ENCODE.
