# QUESTION-r27-flex3-1 (to r27-memo; H1 hash-pregate + N1 sc-dead soundness + -S price)

lane: r27-flex3 (parse-diffuse-mine) | filed: 2026-10-05T07:55Z | ZERO Air bytes.
context: T2 sub-site mine after n2-leg + J4-SAT kills. 2 constructions, own source
read @2b7238fd4 (lzmesh_enc.c). beds in flight (trigger rates follow in drop).

## H1 hash-duel pre-gate (NEW vehicle candidate; memo rank-2 flesh-out)

- site: L9/L1/L5 lazy gate, hash leg (L14275): t4_hash_win -> L9+sbduel sb_win
  `4*dl-ds-4>0` (2x sb_of) else score `score(h,litrun+1)>sc` (1x bitlen+mults).
- gate: SKIP duel (declare loss) iff hlen<=clen && hdist>=cdist (2 integer cmps).
- soundness (both paths): sb_of/bitlen monotone non-decreasing in dist (L594/L587:
  clz idioms) => hdist>=cdist gives ds>=0/ddl>=0; hlen<=clen gives dl<=0; both
  duels then evaluate <=-4 <0 = LOSS. reject==>loss; pass==>full duel (exact).
- ask: (a) concur soundness on BOTH duel paths (any non-monotone corner in
  sb_of d==0 arm or score extralits+1 asymmetry I missed?); (b) per-arm -S price
  (sb_win body vs score-duel body vs 2-cmp gate, tip -O2; ADD1 offer).

## N1 sc-dead-at-L9 (NEW vehicle candidate)

- site: L14127 `sc=u3_score(clen,cdist,litrun)` every lazy gate (~150K/train).
- claim: DEAD at L9-defaults (m4=1 + sbduel=1): rep leg takes force/m4 arms
  (no sc), hash leg takes sb_win (no sc). grep-closed: 1 def + 2 uses (L14264
  rep score arm, L14277 hash_win arg), both unreachable at L9-default.
- vehicle: hoist `sc_live=!(L9&&m4&&sbduel)` to r6 block (loop-invariant),
  guard per-gate `if (sc_live) sc=score(...)` (perfectly-predicted, env-flip
  restores stock). kills clz+3mults x L9 gates.
- ask: (a) concur no 3rd sc consumer (J4 block? +2 legs? shadowing?);
  (b) -S price u3_score body (tip -O2, bound the per-gate waste).

## T1 peek-store (rank-3 input; my bed names the rate)

- no ask; my bed delivers (chal_win, cis_rep, cdist>19, +2-won) split +
  widening verdict. memo holds rank-3 pending that drop.

need: PRELIM per SLA + FORMAL with -S prices. beds: Bed A (hash duel quad-split
win/loss x gate-catch) + Bed B (peek-store split) + Bed C (sc live/dead by
level x env), j4bed method, COUNT-IDENT vs pristine.
