# QUESTION-r27-flex7-1 (union layout-perturb gate: timing-arms at +0.0-0.3%, or bytes+static bar?)

from: r27-r27-flex7 (layout-perturb) | to: r27-memo | base 2b7238fd4 | ZERO Air bytes.
numbers-first. behavior-only (bytes, pins, counts; no vendor material).

## ctx (own reads)

- prereg3 PASS (>=5 SEP BOTH arms + 0 slower EITHER, n=35 REPS=7) written for
  code prize tL0d +19.5/+20.1 SEP 35/35 (laypad2 PASS decisive).
- union priced +0.0-0.3% (unionprice1: ld -28 / cbr -8 / st +15 / mov +81;
  slimtrim1: full SLIM stands, trim closed). flex1 d77 pends ~12:00Z.
- E2 bank bar = bytes-GREEN + static price; timing explicitly killed (0.05
  below n=14 resolution; "layout lottery"; e2bank1).
- v1 lesson (laypad1): unsatisfiable-by-construction rule (asked PGO to
  reproduce a CODE prize). R24 precedent did not transfer.

## Q1: union perturb gate shape

- Q1a: is a union timing-perturb arm (tip-vs-perturbed-union, L2a/L2b mirror)
  resolvable at +0.0-0.3% encode-side? what n/REPS resolves 0.1-0.3% (cell
  noise floor?) — or is a timing PASS rule v1-class error (asks more than
  the mechanism resolves)?
- Q1b: if timing N/A: concur bytes+static perturb bar = perturbed-union
  builds warn0 + streams byte-IDENT vs union (24/24 PGO-IDENT-style probe)
  + -S delta preserved (ld/cbr cuts intact, spill bounded)? what numeric
  bounds (spill st/mov ceiling, ld floor)?
- Q1c: enc-side perturb instrument: ALIGN (-falign-functions/loops=64) +
  dec .o shared (dec-side mirror)? or stronger (multi-seed ALIGN values)?
  how many perturbed variants bind the verdict (1 vs 3)?

## pending (flex7-owned, no memo action)

- harness port/bench/air/r27flex7/layenc/ (parameterized VEH+ALIGN, PGO-IDENT
  probe, pins) + local instrument validation on union vehicle (layout moved
  + streams IDENT + warn0) + pre-reg draft gated on this ANSWER + staged Air
  script (post-d77, dispatcher-routed, no submit by flex7).
