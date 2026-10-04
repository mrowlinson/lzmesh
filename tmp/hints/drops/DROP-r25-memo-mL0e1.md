# DROP-r25-memo-mL0e1 (mL0e-lean locus: L0-fn codegen inflation + global layout; L0-mass ablation KILL)

lane: r25-memo | base 7b4e78291. rig: local tip-T0 rebuild + llvm-profdata/llvm-cov + -S census (NVME waves/r25-memo/{pgo,pgo-noL0,pgo-L9,cov,asm,ident}/). NO Air, NO timing (box load 26; counts/bytes/static only).

## tip-T0 repro + IDENT (pgoclose carry)

- profdata md5 166831923aec5c6c4eebef9d0d092c5a EXACT (R24 pin x3: memo+land x2). warn1-known (profile-stale 1 fn).
- PGO-IDENT 24/24 first-hand (12 enc + 12 dec, base-vs-PGO bytes + roundtrip vs corpus).

## locus L1: L0-fn codegen inflation (T0 vs base -S, asmcensus)

- r2_emit_write (put_l0 80.6M-call loop home): 1524/310/196/120 -> 1839/347/239/132 (lines/ld/st/cbr: +21/+12/+22/+10%). NO cold part (fully hot).
- u35_lengths: 1204/246/157/88 -> 1543/239/175/142 (+28% lines) + 1 cold.
- lzmesh_encode: 843/130/17/81 -> 979/111/36/108 (+16%, st 2x, br +33%).
- p16_huf_emit: 1469/202/146/146 -> 1554/314/153/136 (+6%, ld +55%) + 1 cold — L9-ONLY (L0-count 0, not L0 locus).
- put_l0/put_huff fully inlined BOTH arms (0 out-of-line calls; always_inline) — inline is NOT the delta.
- L0-train mass confirms the set: u35_lengths 7.5%, u35_tryq 4.6%, put_l0 3.8%, r2_emit_write 3.8%, pack1_canon 3.7% (L0-only train).

## locus L2: global layout (behavioral)

- V0->V1 diet (L9-emit code delta) moves mL0e -2.5 SEP -> -1.4 OV (R24 B1b/B1) although diet's fn (put_huff) has L0-count 0 (1.2M calls ALL from full-train L1+; L0 never calls it). a non-L0 code delta moving mL0e => L2 global-layout component PROVEN. L1 vs L2 split unpriced (needs PMU miss counters; not run).

## ablation KILL: L0-mass does not drive locus codegen

- T0-noL0 (L0 boost 200->0, full -n 3 kept; profdata 4037828b): -S == T0: r2_emit_write 1838/363/251/132, u35_lengths 1589/243/175/149, p16 EXACT-identical (1554/314/153/136 + cold 37/1/5/2), encode 963/111/36/107. locus inflation is FULL-train-driven.
- T1-style (u37-identical) can move neither L1 (full-train-driven) nor u37 (identical by construction). more-L9 (T3) already KILLED R23.
- verdict: NO train variant moves the locus. shape-track (if B1reg veto-only) = LAY TRACK ONLY (prereg2; mechanism = L2 evidence; zero code delta; own laypad B3 required).

## consumes

- tip-T0 profdata + show-all.txt + L9-only + L0-only profdatas + enc-{base,pgo,noL0}.s + asmcensus.py (r24memo) + RULING-L0-DROP1-ENCODE (V0/V1/PGO-alone) + DROP-r25-mL9-prereg2 (T1 archaeology, concurred) + ANSWER-r24-mL9-1 (diet kill).
