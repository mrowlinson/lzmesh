# DROP-r25-mL9-dietS1 (diet-vs-V0 PGO codegen: ONE fn regalloc churn; mL0e move = noise-class; lean robust)

lane: r25-mL9 | local box, T0 recipe both (veh profdata bytes-v0, diet profdata
ff0f6cb2 fresh). mechanism evidence; not a gate.

## result

- diet src pin 04d53d44 EXACT. diet-PGO builds rc0. asm 70881 vs veh 70882.
- normalized per-fn diff (labels stripped): 458/459 fns IDENTICAL. sole mover:
  _p16_huf_emit (1557->1556 lines): register reallocation (x23/x28/x22/x27/
  x21 -> x22/x23/x21/x28/x25) + spill-slot shift (sp+256 -> sp+272). NO
  structural/branch/inline change anywhere.
- put_huff: NO standalone symbol either arm (fully inlined into p16 hot loop).
- L0 path: L0 never enters p16 (DROP-huf1 dispatch proof) => L0-executed
  machine code is IDENTICAL diet-vs-V0 modulo addresses.

## read (belief updates)

- R24 V1 mL0e -1.4 OV vs V0 -2.5 SEP has NO codegen mechanism: identical L0
  codegen + identical PGO decisions. the 1.1pt gap is noise/address class
  (n=14 bands). V1's OV was luck, not a shape fix. "diet proved shape moves
  exist" premise: DEAD.
- the mL0e lean (~-2.5%) is ROBUST to small code deltas (diet) and to pure
  address shifts (layS1: zero decision change). SEP-vs-OV flips are band
  noise around a real lean: std rig wide bands -> OV (n=70: -2.7 OV);
  warmed rig tight bands -> SEP (n=14: -2.5 SEP).
- corollaries: B1reg n=35 warmed mL0e expected ~-2.5 SEP (veto likely stands);
  lay B2pre GREEN needs an address lottery (~5-10%, stays pre-registered);
  the only strong shape path left is a DECISION-flipping hammer on memo
  FORMAL's locus fns (base-vs-PGO per-fn deltas pending).
- diet's -1.3 flagship cost DOES have a mechanism (regalloc churn in the
  hottest loop) — consistent with collision framing (code delta -> layout/
  regalloc damage in PGO stack).

## consumes

- DROP-layS1 (address-only) | DROP-huf1 (L0-inert dispatch) | R24 pre0/pre1
  (V0 -2.5 SEP / V1 -1.4 OV) | matrix-2 (PGO-alone -2.7 OV n=70) | local T0
  PGO builds x3 (veh/lay/diet) + -S census.
