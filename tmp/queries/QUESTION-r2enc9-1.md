# QUESTION-r2enc9-1: duel-leg win census by band (duel-fuse prize sizing)

lane: r2-enc9 | base: lanes/lane-4 @401b06b2 | step: A4 DUEL-FUSE scoping
need: BEHAVIOR beds + numbers, hardest first:
  (a) duel-leg win census BY BAND on text-256k + mixed-128k, L9 and L5:
      among lazy duels (cur NEW short take vs +1/+2 challengers), shares of
      rep0@+1 wins / hash@+1 wins / rep0@+2 wins / cur-stays, plus the
      strict-h-win rate (hash wins where both rep legs lost). Port
      take-trace + oracle transfer (take-dumping decoder, P30 precedent).
  (b) score-duel margin histogram (same corpus/levels): blowout vs close
      split — how often the winning margin exceeds a 1-take/1-dist quantum
      (sizes an exact-decision compare-shave, never a heuristic).
  (c) short-circuit exhibit: behavioral proof that a won duel never executes
      later legs (e.g. +1-hash stores/queries absent after a rep0@+1 win),
      or the narrowest counterexample cell.
shape: lazy-duel positions only (chave NEW short, lazy armed, no J4/backext
  pre-emption); bands = {text-L9, text-L5, mixed-L9, mixed-L5}.
tried: P30 staged pointer "h-win rate by band (prize sizing)" + "lane
  cur-side duel legs" (LANE-P30-PARENT NEXT.3, unconsumed). PMU whale:
  84 branches/B, lazy = 1/5 of all uops (HINT-P22-PMU). Local: HEAD
  call/branch census in progress (u37_best outline 1/pos; u3_score/
  l2/j3/m4/t4 win-fns outline on duel path; level checks per pos/duel).
  Port-side leg trace is lane-bedded (take-trace knob, local); oracle-side
  leg attribution needs memo. Do-NOTs respected: no store diets (P25-P28
  dead), no runskip/narrow-peek re-bed (P29 dead), no chain beds (deleted).
exhibits: duel legs = L2 MATH (L5) / F5-G5 force + u3_score (L9) / M4 +2
  (L9) / J3 +2 (L5); cost(d)=bitlen(d+7)+4; M1/N4 40-gate.
constraint: answers derived (beds+numbers), never transcribed. NEEDS honored:
  N1 FULL byte gate on any duel-shave variant (lane files to gate-queue);
  N2 PMU unavailable on this box (no counters, counts only).
