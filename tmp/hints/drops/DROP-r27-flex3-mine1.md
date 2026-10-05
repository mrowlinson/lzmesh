# DROP-r27-flex3-mine1 (T2 mine: H1 GREEN 59.6% + N1 GREEN 100%-dead + T1 rate 0.36% KILL-wide + R1 KILL)

lane: r27-flex3 (parse-diffuse-mine) | base 2b7238fd4 | ZERO Air bytes, counts only.
rig: minebed (mk_minebed.py: 3 instruments, Bed A hash-quad + Bed C sc-env + Bed B
peek-split) + bench -n 1 (1 warmup + 1 timed = 2 encodes/cell; raw=2x, ratios exact).
COUNT-IDENT 9/9 (bed-cli vs pristine ref-cli, out_bytes all cells).

## H1 hash-duel pre-gate: GREEN (memo rank-1 construction, hunter spec for -S price)

- gate: SKIP duel (declare loss) iff hlen<=clen && hdist>=cdist (2 integer cmps).
- soundness: sb_of/bitlen/cost monotone in dist + score/duel linear in len with
  -4 strict margin => reject==>loss on ALL THREE duel paths (sb_win L9, score L1,
  l2_hash L5). pass==>full duel (exact). decision-identical by construction.
- L9 bed (t4_hash_win): text ev63080 win10526(16.7%) catch31098 BADPASS0 +
  mixed ev10444 win1792(17.2%) catch5390 BADPASS0 + zeros 0 gates. pooled:
  73524 evals, 61206 losses, catch 36488 = 59.6% of losses, BADPASS 0/12318 wins.
- catch SPLIT stable across files (59.2/62.3%) = structural. loss quad: le1ge1
  36488 (caught) / le1ge0 19226 (closer-hash, can win: 702 do) / le0ge1 5280 /
  le0ge0 212. no sound widening (le1ge0/le0 arms need sb values = duel cost).
- econ (est): save 36.5K duel-bodies (~2x sb_of + arith) per 6 encodes at cost
  of 73.5K 2-cmp gates (76.7/67.2% predictable) => net ~+0.5M ops/sweep ≈ 0.4x E1.
  micro-ticket, additive-SAFE. needs: memo concur (Q1) + prototype + bytes-gate.
- L5 l2_hash_win: same gate SOUND (cost1+4(dlen)+4 vs cost0) but UNBEDDED (Bed A
  covers t4_hash_win only; L5 ev=0 there by construction). ship L9-first or A2-bed.

## N1 sc-dead: GREEN, bigger than filed (100% dead ALL levels at defaults)

- bed: L9 sc-computes 75076, ALL m4_1+sb_1 (dead); L5 76188, dead UNCONDITIONALLY
  (L5 takes l2 arm, score arms unreachable even env-flipped); L1 0 gates (no lazy).
  total dead 151264/151264 = 100%. grep-closed: 1 def + 2 uses, both bypassed.
- vehicle: hoist `sc_live = (level==9) && (!r6_m4 || !r6_sbduel)` to r6 block
  (loop-invariant), per-gate `if (sc_live) sc=score(...)` (perfectly-predicted,
  env-flip restores stock). kills clz+mults x 151K. ~1x E1 scale. additive-SAFE.
- needs: memo concur no-3rd-consumer (Q1a) + prototype + bytes-gate.

## T1 peek-store: RATE NAMED (memo rank-2 input), WIDENING KILLED, rank LAST

- L9: gates 75076 (== SC count, cross-checked), stored 74806 (99.64%), skipped
  270 (0.36%): TC rep-far 236 + +2-won 34. ratio 0.36% == garnish1 540/150152 EXACT.
- widen field: near-rep must-store 32 (s05-n129 PROVES load-bearing) + cur-win
  62456 (store IS the mechanism) + h-win 12318 (Q5 183/183 load-bearing). only
  32 removable-in-principle, all proven-load-bearing => WIDENING KILLED ever.
- memo rank FINAL stands: hash+1(H1) > T4-skip(LAST, closed).

## R1 rep+1-score-arm: KILLED by inspection (no bed)

- env-gated (r6_m4, LZMESH_M4_DUEL) + perfectly-predicted ternary => cost ~0,
  deletion unsound under env. ZERO economics. CLOSED.

## ledger cross-repros (method sound)

- hash win-rate 16.7/17.2% vs garnish1 16.8% ✓. peek skip 0.36% EXACT ✓.
- note: bench -n 1 = 2 encodes (warmup+timed); memo j4tail1 raw 934/594 =
  mL9 467/297 per-encode x2. reconciled; all absolutes above raw (halve per-enc).

## consumes

garnish1 (ledger) + ANSWER-r27-mL9-2-PRELIM/FORMAL (rank + hunter-spec ask) +
DROP-r27-memo-j4tail1 (kill method) + e1census1/e1jsplit1 (read, E1 owned flex2) +
ANSWER-r27-flex2-1-FORMAL (read, union ctx). ev: lane scratch-cov/ (mk_minebed.py,
mine-*.tsv x9, ref/bed outs, mine-analyze.py; binaries regenerable, uncommitted).
next: H1+N1 prototypes (mk_h1n1.py) + local COUNT/smoke; Air price needs slot (HOLD).
