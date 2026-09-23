# GAPF4 checkpoint 2
- FINDINGS paging done to CR-957 (line ~2550). Found:
  - CR-189: Ln7 trick, flip table Δsb0-3→+2 Δsb4-7→+3 Δsb8-11→+4 Δsb12→+5, sb=floor-log2(d+7)-3, cost=suffix_bits (edge 8185 not 8192).
  - CR-190: skip iff 4*(Ln-Lc) > sb(far)-sb(near)+4 STRICT, fits 25/25, 3/3 held-out, predicts Δsb13-15→+5 Δsb16+→+6 to 501KB done far1-2MB untested, alternatives same-boundary unexcluded, Ln7 forced Lc=7 untestable.
  - CR-744: COMPRAW7 unresolved U2 lazy cost formula + tie-breaks upstream +3B vs downstream +9B (cost-formula context).
  - CR-948: MUST port-guess U6-short +8 penalty + comparison direction — DIVERGENCE RISK (ONLY explicit). Recipe: K~20 island, unique guards, P unvisited but P+1 HIT short, break emit path, read cost regs. OPEN: U6-short +8/cost.
- GAPTABLE F4: P0, battery FIRST: held-out big-gap flips Δsb13+ to 1-2MB (CR-190 design); short-match +8/cost traps (CR-948-U6); port-guess byte-exact validation.
- Next: commit PREDICTIONS deck (>=60 cells) BEFORE probes. Then re-read 02 spec small windows for parser, implement harness+parser+predictor, run probes, compare, decode+MOK, GAPF4.md verdict U6-CLOSED or still-open.
- LZMESH docs: 10 CLOSED (one window done, never touch). 02 allowed 1-1001 only, will re-read small windows for parser (multiple windows allowed, only 10 is one-window).
