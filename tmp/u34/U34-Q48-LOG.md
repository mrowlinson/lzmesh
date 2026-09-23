# U34-Q48-LOG — Q48-CONTENT (within-block sav/dc anatomy)

## Inputs (READ-ALLOW only)
- Q47 log: READ. Verdicts ADOPTED WHOLESALE (FORGE 12/12;
  B-EDGE-SHARP 8/8; B-EDGE-SEEDSTABLE +caveats; B-POS-STABLE
  CONFIRM / DRIFT-REFUTE; H-OFF0-EDGE REFUTE; B-STRIPES REFUTE;
  Q46-RESID 2-cell anomaly; d-keyed-RNG confound OPEN). Census
  adopted as sweep source: 6981-88 (8), 7009-16 (8), 8145-57
  (13), 8177-89 (13). Edge coords adopted.
- oq.py: READ + RAN (encode + parse_comp only, alg 0xE05).
- SPECFINAL-v12 §§S3.9-S3.11: READ. S3.11 d-formula + sb
  inverse used for (sb,low3,suf) coords of steps/edges. S3.9/
  S3.10 read, no conflict, untouched by Q48. Rest NOT used.
- Nothing else read. No commits.

## Candidates (Q48 scope)
- Q47-ADOPT: adopt Q47 verdicts wholesale.
- FORGE-REPRO: our oracle-only rebuild reproduces Q47 anchors.
- FORGE-SPLIT (new): PRE vs TAIL cells need decoupled forges.
- SAV-FLAT-PRE vs SAV-GRADED-TAIL: within-block sav pattern.
- TIER-2STEP (new): TAIL content = two flat tiers + 1 step.
- DC-FLAT vs DC-GRADED: within-block dc pattern.
- STRADDLE-STEP: sav steps at INTERNAL suf/sb boundaries.
- CONTENT-SEEDSTABLE: pattern identical across seeds.
- DKEY-CONFOUND: d-keyed-RNG as tier vs glitch source (Q47 gap).
- LOW3-TIER / PRE-CORE-MASK / HOLE-LEAD (new leads).
- Q46-RESID carry: 6986/6994-s9 under our rebuild.

## Method (0xE05, fire = dc_t>dc_c OR sav>=2)
- Rebuild from Q47 §Method: Random(seed*1000033+d*1013+7),
  A=d rand bytes, B=A[:16], Bc=B^0x5A, L=16. Layouts: PRE=
  pre+A+B vs pre+A+Bc; TAIL=A+B+TAIL vs A+Bc+TAIL; FULL=
  pre+A+B+TAIL vs pre+A+Bc+TAIL. pre=ABx64, tail=AABBx256.
- R1: closure grid 6 variants (3 layouts x randbytes/
  getrandbits) x 10 anchors + 5 fallbacks (pre256, BA-pre,
  BBAA-tail, AB-tail, randrange) x 4 key cells + key4 re-probe.
- R2/R3: PRE/randbytes anatomy, 4 blocks x s8/s15/s22, d-keyed
  (R2) + fixed-A (R3: R=Random(seed*1000033+7).randbytes(9000),
  A=R[:d], B=R[:16] const across d) + controls + resid.
- R4T: TAIL/randbytes anatomy, B3/B4 x 3 seeds x 2 builds +
  B1/B2 x s15 x 2 builds + anchors + controls.
- R5: robustness: TAIL/getrandbits B3/B4 x s15; PRE/getrandbits
  B2 x s15.

## Batches (638 probes x2 = 1276 encodes; quota >=400 MET 3.2x)
- R1: 124 (V-grid 60 + fallbacks 20 + key4 re-probe 44).
  V2/V5 TAIL EXACT 4/10 (8146 sav56, 8186 sav149, 8166 dead,
  7000 0/1/1); V3 PRE 2+1 (6984 9/2/1 strict, 8166 dead,
  7000 savOK); V6 PRE 3/10; V1 FULL 2+1; V4 1+1. Fallbacks
  F1-F5 ALL 0/4. Key4: V3=V6=1, rest 0. 8165/8159/6997 dead
  under ALL 11 variants; 8156->49 (Q47: 70), 8181->156 (Q47:
  71) = tier-canonical, not variant.
