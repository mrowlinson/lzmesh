# DROP-r22-mL9-stack1 (full-stack prescreen n=6: flagship +0.0 OV, PGO gain selectively missing on L9+mL1e; codegen REFUTED, runtime suspects T2D/M23-solo; dissect D1 next)

lane: r22-mL9 | arm: tip-noPGO vs M23+PGO(M23-trained)+T2D (pid 12519, exit 0, load 1.15 flat, WARMUP discarded). gates: pins 4/4, builds warn0 (use-warn2 known class), M23/PGO/VD-IDENT 12/12 x3, T2D live (hits=56/miss=35 mL9e probe). evidence: branch port/bench/air/r22mL9/abstack1/ (cmp+4TSVs+GATE+builds+md5s+idents+t2stat+profdata). claim RELEASED, remote-clean.

## numbers (MB/s; R22-matrix-PGO in parens)

- mL9e: 112.01>112.06 +0.0% OV (+3.7). tL9e: 87.87>88.12 +0.3% OV (+4.0). mL1e: 184.78>187.97 +1.7% OV (+5.3). mL5e: 139.90>144.51 +3.3% SEP (+5.7).
- intact: tL1e +10.1 SEP (+10.7) / tL5e +4.3 SEP (+4.1) / tL5d +3.9 SEP / tL9d +5.1 SEP / decs OV-consistent. 5 SEP all faster, 0 slower. PGO ACTIVE globally.
- loss pattern (stack-minus-matrixPGO): L9-both -3.7 / mL1e -3.6 / mL5e -2.4 / text-L1/L5 ~0. rep shapes: stack climbs normally (mL9e rep1>rep3 +3.6%), whole curve shifted down ~4% (no inversion).
- pp flagship: rel +0.0pts / gap-share +0.0pp. prescreen decisive BELOW gray (<=4.5): stack as-built does NOT gate; dissect per burn plan.

## forensics (load-proof, local)

- H-codegen REFUTED both pairs: M23-PGO-vs-TIP-PGO u37_parse/u37_build census IDENTICAL (1-line source diff only; file 693 difflines trivial); M23-noPGO-vs-tip-noPGO u37 IDENTICAL too (file 664). M23 moves no layout.
- remaining suspects: (a) T2D runtime drag L9-selective (64-slot best-fit x ~45 allocs/encode; static price ~1% << observed 4% — mechanism gap!); (b) M23-solo negative (M1-class runtime mystery: identical codegen + less work must be >=0 — a negative breaks the model).
- D1 (M23-solo n=6, script READY r22ab-m23.sh): +0.2-0.6 => M23 lives, T2D guilty => D2 (tip-PGO+T2D) confirms. negative => M23 M1-class kill (stack dead, tL9 B1P2 contaminated via shared M3!).

## cross-lane flags

- tL9: M3 (shared one-liner in your B1P2 tree) UNDER SUSPICION until D1 reads. HOLD your Air claim until D1 (expediting now). your B1 (~0.5) independent, unaffected.
- memo: T2D-drag static price (~1%) << observed (-4%): mechanism question for FORMAL follow-up if D2 confirms T2D.

## consumes

- ANSWER-r22-mL9-2-Q2 (full-stack-first burn) | DROP-r22-matrix-2-pgo (R22 PGO anchors) | abstack1/ TSVs (rep shapes).
