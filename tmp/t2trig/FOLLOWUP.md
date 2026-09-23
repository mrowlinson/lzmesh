# FOLLOWUP predictions — committed before follow-up probes run
date: after 53-cell main run. H0 (b1 stop 49161) falsified. no transition at 49161-49162 (all 3 blocks).
pivot: T2 = second split (b1->b2), B1 budget 0x8000. B-chain BASE L5 measured: b0=9455, b1=22034 (abs 31489), b2=48395 (abs 79884).
style: terse fragments.

## F. T2 pinpoint (11). BASE L5. pred first-3-block n=31490.
- F01 31484 -> 2 blocks. b0=9455 full, b1 partial raw=22029 (31484-9455).
- F02 31485 -> 2. b1=22030.
- F03 31486 -> 2. b1=22031.
- F04 31487 -> 2. b1=22032.
- F05 31488 -> 2. b1=22033.
- F06 31489 -> 2 full blocks, no trailing. b1=22034 exact.
- F07 31490 -> 3. b0=9455,b1=22034 stable, b2 raw=1. enc jump vs F06 >=30.
- F08 31491 -> 3. b2=2. delta <10.
- F09 31492 -> 3. b2=3.
- F10 31493 -> 3. b2=4.
- F11 31494 -> 3. b2=5.
- B1 spend pred: numerator (len+lit+tok+5*dist) = 32768 exact for full b1 (measured in A02+). re-verify in F06/F07.

## G. T3 pinpoint (11). BASE L5. pred first-4-block n=79885.
- G01 79879 -> 3. b2 partial 48390.
- G02 79880 -> 3. b2=48391.
- G03 79881 -> 3. b2=48392.
- G04 79882 -> 3. b2=48393.
- G05 79883 -> 3. b2=48394.
- G06 79884 -> 3 full. b2=48395 exact.
- G07 79885 -> 4. b3 raw=1. enc jump >=30.
- G08 79886 -> 4. b3=2.
- G09 79887 -> 4. b3=3.
- G10 79888 -> 4. b3=4.
- G11 79889 -> 4. b3=5.
- B2 spend pred: numerator = 62451 (+3 over 0xF3F0=62448). re-verify.

## D. dumps + XMOK (7). harness v2 (dump arg + XMOK content check).
- D01 49161 base8 5 dump=d01.enc (re-run A06).
- D02 49161 base8 5 dump=d02.enc (re-run A17). pred: cmp d01 d02 identical.
- D03 49161 fliplast 5 dump=d03.enc. pred: leading (b0+b1 bytes = b0_blen+b1_blen from walk) identical to D01. full differs (b2 tail).
- D04 49161 ovrend 5 dump=d04.enc. pred: leading identical to D01.
- D05 49500 base8 0. pred: XMOK=1 (L0 stream decodes under 0xE05, content match).
- D06 49500 base8 1. pred: XMOK=1.
- D07 49500 base8 9. pred: XMOK=1.
- D01 vs A06: enc len + HEAD + blocks identical to original A06 log (rebuild reproducibility).

committed before F/G/D runs. amendments in T2TRIG.md.
