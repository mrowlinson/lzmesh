# U34-Q43-LOG — Q43-ALTILING (alternate tiling/window aftermath)

## Inputs (READ-ALLOW only)
- Q42 log: READ. Verdicts ADOPTED WHOLESALE (table below). Q42 data: 800/800
  encodes, bands sb0:1-8,sb1:9-24,sb2:25-56,sb3:57-120,sb4:121-248,sb5:249-504,
  sb6:505-1016,sb7:1017-2040,sb8:2041-4088,sb9:4089-8184,sb10:8185-16376,
  sb11:16377-32760; minlen 3; 11 confirmed sb9 holes + 6993 lone-fire.
- oq.py: READ + RAN (encode + parse_comp only, alg 0xE05 unless noted).
- SPECFINAL-v12 §§S3.9-S3.11: READ (formula d=(8<<sb)+low3+8*suffix-7,
  sym=(sb<<3)|low3, suffix lane i%8 LSB-first batch-16, sb0 no-suffix;
  sb inverse + d_max per Q32; R-011 sb0-HUFFMAN + unaligned-sb3 OPEN).
  Rest of spec NOT used. Nothing else read. No commits.

## Q42 adoption (wholesale, not re-litigated)
- Structure-CONFIRM (band edges/tiling where testable) + tiling-REFUTE
  (sb9 holes) for C-v8 AND F-RE (algebraically identical mapping): ADOPTED.
- 9000-fire (sb10, pos2=9000, kills hard-8192-split): ADOPTED as leg.
- Decoder-mapping reading UNTESTED / bit-order UNTESTED(blind) / R-011 items
  UNTESTED / F1,F2 gaps: ADOPTED as standing gaps.
- Q42 hole TABLE (binary per-d): data ADOPTED as observed fails; INTERP
  REFINED by Q43 mobility (§MOB): holes have DEPTH (fail-rate over seeds),
  not binary state. Q42's 6993-fire + Q43's 6993-0/3 coexist = marginality.

## Candidates
COVERAGE-CHANGING (encoder-testable):
- O-UP: band-start d unencodable (9,25,...,2041,4089,8185). O-DN: band-end
  d unencodable (8,24,...,2040,4088,8184). H-OFF0: v8 edges exact.
- G-SYM: fixed sym-row ban (sb9 syms 72..79). G-SUF363: fixed suffix ban.
  G-ROW509/364/363: fixed full-suffix-row bans. G-PER8: low3/stride-8 ban.
- S-STRIDE2/S-STRIDE4: even-suffix-only / quarter-coverage restriction.
- W-8K-HARD: pos2>=8192 blocks. W-8K-SOFT: d>=8192 region degraded.
- H-FF0: reserved-marker 0xFF specifically. H-FFC: context/alignment-
  dependent bit-pattern breakage class (Q42 H-FF generalized).
COVERAGE-PRESERVING (provably encoder-blind, D1-only, no legs spent):
- P-STRIDE35 (prime stride 3/5/7 over 8 lanes = permutation), P-WINOFF
  (window bit-offset), P-WINGAP (noncontiguous full-range window),
  P-MSB (MSB-first order, cf Q42). Blindness: any fixed full-range
  selection/permutation of sb window bits keeps suffix range 0..2^sb-1,
  identical encodable SETS => encoder-only oracle cannot discriminate.
  Algebraic, same class as Q42 bit-order proof.

## Method (0xE05, fire = dc_t>dc_c OR sav>=2, sav=oc-ot, dc via parse_comp)
- PRE: 256B periodic (ABCD) + A(d random bytes, seed) + B(=A[:16]);
  ctrl = same with Bc=B^0x5A. pos2=256+d. TAILCOMP: A+B+512B periodic;
  pos2=d (in-block legs for d>=7900). L=16 (>>minlen 3).
- Smoke: periodic512 E00->175 dc0 / E01,E05,E09->32 dc1 (matches Q42 P0
  shape; E00 lane-out N/A as Q42). All 446/446 probe encodes COMP
  (tag 01/01 both legs) => framing forcing 100%.
- RIG VALIDATION: CAL-GOOD 8/8 fire (9,57,121,249 x seeds1,2, sav 3..14,
  dc 2/1); CAL-HOLE 7000 0/2 (dc 1/1 sav 0). Rig reproduces Q42 on ALL
  non-marginal points. Divergences ONLY marginal => finding, not rig error.

