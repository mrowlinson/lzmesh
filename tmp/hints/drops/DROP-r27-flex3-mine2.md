# DROP-r27-flex3-mine2 (H1N1 prototype: 7-line vehicle, IDENT 9/9 + env 6/6 + units 47/47 x2 modes, warn0)

lane: r27-flex3 | base 2b7238fd4 | ZERO Air bytes. vehicle: mk_h1n1.py -> enc-h1n1.c
(H1 3-line fast-loss + N1 hoist 1-line + guard 3-line). memo Q1 concur still open;
prototype proves decision-identity empirically pending formal concur.

## gates (local; Air/fleet tiers HOLD for slot)

- build: warn0 default + scalar (-O2 -Wall -Wextra, cc local).
- COUNT-IDENT 9/9 bench cells (ref bench vs bench_h1n1, out_bytes; enc+dec rows).
- env-flip IDENT 6/6 (M4_DUEL=0 / SBDUEL=0 / both x text+mixed e09): N1 guard
  restores stock exactly; H1 gate env-independent (pure duel math).
- units 47/47 pass, ref-vs-proto outputs 0 diffs, BOTH modes (default + TRUE-scalar
  -DLZMESH_SCALAR=1, libs rebuilt per mode). canonical counts preserved.
- OWED (slot): smoke + FULL/HOLD/FRESH/d77 NEW=0 + Air prescreen price (0-slower bar)
  + layout-perturb. staged for R28 or late-R27 slot (claim-poll respected; HOLD).

## stack note (for memo Q2)

- H1+N1 rough ~0.03% combined (E1-relative, own loose conversion; memo prices exact).
  stack (h3+E1+E2+H1+N1) ≈ +0.15-0.4% by my math = BELOW +0.6. Q2 asks memo for the
  exact total + keep-or-kill on the A-pre-stack road. L5-l2 H1 extension = R28 seed
  (construction proven, A2 bed owed for the rate).

## consumes

mine1 (beds) + unionprice1 (h3 price + method; LANE cites exact model) + decleg1
(read, decode-side, ignored: tL5d road, no encode transfer). ev: lane scratch-cov/
(mk_h1n1.py, enc-h1n1.c, proto-*.tsv x9, unit-ref/proto/scal outs; bins uncommitted).
