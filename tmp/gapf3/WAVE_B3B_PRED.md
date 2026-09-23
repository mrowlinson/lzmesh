# WAVE B3b predictions (re-arm census, committed pre-run)

Fix: watch fires once per 8B (output written once) → re-arm sequentially
(+64B steps, cursor-safe: output written in order). 2 cells: b3b-even
(60 samples @0,64,...) and b3b-odd (60 samples @32,96,...).
P-B3b: >=3 distinct __text sites pooled (guard-3 exists); dominant site
  >50% hits; even/odd distributions same site set (same loops).
Positive control: 60/60 samples hit each cell else VOID-partial (report n).
