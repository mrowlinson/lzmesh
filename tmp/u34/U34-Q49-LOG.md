# U34-Q49-LOG — Q48 follow-up (DEEP/variant close-or-cut)

## Inputs (READ-ALLOW only)
- Q48 log: READ. Verdicts ADOPTED WHOLESALE (FORGE-SPLIT
  CONFIRM decoupled PRE/TAILCOMP 7/10; FORGE-REPRO PARTIAL
  BAND 5/5 exact + DEEP/variant 0/6 A-sensitive-immaterial;
  TIER-2STEP 18/18; STRADDLE-STEP REFUTE 31/32; DKEY-CONFOUND
  SPLIT; LOW3-TIER lead; HOLE-LEAD open; Q46-RESID open).
- oq.py: READ + RAN (encode + parse_comp only, alg 0xE05).
- SPECFINAL-v12 §§S3.9-S3.11: READ. S3.11 d-formula + sb
  inverse used for (sb,low3,suf) coords of variant vs BAND
  cells (forge math, §Coords). Rest NOT used.
- Nothing else read. No commits.

## Candidates (Q49 scope)
- Q48-ADOPT: adopt Q48 verdicts wholesale.
- VARIANT-IMMATERIAL: variant cells never affect BAND verdicts
  across builds (close) vs live S3.11 leg (cut-or-keep).
- LIVE-S3.11-LEG: variant cells encode d-structure (to CUT).
- BAND-XBUILD: BAND sav-exact across >=3 builds.
- DEEP-FLIP: variant cells flip across A-instances at fixed d.
- MICRO-CLOSURE: new A-gens close DEEP (Q48 gap).
- HOLE-LEAD / Q46-RESID / LOW3-TIER carries.

## Method (0xE05, fire = dc_t>dc_c OR sav>=2)
- Rebuild from Q48 §Method: A=d bytes per build, B=A[:16],
  Bc=B^0x5A; PRE=pre+A+B vs pre+A+Bc; TAIL=A+B+TAIL vs
  A+Bc+TAIL; pre=ABx64, tail=AABBx256. sav=len(enc_c)-
  len(enc_t); dc=parse_comp dist_count; sav/dc_t/dc_c form.
- Builds (A-instances): dkey=Random(seed*1000033+d*1013+7).
  randbytes(d); fixA=Random(seed*1000033+7).randbytes(9000)
  [:d]; alt=Random(seed*7919+d*1000033+13).randbytes(d);
  gb=Random(dkey-key).getrandbits(8)x d (R5 FIXED rerun;
  first gb attempt VOID: fresh-RNG-per-byte bug -> constant
  A, uniform sav3); hash=sha256(seed:d:q49:ctr) stream;
  hashfix=sha256(seed:q49fix:ctr) stream (R4 only).
- R1: 8 BAND reps x s8/s15/s22 x 3 builds (dkey/fixA/alt).
- R2: 7 variant cells x 3 seeds x 5 builds + 6986/6994-s9
  x 5 builds x PRE+TAIL. R3: 7 variant/BAND pairs (10
  cells) x s15 x 5 builds. R4: hashfix x 6 cells s15.
- R5: gb-fixed rerun of all 35 voided gb combos.

## Batches (253 valid probes / 506 encodes; quota >=400 MET;
## + 35 VOID gb-bug probes excluded from all verdict counts)
- R1: 72. 8146 56 9/9; 8153 49 9/9; 8179 156 8/9 +
  sav157 1/9 (s15-alt); 8186 149 9/9; 6981 48 7/9 + dead
  1/9 (s15-alt) + sav100 1/9 (s22-alt); 6984 41 9/9;
  7009 48 9/9; 7012 41 9/9. All firing dc2/1.
- R2a: 105 (84 + 21 R5). 8165: dead 14/15, FIRE 1/15
  (alt-s8 sav110 dc2/1). 8159/6997: dead 15/15. 8156:
  49 15/15. 8181: 156 15/15. 8145: s8/s22 56 10/10;
  s15 3F/2D (dead dkey/fixA, fire alt/hash/gb). 8177:
  s8/s22 156 10/10; s15 3F/2D (dead fixA/hash, fire
  dkey/alt/gb).
- R2b: 20 (16 + 4 R5). 6986-s9: PRE sav9 5/5, TAIL
  sav41 5/5. 6994-s9: dead 10/10 (5 builds x 2 layouts).
- R3: 50 (40 + 10 R5). Variant side: 8165/8159/6997
  dead 5/5; 8145 3F/2D; 8177 3F/2D. BAND side: 8157 49
  5/5; 6988 41 5/5; 7009 48 5/5; 8146 56 5/5; 8178 156
  5/5. Paired combos 35/35 BAND-canonical.
- R4: 6. hashfix s15: DEEP-3 dead 3/3; 8146 56, 8156
  49, 8181 156.
- R5: 35 (gb-fixed). DEEP-3 dead 12/12; BAND reps
  tier-canonical 15/15; holes filled (8145-s15 56,
  8177-s15 156); 6986 PRE9/TAIL41, 6994 dead x2.
- Determinism: R3 dupes of R2a s15 combos agree 20/20.
- 0 ENCFAIL, 0 PERR in valid set.

