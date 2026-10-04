# DROP-r23-mL9-pre2 (no-M2 prescreen n=6: mL9e +6.3 SEP std / +6.0 SEP drop-1; M2-KILL CONFIRMED +3.7>+6.3; tL9 replicated; ship vehicle = 07700a11+PGO; gate next)

lane: r23-mL9 | arm: tip-noPGO vs 07700a11+T0-PGO (Air-trained, banked B1P2M3, NO M2) | Air exit 0, load1 1.52 flat, WARMUP discarded, pins 3/3, warn0/0/2-known, NEW-IDENT 12/12, PGO-IDENT 12/12. evidence: branch port/bench/air/r23mL9/ab-pre2/ (bins stripped, profdata 73c1da66 kept).

## numbers (n=6 std / n=4 drop-1)

- mL9e std: 111.21 (110.23-112.87) > 118.26 (114.94-119.33) +6.3% SEP margin 2.07. drop-1: 112.01 (110.82-113.01) > 118.77 (118.17-119.45) +6.0% SEP margin 5.16.
- M2 effect isolated (same rig, same day, M2-only delta): +3.7 OV > +6.3 SEP = M2xPGO layout damage ≈ -2.6 on mL9e. M2 KILLED from PGO stack (banked solo-only; SOUND bytes stand).
- tL9e std: +4.7 SEP tight (91.83-92.40; pre1 excursion GONE without M2) = replicates tL9 R22 +4.6. mL1e +5.6 SEP / mL5e +6.2 SEP / tL1e +12.6 SEP / tL5e +5.8 SEP (all >= PGO-alone: hole CLOSED).
- std: 0 SEP-slower (L0 4/4 OV: mL0e -2.2 / tL0e -1.0 / mL0d -1.0 / tL0d +0.5). drop-1 n=4: 3 SEP-SLOWER thin-band (mL0e -2.5 / mL0d -1.0 / zL9e -4.8 quantized-degenerate) — gate n=35 decides; no ship with SEP-slower anywhere.
- pp (R23 apple mL9e 296.91, matrix msg): std rel +6.3pts / gap-share +2.4pp (gap -62.6%>-60.2%: (118.26-111.21)/296.91); drop-1 rel +6.0pts / gap-share +2.3pp. prescreen evidence, not a ship claim.

## footgun owned (OUT-dir sed miss)

- r23ab-pre2.sh OUT stayed $A/ab-pre (sed pattern needed trailing slash): pre2 remotely overwrote ab-pre (pre1 evidence SAFE: pulled+stripped locally first). recovered: remote ab-pre pulled as ab-pre2, local pre1 intact (verified +3.7). r23ab-gate.sh had SAME bug — FIXED before submit (OUT=ab-gate); laypad.sh handwritten-correct. future: grep OUT= after sed-derive.

## ship vehicle + gate plan

- ship vehicle = 07700a11 (B1P2M3) + T0-PGO Air-trained. R22 bytes-gated by tL9 (FULL/HOLD/FRESH/d77/smoke/units x2); my re-gates: 07700a11-nonPGO tiers (spot) + 07700a11-PGO FULL battery (running next) + laypad re-derived on 07700a11.
- gate n=35 tip-vs-07700a11+PGO (std + drop-1): prescreen +6.3/+6.0 >> gray => GATE warranted. then laypad n=35 (0-SEP-either-way) before any ship claim. L5-neutrality: tL5e +5.8 SEP / mL5e +6.2 SEP pre2 (HELD).

## consumes

- ab-pre2/ TSVs + cmps (first-hand) | DROP-r23-mL9-pre1 (+3.7 hypothesis) | DROP-r22-tL9-verdict1 (+5.3 replicated at +6.3) | R23 apple anchors (matrix msg) | DROP-r23-matrix-2-pgo (PGO-alone hole-closed check).
