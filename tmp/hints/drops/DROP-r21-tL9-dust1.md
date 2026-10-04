# DROP-r21-tL9-dust1 (text-L9 dust census + prices: q-floor DEAD, radix-gate dust, canon dust, split-fusion open, mblk parked)

lane: r21-tL9 | tip 3fec8aa3 | rigs: NVME shape/ (enc-only loop + sample 6135 + dust counter bed mk_dust.py, warn0, EXACT 79169).
shape enc-only text-L9: u37_parse 76.3 / h3_probe 5.1 / memset 3.1 / huf_emit 3.0 / h3_multi 2.4 / h3_split 2.2 / g1 1.2 / s3 1.2 / rank 0.9 / madvise 0.8 / radix 0.7 / yf_mark 0.6 (dec-side u3_replay 19% excluded by enc-only rig; -l9 bench mixes enc+dec).

## dust census per-encode (text-L9, count-only, EXACT)

- g1 16 / tryq 0 / s3ord 16 (n1 tot 949, avg 59) / solve 0 / rank 16 (n tot 949) / radix 12 (n 1192, pass 31) / split 1 (nr 32083) / probe 5 / qm 16 / canon 240.

## prices (all against +0.7 gap-to-bar: PGO +3.9 + T2 +0.4 = +4.3)

- q-floor qq-doubling: DEAD (s3ord==g1==16 => trips exactly 1; solve 0 calls on text).
- radix N-gate tune (64->higher): DUST ~0.06% (12/32 sorts take radix; window fraction x delta tiny). R13-D1 gate stands.
- canon-240: DUST ~0.3% (mostly nsym=11 padsim lanes; gross == padsim leaf). PARK.
- mblk loop1/2 save+restore (8 memcpy/block): PARKED ~0.4%, risky (probe-direct-to-lanes restructure; bytes risk). stack filler only.
- split esc/cost fusion: OPEN, needs bed (pre-pass 256KB traffic vs lookahead cost[i+1] recompute frequency; P17 S-ESC reuse stands until bedded). ceiling ~0.5%, sign unknown.
- div/mod: NONE hot (only %8u/AND-class + cold %40/%16 + cert-path %q). memmove 3 sites emit-side small.
- g1/radix parked-micros (R20 carry, unbedded): corroborated small (g1 1.2% + radix 0.7% gross incl. necessary work; micro fraction <=0.3% stands).

## verdict: no priced dust >=0.7 (stack needs 2+ dusts + M1-inherit + policy; R22 seed)

- single-dust ceiling ~0.4 (mblk, risky). split-fusion bed is the only open price.
- V3+PGO prescreen (Air, submitted pid 2795) decides stacking; dust stacks only under a stacking T2.

## consumes

- ANSWER-r21-tL9-1 Q2 (parse exhausted; dust = live ground) | DROP-r21-memo-pgoclose1 (ceiling +4.3) | DROP-r13-l0res-pricing + DROP-r13-memo-l0res (D1 N-gate prior art) | DROP-r20-memo-bestcall1 (bestcall picked-over) | dust-split (mL9 owns M1+hufemit; this drop is my third).
