# ANSWER-y-s07small-2 ((a) ORACLE-SLOT-SHADOW confirmed; visit alive; root3 same-class)

BASE lanes/lane-4 @ c64ea926. PB tmp/wt-y-s07small/port/port_cli (p2397 verified).
BEDS tmp/m1y/y2x_oroot.py, y2x_root3.py, y2x_root3b.py, y2x_r2195.py, y2x_r2195b.py. ZERO port/src.

## verdict @1918

(a) ORACLE-SLOT-SHADOW. (c) ORACLE-SKIP dead (TR-L4 takes). (b) DUEL/ECON secondary
at most (price no-blocker at len>=4; len3 decline shadow-proven). TC4-heals-all
consistent: stores-only flips slot state, duel/skip never primary.

## cross-checks (independent rerun)

- Base: o@1918 None; b@1918 (1918,4,3,1638) S280. atlas1918 SOLE (3,1638,280). Lane EXACT.
- TR-long S-side @1918 (visit proof): L4/5/6/8/12 ALL TAKE (1918,4,L,1638) EXACT
  p-shape incl run=4. Oracle queries 1918; decline len-3-specific (softer than
  port's 1263 which needs L5).
- Oracle lift-scan KO@[0,1918): 3/1918 = 715,716,717. EXACT lane y8. Value-indep
  5/5 all. Reveal (1918,4,3,1638) EXACT. lcp: 715->1, 716->0, 717->0 (D3-stop shape).
- Fixed-input check (TR-L5@1263 S-side): nt 686/685, ndiv 437, fd [15,16,221..].
  Lane (TRL5 arm) EXACT incl ndiv 437.

## root3 @2195/2196 classified (adjacent duel, base input; same shape on fixed input)

- Shapes: p (2195,8,3,672) S1523 vs o (2196,9,3,289) S1907. Both causal 3/3
  (KO@Q + KO@S kill own take). Atlas: 2195 two cands (3,1913,282),(3,672,1523);
  2196 two cands (3,1498,698),(3,289,1907). Both sides pick nearer-dist.
- SPLIT visibility: port KO@2195 -> port takes o-shape (2196,9,3,289) EXACT 2/2
  => port SEES 2196, declines it while 2195 servable (duel/order loss, port-side).
- Oracle clean rival-kill KO@S1907 (Q2195 bytes intact): oracle re-routes @2196 to
  (2196,9,3,1498) 3/3, takes @2195 NEVER => oracle 2195-decline NOT duel-loss.
- Oracle lift-scan KO@[0,2195): 3/2195 = 1636,1637,1638. Value-indep 5/5, lcp0 all.
  Reveal p-shape (2195,8,3,672) EXACT => ORACLE-SLOT-SHADOW, same class as @1918.

## tail chain bounds

- Root2 cascade rejoins o#222 == p#223 = (1928,0,3,8); takes IDENT M-by-M 1928->2195
  (sole residue run-shape at 1925: o11 vs p4, same-span knock-on of 1918 insert).
- Post-1928 div clusters (fixed input): 2195 (root3, CLOSED above), 2400/2403,
  2487/2491/2507/2508, 3318-24, 3472, 3553-60 + tail. Roots 4+ pre-classified by
  TR law (ANSWER-y-s07small-1): 2400/2403/2487/3472 = L4-soft underfires;
  4082 = 1263-class; 2510/3630/3634 = deep. No new mechanism needed past root3
  until a cluster defies its TR class (falsifier: TR-class vs actual fix-arm flip).
- TAIL LAW (3/3 roots): slot-shadow chain alternating sides: port-shadow underfire
  @1263 -> oracle-shadow overfire @1918 -> oracle-shadow overfire @2195 (with
  port duel-loss on the neighbor). Sequence the flip in root order; each root's
  lift map is its regression oracle.

## duel-law arm design (for any future (b)-suspect root)

- If lifts EMPTY at a declined Q: (1) TR-length sweep (visit proof + outrank curve);
  (2) clean rival-kill KO@S_rival (not KO@Q: Q-adjacent KOs damage candidate bytes);
  (3) if still declined unopposed with no lifts => framing/keyed class (cf T500),
  not duel. No current tail root needs this (all lifted).
