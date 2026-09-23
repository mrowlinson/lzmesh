# U34-Q54-LOG — G8-H3 LEG-2: sav-value skew sweep (Q53 follow-up)

## Inputs (READ-ALLOW only)
- Q53 log: READ. Verdicts ADOPTED WHOLESALE
  (fire/dead = length-invariant; MID==LONG
  exact; SHORT gate-flip channel).
- oq.py: READ + RAN (encode + parse_comp
  only, alg 0xE05).
- SPECFINAL-v12 §§S6-S7: READ. S7.3
  economic floors + S6.7 truelen-indexed
  filter + S6.6 far-window scale =
  motivation: is the SAV VALUE (not just
  fire/dead) length-invariant? Rest NOT
  used.
- Nothing else read. No commits.

## Candidates (Q54 scope)
- Q53-ADOPT: adopt Q53 verdicts wholesale.
- SAV-MIDLONG: null = sav value exact
  MID==LONG per probe.
- SAV-SHORTDRIFT: SHORT sav systematically
  below MID (drift, not noise).
- SAV-NOUNIVERSAL: sav value NOT invariant
  across all 3 tiers (refute invariance).
- SAV-TIERSTEP: 8181|8182 sav gap direction
  preserved all tiers.
- SAV-EXOTIC: exotic sav recurs cross-tier
  with same dc3 signature.
- SAV-DEADZERO: dead sav==0 all tiers.
- SAV-UNIFORM: within (cell,tier), sav
  constant across seed/build (normal fire).
- SAV-XFORGE: MID sav constants reproduce
  Q53's under independent re-derivation.

## Method (0xE05, fire = dc_M>dc_C OR sav>=2)
- Forge per Q53 §Method (re-derived, NO
  Q52/Q50 bytes): M = A+B+tail, C = A+Bc+
  tail, B = A[:16], Bc = B^0x5A; dkey/
  alt = sha256-counter(seed,d,stream);
  fixA = per-seed buf[:d]; sav =
  len(enc_C)-len(enc_M); dc via
  parse_comp; RAW (parse N/A): fire by
  sav>=2.
- Tiers vary TAIL ONLY (A/B/Bc byte-
  identical across tiers per seed/build/
  d): SHORT = ABx16 (32B), MID = ABx256
  (512B), LONG = ABx2048 (4096B).
- 12 fixed d (Q53 set: 7063/7156/7218/
  7242/7435/7559/7838/8145/8146/8149/
  8181/8182) x 3 tiers x seeds s45/s46
  x builds dkey/fixA/alt = 216 probes.
- Recording: tagM/tagC + lenM/lenC + sav
  + dcM/dcC + fire per probe.

## Batches (216 probes / 456 encodes;
## quota >=400 MET; 0 ENCFAIL)
- R-A MAIN: 216 probes / 432 encodes.
  MID+LONG 144/144 C/C parsed (all
  single-block). SHORT 72/72 asymmetric
  (65 M-COMP/C-RAW + 7 R/R), same
  TIER-1 gate-flip channel as Q53.
- R-B DUPES: 6 probes / 24 encodes,
  6/6 byte-identical AGREE, 0 splits
  (determinism holds incl SHORT
  C-RAW + R/R rows).

## Findings
- SAV VALUE TABLE (normal-fire sav by
  cell x tier; exotic/dead excepted):
  cell | SHORT | MID | LONG
  7063 | 14 | 51 | 51
  7156 | 16 | 74 | 74
  7242 | 16 | 75 | 75
  7435 | 13 | 55 | 55
  7559 | 10 | 48 | 48
  7838 | 14 | 81 | 81
  8145 | 12 | 59 | 59
  8146 | 13 | 59 | 59
  8149 | 16 | 59 | 59
  8181 | 16 | 93 | 93
  8182 | 10 | 86 | 86
- MID==LONG EXACT on value: 72/72
  probe-pairs identical on (tagM,tagC,
  lenM,lenC,sav,dcM,dcC). Zero drift
  MID->LONG over +3.5KB tail: sav is
  length-invariant in the COMP/COMP
  regime.
- SHORT DRIFT universal: 65/65 firing
  combos sav_SHORT < sav_MID, no
  exceptions, no overlap (SHORT 7-16
  vs MID 48-93). Every cell drops to
  ~1/4-1/5 of its MID value through
  the M-COMP/C-RAW channel.
- Dead value invariant: dead sav==0
  all tiers, 21/21 (7 combos x 3:
  SHORT R/R byte-equal <=> MID/LONG
  dc1/1 sav0, same combos).
