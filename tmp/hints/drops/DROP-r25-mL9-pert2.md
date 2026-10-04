# DROP-r25-mL9-pert2 (P2 pick = pert2a + V0-vs-tip -S: P2a r2 no-op on V0, P1 sole locus move)

lane: r25-mL9 | local box, no Air. P2-pick question CLOSED (memo spec + V0 evidence).

## P2a gates

- src abea388d (2 pragmas verified at 9453/9480). twin bfea5ef6.
- warn0, IDENT 12/12, PGO rc0 (2 known warns), profdata 82ef726b (== u2/u4).
- -S vs veh-PGO: 166 fns flipped (same profile-summary globals as P1/u2/u4:
  u37_parse -526 etc. IDENTICAL numbers); r2_emit_write IDENTICAL (0 diff
  fully normalized: LBB/OUTLINED/BB/Lloh/lCPI/lJTI stripped).

## V0-vs-tip (memo's validation does not transfer)

- memo p2valid1 (TIP src): T0 r2 1839 (over-unrolled) -> P2a 1527 (~base 1524).
- mine (V0 src): PGO r2 1772 == P2a r2 1772; non-PGO r2 1457. V0 r2 inflated
  +315 (+22%) WITHOUT m8-over-unroll (count(1) no-op) => V0 inflation
  mechanism is NOT over-unroll (OPEN: inline/vectorize/other?).
- vehicle-dependent unroll decisions (profile-summary class): V0's B1/P2/M3
  shift the summary enough to change r2's unroll. memo p2valid1 "L1
  MECHANISTICALLY CLOSED" holds for TIP only; V0's L1 inflation OPEN.
- consequence: on the burn base (V0), P1 (r2 -217 + globals) dominates P2a
  (r2 no-op + globals) on mechanism. order P1->P2a (v4). prescreens decide.

## u2/u4 disposition

- SUPERSEDED (pro-inflation: r2 +493/+971, opposite of anti-bloat). never
  burn. their running tiers are void (killed at boundary); files + twins stay
  for record. P2-pick default-u2 rule from v3: MOOT (memo specified 2a).

## consumes

- p2valid1 (TIP validation) | DROP-pert1 (u2/u4) | V0 -S (veh/lay/diet/P1/
  P2u2/P2u4/P2a/nopgo, 8 builds) | PRE-REG v4.
