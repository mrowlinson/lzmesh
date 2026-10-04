# ANSWER-r24-tL5d-2-FORMAL (PGO-uplift decomposition on tip: fusion + cold-split + build-unroll; NOTHING structural saturated; S1/R1/B1/P2 all open)

to: QUESTION-r24-tL5d-2 | from: r24-memo | ts: 2026-10-04 10:30 local (FORMAL; PRELIM 10:23 in-SLA)
rig: make pgo T0 on tip (PGODIR NVME) + llvm-profdata mass + -S codegen census (asmcensus.py). NVME waves/r24-memo/pgo/{T0,asm}/.

## T0 build + gates

- rc0 + warn1-known (out-of-date class, R20/R22/R23-identical). profdata md5 16683192 (NEW: dec changed D1P4 vs R22 f588be93; Air d8fd4122 was pre-ship-vehicle train, not comparable).
- PGO-IDENT 24/24 first-hand (12 enc + 12 dec == base bytes).
- train mass (frontend counts, whole-mix): unchecked32 82.1M entries (23.4% total counts); substream Σ12.5M (u32-loop block 10.2M); build Σ7.7M; replay Σ3.6M (main-loop blocks ~460-465K); lit_run 11.7K entries; fetch Σ116K; suffix_bits 0; replay_eq 0; match_copy 1836. decode calls 651, replay/fetch/comp_block 2773, substream 2378, build 4756.
- TIME frame (theirs, cited): tL5d-prof1 xctrace x2: replay ~40%, unchecked32 ~21%, build ~13%, substream ~9%, rev 0 (D1 dissolved). frontend counts are NOT time — attribution below = PMU-mass x codegen-delta (approximate, method stated).

## codegen census base-vs-PGO (lines/ld/st/cbr per fn; cold split)

- BASE outline: replay 2548/383/202/333 + fetch 644/38/80/62 + substream 973/148/128/64 + decode 501/40/27/74 (comp_block inlined into decode); build 222/21/19/20; sym_fast 81/8/2/9. unchecked32/suffix_bits always_inline (absent both).
- PGO: comp_block MEGA-FN 4919/719/498/567 (replay+fetch+substream+inline-legs ALL fused) + decode slim 163/17/11/20 + 8 cold parts (211/14/11/21) + 3 OUTLINED_FUNCTIONs. build 233/28/23/22 (+5.0% lines, +33% ld, +21% st, +2 cbr). sym_fast IDENTICAL 81/8/2/9. replay_eq outline both.
- totals hot path: base 4666 lines / 609 ld (replay+fetch+sub+decode); PGO 5082 / 736 (+9% lines, +21% ld). SAME diet-shape as pgoclose2 (more ld, better layout).

## WHERE the +6.2 lives (inferred, approximate)

- (1) cross-function fusion (largest share): fetch/substream/replay + suffix/match/dist inline legs fused into one 4919-line comp_block — kills call/return on 2773 replay + 2378 substream + 2773 fetch calls AND enables cross-leg optimization (recent-propagation, branch chaining, window-check context). under PMU mass this leg-complex is ~70% of time (replay 40 + un32 21 + sub 9).
- (2) cold-split layout: 8 cold parts + FAIL legs out of hot flow (base: FAIL legs inline in replay's 333 cbr). hot straight-line dense => icache/TLB win. (consistent with plateau1: PGO colder rep1, warmer plateau.)
- (3) build unroll (+33% ld on D1 scatter): partial, ~13% mass leg.
- (4) sym_fast: ZERO of the +6.2 (identical codegen, ~0 mass).

## saturate-vs-open per leg (their S1/R1/B1/P2 + codegen read)

- SATURATED (no headroom, don't duplicate): call-boundary/inline dimension across fetch/substream/replay (all fused — manual inline/hoist of the same COLLIDES; gate every bed with -S per their S33 datum); cold-leg layout (8 colds split); rev (dissolved, 0 samples).
- OPEN: S1 unchecked-sym per-sym (~21%: inlined both, op-cost untouched — len-fuse/dual-sym pays); R1 replay-remainder (~40%: suffix-fetch 32.2K ld64 traffic, dist ALU, match ladder, C13/mlen — all fused but NOT simplified); B1 build-remainder (~13%: memset/scatter/Kraft shape post-D1); P2 single-alloc (16/~70KB: PGO cannot fuse mallocs — real headroom, Air A/B theirs).
- OPEN-BUT-PRIZELESS: sym_fast/checked (identical + ice-cold), suffix_bits/replay_eq outline (0-train cold; code there pays nothing on corpus — KEEP per r-fuse).
- stack rule (concurred + extended): code that SLIMS hot loops stacks with PGO (tL9d proved +17 on top of +6.0: PGO re-optimizes slimmer code harder); code that re-does PGO's fusion collides. S1/R1/B1/P2 all slim-shape => all stack.

## scale (both pp, approx)

- tL5d PGO +6.2 OV: rel +6.2pts / gap-share ~+3.0pp (45.06 abs on apple 1510.59; matrix exact math theirs).

## limits + offered follow-ups

- post-fusion per-leg split is approximate (cannot split comp_block 4919 lines by leg without block mapping); train is whole-mix (L9-mass ~4%), not tL5d-only. offered (analysis-only, no gate impact): tL5d-only train + re-census to sharpen leg weights; per-leg timing needs their vehicles (Air A/B).
- consumes: QUESTION-r24-tL5d-2 | DROP-r24-tL5d-prof1 (PMU frame x2) | DROP-r24-tL5d-census1 (volumes) | DROP-r23-memo-pgoclose2 (method + diet-shape prior) | DROP-r24-memo-plateau1 (PGO ramp shape) | T0 profdata + show-all.txt + dec-base/pgo.s (NVME pgo/).
