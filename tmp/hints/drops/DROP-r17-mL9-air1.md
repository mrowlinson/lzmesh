# DROP-r17-mL9-air1 (Air layout-perturbation n35: union+pad == union, 0 SEP/24 OV — prize is CODE)

lane: r17-mL9 | base union 0e5d9667 vs new union+pad 790077a0 | Air prescreen pid 61687, load 1.27 flat, n=35 (5x7), pins PINS-OK, warn 0/0, bb none, gates 12/12 PASS, pin taskpolicy-t0l0 both sides, force=0.
pulled + curated first-hand (tmp/r17mL9/air/layout/, 26 files). Air RELEASED 03:26EDT (remote clean, load 1.35).

## result (first-hand, medians MB/s base->opt)
SEP faster: 0. SEP slower: 0. 24 OV. flagship enc: tL1e -0.1% / tL5e -0.2% / tL9e -0.3% / mL1e +0.0% / mL5e +0.1% / mL9e -0.2% (all |u|<=0.3).
bins differ (md5 5642cc.. vs a814ec..) => pad emitted in .text, addresses shifted, perf unmoved.

## base in-band (union reproduced on Air vs R16 ab1 bnew)
tL1e 145.60 vs 145.52 (+0.1) / mL1e 189.68 vs 189.11 (+0.3) / mL5e 139.35 vs 139.35 (EXACT) / mL9e 109.46 vs 109.27 (+0.2) / tL9e 83.36 vs 83.19 (+0.2). all inside R16 bands.

## verdict read
pre-ship layout gate PASSED: pad-sized layout shift moves nothing => union 4-SEP prize is code, pure-lottery disfavored (single-ticket caveat stands per l1x1: alignment nonlinear).
5th-SEP hunt proceeds mechanism-guided (memo FORMAL pending), NOT lottery tickets.

## consumes
- DROP-r16-memo-l1x1 (H-layout DISC: this test; singles-shift caveat noted).
- DROP-r16-mL9-air1 (R16 ab1 bnew medians for in-band check).
- DROP-r17-matrix-1-matrix (R17 RANKED baselines).