## Coords (S3.11 forge math: sb=floor(log2(d+7))-3,
## low3=(d+7-(8<<sb))&7, suf=(d+7-(8<<sb)-low3)/8)
- Variant: 8159 (sb9,low3-6,suf508); 8165 (sb9,low3-4,
  suf509); 6997 (sb9,low3-4,suf363). ALL mid-suf, none
  at suf 7|0 or sb 9|10 boundaries (8152|53, 8184|85).
- Holes: 8145 (sb9,low3-0,suf507); 8177 (sb9,low3-0,
  suf511). Both block-leading suf-start cells.
- Fragile: 6981 (sb9,low3-4,suf361, B1-leading).
- Refs: 8149|50 4|5 suf507; 8181|82 4|5 suf511;
  8184|85 sb9-7-511|sb10-0-0; 8157|58 4|5; 8189|90 4|5.

## Findings
- BAND-XBUILD: sav-exact across 5-6 builds: 8146 16/16,
  8156 16/16, 8181 16/16, 8153 9/9, 8186 9/9, 6984 9/9,
  7009 15/15, 7012 9/9, 8157/6988/8178 6/6. Exceptions:
  6981 7/9 (B1-leading fragile), 8179 8/9 + sav157.
- Decoupling: 35/35 paired combos BAND-canonical while
  variant side flips (8145/8177) or stays dead (DEEP).
- A-flip at fixed d: 8165-s8 alt fires vs 14 dead;
  8145-s15 3F/2D; 8177-s15 3F/2D. d fixed, only A
  changed -> A-gated, not d-driven.
- 8159/6997: dead 15/15 + R3/R4 dupes (no flip found;
  immaterial-by-isolation; Q47-fire unexplained).
- 6986-s9 stable fire under our forge (PRE9/TAIL41 5/5
  builds); 6994-s9 stable dead 10/10.
- Lower-block tiers generalize s8/s22: 6984/7012 41
  6/6, 7009 48 6/6; only 6981 deviates (alt-keyed).
- dc: firing BAND/variant cells all 2/1 (incl 8165-s8-
  alt); dead cells 1/1. No dc exotics in Q49.

## Verdicts
- Q48-ADOPT: ADOPTED wholesale. Corroborated: BAND 4/4
  values in place across 5-6 builds; TIER-2STEP shape;
  holes A-gated; STRADDLE-REFUTE untouched (no step
  re-census; coords consistent).
- VARIANT-IMMATERIAL: CONFIRM (CLOSE) — BAND verdicts
  constant in 35/35 paired combos across 5 builds while
  variant side flips or holds dead; flips occur at
  fixed d (A-gated); no S3.11 boundary correlate.
- LIVE-S3.11-LEG: REFUTE (CUT) — variant cells mid-suf
  (coords), fixed-d A-flips, 0 tier/mask coupling.
- BAND-XBUILD: CONFIRM + 2 caveats — sav-exact per
  counts up; caveats: 6981 B1-leading fragile (s15-alt
  hole, s22-alt sav100 novel exotic); 8179-s15-alt
  sav157 off-by-one.
- DEEP-FLIP: SPLIT — 8165 CONFIRM (1/15 fire, alt-s8
  sav110 dc2/1 real-match fire); 8159/6997 NO-FLIP
  (dead 15/15+; immaterial-by-isolation only).
- MICRO-CLOSURE: PARTIAL-OPEN — 8165 OPENS (fires under
  1 new A-gen); 8159/6997 dead under 6 builds (dkey,
  fixA, alt, gb-fixed, hash, hashfix) + Q48's 11.
- HOLE-LEAD: REFINED — holes = leading-edge suf-start
  cells (8145/8177 low3-0) AND A-instance-gated (s15
  3F/2D x5 builds; s8/s22 fire 10/10). Extend watch to
  B1-leading 6981 (fragile under alt key).
- Q46-RESID: 6986-s9 RECLASSIFIED forge-sensitive (not
  A-sensitive): fires 5/5 builds x 2 layouts under our
  forge vs Q47-closed dead; 6994-s9 SUSTAINED anomaly
  (dead 10/10 vs Q46 fire).
- LOW3-TIER: SUSTAINED/adopted (steps not re-censused).
- FORGE-SPLIT / TIER-2STEP / DC-FLAT: sustained, no
  conflict (Q49 dc 2/1 on all firing, 1/1 dead).
- All other Q48 adoptions unchanged.

## Gaps -> Q50 candidates
- 6981 B1-leading fragility census (alt-key-only? wider
  key sweep; B1-leading vs core mask mechanism).
- 8165-s8-alt sav110 one-off: replicate + neighbor d
  scan (real tier or single-cell exotic?); alt-key
  DEEP sweep (does alt fire 8159/6997 at other seeds?).
- 8159/6997 micro-closure (dead under 17 build-
  variants; forge-pair beyond PRE/TAILCOMP?).
- 6994-s9 sustained anomaly (Q46 fire irreproducible
  10/10; needs Q46-forge delta, out of oracle-only?).
- B2 full-stripe LOW3 exception (Q48 carry, untouched).
- 8192+ / sub-6970 extent; 8151-s15 gap (untouched).
- No commits. Q49 own counts: 253 valid probes / 506
  encodes (R1 72; R2a 105; R2b 20; R3 50; R4 6; R5 35
  incl in per-R totals as noted) + 35 VOID gb-bug.
