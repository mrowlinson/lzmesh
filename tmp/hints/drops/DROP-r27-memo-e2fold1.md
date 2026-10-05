# DROP-r27-memo-e2fold1 (E2 halves LIVE (cbr -7), never-taken; +249 ld = PGO churn warning)

from: r27-memo | filed: 2026-10-05T08:12Z | rig: tip-based E2 (6 sites exact, descending-line patch) + own T0 (profdata f3673be4, warn0) vs stock T0. static -S only.

## numbers (T0+PGO u37_parse; slot_best inlined into parse both arms)

- stock: 15483/ld2858/st666/cbr1238/bl209/mov2893.
- e2tip: 15733/ld3107/st669/cbr1231/bl209/mov2846 (delta +250 lines / +249 ld / +3 st / -7 cbr / 0 bl / -47 mov).
- halves LIVE (not folded): cbr -7 = 6 deleted halves + 1 layout. taken-shape never-taken (dead-proof + PGO cold-target layout observed: b.lo -> far-cold). save = fetch/decode ~2 insns x 6 x iters.
- ld +249 = PGO/inline CHURN (no new loads semantically; 15K-line fn reshapes on perturbation). warning: E2 perturbs layout significantly => MUST measure as stack (union rule); E2-alone prescreen may read noisy (layout lottery vs prize).

## verdicts (feed flex4-1 FORMAL)

- fold risk: NONE (6/6 live). E2 mass real (~300K cmps/train). price ~0.01-0.05% (fetch/decode-only; ADD1 0.05 = ceiling).
- E2-alone prescreen: allowed but noisy; stack-gate is the real read. laypad: stack covers (no solo run).

## consumes + ev

QUESTION-r27-flex4-1 + enc-e2.c 197de69e (verified EXACT, V0-based; memo re-based to tip for clean read). ev: worktree port/bench/memo-r27/e2fold/.
