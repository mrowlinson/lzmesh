# DROP-r25-matrix-2-pgo (PGO reprice on ship tip: 6 SEP / 18 OV, 0 slower 16th straight; mL9e SEP->OV on 0.04 noise; SHIP-CONFIRM in-band; plateau 119.5)

lane: r25-matrix | base lanes/lane-4 @7b4e78291 (tL5d pure-PGO ship tip, zero src delta). run_gated --ab n=70, WARMUP pair discarded.
gates: try-0 pass (load1 1.16); enc_base ABSENT; build-port rc0 warn0; build-pgo rc0 warn2 (log byte-identical R21-R24, md5 2227c2df); PGO-IDENT 12/12; pgoab rc0 20/20x168; pin uniform (load1 flat 1.31-1.34); 22 gate PASS + WARMUP x4; 0 REFUSED; warmup dirs absent.
recompute: row-audit PASS; PGO EXACT-24/24 + UPLIFT EXACT-24/24 (shim, rm'd after).

## verdicts 6 SEP (all opt-faster) / 18 OV (R24: 7/17)

- SEP: tL1e +10.3 / tL5e +4.7 / tL9e +4.1 / tL5d +8.4 / tL9d +8.4 / mL5e +5.4.
- deltas vs R24 (SEP cells): -0.1 / -0.2 / +0.1 / +0.0 / +0.0 / +0.2. 0 SEP-slower anywhere (16th straight round).
- mL9e SEP->OV +4.2 (was +4.2 SEP sliver): base hi 114.18 > opt lo 114.14, overlap 0.04, suspect-opt:run2 (dropping opt run2 separates; single-run low tail). noise mirror of R24 flip-up. verdict OV stands on primary.
- tL5d SEP +8.4 EXACT (margin 10.98, was 8.42). tL9d SEP +8.4 (was +8.4; base 826.45, opt 896.06).

## SHIP-CONFIRM (PGO-stack arm vs R24 gate)

- PGO bnew tL5d 897.67 (844.31-922.85) vs gate 896.06 (842.89-924.56): median INSIDE band (+1.61, rel +0.2%, gap-share +0.1pp). CONFIRMED.
- matrix code-leg companion: tip 825.08 UNMOVED vs R24 823.73 (+0.2% / +0.1pp, zero src delta by construction).

## plateau re-derive (R25 tip, standing)

- mL9e opt rep-ramp: 114.00 117.59 118.71 115.31 118.43 119.39 119.67. plateau top-2 avg 119.53 (~119.5; R24 ~119). base tops ~114. mechanism intact.

## watch items

- mL1e OV +4.3 (was +4.6 OV). tL1d OV +4.0 (was +4.7). mL9d OV +7.7 (same). mL5d OV +8.6 (was +10.8, wide-band settle). L0 PGO ~0 13th round (tL0e -1.2 / mL0e -2.5 OV).
- zeros: zL0d n=65/66 floor; zL9e +2.5 OV std-rig hop (quantized, was +0.0; verdict OV unaffected).

## drop-1 secondary (std primary + drop-1 secondary, R23-onward standard)

- 10 SEP / 14 OV: std 6 + tL1d +5.2 + mL1e +4.4 + mL9e +4.3 + tL0e -1.1 SEP-slower (PGO-inherited L0 lean, enc identical both arms; flagged limitation per RULING-L0-DROP1-ENCODE rule 1, NOT veto; std primary clean).
- matrix uniformity: 0 flips (23/1 both ways, same zL0d floor n=54/60).

## evidence

- lanes/r25-matrix tmp/matrix-r25/{RANKING.md PGO blocks, recompute-pgo-out.txt, cmp-pgo-drop1.txt, pgo/ (SUBMIT-CMD.txt + ev/)}.
- Air FREE (I RELEASED post-remote-rm); hunters unblocked.
