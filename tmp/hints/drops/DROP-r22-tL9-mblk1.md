# DROP-r22-tL9-mblk1 (mblk PRICED: safe form EXACT-no-op, risky ceiling ~0.2%; BOTH KILLED)

lane: r22-tL9 | base 2c5fc993f (enc 3fec8aa3) | rig: NVME waves/r22-tL9/shape/bench-mblk (enc copy + counters, warn0, pins 79169/32708 EXACT).

## census (per encode, EXACT, destructor totals, bench -n 1)

- text-L9: blk=10 sok0=0 comp=10 rescue=0 stored=0 save=10 lanes=10 laneB=139798 mhit=10 mmiss=0 huf=10 rsc=0 raw=0 fbk=0.
- mixed-L9: blk=6, all comp+huf, laneB=60924. text-L5: blk=10 comp+huf laneB=141106. text-L1: blk=10 comp+huf laneB=158368.
- zeros-L9 + text-L0: blk=0 (h3_multi never runs).

## prices

- safe form (scalars-always / lanes-iff-needed: skip malloc+8memcpy for stored blocks): EXACT 0. stored path fires NOWHERE (0/36 blocks over 4 cells; loop2 always huf path consuming lanes). KILLED as no-op, no variant built.
- risky form (probe-direct-to-lanes restructure): ceiling ~0.2% (280KB save+restore traffic/encode @ ~20GB/s ~= 14us vs 8.5ms text-L9 enc; +10 malloc/free dust). bytes-risky restructure for 0.2. KILLED by bar discipline (PGO 3.9 + 0.2 = 4.1 < 5 even before interpose-doubt).
- per-block single-malloc micro: dust ~0.01 (9 malloc/free saved). not built.

## verdict: mblk FULLY KILLED (a) closed. bank nothing.

next: (b) FRESH hunt via xctrace inside u37_parse (76.3% shape) + g1/radix parked-micro re-price. no Air claim (no stack).

consumes: DROP-r21-tL9-dust1 (mblk parked ~0.4) | DROP-r21-tL9-dust1-ADD1 (split-fusion kill precedent) | DROP-r21-memo-pgoclose1 (ceiling +4.3).
