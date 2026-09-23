# U34-Q42-LOG — Q42-SUFFIXFORMULA (query-probe hunter)

## Inputs
- oq.py: READ (fixed rig, encode-only oracle).
- SPECFINAL-v8.md S3.11: READ (L380-457 zone). Formula: d=(8<<sb)+low3+8*suffix-7,
  sb=sym>>3, low3=sym&7, suffix=lane i%8 LSB-first batch-16; sb0 no-suffix 1..8.
  Status: PROVEN mod R-011 (OPEN: sb0-HUFFMAN + unaligned-sb3).
- U34-Q41-LOG.md: ABSENT (2 attempts) — proceeding WITHOUT, noted.
- MAILBOX tail: READ (#111/R59/Q38-pool/v7/Q40/u34 scopes; #107 G21-80/20; no Q42
  guidance; nothing contradicts this probe).

## Candidates
- C-v8: v8 S3.11 formula + LSB-first batch-16 suffix.
- F-RE (brief hypothesis): distance=(8<<suffix_bits)+low3+8*suffix-7,
  suffix_bits=sym>>3, low3=sym&7, suffix=lane_window mod 2^suffix_bits.
- EQUIVALENCE (algebraic, pre-oracle): F-RE ≡ C-v8 as distance mapping.
  (8<<sb) identical; low3+8*suffix-7 identical; suffix ranges identical
  (suffix in [0,2^sb) both). ONLY possible divergence: suffix bit-extraction
  order (LSB-first batch-16 vs lane_window mod 2^sb) — same value if window
  read LSB-first; permuted suffix<->distance assignment if MSB-first.
  Both orders yield IDENTICAL encodable-distance SETS (suffix still covers
  all 0..2^sb-1). Encoder-only oracle (olen only) CANNOT discriminate order.
  Discriminating vs gapped/offset/stride alternatives: YES via coverage.

## CORRECTED bands (flush-1 had sb7+ edges wrong; formula base=(8<<sb)-7,
## end=(16<<sb)-8): sb0:1-8, sb1:9-24, sb2:25-56, sb3:57-120, sb4:121-248,
## sb5:249-504, sb6:505-1016, sb7:1017-2040, sb8:2041-4088, sb9:4089-8184,
## sb10:8185-16376, sb11:16377-32760. (v8 text states only sb0 1..8 + formula;
## no v8 contradiction — my skeleton arithmetic was wrong, fixed here.)

## Method (all on 0xE05 unless noted; fire = dc_test>dc_ctrl OR sav>=2,
## sav = olen_ctrl-olen_test; dc from oq.parse_comp; COMP forced via 256B
## periodic prefix (PRE) or 512B periodic tail (TAILCOMP); small inputs go RAW
## so framing-forcing was required; minlen measured = 3)
- P0 alg select (8): 0xE00 periodic512->304 dc=0 (no matches, lane-out, N/A);
  0xE01/0xE05/0xE09 ->49 dc=1. Chose 0xE05 (e5 pinned shape).
- P1 minlen (30): L=2 no-fire; L>=3 fire. MINLEN=3.
- P2 d=1..15 (30): ALL FIRE, dc 2/1, isolated-d construction (L=2d+2).
- P3 d=16..300 (570): ALL FIRE, 285/285, zero failures. sav hist: 12x202,
  13x3, 16x80. True band edges both-sides-fired: 8/9,24/25,56/57,120/121,
  248/249 (sb0..sb5 edges PINNED).
- P4/HUNT (68): edges 249,250,504,505,1016,1017 fire; interior 2032,2033,
  4064,4065,4090,4095,4096,4097,5000,6000 fire; 7000 FAIL; 7900 FIRE;
  7936,8000,8160,8161,16336,16337,32688 FAIL; sav-16 window ~d180..250
  seed-stable, SPANS 248/249 edge -> framing cost, not band-driven (gap F1).
  XSHAPE: 0xE01/0xE09 byte-identical olens to 0xE05 at d=9,57,121.