- R2/R3 (PRE): 268 (252 anatomy + 12 ctl + 4 resid). B1/B2:
  FLAT sav9 (fixA 48/48; dkey 6 single-cell glitches: 6984-s8
  hole, 7009-s15 hole, 7014-s15 sav13/dc3-2, 7016-s22 sav10,
  all B2/B1). B3/B4: 8-run CORE sav9 (8149-56, 8181-88) +
  dead shoulders (8145-48+8157; 8177-80+8189), 12/12 combos;
  dkey glitches: 8187-s8 hole(dc2/2), 8183-s22 sav13/dc3-2.
  Resid: 6986-s9 FIRES sav9/2/1 (2/2 builds); 6994-s9 dead.
  Controls 8166/7000 dead 12/12 (1 dc2/2).
- R4T (TAIL): 212 (188 anatomy + 12 ctl + 12 anch). B3:
  56x5 (8145-49) + 49x8 (8150-57), step 8149|50, 6/6 combos
  (+R5 1/1); 8145-s15 hole 2/2 builds. B4: 156x5 (8177-81) +
  149x8 (8182-89), step 8181|82, 6/6 (+R5 1/1); dkey: 8178-s8
  sav26/dc4-3, 8188-s15 hole(dc2/2), 8182-s22 sav150; fixA:
  8177-s15 hole. B1/B2 s15: 48x1 + 41x7 (leading-cell bump),
  4/4 (2 blocks x 2 builds). Anch: 8165/8159/6997 dead 6/6;
  8156-s41 49, 8181-s15 156, 8148-s22 56 (tier-canonical).
  Controls dead 12/12, all 0/1/1.
- R5: 34. TAIL/gb B3/B4 s15: canonical tiers 26/26 (incl
  8145=56: NO hole under getrandbits). PRE/gb B2 s15: flat
  sav9 8/8 (V3/V6 ambiguity immaterial).

## Findings
- FORGE-SPLIT: no single layout closes both classes. PRE-exact
  on PRE cells (6984 9/2/1, both Agens); TAIL-exact on TAIL
  cells (56/149 savs, 7000 0/1/1, 8166 dead, both Agens);
  FULL strictly worse (2/10). Q47 "closed forge" = decoupled
  pair (PRE, TAILCOMP). Combined-decoupled 5/5 BAND/control
  sav-exact + 2/2 tier-canonical; 0/3 DEEP (A-sensitive).
- PRE-side content: FLAT sav9 on all firing cells (196/199
  dkey+fixA; fixA 97/97). Firing mask: 8-blocks full (B1/B2
  12/12 combos); 13-blocks 8-run core + 5 dead shoulders
  (12/12). Cores 8149-56 / 8181-88 both start at low3 4 and
  SPAN the internal suf/sb boundary.
- TAIL-side content: TWO-TIER, all 4 blocks, 16/16 combos.
  B3 56x5+49x8, B4 156x5+149x8 (tier-canonical 208/210 R4T+
  R5T firing; +6/6 anchors). B1/B2 s15: 48x1+41x7 (32/32).
  All 4 Q47 BAND values (56/49/156/149) reproduced IN PLACE;
  41/48 are new (lower blocks under TAIL unprobed in Q47).
- Tier steps NOT at internal boundaries: 8152|53 = 49|49
  (14/14 incl R5), 8184|85 = 149|149 (14/14), 6984|85 = 9|9
  PRE (5/6, 1 dkey hole). Steps at low3 4|5 mid-stripe in
  B1/B3/B4 (16/16 combos); B2 step at low3 0|1 (2/2, s15).
  Block upper edges B3/B4 also at low3 4|5 (incl sb10).
- dc: FLAT 2/1 on 412/415 firing cells (both forges). Exotics
  (3): 8178-s8-TAIL 26/4/3, 7014-s15-PRE 13/3/2, 8183-s22-PRE
  13/3/2 — all dkey-only. Holes: dc 1/1 (7) or 2/2 (2).
- Seed-stability: tier/mask STRUCTURE 40/40 combos (24 PRE +
  16 TAIL). Per-cell sav-agree: fixA 66/68, dkey 58/68.
  Breakers: s15 leading-edge holes (8145 both builds, 8177
  fixA), dkey exotics (3), dkey holes (3).
