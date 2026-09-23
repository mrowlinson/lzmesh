# Q22-REQUEST — DEF-2 listed-hit hunt round 2 (seed sweep + sub-25:1 skews)

Wall: sibling ONLY (U34-Q21-APPLY §5 G1 + U34-DEFS + Q21-ANSWERS +
MAILBOX tail). No LZMESH/ contact. No commits. Rig: oq.py dlopen
Apple libcompression, black-box; parse_comp + verdict + rerun-ident
per vector. KEY RULE (kept ex Q21): every leg files INPUT bytes
alongside OUTPUT (full hex in res_q22_{s,m}.json; recipe-notation
in-text for inputs; full out_hex in-text for vecs <=750B, head/tail
above; full lane_hex in-text for lanes <=100B, head/tail otherwise,
full in JSON; lane_hex+ib+idx on EVERY HUF vec).

## Need (ex Q21-APPLY §5 G1)

G1 DEF-2 closer: listed-hit dc=0 input. Q21 refuted S-sk1b/V-i1 as
discriminator inputs (24/24 decoded lanes unlisted, 4th
refutation-shape); pins dc=0 skew ceiling between 20:1 and 25:1 and
REFUTES stride-spread. Hunt round 2: (a) wider seed sweep on the
sk1 20:1 multiset — fresh (lastL,k) deals over the same oracle
codebook (shuf7/shuf99 both dc=0 TRUE-8, shuf1234 fell to dc=1);
(b) sub-25:1 intermediate skews (21:1/22:1/23:1/24:1 @shuf7) to
narrow the ceiling and catch any dc=0 steeper codebook. NO stride.

## Legs (9 vecs x2 = 18 encodes + 2 smoke = 20)

- Leg s (seed sweep, 5 @E01): shuf(SK1R,seed) n=1770 u=44,
  seeds 3/17/42/777/31337 (fresh deals; 7/99/1234 already probed).
  SK1R = runs([(1,7,200),(8,0x2C,10)]) (run_q21.py verbatim).
- Leg m (mid skews, 4 @E01): shuf7 of runs([(1,7,c),(8,0x2C,10)]),
  c=210/220/230/240 (21:1/22:1/23:1/24:1), n=1840/1910/1980/2050,
  u=44. Isolates skew (fixed order seed 7).

## Per-vector filing (every HUF vec)

out_hex full in-text (<=750B) + JSON; lane_hex = out[bo:fo] + ib +
idx_size from parse_comp; verdict rt-ok; rerun-ident; sha256.
Listed-or-not decodes ride parent-side from filed lanes; this lane
claims NO row selection, NO listed-hit proof.
