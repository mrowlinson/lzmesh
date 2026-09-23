# U34-Q44-LOG — Q44-DEEPZONE (G-ROW364 + G-ROW509 heavy-seed closeout)

## Inputs (READ-ALLOW only)
- Q43 log: READ. Verdicts ADOPTED WHOLESALE (H-OFF0 CONFIRM 38/38;
  O-UP/O-DN, G-SYM, G-SUF363, G-PER8 REFUTE; G-ROW364/G-ROW509 OPEN
  under-seeded; mobility headline; hole-field map Zone A/B; method
  PRE/TAILCOMP, fire = dc_t>dc_c OR sav>=2, 0xE05, L=16).
- oq.py: READ + RAN (encode + parse_comp only, alg 0xE05).
- SPECFINAL-v12 §§S3.9-S3.11: READ (S3.11 suffix-isolation target
  zone: d=(8<<sb)+low3+8*suffix-7, (sym,suf) addressing of sb9 rows).
  Rest of spec NOT used. Nothing else read. No commits.

## Candidates (Q44 scope: the 2 Q43 OPENs)
- G-ROW364: fixed full-suffix-row ban, suf 364 = d 7001..7008
  (low3 0..7). Q43 state: OPEN, 0/10 under-seeded.
- G-ROW509: fixed full-suffix-row ban, suf 509 = d 8161..8168.
  Q43 state: OPEN, 0/12 under-seeded.

## Method (0xE05, L=16, seeds 1..13 per cell)
- ROW364: PRE construction (256B ABCD-periodic + A(d random) +
  B=A[:16]; ctrl Bc=B^0x5A; pos2=256+d), per Q43 GAP-ROW9a.
- ROW509: TAILCOMP in-block (A+B+512B periodic; pos2=d), per Q43
  GAP-ROW9b (avoids pos2>=8192 confound).
- RNG: random.Random(seed*1000033 + d*1013 + 7), fresh stream per
  (d,seed). Seeds are Q44-local (Q43 seed streams not re-litigated);
  depth/fail-rate is the measurand per Q43 §MOB.
- CAL: 9,57,121,249 x s1,2 (GOOD) + 7000 x s1,2 (HOLE), PRE.

## Batches (218 probes x2 = 436 encodes; quota >=400 MET)
- CAL-GOOD 8/8 fire (sav 3,3,10,10,10,10,14,14; dc 2/1 throughout;
  values IDENTICAL to Q43). CAL-HOLE 7000 0/2 (dc 1/1 sav 0).
  Rig reproduces Q43 exactly on all controls.
- ROW364 2/104: fires 7004-s9 (sav13 dc3/2) + 7005-s9 (sav13 dc3/2).
  Per-cell: 7001 0/13, 7002 0/13, 7003 0/13, 7004 1/13, 7005 1/13,
  7006 0/13, 7007 0/13, 7008 0/13.
- ROW509 2/104: fires 8165-s8 (sav127 dc3/2) + 8167-s8 (sav73 dc3/2).
  Per-cell: 8161 0/13, 8162 0/13, 8163 0/13, 8164 0/13, 8165 1/13,
  8166 0/13, 8167 1/13, 8168 0/13.
- GRAND: 218 probes, 436 encodes, 12 fires (8 CAL + 4 deep-zone).

## Findings
- Both OPEN rows FIRE under heavy seeding: fixed-row-ban models for
  suf 364 and suf 509 are REFUTED by existence (same logic as Q43
  G-ROW363 refutation via 6996-s3).
- All 4 deep fires carry the planted-B signature Ddc=+1 (3/2 over
  noisier bg): 7004/7005-s9 sav13 (F1-class framing wobble scale,
  cf Q43 6996-s3 sav13); 8165-s8 sav127 + 8167-s8 sav73 (TAIL
  in-block large-sav scale, same class as Q43 8172-s1 sav59).
  Per Q43 length argument these are encoder USES of distance d.
- Seed clustering: row364 fires share s9 (adjacent d 7004/7005 =
  suf364/low3 3,4); row509 fires share s8 (d 8165/8167, low3 4,6).
  Same-seed multi-cell escape + same-cell multi-seed death =
  legality varies with content/context, NOT with (sym,suffix) alone.
  Extends Q43 §MOB: mobility now demonstrated INSIDE both ex-OPEN rows.
- Depths: row364 2/104 (~2%), row509 2/104 (~2%) — deep zones with
  marginal escapes, consistent with Zone A (7001..08 interior) and
  Zone B (8161..68 interior) placements on the Q43 map.
- No (sym,suffix)-fixed ban survives anywhere tested: G-SYM, G-SUF363,
  G-ROW363 (Q43) + G-ROW364, G-ROW509 (Q44) all refuted; G-ROW508/510/
  362 partial fixed bans already refuted Q43. Remaining hole-field
  structure is regional + content-dependent (H-FFC class).

## Verdicts (Q44 legs + adopted Q43 where noted)
- G-ROW364 (fixed suf-364 ban): REFUTE (7004-s9 + 7005-s9 fire;
  2/104). Deep-zone (high-fail-rate) character CONFIRMED as region.
- G-ROW509 (fixed suf-509 ban): REFUTE (8165-s8 + 8167-s8 fire;
  2/104). Deep-zone (high-fail-rate) character CONFIRMED as region.
- H-OFF0 / O-UP / O-DN / G-SYM / G-SUF363 / G-ROW363 / G-PER8 /
  S-STRIDE2/4 / W-8K-HARD / W-8K-SOFT-monotonic: ADOPTED from Q43
  (CONFIRM/REFUTE as logged there; not re-probed).
- H-FFC (context-dependent bit-pattern class): SUPPORTED, strengthened
  (seed-clustered escapes inside both deep rows; 4th/5th/6th/7th lone
  fires after Q42-6993, Q43-6996-s3, Q43-8172-s1). Mechanism still D1.
- W-8K-SOFT residual (8188..91 gap) / H-FF0 / P-class / R-011 / F-RE +
  C-v8 / S3.11 standing: ADOPTED from Q43 unchanged.
- Q43 OPEN count: 2 -> 0 in Q44 scope. No fixed-ban candidate remains
  OPEN anywhere in the sb9+ field.

## Gaps -> Q45 candidates
- Q43 gap list carries over intact (8188..91, 7009..15, 7129..7900
  census, 8177..81, Q42 single-leg reseeds, sb10/11 interior, sb6/sb8
  deep-interior stride legs, hole-depth seeding e.g. 7000 0/20,
  16376/16377 + 32760/top true edges, F3 TAIL-olen plateaus).
- NEW: seed-cluster mechanism — same-seed multi-cell escapes (s9/s8
  here) suggest per-seed alignment/compressibility phases; D1 forge
  matrix should sweep packing alignment AND seed/content phase jointly.
- No commits. Q44 own counts: 218 probes / 436 encodes (quota MET).