- BISECT (20): 4090-4097,5000,6000 fire; 7000 fail; 7900 fire; 7936,8000 fail.
- RESEED/TAILCOMP (20): 7000 fails 6/6 seeds PRE + 1/1 TAILCOMP (positional
  ruled OUT); 8160/8161 fail TAILCOMP in-block (pos2<8192); 9000 (sb10!)
  FIRES sav=152 stable (dc 2/1; magnitude unexplained, gap F2).
- HOLEMAP+LAST (24): 6992✗ 6993✓ 6994✗ 6996✗ 6999✗ 7000✗ 7001✗ (6993 lone
  fire: sym72/suf363 fires; same suf363 sym73/75/78/79 fail; same sym72
  suf364 fails -> JOINT (sym,suffix) dependence, not sym- nor suffix-only);
  8159✗ 8168✗ 8176✗; 9000-newseed ✓ sav152.
- TOTAL: 800/800 encodes (8+30+630+68+20+20+18+6).

## Results: hole table (sb9 base 4089; d = 4089+low3+8*suffix)
- CONFIRMED holes (multi-seed or multi-construction): 6992 (s79/362),
  6994 (s73/363), 6996 (s75/363), 6999 (s78/363), 7000 (s79/363, 7 seeds,
  2 constr), 7001 (s72/364), 8159 (s78/508), 8160 (s79/508, 2 constr),
  8161 (s72/509, 2 constr), 8168 (s79/509), 8176 (s79/510).
- SINGLE-LEG (PRE only, pos2>=8192; positional split at 8192 NOT ruled out
  for these alone, but 9000-fire at pos2=9000 kills hard-split theory):
  7936, 8000, 16336, 16337, 32688.
- Hypothesis H-FF for decode lanes: holes may be packed-bit patterns hitting
  a reserved marker (e.g., lane byte 0xFF); joint (sym,suffix) dependence
  fits bit-pattern breakage, not sym- or suffix-only bans. UNTESTED here.

## Verdicts
- C-v8 band-structure (edges/tiling where testable): CONFIRM. Legs: full
  1..300 (dc+olen), sb0..sb6 edges pinned both sides, sb7/8/9 interior +
  sb5/6 edges + sb10 point(9000) fire; xshape e01/e09 identical.
- C-v8 full-tiling (every d encodable): REFUTE. 11 confirmed holes sb9
  (6992..7001 cluster incl lone-fire 6993; 8159..8176 cluster).
- F-RE: SAME AS C-v8 (algebraically identical mapping; verdict EARNED via
  the same 800 oracle legs, not brief authority): structure-CONFIRM,
  tiling-REFUTE.
- Decoder-mapping reading (decoder implements formula exactly; encoder
  avoids holes): UNTESTED — encoder-side oracle cannot reach it; needs
  decode-oracle blobs with crafted (sym,suffix). Decode-lane gap D1.
- Suffix bit-order LSB-first vs MSB: UNTESTED — provably oracle-blind
  (identical distance sets either order).
- R-011 sb0-HUFFMAN: coverage 1..8 CONFIRM; huffman detail UNTESTED.
  R-011 unaligned-sb3: UNTESTED (alignment unobservable via encoder).
- S3.11 standing: formula HOLDS as band-structure; sb9 HOLES are NEW
  (not in v8 S3.11 as read; not covered by R-011) -> dealer/decoder followup.
- Gaps: true edges 2040/2041, 4088/4089, 8184/8185 untested (budget);
  hole census incomplete (points only, ~6994..7900 and 8177..9000 unmapped);
  H-FF untested (D1); F1 sav-16 window mechanism (framing lane); F2
  d=9000 sav=152 mechanism; sb10/11 beyond 9000 untested; 0xE00 N/A.
- No commits. Q41 absent noted. F-RE earned its verdict via oracle.
