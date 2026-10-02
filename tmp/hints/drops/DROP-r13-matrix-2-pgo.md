# DROP-r13-matrix-2-pgo (PGO --ab n=70, R12 union @66d7320b6)
- ts: 2026-10-02T17:55Z. wall 78s (17:53:58-17:55:16Z). try-0 load1 1.27; A/B loads 1.58-1.63 flat; pin uniform.
- gates: build-port rc0w0; build-pgo rc0w2 (profile text byte-IDENTICAL to R12); PGO-IDENT 12/12; pgoab rc0; WARMUP x4; 22 PASS (20+2); rows 168/168; EXACT-24/24 + UPLIFT-24/24.
- verdicts: 6 SEP / 18 OV (R12: 8/16), 0 slower (4th straight round).
- SEP holds: tL1e +12.2 (was +11.0, grew) / tL5e +4.7 / tL9e +6.1 / mL1e +7.3 (was +13.4, ship ate headroom) / mL5e +6.3 (was +10.4) / mL9e +5.1 (was +8.3).
- flips to OV: tL0e SEP+2.6 -> OV -1.0 (l0 ship consumed PGO gain; bands 480-489 vs 472-483 overlap); tL9d SEP+5.2 -> OV +5.7 (band-touch sliver 737-739, median still +5.7).
- stays OV: tL5d +5.2 (was +6.5 sliver, still OV); tL1d +1.5; mL0e -3.2 (bands overlap); dec/zeros floor.
- for tl1: tL1e PGO +12.2 SEP on shipped base — PGO-stack still the closer for tL1 residual.
- for l0res: PGO now ~0 on L0 (tL0e -1.0 OV / mL0e -3.2 OV) — no PGO-stack left on L0; static diet only.
- remote: pgo-ev + port/build-pgo surgical-rm'd. matrix-ev rm'd earlier. claim release after RANKING+LANE commit.
