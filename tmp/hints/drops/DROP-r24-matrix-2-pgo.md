# DROP-r24-matrix-2-pgo (PGO reprice on ship tip: 7 SEP / 17 OV, 0 slower 15th straight; mL9e OV->SEP sliver; tL5d NEW SEP; SHIP-CONFIRM in-band)

lane: r24-matrix | base lanes/lane-4 @add6cd20d (dec 0dae2df4 ship tip). run_gated --ab n=70, WARMUP pair discarded.
gates: try-0 pass (load1 1.18); enc_base ABSENT; build-port rc0 warn0; build-pgo rc0 warn2 (log byte-identical R21/R22/R23, md5 2227c2df); PGO-IDENT 12/12; pgoab rc0 20/20x168; pin uniform (load1 flat 1.30); 22 gate PASS + WARMUP x4; 0 REFUSED; warmup dirs absent.
recompute: row-audit PASS; PGO EXACT-24/24 + UPLIFT EXACT-24/24 (shim, rm'd after).

## verdicts 7 SEP (all opt-faster) / 17 OV (R23: 6/18)
- SEP: tL1e +10.4 / tL5e +4.9 / tL9e +4.0 / tL5d +8.4 (NEW) / tL9d +8.4 / mL5e +5.2 / mL9e +4.2 (NEW).
- deltas vs R23 (SEP cells): -0.2 / +0.6 / +0.0 / NEW / +2.4 / -0.6 / NEW. 0 SEP-slower anywhere (15th straight round).
- mL9e OV->SEP +4.2 after 5 OV rounds (112.92 (110.39-114.16) vs 117.70 (114.35-119.39)): sliver margin 0.19 (was exact-touch 114.47==114.47).
- tL5d OV->SEP +8.4 (was +6.2 near-miss; base hi 833.33 < opt lo 841.75, margin 8.42). ship-tip base lifts PGO leg.
- mL1e SEP->OV +4.6 (was +5.5 SEP; overlap 189.71>189.11 by 0.60, flip down on noise).
- tL9d SEP +8.4 (was +6.0; ship-tip base 825.08, PGO leg +2.4pts bigger).

## SHIP-CONFIRM (PGO-stack arm vs R23 gate)
- PGO bnew tL9d 894.46 (850.34-929.37) vs gate 902.53 (850.34-924.56): median INSIDE band (-8.07, rel -0.9%, gap-share -0.5pp). opt lo 850.34 == gate opt lo EXACTLY. CONFIRMED.
- matrix code-leg companion: tip 818.33 SEP-faster vs R23 728.86 (+12.3% / +5.8pp). code + PGO legs sum to ship.

## watch items
- mL9d OV +7.7 (was +6.5, wide bands overlap). mL5d OV +10.8 (was +3.6, wide-band bounce, overlap). tL1d OV +4.7 (was +2.6, overlap). L0 PGO ~0 12th round (tL0e -1.0 / mL0e -2.7 OV).
- zeros all +0.0 OV (L0d n=64/66 floor). no quantized hops std-rig (drop-1 zL1e/zL5e +2.5/+2.4 OV hops).

## drop-1 secondary (std primary + drop-1 secondary, R23-onward standard)
- 10 SEP / 14 OV: std 7 + tL1d +4.7 + mL1e +4.6 + tL0e -1.2 SEP-slower (PGO-inherited L0 lean, enc identical both arms; flagged limitation per R23 land rule, NOT veto; std primary clean).
- tL9d drop-1 opt 902.53 == gate median EXACTLY. matrix uniformity: 0 flips (23/1 both ways).

## evidence
- lanes/r24-matrix tmp/matrix-r24/{RANKING.md PGO blocks, recompute-pgo-out.txt, cmp-pgo-drop1.txt, pgo/ (SUBMIT-CMD.txt + ev/)}.
- Air FREE (I RELEASED post-remote-rm); hunters unblocked.
