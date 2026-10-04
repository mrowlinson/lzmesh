# DROP-r25-mL9-layS1 (-S veh-PGO vs lay-PGO: ZERO codegen-decision change; lay = address-shift only)

lane: r25-mL9 | local box, T0 recipe both (veh profdata banked bytes-v0 run,
lay profdata 379b055b fresh). NOT a gate (B2pre prescreen decides empirically);
mechanism evidence for the lay track.

## result

- asm: veh 70882 lines vs lay 70914 (+32). normalized diff (LBB/OUTLINED/BB
  numbers stripped): ONLY the pad fn itself (+31 lines
  lzmesh_r23_laypad) + one jump-table label renumber (same class).
- every other function incl u37_parse/u37_build/put_huff/L0-emit/shared
  dispatch: IDENTICAL modulo labels. outlined-body multiset: same modulo
  numbering. PGO made ZERO different inline/layout/block decisions.
- lay twin moves ADDRESSES only (icache-align/BP-alias class, typically
  ~0-0.5%, occasionally ~1%). needs +1.5-2.5 on mL0e for B2pre GREEN(b).

## read (my belief, prescreen still decides)

- diet moved mL0e -2.5->-1.4 via REAL codegen-decision change (put_huff size
  -> inline/layout decisions). lay cannot reproduce that class; shape fix via
  pure address shift is unlikely (~10-15% by base rate, not a number I claim).
- B2pre stays PRE-REGISTERED and ungated (cheap n=14, empirical decider; -S is
  support, not a gate). if B2pre RED -> HOLD per PRE-REG (veto/double-red).
- path kept open: PRE-REG amendment v3 (filed after B1reg if veto-only, before
  any shape burn) may ADD a memo-FORMAL-blessed codegen-perturbation variant
  (inline-attribute/size knob on locus fns, additive-only) alongside lay.
  principle: file before the burn it governs; B1reg data selects the branch
  only (v1 conditions on it already).

## memo scope extension (Q-1 Q2, no new Q file)

- Q2(b) "any OTHER variant" now explicitly includes CODEGEN-PERTURBATION
  garnish: inline attributes / cold-size knobs on the locus fns that perturb
  PGO decisions toward mL0e-OV without hot-loop deletion (diet did the shape
  half; need the same shape move with flagship-neutral-or-better).
- need FORMAL: locus fn list + per-fn base/PGO asm deltas + perturbation
  candidates ranked (additive-only rule stands).

## consumes

- PRE-REG AMENDMENT v2 (lay track) | ANSWER-PRELIM Q2 (shared-layout locus,
  no train predictable-positive) | local T0 PGO builds x2 + -S census.