## Batches (223 probes x2 = 446 encodes; fire=n/N probes)
- CAL-GOOD 8/8, CAL-HOLE 0/2, CAL-LONE(6993 s1,2) 0/2 (!! Q42 fired it).
- EDGE-PAIR 20/20: 504/505,1016/1017,2040/2041,4088/4089,8184/8185 all
  both-sides-fire, seeds1,2 (tail for 818x). EDGE-NB 12/12 (2038/39/42/43,
  4086/87/90/91, 8182/83/86/87). EDGE-SEED3 6/6 (2040/41,4088/89,8184/85).
  EDGE total 38/38. True edges now both-sides-pinned thru sb10 (8184/8185).
- EDGE-SB10 0/4: 8192 (s87/suf0) + 8200 (s87/suf1) fail s1,2. sb10 mixed
  from row 0 (8185=s80/suf0 FIRES). NOTE pos2=d>=8192 confound; hard-
  positional excluded by adopted 9000-fire; soft-8192 OPEN (8188..91 gap).
- GAP-CLUS 1/26: 6992..7001 x s1,2,3 (minus 4 CAL dups). Sole fire 6996-s3
  (dc 3/2 sav 13). With CAL: cluster = 1/30. 6993 0/3 here vs Q42 fire.
- GAP-ROW9a 4/14: 6985..6988 FIRE (s362/low3 0..3); 6989..6991 FAIL;
  7002..7008 FAIL. Boundary INSIDE row 362 at low3 3/4 (6988 s75 | 6989 s76).
- GAP-ROW9b 6/24 (TAIL in-block): 8153..8157 FIRE (s508/low3 0..4);
  8158..8171 FAIL except 8172 FIRES lone (s75/suf510, dc 3/2 sav 59);
  8173..8176 FAIL. Boundary inside row 508 at low3 4/5 (8157 s76|8158 s77).
- GAP-PER8 5/15 (low3=7 line, PRE): fires 7016,7040,7072,7096,7128 =
  suf 365,368,372,375,379 (spacing 3,4,3,4; parity odd,even,even,odd,odd;
  mod4 1,0,0,3,3). Expectation 15/15 WRONG: region hole-ridden, escapes
  irregular. Fixed-low3 alternation stands as discriminator.
- STR-DENSE 80/80: 1100..1179 consecutive (sb7 suf ~10..19), sav 10, dc 2/1.
- STR-W8K 0/8: 8159,8160,8161,8168 x s2,3 TAIL in-block all fail.
- STR-W8K-POS 0/2: 8100 (s75/suf501) FAILS s1,2 in-block. Positive control
  FAILED => hole field covers 8100 (extends Q42 7936/8000 single-legs).
- GRAND: 223 probes, 446 encodes, 142 fires. 446>=400 quota MET.

## Hole-field map (NEW census; (sym,suf) via d=4089+low3+8*suf sb9)
- Zone A: >=6989..>=7008 open both ends below/above (6988 clean, 7008 dead;
  7009..7015 GAP). Interior: 1/30 fire (6996-s3). Q42 pts consistent
  (6992,6994,6996,6999,7000,7001 fail multi-seed; 6993 marginal).
- Zone A tail: 7016..7128 patchy 5/15 along low3-7 (suf 365..379).
  7129..7900 GAP (Q42 gap persists). Q42: 7900 fires, 7936/8000 fail(sl).
- Zone B: 8100 dead (NEW, in-block); 8153..8157 clean pocket; 8158..8176
  dead except 8172-lone; 8177..8181 GAP; 8182..8187 clean (incl sb10 8185).
- sb10: 8185 clean, 8192/8200 dead (pos-confounded), 9000 clean (adopted).
- sb0..sb8: CLEAN everywhere tested (Q42 1..300 + Q43 38/38 edges + 80/80
  dense). Onset of field: sb9 interior ~suf 362, NOT at sb9 start (4089..91
  clean) => onset is suffix-pattern-driven, not band-driven.

## MOB: lone-fire mobility (HEADLINE finding)
- Lone fires MOVE with seed/construction: 6993 fires Q42, 0/3 here;
  6996 fails Q42, fires s=3 here (0/2 other seeds); 8172 fires s=1 here.