- XBUILD dkey-vs-fixA: 194/204 (95%); all 10 diffs are
  single-cell holes/exotics, 0 tier/mask changes. XAGEN
  randbytes-vs-getrandbits: 24/26 (diffs = 2 A-dependent
  holes). V2/V5 identical on all 10 R1 anchors.
- Holes cluster at block LEADING edge, seed-specific: 8145-s15,
  8177-s15(fixA), cf Q47 7009-s33, 8177-s33, 6986-s9.
- 6986-s9 now 3-way split: Q46 fire / Q47-closed dead /
  Q48-PRE fire (2/2). A-sensitive cell. 6994-s9: dead 2/2
  (sustained anomaly vs Q46 fire).

## Verdicts
- Q47-ADOPT: ADOPTED wholesale. Corroborated: BAND values 4/4
  in place; 8166 dead 24/24 (both forges); 7000 0/1/1 TAIL
  6/6; block interiors fire, gap controls dead.
- FORGE-REPRO: PARTIAL-CONFIRM — BAND/controls 5/5 sav-exact
  (+2/2 tier-canonical subs); DEEP/variant 0/6 (A-sensitive
  class; our A-gen != Q47's on those cells; immaterial: BAND
  proven A-robust via XAGEN 24/26 + V2/V5 10/10 tie).
- FORGE-SPLIT: CONFIRM — decoupled (PRE,TAILCOMP) 7/10
  combined vs best-single 4/10; FULL refuted as closer.
- SAV-FLAT-PRE: CONFIRM — sav9 on 196/199 firing (fixA 97/97).
- SAV-GRADED-TAIL / TIER-2STEP: CONFIRM — two-tier 18/18
  combos (R4T 16 + R5T 2); per-cell canonical 214/216 firing (holes 6,
  exotics 2: 8178-s8 sav26, 8182-s22 sav150).
- DC-FLAT: CONFIRM — 412/415 firing dc2/1; 3 dkey-only
  exotics (4/3 x1, 3/2 x2). DC-GRADED: REFUTE.
- STRADDLE-STEP: REFUTE (strong) — no step at internal
  suf/sb boundaries 31/32 (1 dkey hole).
- CONTENT-SEEDSTABLE: CONFIRM + caveats — structure 42/42;
  per-cell fixA 66/68, dkey 58/68 (holes/exotics listed up).
- DKEY-CONFOUND: SPLIT — as tier/mask explanation RULED OUT
  (XBUILD 194/204, 0 structural diffs); as glitch source
  CONFIRMED (9/9 dkey exotics/holes move or vanish; holes
  are A-instance-sensitive, not d-key-driven: 8145-s15
  persists fixA, clears under getrandbits).
- LOW3-TIER: STRONG LEAD — steps at low3 4|5 in 16/18 combos;
  B2-exception (0|1, s15-only) OPEN.
- PRE-CORE-MASK: CONFIRM (descriptive) — 13-blocks 8-run core
  + 5 shoulders 12/12; 8-blocks full 12/12; mechanism OPEN.
- HOLE-LEAD: OPEN — seed-specific leading-edge holes (list).
- H-OFF0-EDGE: REFUTE sustained + content extension (8184|85
  no-step 13/13 (PRE 6/6 + TAIL 6/6 + R5 1/1)).
- B-STRIPES: sustained REFUTE — tiers span stripes, steps
  mid-stripe; lower-edge-S form now moot for content.
- Q46-RESID: OPEN — 6986-s9 A-sensitive 3-way split; 6994-s9
  sustained anomaly (dead 2/2 vs Q46 fire).
- All other Q47 adoptions unchanged.

## Gaps -> Q49 candidates
- Stride-8 d census sb9 (Q47 gap, still open): test LOW3-TIER
  + PRE-CORE-MASK across stripes; B2 full-stripe exception.
- Lower-block TAIL tiers at s8/s22 (seed-generality; now s15).
- A-gen micro-closure for DEEP/variant (8165/8159/6997/70/71/
  75): 11 variants dead; RNG-method/key sweep beyond randbytes/
  getrandbits/randrange (all failed 0/4-0/10 on DEEP).
- Leading-hole census (s15/s33/s9 holes + fixA 8177-s15).
- 8192+ / sub-6970 extent; 8151-s15 gap (Q47 gaps untouched).
- No commits. Q48 own counts: 638 probes / 1276 encodes (R1
  124 incl key4 re-probes; R2/R3 268; R4T 212; R5 34).
