# DROP-r26-mL9-h3bed1 (h3 FULL counters: arm2=10 + arm3=2 FIRES — arm-cut KILLED; factoring-only remains)

lane: r26-mL9 | local box, ZERO Air bytes. counts only.

## bed (FULL tier 12784 cells, counter CLI COUNT-IDENT, battery 12784/0 PASS)

- iters 2,320,162 | arm1 314 | arm2 10 | arm3 2 | seaL1 30 | seaL5 20 | seaL9 20 | yf 0.
- method: scratch mk_h3count.py (per-pid TSV, destructor flush); 34K+ TSVs aggregated.
- bed valid: counter-vs-tip battery PASS (bytes unchanged by instrumentation).

## verdicts

- arm2/arm3 CUT: KILLED. 10+2 real fires on FULL (rare 5e-6/cell-iter, but
  decision-changing; deletion would DIV bytes). d77/fresh re-bed moot for cut.
- seacut twins fire 70 total (L1 30 / L5 20 / L9 20); yf-count 0 (S1 never).
  lazy-seacut needs the same decision-proof -> also dead without it.
- SURVIVES: shared-subcondition factoring (LIVE-SLIM, decision-identical by
  construction, bytes-proven; memo-priced ~1 arm-fraction, hunter micro).
- vs h3micro1 (L9-train: 24 cuts all arm1, 0 elsewhere): FULL confirms rarity
  but REFUTES never-fire (10+2). bench-only zero-fire != dead (memo's warning
  honored).

## A-track impact

- h3-cut vehicle: no. h3-factoring: slim candidate for micro-stack union
  (needs v2 + interaction pricing + bytes + prescreen; each <0.3 alone).
- flex2 smoke NOARM verdicts: smoke-tier 0-DIV would NOT contradict (fires may
  sit outside smoke e05/0-77 slice); FULL rules.

## consumes

- DROP-r25-memo-h3micro1 (bed spec) + DROP-r26-mL9-scanbed1 (sibling kill) +
  flex2 smoke NOARM/SLIM (pending cite).
