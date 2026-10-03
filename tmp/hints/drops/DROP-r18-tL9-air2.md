# DROP-r18-tL9-air2 (D22-stack prescreen n=35: flagship +0.1 OV, prefetch KILLED, L1 lottery)

lane: r18-tL9 | base c9f8cefd vs D22-stack 10faf7ef (D21b + L9-gated cur-h1 prefetch).
Air prescreen runs=5, load 1.12 flat, pins PINS-OK, warn 0/0. pid 72918 exit 0.
claims filed+removed, remote clean, idle 1.01.

## verdicts (24 cells, n=35/35)
- tL9e +0.1% OV (87.35 (81.93-87.61) -> 87.44 (86.62-87.66)). prefetch adds ~0
  over D21b (+0.5): rep-window lead (~10-20c) insufficient. PREFETCH KILLED.
- tL1e +3.0% SEP / mL1e +5.6% SEP (both faster; L9-gated code never executes at
  L1 => pure shared-parse reshape, spills -49; LOTTERY class, faster not slower).
- tL5e -0.9 OV / mL5e +1.2 OV / mL9e -0.1 OV. dec+zeros OV.
- verdicts: 2 SEP (faster) / 22 OV / 0 slower. base in-band (tL9e 87.35 vs 87.47).

## reads
- D22 reverted (killed idea leaves no codegen residue; stack unshippable lottery).
  lane tree back to D21b (65ad1f37, priced +0.5 atom). fusion (Q-r18-tL9-1, memo
  pending) + SIMD remain toward +5.

## evidence
port/bench/air/r18tL9-D22/ab/ (cmp.txt + GATE.log + build logs + md5s + 10 TSVs).

## consumes
- DROP-r18-tL9-census2 (h1 77% motivated prefetch) | air1 (D21b +0.5 baseline).
