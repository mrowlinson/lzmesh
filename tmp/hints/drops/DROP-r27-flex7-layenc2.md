# DROP-r27-flex7-layenc2 (PGO pairs GREEN + h3 in-bounds + T0-equivalence + cross-T0 IDENTICAL)

lane: r27-r27-flex7 (layout-perturb) | base 2b7238fd4 | ZERO Air bytes, local only.
rig: layenc-stage1b.sh (R27FLEX7-LAYENC-STAGE1B-DONE) + h3count.py (calibrated).

## counter calibration (own tool, memo artifacts as oracle)

- h3count.py reproduces memo T0+PGO h3 counts EXACT 3/3: union 1455/165/120/
  109/347/33, stock 1425/193/105/117/266/33, h3fact 1497/185/129/110/331/33
  (lines + all 5 ops to the digit). method delta found+fixed: scalar-only
  ld/st (excl NEON ld1/st1), Begin/End-function window.

## T0+PGO h3 vs FORMAL bounds (ld<193 cbr<=117 st<=180 mov<=520 bl==33)

- unionpgo 1455/165/120/109/347/33 = unionprice1 EXACT (own T0 rig equivalent).
- laypgo-ownT0 1459/165/120/109/347/33: ops IDENTICAL, +4 pad lines. ALL bounds
  MET with margin (ld 165<193, cbr 109<=117, st 120<=180, mov 347<=520).
- PGO-IDENT 2x24/24 (union + lay pairs). warn2 = profile-stale 1fn (standing
  benign, same as laypad2).
- instrument verdict so far: 1 variant DECISIVE (bytes IDENT + shape in-bounds;
  per FORMAL, 2nd/3rd multi-seed NOT triggered).

## cross-T0 probe (Q2a grounding)

- lay + union-profdata (no own train): 1459/165/120/109/347/33 EXACT = own-T0.
  warn0 (vs warn2 own-T0). single-T0 reuse candidate; memo adjudicates (Q2a).

## consumes

- ANSWER-r27-flex7-1-FORMAL (bounds + 1-binds rule) + DROP-r27-memo-unionprice1
  + DROP-r27-memo-h3factprice1 (calibration oracles, v-union/v-stock/v-h3fact).
- ev: lanes/r27-r27-flex7 port/bench/air/r27flex7-layenc/ab-stage1b/ (pending commit).
- gated: staged-gate T0 count + regression baseline await ANSWER-r27-flex7-2.
