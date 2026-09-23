# RES_W4 — flushed. 19 sweep + W4S lldb (2 runs, 1 cell) = 20. logs/w4.log,w4s*.log

4a rem-cap:
- P1 P: E00 ds 16385/32768/62448 ×5 exact (formulaic).
- P2 X: NO merge at any R (30,36,39,42,45): all nblk=4, b3 RAW ds=R. Item (12) OPEN (E00-leg negative; 39-cap not a merge rule here — likely S5.8.3 lazy-take scope, E01/E05 leg).
- P3 P: tiny finals RAW.

4b final≠full:
- P4 P: F1 62K-spends b2..b6 = 62449/62452/62448/62454/62448 (+1/+4/+0/+6/+0); finals 5497 (F1b7), 37451 (F2b7). P5 P: final tc 786/5357 < ~8930 full; modes [1,2,2,2] same. P6 P: nblk 8/8.
- Item (13) CLOSED: full = budget-ended (spend=budget+[0..6]); final = input-ended (spend<budget). Same modes.

4c contents/step4/pad:
- P7 mixed→CENSUS: tok u 2..14 maxl 1..6 ✓; dist u 41..70 maxl 7..9 ✓; lit-H only on noise (rand-a8 u=8=maxl3; text lit always RAW) ; len-u text 5..8 (X vs ≥50), noise 79. Item (14) CLOSED-as-census (content-dependent).
- P8 P(path)/OPEN(site): msh_encode_buffer RESOLVES on host (+45952; scratch_size +45900); br hits; caller compression_encode_buffer+588 (dispatch CONFIRMED); entry regs x5=0x1 (level!), x4=lib-alloc scratch, x3=n; first insns lsr x8,x3,#31/cbz/ret (2GiB guard). S5.8-step4 cost-code-site stays OPEN (inner-loop scope, out of B8). Item (15) PARTIAL.
- P9 X→FLIP (big): E01 pads NONZERO (P1: 7 bad e.g. L1b47=1 in 0x99; P2: 6 bad e.g. L0b3478 in 0x55); E05/E09 identical-nonzero (same bytes!); E00 4/4 blocks padzero=True (incl 100K 3-blk). Exact-fit lanes (176/176, 3176/3176) prove bit-exact accounting → pads genuinely stale. Deterministic (esha-stable W1). Item (16) CLOSED-as-contradicted: S5.6.b false for E01+; rule = E00-zero / E01+-stale-deterministic. Mechanism → GAP-05 stale-survey (P2).
- REPLAY battery 12/12 byte-exact (E00/E01/E05/E09 × text/rand/per/matchdist/tailmerge/RAW; multi-blk incl E00-1M-19blk, E05-1M-3blk). Item (1) UPGRADED to PROVEN. Discovery: +2 OVER-clamp (noise/E00/tail blocks emit ds+2; decoder clamps copies to ds) — bounds → GAP-06 (OVER-clamp item).

4d window-END: P10 X (null): tails 64/70/106/112/158 all single-COMP, smooth (litc−tail=282..284 const; elen +1B/B tail; tc 344→342 drift). Item (17) OPEN (67/109/158 not special this leg; multi-block-tail leg untested).

4e tot65186: P11 P-as-null: T1/T2 nblk=1, counts identical (tc745...), elen 1618/1616 (H-pack variance). Item (18) OPEN (no anomaly E01-text-s2 @65180/92).
