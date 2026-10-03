# DROP-r18-mL9-census2 (mixed-L9 work volumes: flood+catchup walk full input each)

lane: r18-mL9 | tip: union' 91e0c10c | corpus: mixed-128k L9, n=1.
rig: NVME census/enc_census2.c (7 hook pairs) + loop_census2, -O2 warn 0.
bytes EXACT: m0=32708 md5 efdcda5b == CLI.

## volumes per rep
- flood: 508 calls / 131069 iters (~258/call).
- catchup: 5823 calls / 131069 iters (~22.5/call). flood-n == catchup-n EXACT (both walk ~full input once, different granularities).
- skipback: 825 calls / 835 iters (~1/call, tiny).
- direct: 27680 calls. t4drain: 5795 calls / 5823 pends (~1.0). k2drain: 0.
- vs tL9 TEXT: flood 302/262135 (~full 256k), span 229509, drain 64k. same shape, smaller input (262k combined slot-visits here vs ~490k there).

## hunt reads
- lever #2 (jointly-dead flood/span fusion) needs per-position overlap (memo rig), not totals. totals corroborate.
- H9-skip reprise: flood 508 + skipback 825 calls/rep are RARE => outline overhead negligible (~13k cyc). skip stays BACKUP (enc 7bd64395, u37 -64/br -38). sink PRIMARY (enc 3fec8aa3, u37 +201/br -14, no outlines, 12/12 identical, FULL running).

## consumes
DROP-r18-tL9-census1 (TEXT volumes) | DROP-r18-mL9-census1 (own site table).
