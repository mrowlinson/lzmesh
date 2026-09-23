# U34-Q52-LOG — S3.11-FINAL-CLOSE: residual disposition (Q51 follow-up)

## Inputs (READ-ALLOW only)
- Q51 log: READ. Verdicts ADOPTED WHOLESALE
  (counts + caveats + corrections stand; Q52
  tests disposition, does not relitigate).
- Q50 flags: visible ONLY as cited in Q51
  (Q50 log wall-forbidden). All cited
  classes re-probed (hole/dkey-dead, s15
  exotics, sym-dead).
- oq.py: READ + RAN (encode + parse_comp
  only, alg 0xE05).
- SPECFINAL-v12 §§S3.9-S3.11: READ. S3.11
  d-formula + sb inverse used for coords
  of notable cells (forge math). Rest NOT
  used.
- No partial Q52 (fresh run). Nothing else
  read. No commits.

## Candidates (Q52 scope)
- Q51-ADOPT: adopt Q51 verdicts wholesale.
- 7218-CLASS: Q51 OPEN (novel dead->fire);
  11-cell sweep incl 7218+/-31 siblings.
- 8181-COL: fragility watch; suf-max col
  8177-8186 seed sweep, fragile vs stable.
- CORRECT-7063/7838: adopted clean sav48/
  sav141 re-check at fresh seeds.
- SAV-WATCH: 8179/7559 novel savs recur?
- 8146-MSIDE: M-side-only lb-clean class.
- 8145-HOLE: hole-gating flake recur?
- SYMDEAD: sym-dc-dead class recur?
- AUTOPSY-s42-fixA: buffer property (forge
  math only).
- READY-GATE: all flags disposed (survivor
  = OPEN = blocks READY).

## Method (0xE05, fire = dc_M>dc_C OR sav>=2)
- Forge RE-DERIVED from Q51 §Method summary
  (Q50 byte-formulas wall-forbidden, NOT
  reproduced): TAIL canonical (M = A+B+
  tail, C = A+Bc+tail, B = A[:16], Bc =
  B^0x5A, tail = AABBx256); A len d;
  dkey/alt = sha256-counter(seed,d,stream);
  fixA = per-seed buf[:d] (d-independent
  source, shared across d); sav =
  len(enc_C)-len(enc_M); dc via parse_comp;
  lb = len(enc_C) (control length).
- Assumptions (no case distinguishes):
  dc_B read as dc_C; T-first convention
  not used.
- Fresh seeds s43/s44 (prior: 8/9/15/22/
  40/41/42). Expectations = Q51 recorded
  fire/dead (+sav where Q51 states it).
- CAVEAT: byte-exact Q50 reproduction NOT
  claimed (PRNG family differs). Dispo-
  sition rests on fire/dead + classes
  (forge-robust: d-edges align exactly,
  no shift). Absolute sav is calibration-
  sensitive (see Findings).

## Batches (210 probes + 8 dupe-probes / 452
## encodes; quota >=400 MET; 0 ENCFAIL, 0 PERR)
- R-A 7218-SWEEP: 66 (11 cells x 2 seeds x
  3 builds). 7218 D5/6 + s43-alt F sav24
  dc3/2 lb-shifted (C7289 vs sib 7331);
  sibs 7187/7249 D6/6; zone D6/6 at 7217/
  7219/7226/7249/7280/7187/7194; F6/6 at
  7156 (sav74) + 7210 (sav75); 7242 F5/6
  (sav75) + s43-dkey D lb-clean M-side-
  only (C7360 both).
- R-B 8181-COL: 54 (9 x 2 x 3). 8181 F6/6
  sav93; tier step 8181|8182 (93|86)
  reproduced 12/12; 8177 F5/6 + s43-fixA
  D lb-clean M-side-only (C8317 both);
  8179 F6/6, s44-alt sav63 dc3/2 lb-
  shifted (C8292 vs 8317); 8178/8180/
  8182/8183/8184/8186 F6/6.
- R-C CORRECT: 12 (2 x 2 x 3). 7063 F6/6
  sav51 (s44-alt 52, 1B M-wobble) vs
  corrected 48; 7838 F6/6 sav81 vs 141.
  Fire + canonical dc2/1 hold; sav differs.
- R-D 7559-WATCH: 6. F4/6 sav48 + s44-dkey
  sav57 dc3/2 lb-shifted (C7667 vs 7656)
  + s44-alt D dc2/2 sym-dead lb-shifted
  (M=C=7672 vs C7656).
- R-E: 12. 8145 F4/6 sav59 + s43-fixA/alt
  D lb-clean M-side-only x2 (C8251 all);
  8146 F6/6 sav59.
- R-F SYMDEAD: 24 (4 x 2 x 3). 7435 F5/6
  sav55 + s44-dkey D dc2/2 sym-dead lb-
  shifted (M=C=7519 vs C7536); 6981/
  8153 F6/6; 8156 F6/6 + 1B M-wobble
  (s44-dkey sav53, C clean).
- R-G ANCHORS: 36 (6 x 2 x 3). Fire/dead
  36/36 exact: 8144/8176/8190 D; 8149/
  8152/8185 F.
- Determinism: dupes 8/8 AGREE (incl 7559-
  s44-alt sym-dead exotic + 7218-s43-dkey
  dead combo).

## Coords (S3.11 forge math; notable cells)
- Adopted (Q51): 7218 sb9-1-391; 8181
  sb9-4-511; 8145 sb9-0-507.
- Computed: 7242 sb9-1-394; 7156 sb9-3-
  383; 7210 sb9-1-390; 8177 sb9-0-511;
  8182 sb9-5-511 (tier step inside suf511:
  low3 4|5 = sav 93|86); 8149 sb9-4-507;
  8152 sb9-7-507 (step low3 4|7 = 59|52).
