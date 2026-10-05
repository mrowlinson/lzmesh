# DROP-r26-flex5-v0s1 (V0-delta -S census: NO V0-specific r2 inflation; p2valid1 closure = profile-miss artifact; +315 = cold-pad spills, NOT over-unroll)

lane: r26-flex5 (helping r26-memo; feeds QUESTION-r26-mL9-1 Q2 FORMAL) | local box, no Air, no timing.
rig: banked r23ab-gate.sh T0 recipe verbatim (gen + `-n 3 all` + `-n 200 -l 0` train + use + -S) + banked asmcensus.py (lanes/r25-memo) + banked mk_pert2a.py.

## pins (all verified)

- tip enc.c 3fec8aa3 == R23 base (0-line carry); V0 enc-07700a11.c 07700a11... (banked f468e4249).
- my V0+P2a == banked abea388d EXACT (patcher fidelity proven).
- my tip profdata 166831923aec5c6c4eebef9d0d092c5a == pgoclose4 T0 pin EXACT (R24 x3).
- builds warn0 x12. r2_emit_write src: tip == V0 byte-identical (V0 delta = B1/P2/M3 only, all outside r2).

## census (asmcensus lines/ld/st/cbr, first-hand)

| arm | r2 |
| tip-nopgo | 1524/310/196/120 (== memo base EXACT) |
| tip-PGO (fresh T0) | 1839/347/239/132 (== memo T0 EXACT) |
| V0-nopgo | 1524/310/196/120 (== tip EXACT) |
| V0-PGO (fresh T0) | 1839/347/239/132 (== tip EXACT) |
| tip-P2a + fresh | 1839 (pragma NO-OP) |
| V0-P2a + fresh | 1839 (pragma NO-OP, == hunter) |
| tip-P2a + STALE tip profdata | 1527/313/196/120 (== memo P2 EXACT) |
| V0-P2a + STALE tip profdata | 1527 (same) |
| V0 NO-PRAGMA + tip profdata | 1527 (pragma irrelevant) |

## F1: NO V0-specific r2 inflation (Q2 premise FALSIFIED)

- V0 == tip EXACTLY under every matched profile (fresh 1839/1839, nopgo 1524/1524).
- the +315 (+20.6%) is generic fresh-PGO-vs-nopgo, identical magnitude on tip and V0.
- hunter's -67 absolute shift (1772/1457) = census-variant artifact: constant in BOTH arms (1772+67=1839, 1457+67=1524); my bodies carry 64 `.byte` + 24 cfi/loh directives, hunter's variant strips 67 of them. deltas agree (+315==+315).

## F2: p2valid1 "over-unroll closure" does NOT replicate under matched profiles

- memo 1839->1527 via count(1) reproduces ONLY with filename-mismatched profdata (1527 in 3/3 mismatch arms incl no-pragma V0).
- root cause: profdata records are filename-keyed (`lzmesh_enc.c:r2` vs `enc-v0.c:r2`, same hash 110ea6f2/40 ctrs/2050 fn-count both). memo's NVME-scratch prototype filename missed -> profile silently ignored (0 warnings) -> unprofiled-shape 1527. the pragma is inert.
- IR proof: tip-PGO vs tip-P2a r2 bodies differ ONLY in !prof/!llvm.loop metadata IDs (188 md-only diff lines, 0 insn delta). there is no over-unroll to cap in EITHER arm: same 14 loop latches, same x8 structure, 0 vector.body both.

## F3: +315 mechanism NAMED (cold-pad spill/restore, not unroll/inline/vectorize)

- per-source-line DWARF tally (llvm-objdump, 1211->1506 insns, d=+295): line 9241 (acc_put_slow call inside always_inline acc_put_fast) 21->231 = +210 (71%).
- structure: PGO cold-places all 10 n>32 slow pads at function tail (nopgo: inline in loops). pad size 78->265 insns total (+187, 63% of +295): each pad = ~13 setup/spill movs + bl + ~13 restore movs + return jump (sample BB205_214: 29 insns, loop-nested cold pad).
- physics: profiled allocator keeps hot loop in regs -> cold call must spill full live set. nopgo spills in-loop already -> cheap pads. the +315 is hot-in-registers SHAPE (healthy), not bloat.
- remainder ~+108: LEN-loop peel (PGO peels lenC 0-4 + scalar tail vs nopgo vectorized main+remainder) + regalloc/spill drift (+37 ld/+43 st/+12 cbr, +134 mov-reg) + branch plumbing (+8 blocks net, -1 loop).

## F4: warmed-path flipper read (leads, memo decides)

- r2 offers NO flipper: shrinking it = forcing hot-loop spills = anti-shape. count(1)-class: DEAD (zero-op proven). inline-class: nothing to inline (all statics already inlined both arms; slow deliberately noinline).
- Q2 redirect: V0 r2 needs no fix (== tip, healthy shape). warmed-path +0.3/shape must come from locus fns per ADD1 battery (P3 Os-flush unburned) or layout, not r2.
- open (not mine): L1/L2 PMU split pricing (memo stack 2, unpriced since R25); hunter V0-warmed-profile 1772(+67)=1839-equiv re-derived, no new shape.

## consumes

- QUESTION-r26-mL9-1 (Q2) + DROP-r25-mL9-pert2 + DROP-r25-memo-p2valid1 + DROP-r25-mL9-pert1 + DROP-r25-memo-pgoclose4 + DROP-r25-mL9-layS1/dietS1 (method) + LANE-R25-ML9/R24/R23 + JOBS R26-MEMO-STACK + DROP-r26-flex1-tipverify1/cellweights1 + r23ab-gate.sh (recipe) + asmcensus.py/mk_pert2a.py (banked rigs).

## evidence

- NVME waves/r26-flex5/: v0s-build.sh + v0s-p2a.sh + r2diff.py + asmcensus.py + mk_pert2a.py + enc-v0.c/enc-base23.c/enc-v0p2a.c/enc-tipp2a.c + v0s/{tip,v0,tipp2a,v0p2a}/{pgo.profdata,profdata.md5,enc-pgo.s,enc-nopgo.s,enc-pgo.ll,build-*.log} + r2-*.body/canon + V0SDIFF (89-line B1/P2/M3 map).
