# cp3 CHECKPOINT — (a) size sweep done (6 fams x 10 sizes, 7 trials)

## verdicts per size (D=DIFFER I=IDENT; delta B E09-E05)
sizes: 1K 2K 4K 8K 16K 32K 64K 128K 256K 1M (prefixes of 1M masters, same seed/pos)
- a8:    D D D D D D D D D D | d=-3 -9 -20 -37 -58 -62 -436 -1429 -4007 -17703 (no flip; always DIFFER)
- tw:    D D D D D D D D D D | d=-1 -6 -8 -15 -21 -26 -48 -122 -380 -2618 (no flip; E09 always wins this seed)
- a256:  I I I I I I I I I I | all single RAW n+6 (no flip; always IDENT)
- mix:   I I I I I I I I I I | out 116..264450B multiblock COMP IDENT (no flip; always IDENT)
- a64:   I I I I I I D D D D | FLIP in (32K,64K]; d=+0 +5 +8 +647 (E09 worse-or-equal, regress grows)
- code:  I D D D D D D D D D | FLIP in (1K,2K]; d@2K=+0,4K=+1,8K=+0,16K=+3,32K=-5 (sign +->- between 16K,32K)

## notes
- sz_a8_64K == anchor alpha8_64K bytes (30419/29983/-436): same seed+prefix => determinism + prefix-consistency confirmed.
- a8 delta jumps 7x at 32K->64K (-62 -> -436): block-split effect (check walks in logs/sizes.log).
- sz_tw_1M trat=0.946 (E09 faster): suspect noise; RETEST flagged.
- anchor mix_1M (gen_anchor w_mix) has text-chunk bug (chunk0 empty, chunk4 8K): length != 1M. Size-sweep mix (gen_size m_mix) is correct. Both IDENT. Use sz_mix_* as canonical; note in final.
- Next: flip-size bisect (a64: 40/48/56K; code: 1280/1536/1792) + (b) content ladder 10 steps + retests.