- s43-fixA pair (8177 + 8145 M-side-only
  dead) share one buffer source; 28/30
  other s43-fixA cells canonical => noted,
  not an event (contrast Q51 s42 10/10).

## Findings
- 199/210 canonical-majority (94.8%). 11
  flags, ALL classed: 5 lb-shifted
  exotics (7218-alt F; 8179-alt sav63;
  7559-dkey sav57; 7559-alt + 7435-dkey
  sym-dead); 4 M-side-only lb-clean
  (7242-dkey, 8177-fixA, 8145-fixA/alt);
  2 1B M-wobbles (7063-alt, 8156-dkey).
  ZERO unexplained contradictions.
- 7218-class RECURS with identical signa-
  ture (exotic dc3/2 + lb shift, 2nd
  sighting, new seed/build/sav24): A-
  gated exotic fire, NOT one-off. Map
  dead-value intact (D5/6 + sibs D6/6,
  dead zone solid, no new holes at +/-31).
- M-side-only class EXTENDED: Q51 instance
  was fire-preserved; Q52 shows clean-A
  fire/dead flips (4 instances, 3 cells,
  bounded minority, majority canonical).
  Mechanism: A-content gates M match in a
  C-invisible way. Bounded, not map-
  breaking.
- sav-transfer 0/11 cells (93v156, 86v149,
  52v49, 59v56, 51v48, 81v141, 55v82,
  48v75): absolute sav is forge-relative.
  BUT tier gaps preserved exactly (7|7:
  59-52, 93-86) with per-band uniform
  delta (+3/+3, -63/-63, -27/-27) and all
  d-edges aligned => map = fire/dead +
  tiers; sav constants are NOT map claims.
- Sym-dead RECURS at same cell (7435, new
  seed/build) + 7559, both lb-shifted,
  deterministic: confirmed A-gated known
  class.
- 8145 boundary flake RECURS (2/6, lb-
  clean M-side-only); 8144 D6/6 anchors
  the edge => boundary-cell edge effect.
- 8181 stable 6/6 at clean A (Q51 6/9
  fragility = A-gated; watch downgraded).
  8146 stable 6/6 (flag stayed with class,
  not cell). 6981/8153/8156 stable.
- No degenerate buffers in 2/2 random-A
  seeds (all lb byte-identical when
  clean) => degeneracy is PRNG-structure-
  specific (artifact-side), consistent
  with A-gating reading.
- Fire-exact on known-baseline cells:
  126/132 (95.5%); unknown-baseline 77/
  78 majority-canonical.

## Verdicts
| candidate | verdict | counts |
| Q51-ADOPT | ADOPTED | wholesale; corroborated (exotics/sym-dead recur in-class; 8/8 determinism) |
| 7218-CLASS | CONFIRM known-class (CLOSE Q51 OPEN) | D5/6 + 1 lb-shifted exotic fire (sav24 dc3/2); sibs +/-31 D6/6; dead->fire now precedented x2, A-gated both |
| 8181-COL | CONFIRM stable-at-clean-A | 8181 6/6; col all-fire-majority; tier step 12/12; sole flag 8177 1 M-side-only dead |
| CORRECT-7063/7838 | SPLIT: fire CONFIRM / sav-constant REFUTE | F12/12 dc2/1; sav51/81 vs 48/141 => clean sav is forge-relative, not universal |
| SAV-WATCH | CONFIRM known-class | 8179 exotic recurs (sav63, value differs from 137); 7559 2/6 both lb-shifted in-class; exotic savs are seed-snapshots |
| 8146-MSIDE | CONFIRM (cell stable; class extended) | 8146 6/6; class recurs x4 at 3 cells, now incl bounded clean-A flips |
| 8145-HOLE | CONFIRM boundary-cell | flake recurs 2/6 M-side-only lb-clean; edge 8144D6/6 intact |
| SYMDEAD | CONFIRM known-class | recurs at 7435 (same cell) + 7559; lb-shifted, deterministic |
| AUTOPSY-s42-fixA | OPEN (wall-blocked, non-map) | needs Q50 buffer bytes (forbidden); random-A forges don't degenerate => artifact-side; does not block map READY |
| S3.11-READY-GATE | CONDITIONAL-PASS (carried) | structure (fire/dead majority + tier gaps + edges) unrefuted at 2 fresh seeds; sav-constants excluded from map claims; READY = coordinator call |

- Gate reading: PASS on structure; census/
  sav point-universality REFUTED (even
  clean-dc sav is forge-relative: Q52
  0/11 transfer). S3.11 map claims MUST
  cover fire/dead + tier steps only. No
  S3.11 structural reopen; M-side-only
  scope widened (bounded flips) within
  adopted model.

## Gaps -> coordinator
- READY call with narrowed claim (fire/
  dead + tiers; no sav constants).
- 8145 recorded as boundary-flake cell
  (edge effect, not hole interior).
- Dead->fire direction precedented x2
  (Q51 sav47 + Q52 sav24, both lb-
  shifted exotic dc3/2); file under
  A-gated exotic.
- Autopsy needs main-line (Q50 bytes).
- No commits. Q52 own counts: 210 probes
  + 8 dupe-probes / 452 encodes (R-A 66;
  R-B 54; R-C 12; R-D 6; R-E 12; R-F 24;
  R-G 36; dupes 8). 0 ENCFAIL, 0 PERR.
  Flags 11 (5 lb-shifted exotic; 4 M-
  side-only lb-clean; 2 1B M-wobble).
