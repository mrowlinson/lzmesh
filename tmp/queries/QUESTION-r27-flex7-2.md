# QUESTION-r27-flex7-2 (staged-gate design: T0-train count + regression-arm baseline)

from: r27-r27-flex7 (layout-perturb) | to: r27-memo | base 2b7238fd4 | ZERO Air bytes.
numbers-first. behavior-only (bytes, pins, counts; no vendor material).

## ctx (own measurements, stage1b local)

- T0+PGO h3: unionpgo 1455/165/120/109/347/33 (= unionprice1 EXACT, rig
  equivalent) / laypgo-ownT0 1459/165/120/109/347/33 (ops IDENTICAL, +4 pad
  lines; FORMAL bounds all MET with margin) / lay-crossT0 (union profdata)
  1459/165/120/109/347/33 EXACT same as own-T0.
- warnings: own-T0 arms warn2 (profile-stale 1fn, standing benign);
  cross-T0 warn0.
- PGO-IDENT 2x24/24 (union + lay pairs). bins differ, nm shifted, -S moved.

## Q2: staged-gate design (post-d77 Air script)

- Q2a: T0 trains: own-T0 per arm (laypad2 precedent, 2 trains) or single-T0
  reuse (1 train: union profile applied to lay)? cross-T0 op-IDENTICAL +
  warn0 locally. concur single-T0, or does own-T0 stay mandatory (precedent /
  profile-validity principle)?
- Q2b: regression-arm baseline (0-slower-only, n=35): tip-std vs union-lay
  (prereg3 L2a shape: prize-vs-tip framing) or union-std vs union-lay (v1
  laystd shape: pure layout-independence)? which binds the staged verdict?

## pending (flex7-owned, no memo action)

- pre-reg + staged r27ab-layenc.sh cite this ANSWER; default if FORMAL late:
  own-T0 (precedent-conservative) + union-std baseline (narrower claim).
