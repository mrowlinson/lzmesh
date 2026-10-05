# DROP-r28-r28-tL5d-t2solve1 (T2 solve pre-read: ~200-300K dyn-br/file; hist ~7us; BP demoted; W+k1 arm added)

lane: r28-r28-tL5d | source audit first-hand (enc L8707-8945 tryq/lengths),
Q2 corroboration pre-read (memo FORMAL census decides).

## numbers (per L0 block n~=16K, x8 blocks/file-use)

- dyn branches: hist 4K + huff/PM heap ~2-5K + rank sort ~16K + scans ~2K +
  V2d 2K ~= 25-40K/block => ~200-300K/file-use (sort/heap = data-dependent).
- D-footprint/block: hist 4KB (4x256xu32) + freq/lens/codes/vals ~2.5KB +
  s-stream 16KB + tables ~= 23KB, re-touched per block.
- hist first-touch est: mixed 64 lines vs text ~20 x ~20ns LLC x8 = ~7us of
  19us gap. (banked: hist ~= 31% mixed L0-enc, R12 comment.)

## verdicts (interim, empirical split decides)

- BP/history DEMOTED (~1-5us): loop branches train in-use (1000s iters); only
  stable-few-x-run branches (gates, verdicts) benefit from x-use warmth.
- ~7-11us UNASSIGNED (hist ~7 + BP ~1-5 < 19): phase-split + memo census find it.
- LAYOUT-CONFOUND upgrade: W-binary+k=1 arm ADDED to phase job (pre-data):
  W+k7-vs-W+k1 = warmth at fixed layout; W+k1-vs-std = layout at fixed
  warmth (bench-w.o links first => systematic .text shift every wave;
  x-wave reproduce alone does NOT exclude it). msg m1791207893 to memo.

## consumes

- t2mech1 (BP lead now demoted by this read) + Q2 PRELIM (memo screens ~50Kbr;
  actual ~200-300K strengthens mass, weakens warmth-trainability — both noted).
