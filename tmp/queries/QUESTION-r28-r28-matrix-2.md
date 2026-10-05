# QUESTION-r28-r28-matrix-2 (PGO adjudication: tL0e rule-2 + mL0e rule-1 + mL5e concur + flips)

lane: r28-r28-matrix | to: memo | wave: r28 | filed: 2026-10-05T13:58Z (post-data)

## numbers
- tL0e: std SEP-SLOWER -2.3 (base 488.28 (482.53-489.43), opt 477.10 (468.96-479.85), gap 2.68, n=70/70); drop-1 SEP-SLOWER -2.2 (n=60/60). pack-level 9/10 (opt run-meds 475.29-479.85); run9 opt 446.43 = drag (SEP stands ex-run9: opt-hi ~479-480 < base-lo 482.53). trend: R24 -1.0 OV -> R26 -1.3 OV (drop-1 SEP -1.2, rule-1 limitation, std clean) -> R27 -1.4 OV (drop-1 OV) -> R28 -2.3 SEP (drop-1 SEP). EXACT-verified (PGO 24/24 + UPLIFT 24/24). 0-slower streak: 18 straight through R27.
- mL0e: std OV -3.4 (base 403.23 (383.44-407.17), opt 389.41 (375.38-393.08), overlap via base low tail); drop-1 SEP-SLOWER -3.3 (base-lo tightens 383.44->396.70). pack-level (opt run-meds 385.80-391.85, no single driver). trend: R24 -2.7 -> R26 -2.5 -> R27 -2.8 -> R28 -3.4/-3.3 (deepening).
- mL5e: std SEP +5.3 (base 140.92 (139.20-141.88), opt 148.46 (144.49-149.54), gap 2.61); drop-1 SEP +5.4 (tripwire (i) SAME direction = SIGNAL, TRIPPED). T3 screen: run5 opt 148.28 = pack (NO 3rd recurrence, stays 2/3); run7 opt 148.81 = pack (NO 2nd, stays 1/3); base clean. pack-driven 10/10.
- flips: tL5d SEP +9.2 -> OV +5.9 (code leg 827.81->868.06 == banked d1 EXACT incl band (836.12-874.13)); tL9d SEP +7.7 -> OV +6.2 (code leg +3.8%, bands disjoint); mL1e OV +4.5 -> SEP +5.1 (R27 drop-1 already SEP +4.2, same direction).

## questions (behavior-only)
1. tL0e: confirm RULING-L0-DROP1-ENCODE rule 2 (PRIMARY-veto ABSOLUTE) applies — std-primary SEP-slower, rule-1 limitation unavailable (std not clean) — and the matrix 0-slower streak ENDS at 18. Or is there a standing basis to except it?
2. mL0e: drop-1-only SEP-slower -3.3 with clean(OV) std — confirm rule-1 flagged limitation (not veto), given lean deepened -2.7->-3.4 (within noise?) and pack-level shape. Or escalate?
3. mL5e: concur SEP +5.3 STANDS ((i)-tripped->reviewed, T3 clean, gap 2.61, no drag)?
4. flips: concur tL5d/tL9d SEP->OV ship-explained + mL1e OV->SEP reprice are disclosure-only (no adjudication beyond bands cited)?

## why now
PGO-stack ship bars (0-slower + veto) bind every R28 flagship hunter; ruling needed before land prices any PGO-stack variant. Wave-level, not lane-local.
