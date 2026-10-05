# DROP-r26-tL5d-verdict2 (FINAL: HOLD d1, fully-gated; code +4.9 SEP + L0 +18-20 SEP banked; D3 killed; warmed-rig validated)

lane: r26-tL5d | G1 n=35 exit 0 (pid 62264, load 1.0-1.2, bb none, pins 5/5, IDENT 24/24 x2, std warn0, PGO known-class, falsifier EXACT medians).

## flagship tL5d-dec (n=35, vehicle d1 = B1B2a+D1)

- code: +4.9% SEP 35/35 (827.81->868.06, paired +4.8 [+4.3,+5.4]). BANK (not ship math).
- std-stack: +3.3% OV 34/35 (889.68->919.12, paired +2.6). reproduces B1B2a +3.3 EXACTLY => D1-stack-add 0.0.
- warmed-primary: +1.5% OV 31/35 (905.80->919.12, paired +1.5). < +5 => HOLD.
- slower: tL0e -1.3 SEP 0/35 uniform (REAL PGO-layout lean, 4/4 same-dir) => reinforces HOLD. no laypad (RED path).

## bank

- L0d: tL0d +19.5-20.3 SEP 35/35 + mL0d +17.9-18.1 SEP 35/35 (code+std+warmed). SHIP-candidate (FRESH gate + laypad owed).
- D3 KILLED (code -3.4 SEP-slower + stack -4.3 + unfused). full KILLED (null + vetoed).
- rig: opt rig-invariant (919.12=919.12); warming lifts base (+16.1) not opt; opt-lo +7.3 (ramp trim works); warmed exposes leans (tL0e).

## pp (R26 gaps: tL5d apple 1524.39)

- warmed +1.5 OV => +0.9pp. std +3.3 OV => +2.0pp. code +4.9 SEP => +2.8pp. L0 rel-only.

## bytes + burns

- bytes: 12/12 x4 + scalar + 3600 mutants 0 + units identical x3x2 + smoke oracle x6 + 358K tiers 0-div + parity x4 + IDENT x5. warn0.
- burns 2/5. LANE-R26-TL5D final. evidence committed (lanes/r26-tL5d: d1b230382/261f7c464/9eee1b31f/95d03b6ba).
