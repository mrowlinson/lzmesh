# CKPT-03 — trig + big + sel + reps done
- trig 20/20: pure->B-only; 1B noise->A small + B live; 1pct->A hot + B blocked; random/plant->A-only B=0; C64 A729+B blocked; D32 A4355+B0; degen 0
- footer corr: A_c15+B_c15 = tc - k; k=0 iff tail-periodic (B=1); k=1..7 random-tail (B=0); noiseend k=1 exception (tc2 B1)
- micro 10/10: B=2nd-half period (p4p8 B8, p8p4 B4, p6p10 B10); p4p4=pure; pos0/end noise invisible; halfsplit: tail decides B (rand+p4 B1, p4+rand B0); 2Bnoise B=2048 gap
- big 4/4: p4_1M B1; rand64+p4 B1 live (3blk); p4+rand64 B0; rand128 B0. B stream-level not block-level
- sel 9/9: E00 all-zero x3; E01 per4 B1, C64 A973 B56000blk, D32 A7 (1:7); E09 per4 B1, C64=A729 same E05, D32 A4355 T3 30 (15:3 vs 15:2)
- reps 5/5 identical (per4 x3, per16 x3, D32 x2)
- next: ONE hunt session (regs at A/B + guard disasm to log only), then IDXHIST4.md