- Length argument: sav 13/59-scale fires need ~14+ byte matches; longest
  accidental repeat in 7KB random ~3-4B (P(6+B)~0). Only the planted B
  (16 exact bytes at d) supplies long-match material; both lone fires
  show planted signature Ddc=+1 (3/2 over noisier bg). => distance d
  USED by encoder in firing seeds => LEGALITY IS CONTENT/
  CONTEXT-DEPENDENT. (6996-s3 sav 13 vs baseline 9-10 = F1-class framing
  wobble, cf Q42 F1 sav-16 window; signature Ddc=+1 intact.)
- Consequence: fixed (sym,suffix)-ban models DEAD; holes = high-fail-rate
  REGIONS with ragged sub-row edges + marginal interior points; per-d
  fail-rate is the measurand (7000: 0/10 deep; 6993/6996/8172: marginal).
- D1 design impact: forged (sym,suffix) blobs MUST vary packing alignment
  (shifting compressible prefixes); fixed-alignment forge can miss
  alignment-dependent breaks.

## Verdicts (Q43 legs + adopted Q42 where noted)
- H-OFF0 (v8 edges exact thru sb10): CONFIRM (38/38 EDGE, 2-3 seeds/pair).
- O-UP / O-DN (offset gaps at starts/ends): REFUTE (same 38/38).
- G-SYM (fixed sym ban): REFUTE (same syms 72..75 fire 6985..88, new row).
- G-SUF363 (fixed suffix ban): REFUTE (6996-s3 fires suf363; +Q42 6993).
- G-ROW363: REFUTE-as-fixed (6996-s3 existence); high-fail-rate CONFIRMED.
- G-ROW364: OPEN (0/10: 7001 0/3 + 7002..08 0/1; single-seed mostly).
- G-ROW509: OPEN (0/12 all cells fail s1 + 2 cells x s2,3; consistent with
  ban OR deep zone; mobility precedent forbids fixed-ban CONFIRM).
- G-ROW508/510/362 partial: fixed-ban REFUTED (sub-row fire/fail split).
- G-PER8 (low3/stride-8 fixed): REFUTE (5/15 alternation fixed-low3).
- S-STRIDE2: REFUTE (80/80 dense sb7; both suf parities fire sb9).
- S-STRIDE4: REFUTE (80/80; all mod4 residues fire sb9 PER8 line).
- W-8K-HARD: REFUTE (adopted Q42 9000-fire; Q43 has no pos2>=8192 fire of
  its own — attribution honest).
- W-8K-SOFT monotonic: REFUTE (8185..87 + adopted 9000 fire above dead
  8192/8200/8100). Residual 8192-boundary interaction: OPEN (8188..91 gap).
- H-FF0 (0xFF specifically): OPEN (value untestable encoder-side).
- H-FFC (context-dependent bit-pattern class): SUPPORTED (upgraded from
  Q42 UNTESTED): moving lone fires + ragged sub-row edges + irregular
  3,4,3,4 escapes + non-modular texture. Mechanism still needs D1.
- P-STRIDE35 / P-WINOFF / P-WINGAP / P-MSB: OPEN, encoder-blind by
  coverage-preservation proof (no legs spent, none can discriminate).
- F-RE + C-v8: structure-CONFIRM EXTENDED (thru sb10 edge 8184/8185);
  tiling-REFUTE EXTENDED (two clusters => patchy sb9+ field). Q42 ADOPTED.
- R-011 (sb0-HUFFMAN detail, unaligned-sb3): still UNTESTED/OPEN.
- S3.11 standing: formula HOLDS as band-structure thru sb10 edge; hole
  FIELD sb9+ (extensive, irregular, content-dependent) is NEW vs v8/v12
  text as read (not in S3.11, not covered by R-011) => dealer/D1 followup.

## Gaps -> Q44 candidates
- 8188..8191 (suf0 row rest; 8192-boundary test); 7009..7015 (zone-A top);
  7129..7900 census; 8177..8181; 7936/8000/16336/32688 reseed (Q42 sl);
  sb10/11 interior census; sb6/sb8 deep-interior stride legs (edges only
  so far); multi-seed/cell rows 364/509/510 fixity; hole-depth seeding
  (fail-rate/d, e.g. is 7000 0/20?); H-FFC mechanism = D1 decode-oracle
  with alignment sweep; F3 (NEW, cosmetic): TAIL-olen plateaus (ot
  d-independent within fire/fail groups, sav 49/149 cascades) unexplained.
- True edges remaining unpinned: 16376/16377, 32760/top.
- No commits. Q43 own counts: 223 probes / 446 encodes (quota >=400 MET).