- Exotics recur, value drifts: 2
  combos dcM3 all tiers with lb-shift
  both regimes: (a) sav 11|63|63
  dc3/RAW|3/2|3/2; (b) sav 7|81|81
  dc3/RAW|3/2|3/2. Signature stable,
  value tier-relative like normals.
- Tier step preserved: 8181|8182 =
  16|10, 93|86, 93|86 (gap 6/7/7,
  same direction 3/3).
- Within (cell,tier) sav constant:
  189/189 normal-fire probes carry
  the cell-tier sav exactly (all 6
  seed/build combos agree per cell;
  only exotic/dead rows deviate).
- X-forge reproduction: all 9 MID sav
  constants (51/74/75/55/48/81/59/
  93/86) match Q53 EXACTLY under
  independent forge re-derivation.
  Sav constants = cell geometry,
  robust across forge instantiations.
- Fire/dead corroborates Q53 verdict
  class: 216/216 probe-level agree
  across tiers in own sweep (65/72
  each tier). Per-combo addresses
  differ from Q53 (own dead: 7218x5+
  8145x2; own exotics at 7218+8149
  vs Q53's 7063+7156; own 7242 6/6
  vs Q53 5/6) — forge-byte-sensitive
  addresses, verdict-class stable.
  NO relitigation: Q53 verdicts stand
  as adopted; own sweep is independent
  corroboration of the invariance
  class only.
- Fire sav floor per tier: SHORT 7,
  MID 48, LONG 48 (Q53's near-line
  SHORT floor corroborated: min fire
  sav7 = exotic row).
- S6/S7 reading: MID->LONG zero drift
  over 7.5K-12.3K (S6.6 decay lives
  at 48M+ scale; S6.7 filter cuts at
  shorter truelen; S7.3 floors stable).
  SHORT drift = TIER-1 gate-channel
  effect (C-RAW economics), not a
  distance-scale effect: take-decision
  invariant, sav value tier-relative.

## Verdicts
| candidate | verdict | counts |
| Q53-ADOPT | ADOPTED | wholesale; own sweep corroborates invariance class (216/216 x-tier fire agree) |
| SAV-MIDLONG | CONFIRM exact | 72/72 probe-pairs byte-identical all recorded fields |
| SAV-SHORTDRIFT | CONFIRM drift | 65/65 firing combos sav_SHORT<sav_MID; ranges 7-16 vs 48-93, no overlap |
| SAV-NOUNIVERSAL | CONFIRM no-universal | sav value tier-relative (SHORT~=1/4-1/5 MID); no sav universal across length |
| SAV-TIERSTEP | CONFIRM preserved | 8181\|8182 gap same direction 3/3 tiers (16\|10, 93\|86, 93\|86) |
| SAV-EXOTIC | CONFIRM | 2/2 exotics recur all tiers, dc3 signature stable, sav 11\|63\|63 + 7\|81\|81 |
| SAV-DEADZERO | CONFIRM | dead sav==0, 21/21 (7 combos x 3 tiers) |
| SAV-UNIFORM | CONFIRM | 189/189 normal-fire probes carry cell-tier sav across seed/build |
| SAV-XFORGE | CONFIRM | 9/9 MID sav constants match Q53 exactly, independent re-derivation |

- Gate reading: G8-generalization leg-2
  PASS with refinement: sav VALUE is
  length-invariant inside the COMP/COMP
  regime (MID==LONG exact) and tier-
  relative across the TIER-1 gate flip
  (SHORT drift universal, dead stays 0).
  Rule: fire/dead + tier steps + sav
  constants transfer across length at
  fixed d ONLY within gate regime; cross-
  regime, transfer the DECISION, scale
  the value. H3 leg (boundary-hold:
  dead-zero + exotic-signature stable)
  corroborated on values as well as map.

## Gaps -> coordinator
- Exotic/dead (seed,build) ADDRESSES are
  forge-byte-sensitive (own vs Q53 differ
  at same seeds): address-level claims
  need byte-pinned forge; verdict-class
  claims replicate.
- SHORT sav floor (min 7) still nearer
  sav>=2 line than MID (min 48): shorter
  tier (tail x4?) could press gate-flip
  boundary; not run (carried Q53 gap).
- Sweep caps ~12.3K single-block; multi-
  block tiers untested (carried Q53 gap).
- No commits. Q54 own counts: 216 probes
  / 456 encodes (R-A 432; R-B 24).
  0 ENCFAIL. 6/6 dupes AGREE.
