# DROP-r23-mL9-pre1 (prescreen n=6 M23B1P2+PGO: mL9e +3.7 OV-touch std / +3.4 SEP n=4 drop-1; SHORT of +5.3; M2xPGO layout-poison suspect; hole structural -1..-2.5; pre2 no-M2 next)

lane: r23-mL9 | arm: tip-noPGO vs 408c6642+T0-PGO (Air-trained) | Air exit 0, load1 1.97 flat, WARMUP discarded, pins 3/3, builds warn0/warn0/warn2-known, NEW-IDENT 12/12, PGO-IDENT 12/12. evidence: branch port/bench/air/r23mL9/ab-pre/ (bins stripped, profdata kept).

## numbers (prescreen, n=6 std / n=4 drop-1)

- mL9e std: 112.11 (109.99-113.33) > 116.28 (113.28-116.93) +3.7% OV (touch 0.05). drop-1: 112.77 (111.95-113.45) > 116.55 (116.24-117.02) +3.4% SEP margin 2.79.
- tL9e std: +1.9 OV (opt band WIDE 84.50-92.03: opt-run2 excursion 2932/2986/2883 vs run1 2726/2722/2711; base flat both runs; all other cells run-clean => single-cell single-run excursion, mechanism OPEN).
- stack-vs-PGO-alone (R23 matrix-2 anchors): mL9e +3.7 vs +4.3 (-0.6) / tL9e +1.9 vs +4.0 (-2.1) / mL1e +3.2 vs +5.5 (-2.3) / mL5e +4.2 vs +5.8 (-1.6). code should ADD +0.5: hole ≈ -1.1..-2.8 STRUCTURAL (4/4 enc cells, both runs, clean rep-climb shapes).
- vs tL9 R22 prescreen (B1P2M3+PGO, same rig): mL9e +5.3 SEP / tL9e +4.6 SEP. deltas: -1.6 / -2.7 on opt medians, base medians same.
- L0 flag (load-bearing watch): std 4/4 OV-slower-lean (mL0e -3.8 / tL0e -1.1 / mL0d -3.3 / tL0d -0.5); drop-1 n=4: mL0e -3.3 SEP-SLOWER + mL0d -2.8 SEP-SLOWER (quantized thin bands; PGO-alone has same lean OV at n=70; gate n=35 decides; no ship with SEP-slower).
- 0 SEP-slower std (5 SEP all faster / 19 OV). L5: tL5e +5.5 SEP / mL5e +4.2 SEP (neutrality HELD this arm).

## forensics (load-proof, first-hand)

- PGO train EXONERATED: Air profdata + local profdata => use-builds 52,646 == 52,646 disasm lines (matched filenames; R22 codegen-identical precedent HOLDS). profiles equivalent; decisions same.
- filename-key footgun owned: first compare 57,549 vs 52,646 was an artifact (static-fn profile keys include source basename; enc-m23b1p2.c vs enc-new.c mismatch => statics unprofiled). redone matched => identical.
- mL9e rep shapes clean: climb rep1>rep3 both runs both arms, whole-curve -3.5% shift, no excursion. +3.7 is REAL, not noise.
- vehicle delta vs tL9 proven stack = M2 ONLY (-1 cbz -1 mov, -8B text shift in put_huff hot path): M2-x-PGO layout-poison is the lead mechanism (PGO hot layout + 8B shift = alignment lottery; tL9e excursion fits ASLR-sensitive layout damage). M2 SOUND (bytes: IDENTs + HOLD-bt + battery running); M2xB1-without-PGO unseparated (noted, academic: ship drops M2 either way).
- pp (R23 apple anchor pending matrix RANKING; R22 296.91 temp): mL9e std rel +3.7pts / gap-share ~+1.4pp; drop-1 rel +3.4pts / gap-share ~+1.3pp. RECOMPUTE at land with R23 anchor.

## verdict + next

- prescreen BELOW gray (<=4.5): M23B1P2+PGO as-built does NOT gate. M2-containing PGO stack HELD (kill pending pre2 confirmation).
- pre2 next (staged): banked 07700a11 (B1P2M3, NO M2) + T0-PGO vs tip, same rig. predict mL9e ~+5 std (tL9 replication). if recovers => M2 KILLED from PGO stack (banked solo-only), ship vehicle = 07700a11+PGO (R22 bytes-gated by tL9 + my re-gates). if still short => PGO/noise/round effect (rethink).
- battery note: gates-final on 408c6642 continues (M2-soundness evidence); PGO-d77 long-pole yields to 07700a11-PGO tiers iff pre2 gates.

## consumes

- ab-pre/ TSVs + cmps (first-hand) | DROP-r23-matrix-2-pgo (PGO-alone anchors) | DROP-r22-tL9-verdict1 (+5.3/+4.6 hypothesis) | ANSWER-r23-mL9-1-ADD1 (T0-gate-first) | R22 codegen-identical precedent.
