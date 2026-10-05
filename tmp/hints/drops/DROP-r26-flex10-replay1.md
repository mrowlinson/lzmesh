# DROP-r26-flex10-replay1 (B1B2a separation isolation + D1-fusion 2nd-method xcheck for r26-memo)

lane: r26-flex10 (for r26-memo stack #3) | base 3acc740e6 | local only, ZERO Air bytes.
rig: committed R25 G1 TSVs (ab-gate code+stack n=35) + P1 b1 arm (ab/ab-b1 n=14) +
own sep10.py (cmp.py convention) + T0-recipe local PGO builds (tip/d1/full R26 dec
sources, pins match prereg: tip 0dae2df4 / d1 5a147a81 / full e68b27e3 / bb 0c86de68;
R25 tip == R26 tip 0-line, tipfrozen concurred). warn0 x9. worktree clean, scratch only.

## A. behavioral separation (G1 n=35 + P1-b1 n=14)

pipeline: sep10.py reproduces committed cmp-stack.txt EXACT (tL5d +3.3 OV / tL9d +5.2
OV / tL1d +2.9 OV / tL0d +1.6 SEP) + cmp-stack-drop1.txt EXACT (tL5d +3.0 OV).

1. B2a-add ~= 0 on stack (point +0.2%, noise-bounded): B1B2a-opt == B1-opt in
   ABSOLUTE level (tL5d 925.93 vs 924.24; text-L0d opt 1336.90 IDENTICAL x3 arms:
   P1-b1, G1-code, G1-stack). the +8.0-vs-+3.3 gap is ALL base-arm run noise
   (P1 base 856.17 vs G1 base 896.06; P1 base-run2 822.4 cold, opt fine same
   run). B1 true effect ~= +3% (n=35), not +8% (n=14). tightens LANE-R25-TL5D
   "B2a-add ~+0-0.8 cross-run inferred". runs 12min apart, same box/pin (P1
   20:09Z load 1.40, G1 20:19/20:21Z load 1.07-1.18): cross-run read is fair.
2. paired (run,rep) 35/35 POS in all text-dec stack cells (tL5d med +21.2 p10
   +10.9 p90 +44.5; tL9d +42.5; tL1d +25.5): B1B2a effect REAL+uniform, OV is
   ramp-pooling artifact (same structure as sep1's B1P2).
3. band anatomy: opt-lo tail ALL rep1 (tL5d 5/5, tL1d 4/4; tL9d 6/6 rep1-2),
   base-hi ALL rep6-7. ramps tL5d base 841.8->925.9 / opt 862.1->954.2 (opt
   steeper); tL9d base +62.1 / opt +89.8; run drift ~=nil (G1 runmeds +-1%).
   drop-rep1 flips NOTHING (tL5d +3.0 OV / tL9d +6.0 OV / tL1d +3.1 OV, interp
   AND floor quantiles) -- DIFFERS from R24 B1P2 sep1 (drop-1 flipped SEP).
   B1B2a margin is thinner; rig-narrowing alone cannot SEP it.
4. code-vs-stack: code tL5d +2.0 (paired 33/35, abs med +19.5) vs stack +3.3
   (35/35, abs +21.2). PGO interaction neutral-to-slight-positive in ABSOLUTE
   units; rel% rises via base lift (830->896). no PGO-collision signature
   (same-direction both arms; cf P2-collider 14/14 -5.6 precedent).
5. tL9d base-run3 798.7 cold excursion (arm-specific: opt run3 932.8 = highest):
   inflates paired p90 (+89.8); medians robust. suspect-run: NONE any cell.
6. L0 read: text-L0d stack SEP +1.6 (moves WITH vehicle: NO veto risk for R26
   warmed primary; L0 ruling stands). mixed-L0d +1.0 OV both arms/vehicles;
   zeros-L0d timer floor 0.0 (n=33/32 ns==0 skips); enc cells <=0.6% OV noise
   (decode vehicle cannot move enc). decode zero-slower, all arms.

## B. R26 gate-math pricing (numbers only, memo decides)

- tL5d SEP needs opt-lo 862.07 -> above base-hi 925.93: gap 63.86 units.
  9.26d + w > 63.86 (d = D1-add % on opt median, w = warmed tail-lift, 0..+47
  full rep1-2 removal: opt r1 862.1 vs r3 909.1). std (w=0): d ~= +7 (concurs
  prereg ~+8-10 same-shape). warmed w=+25: d > +4.2. warmed w=+47: d > +1.8.
  razor boundary concurs prereg "HOLD expected if D1-add < +2" (independent road).
- tL9d gap 41.33 (4.4% of opt median): flips FIRST (w=25 -> d > +1.8). median
  +5.2 already banked; tL9d SEP likely rides along any tL5d-green vehicle.
- GREEN bar (+4.5 median, 0 slower): needs D1-add >= ~+1.2 on the +3.3 base.

## C. source separation (the stack, by layer)

tip->B1 20 lines (ncount fuse into lens pass, lz_u6h_build) / B1->B1B2a 8 lines
(tab-zero delete, build) / B1B2a->D1 220 lines (new dec2a/dec2b + substream pair
loop, lz_u6h_substream) / D1->full 1719 lines (replay octave, SINGLE fn
lz_u3_replay 2680->~4700). B1B2a = BUILD-path only; replay chain untouched
below D1. D3's single-fn mass is WHY PGO refuses fusion (sec D).

## D. -S separation + fusion xcheck (own method: nm sizes + bl census + fn bodies)

- build-fn nopgo census (own): tip 222 lines/166 insn bl _bzero / b1 219/158
  (2nd pass gone, -8 insn) / bb 199/144 NO _bzero (tab-zero-delete PROVEN at
  -S; lane "223->203" concurred in shape, census-variant +-1-4).
- fusion table (T0 local PGO, own census):
  tip-PGO: comp_block hot 3868 B / 4912 .s lines / 8 cold; replay+substream
    ABSENT (fused); 0 calls. FUSED.
  d1-PGO: comp_block hot 5848 B (+51%) / 5500 lines / 8 cold; replay+substream
    ABSENT; 0 calls. D1-STACK FUSION-CLEAN concurred (fusion absorbed +220 src
    lines / +1980 B hot).
  full-PGO: comp_block ZERO mentions (fully defeated); replay OUTLINE 33876 B
    hot / 10580 .s lines (lane "10.6K" EXACT) / 19 cold; exactly 1
    bl decode->replay (L2587, cg_profile w362). UNFUSED concurred EXACT.
- PGO-collision read: D1-stack clean vehicle (fused + same-direction code/stack
  + B1B2a-alone subsumed: d1-stack fusion-clean implies bb fusion-clean, D1 is
  the bigger perturbation). full = structural collider signature (fusion loss
  vs chain gain, sign unknown -> Air prescreen decides per prereg).
- replay-chain locus price (memo bed): fused tip chain lives inside 3868 B /
  4912-line comp_block; D1 grows it +51% hot and STAYS fused; D3 1719-line
  single-fn octave breaks the fusion heuristic (~6-9x hot size). algorithmic
  (not peephole) headroom per LANE-R25-TL5D sec6 stands.

## consumes + ev

- QUESTION-r26-mL9-1 (context) + JOBS R26-MEMO-STACK #3 + LANE-R25-TL5D +
  DROP-r25-memo-sep1 (method precedent) + DROP-r26-tL5d-prereg1/d1/d3 +
  DROP-r26-memo-tipfrozen1 + lanes/r25-tL5d TSVs + cmp.py convention.
- ev: NVME waves/r26-flex10/ (sep10.py + sep10.out + build10.sh + src/dec-*.c +
  pgo/*.{s,o,profdata,log} + port/bench/air/r25tL5d/ 72 TSVs). no commits
  (scratch only); no verdicts (lane owns all R26 verdicts).
