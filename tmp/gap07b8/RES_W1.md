# RES_W1 — flushed. 22 cells (20 sweep + 2 rerun). log: logs/w1.log
Verdicts: P=pred ok / X=miss. All cells MOK=True walk=True dssum==n.

- P1 P: huff 38 OK / 0 FAIL / 3 NONE. n==count every OK. Multi-H impl WORKS (4-H blocks e.g. W1H4 tc2411 lc152 litc1493 dc2318 all-OK; W1M3b2 tc4843 all-H OK).
- P2 ~: rand-a32 tc3 litc≈ds ✓; rand-a256 64K/100K → whole-RAW fallback (S5.3.4), no H. text/per H ✓. per16/64: modes RAW/REPEAT only + tiny rs=5 ib=1 bitstream w/ NO H substream (converse of S3.2.c not required — bitstream may exist w/o H).
- P3 P: 3x W1H1 esha=2d4b05620deabd7f identical. Determinism holds E01.
- P4 P: ib range seen 1..13 ⊂ 1..23. lane7≥0 all (min 0, W1H5/6).
- P5 P: max tc=4844 lc=4844 (W1M3b2) < 0x4000. Caps hold.
- P6 ~: rand tc 1..3/block ✓ small. text tc: seed1 degenerate tc=1 (pure-83B-period, 1 token covers 200K/1M!); seed2/3 realistic tc 753..4844. Lesson: seed1-text ≈ periodic; use seeds≥2 for text claims.
- P7 P-on-COMP: W1C5-E00-rand → RAW (vacuous). W1M6-E00-text: 19 COMP all tc=1 lc=5 litc=ds dc=0. E00 = literals-only + terminator confirmed. E00 ds progression 16385,32768,62448×16,255 = S5.4 budget (0x4000→2x→cap 0xf3f0) in raw bytes (E00 spend≈1B/B).
- P8 P: W1C6 dc=1 tc=190 elen=5536 ratio=0.055. E01 single-probe finds planted matches.
- P9 X: nblk 1M: M1=1 M2=M3=3 M4=M5=1 M6=19. Budget is ENCODED bytes (S5.4): compressible → giant ds/block (W1M2 ds 216716/409074/422786). Only E00 (no matches) hits ≥8.
- P10 X(seed1)/OPEN: M6 0.5738 > M1 0.00010 > M4=M5 0.00011. E01 BEAT E05/E09 on degenerate input (107B vs 116B, esha differ); E05==E09 byte-identical (esha 007dbc32). Fair ladder needs seeds≥2 → W3-3b.
- P11 X: M1 nblk=1 vs M2=M3=3 (seed1 degenerate). s2/s3 equal ✓.
- P12 P: 22/22 MOK walk dssum; endpos==elen−1 all (walkerr empty).

Bonus: seed1-text lit-sha 227ead0a13764e8b identical W1H1/W1C3/W1M1 (prefix-causal literals).
Item status: (1) multi-H decode impl CLOSED (38/38 OK). (2) E01 tok/len caps OPEN (no near-cap block seen; max 4844/16384; need tighter carriers). (3) E01 1M-text OPEN (ladder fair-seed pending).
