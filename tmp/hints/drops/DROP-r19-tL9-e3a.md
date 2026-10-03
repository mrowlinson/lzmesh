# DROP-r19-tL9-e3a (E3 drain-outline: -S -24% parse, bytes greening, SIMD deferred)

lane: r19-tL9 | base abdcc25b9 | vehicle: noinline k2_drain + t4_drain (memo-a, YF-idiom;
re-litigates R2-fuse: regime changed, 19K-line parse, memo -5.4K ceiling).

## -S gate PASS (warn0; recipe cross-validated vs memo spanfloor1 EXACT 14572/2745/1186/332)
- file 76994->73859 (-3135). parse ins 14572->11048 (-3524, -24%). ld -596 / st -372 /
  br -421 / bl 332->281 (-51: inlined bodies' libcalls leave). drain symbols exist (2).
- risk: 13-arg calls x~32k drains/rep (stack-arg traffic); dynamic spill-save vs call-cost
  unknown => Air decides (R2-fuse precedent noted, other regime).

## bytes (NVME e3/, warn 0 all)
- recon 24/24 EXACT (tL9 79169, mL9 32708, all pins) + CLI-match + roundtrip.
- units 1067/6/0 x2 (default + TRUE-scalar) IDENTICAL-base 0-diff, rc0.
- smoke oracle-e05 1232/0 x2 PASS (73.7s + 84.5s).
- FULL base-vs-E3 12784/0 PASS (800.3s). HOLD PASS; FRESH running; d77 next.
- PMU br+l1d pair CLAIMED (queued behind mL9 ACTIVE). Air stage after FRESH/d77.

## SIMD: DEFERRED conditional on E3 Air (static sketch: naive shape loses)
- sketch (span h1-main, h3-4wide NEON + scalar h2/h1): transfers (mov/fmov ~30/fn)
  swamp the 3 saved scalar mults (overlapping u64 windows force scalar loads +
  GPR->NEON moves). naive SIMD NET WORSE/wash. expert shape (vld1q+vext form,
  ~10 NEON replacing 4ld+transfers) might save ~5-8% of loop ALU ~= ~1% enc,
  high exactness risk. build IFF E3 lands near-miss (>=4 needs stack); if E3 <2,
  SIMD can't save +5 anyway. R17 ~1-2% est stands as ceiling, unbedded.

## consumes
- DROP-r18-memo-census2 (outline -5.4K ceiling) | ANSWER-r19-tL9-1 PRELIM (Q1 MOVE=NO =>
  E3 is the live vehicle; Q3 floor motivates SIMD) | DROP-r19-memo-spanfloor1 (recipe).
