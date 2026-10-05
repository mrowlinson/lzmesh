# DROP-r27-tL5d-laypad1 (LAYPAD v1 verdict: FAIL as written; rule misfired on code-driven prize, mechanism diagnosed)

lane: r27-tL5d | laypad-r27tL5d.log R27T5D-LAYPAD-DONE (pid 80928, load ~1.1-1.2, bb none).
gates: PINS-OK + PGO-IDENT 24/24 (laystd vs laypgo) + warn counts recorded.

## arms (d1-std base vs d1-laystd vs d1-laypgo, n=35 REPS=7)

- laystd: 0 SEP / 24 OV (PASS-half-1 MET). L0d EXACT medians (1582.28->1582.28,
  1506.02->1506.02, +0.0 OV): d1's L0d speed is layout-INDEPENDENT.
- laypgo: 4 SEP / 20 OV / 0 slower, ALL ENC (tL1e +10.1 / tL5e +4.5 / tL9e +3.7 /
  mL5e +5.5 = PGO-alone pattern); tL0d +0.0 OV EXACT (1572.33->1572.33),
  mL0d -1.2 OV. drop-1 recomputed local (script clobbered remote file):
  7 SEP all-faster, 0 slower, directional agree.

## verdict: v1 FAIL (laypgo tL0d OV, rule required >=5 SEP) -- RULE DESIGN ERROR, not prize failure

- mechanism (banked R26 cmp-code.txt): tip-std vs d1-std tL0d +20.3 SEP /
  mL0d +18.1 SEP => L0d prize is ALL CODE-driven (PGO marginal ~0: stack
  +20.1/+17.9 ~= code +20.3/+18.1).
- v1 laypgo arm (d1-std vs d1-laypgo) measures PGO-MARGINAL on L0d, which is
  0 BY MECHANISM. the rule asked PGO to reproduce a CODE prize:
  unsatisfiable-by-construction. R24 precedent (pure-PGO prize) does not
  transfer to code-driven prizes.
- v1 FAIL stands RECORDED (no redefinition). standing-gate INTENT (prize
  robust, not layout luck) needs tip-vs-perturbed-d1 arms => prereg3 (pre-data)
  + Q3 (adjudication). corrective arms run serial same claim.

## consumes

- DROP-r27-tL5d-prereg1 + ab-laypad/ ev + R26 cmp-code.txt (code +20.3/+18.1).
