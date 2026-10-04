# DROP-r24-memo-pgoclose3 (PGO-closer reprice R24 on tip: T0 rebuilt/IDENT 24/24, fusion mega-fn + 8 colds; tL5d +6.2 OV is THE closer; mL9 needs +0.6-0.7)

lane: r24-memo | base add6cd20d dec 0dae2df4. rig make pgo T0 (PGODIR NVME) + PGO-IDENT + -S census. NVME waves/r24-memo/pgo/.

## tip-T0 (rebuilt first-hand)

- rc0 + warn1-known. profdata md5 16683192 NEW (dec moved D1P4; R22 f588be93 + Air d8fd4122 not comparable). PGO-IDENT 24/24 (12 enc + 12 dec == base bytes).
- codegen: comp_block 4919-line mega-fn (replay+fetch+substream fused) + 8 cold parts + build +33% ld; sym_fast IDENTICAL. +9% lines / +21% ld hot path (diet-shape, same as pgoclose2).
- train mass: unchecked32 82.1M (23.4% counts), replay main-loop ~460K, build Σ7.7M, suffix_bits/replay_eq 0-train (cold).

## closer status reprice R24 (both pp)

- tL5d PGO +6.2 OV (matrix-2, bands overlap 733.14<735.29): rel +6.2pts / gap-share ~+3.0pp. THE tL5d closer: code must flip OV->SEP (tL9d precedent: code +17 stacked on PGO +6.0). S1/R1/B1/P2 all stack (FORMAL Q2).
- tL9d D1P4+PGO SHIPPED +23.8 (land): rel +23.8pts / gap-share +11.3pp. PGO-alone was +6.0 SEP; code ~+17 super-additive on top.
- mL9e T0-PGO +4.4/+4.3 SEP double-short (land HOLD, banked 07700a11): rel +4.4/+4.3pts / gap +1.7pp. needs +0.6-0.7 more; L0/drop-1 interaction ruling still OWED for any encode-side PGO ship.
- T3 KILLED (dominated + L5 collapse). M2 KILLED from PGO stacks (-2.6 layout). no alternative-PGO live.
- L5 (load-bearing): PGO L5-neutral (tL5d +21.6 SEP co-gain shipped; mL5e SEP; 0 slower std x3 arms R23).

## methodology (stands)

- drop-rep1 blessed prospective-only; R23-onward dual-report (std primary + drop-1 secondary); ship bar on PRIMARY. PGO-vs-nonPGO drop-1 deltas partly ramp-shape (plateau1), not pure code — matrix note stands.

## consumes

- ANSWER-r24-tL5d-2-FORMAL (full decomposition) | LANE-R23-LAND (ship/hold/rulings) | DROP-r23-matrix-2-pgo (+6.2 OV watch) | DROP-r24-memo-plateau1 (ramp shape) | T0 profdata + show-all.txt + asm census (NVME pgo/).
