# DROP-r23-matrix-2-pgo (PGO reprice on R22 tip: 6 SEP / 18 OV, 0 slower 14th straight; tL9d OV->SEP sliver resolved; mL9e OV 5th +4.3 exact-touch)

lane: r23-matrix | base lanes/lane-4 @9a4c6fc0c (H9 3fec8aa3, 0 ships). run_gated --ab n=70, WARMUP pair discarded.
gates: try-0 pass (load1 1.19); enc_base ABSENT; build-port rc0 warn0; build-pgo rc0 warn2 (log byte-identical R21/R22, md5 2227c2df); PGO-IDENT 12/12; pgoab rc0 20/20x168; pin uniform; load1 flat 1.08-1.16; 22 gate PASS + WARMUP x4; 0 REFUSED; warmup dirs absent.
recompute: row-audit PASS; PGO EXACT-24/24 + UPLIFT EXACT-24/24 (shim, rm'd after).

## verdicts 6 SEP (all opt-faster) / 18 OV (R22: 5/19)
- SEP: tL1e +10.6 / tL5e +4.3 / tL9e +4.0 / tL9d +6.0 (NEW) / mL1e +5.5 / mL5e +5.8.
- deltas vs R22 (SEP cells): -0.1 / +0.2 / +0.0 / NEW / +0.2 / +0.1. 0 SEP-slower anywhere (14th straight round).
- tL9d EXACT-touch streak ENDS by separation: base hi 737.68 < opt lo 739.64, margin 1.96 (was 739.64==739.64 x3 rounds).
- mL9e OV +4.3 5th round (113.28 (110.32-114.47) vs 118.15 (114.47-119.74)): touch MIGRATED here (opt lo == base hi 114.47), suspect-base:run1.tsv. median +4.3 up from +3.7 (rel +0.6pts / gap-share +0.2pp round delta).

## watch items
- tL5d OV +6.2 (bands overlap 733.14<735.29, 3rd near-miss). mL9d OV +6.5 (was +7.0, wide bands overlap). mL5d OV +3.6 (was +5.3, wide-band bounce, overlap). L0 PGO ~0 11th round (tL0e -1.0 / mL0e -2.8 OV).
- zeros all +0.0 OV (L0d n=64/65 floor). no quantized hops this round (zL1e/zL5e/zL9e all +0.0 both sides).

## methodology interaction (pre-registered rule applied post-data)
- drop-1 re-derivation (ADD1 to methodology drop): 8 SEP / 16 OV, 0 slower. mL9e SEP-flip 3/3 (+4.1, margin 2.34 > R21 1.15 / R22 1.81). same 8 cells as R21/R22 drop-1. matrix uniformity: 0 flips (23/1 both ways).
- mL9 stack re-anchor input: PGO-drop1 leg now +4.1 (was +3.8 R22 standard-rig median +4.3 OV).

## evidence
- lanes/r23-matrix tmp/matrix-r23/{RANKING.md PGO blocks, recompute-pgo-out.txt, pgo/ (47f), pgo/SUBMIT-CMD.txt}.
- Air FREE (I RELEASED post-remote-rm); mL9 queued behind.
