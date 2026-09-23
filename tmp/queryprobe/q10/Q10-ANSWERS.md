# Q10-ANSWERS — COMP-framed oracle encode legs (pack4)

Runner: queryprobe Q10. Date: 2026-09-17. No commits. Alg 0xE01 all.
Rig: oq.py (dlopen Apple libcompression). rt = roundtrip decode check.
Status: FINAL. Leg (d) done + n21 refine; (e) e5-only (rest wall-blocked);
(f) done; (g) done. All rt-ok. ZERO HUF substreams in all 26 encodes.

## Leg (d) — alleq boundary hunt (17 + 1 headroom refine)

| vec | n | sym | tag | kind | outlen | rt | notes |
|-----|---|-----|-----|------|--------|----|-------|
| d01 | 12 | 41 | 00 | RAW | 18 | ok | n+6 |
| d02 | 14 | 41 | 00 | RAW | 20 | ok | n+6 |
| d03 | 16 | 41 | 00 | RAW | 22 | ok | n+6 |
| d04 | 18 | 41 | 00 | RAW | 24 | ok | n+6 |
| d05 | 20 | 41 | 00 | RAW | 26 | ok | n+6 |
| dR | 21 | 41 | 00 | RAW | 27 | ok | headroom refine, n+6 |
| d06 | 22 | 41 | 01 | COMP | 23 | ok | FIRST COMP |
| d07 | 24 | 41 | 01 | COMP | 23 | ok | |
| d08 | 26 | 41 | 01 | COMP | 23 | ok | |
| d09 | 28 | 41 | 01 | COMP | 23 | ok | |
| d10 | 30 | 41 | 01 | COMP | 23 | ok | |
| d11 | 32 | 41 | 01 | COMP | 23 | ok | |
| d12 | 40 | 41 | 01 | COMP | 23 | ok | |
| d13 | 48 | 41 | 01 | COMP | 23 | ok | |
| d14 | 56 | 41 | 01 | COMP | 23 | ok | |
| d15 | 64 | 41 | 01 | COMP | 23 | ok | |
| d16 | 16 | 00 | 00 | RAW | 22 | ok | twin of d03 kind ✓ |
| d17 | 48 | 00 | 01 | COMP | 23 | ok | twin of d13 kind ✓ |

Verdict-d:
- N* = 22 EXACT (n=21 RAW, n=22 COMP). Grid gap closed by 1 headroom encode.
- Cmin = 23 (all alleq-COMP outlen 23, bo=12 fo=12).
- Cmin 23 > 16 => precedence A-vs-B PROVEN MOOT at container layer.
  No n<=10 input can go COMP (min COMP 23 > RAW max 16). Keep oracle
  order as-is (= A) + comment. A/B identical on all leg-d vectors
  (alleq => token REPEAT both readings) as predicted.
- Symbol controls match 0x41 twins in kind. No suite fault.
- FRAMING NOTE: size-crossover for alleq would be n+6>23 => n>=18,
  but flip is at n=22 (saves 5; n=21 would save 4 yet stays RAW).
  Framing NOT pure min-size: gate ~ savings>=5 or n>=22 floor on
  alleq path. Data for framing-rule follow-up, not a fault.

First-COMP golden (d06, n=22 alleq 0x41), 23B:
hex: 01160000000c000c0041070c49000100010001000000ff
field split: tag 01 | ds 16000000 (22) | bo 0c00 (12) | fo 0c00 (12)
 | lit-payload 41 | tok-payload 07 | len-payload 0c
 | modes 4900 (m1=1 m2=1 m3=1 m4=0: lit/tok/len REPEAT, dist RAW)
 | tc 0100 lc 0100 litc 0100 dc 0000 | END ff
replay check: tok 07 = lit0/sel-rep0/len7-esc; extra 0c=12 -> mc19 ml21;
 1 (first byte) + 21 = 22 = ds ✓. bo==fo==12: empty lane region.
d17 twin (n=48 0x00): 01300000000c000c0000072649000100010001000000ff
 (tok 07, len-extra 26=38 -> mc45 ml47; 1+47=48 ✓)
dR n=21 RAW hex: 0015000000414141414141414141414141414141414141414141ff
d16 n=16 0x00 RAW hex: 001000000000000000000000000000000000000000ff
Raw goldens: all leg-d RAW = tag00 + ds LE + verbatim + ff, outlen n+6.
Full per-vector hex: res_q10d.json in this dir.

## Leg (e) — T5-shape at scale (PARTIAL: e5 done, e1-e4+e6 blocked)

WALL: e1/e2/e3/e4/e6 need Q9-ANSWERS b1/b3 exact bytes (other round,
read-forbidden). e5 layout fully specified in-request => ran (1 encode).
e3/e4 len[44] provisions unowed (no e3/e4 encodes spent).

e5 (n=510, repeats-first: 01..07 x10 then 01..2C x10): COMP outlen 80.
modes 0x0008 (m1=0 m2=1 m3=0 m4=0: lit RAW, tok REPEAT, len RAW,
dist RAW), tc=2 lc=8 litc=44 dc=2, bo=64 fo=69, ib=1, rt=ok.
body: lits 01..2c (44B) + tok ff (REPEAT x2) + len 032522ff6b010000
 (8B) + dist 0613 (d=7, d=28+8s).
lane region [64,69): 06 02000008. payload 1B (06), idx 02000008,
 lens=[0,1,0,0,0,0,0] lane7=0. lane1 byte 06: suffix bits 0b10=2 =>
 d2=44. C=2 m=2 padbit0=bit2=1; lane1 assigned (1<distc=2) => 1
 per RULE-PAD1 ✓; hi bits 0 ✓. lane0 len 0 (slot0 sb0, no bits).
 HUF EMISSION: NO (zero HUF substreams). Rollback: n/a (none taken).
 Pads clean, no residue.
 Prediction token-spec-HUF(2): REFUTED for e5 (encoder chose 44 RAW
 lits + 2 matches; outlen 80 vs RAW 516). "Scale forces HUF" theory
 fails on matchable layouts.
hex e5 (80B):
01fe010000400045000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff032522ff6b010000061306020000080800020008002c000200ff

Verdict-e: H1 golden len[44] STILL BLOCKED (needs e3/e4 + actual HUF
emission, neither obtained). H2: e5 pads = first COMP pad bytes at
scale, CLEAN per RULE-PAD1, no stale window observed. T5-at-scale
COUNT-REPLAY golden = e5 bytes above (tc2/lc8/litc44/dc2).

## Leg (f) — periodic at scale (DONE, 4 encodes)

All COMP, rt-ok, all modes in {RAW,REPEAT} (NO HUF anywhere).

| vec | n | outlen | modes | m1m2m3m4 | tc | lc | litc | dc | bo | fo | region |
|-----|---|--------|-------|----------|----|----|------|----|----|----|--------|
| f1 ABx256 | 512 | 29 | 0208 | 0101 | 1 | 5 | 2 | 1 | 18 | 18 | EMPTY |
| f2 ABCDx128 | 512 | 32 | 0208 | 0101 | 1 | 6 | 4 | 1 | 21 | 21 | EMPTY |
| f3 00..0Fx32 | 512 | 49 | 0208 | 0101 | 1 | 6 | 16 | 1 | 33 | 38 | 5B |
| f4 A256+B256 | 512 | 25 | 0040 | 0010 | 2 | 2 | 2 | 0 | 14 | 14 | EMPTY |

bodies: f1 lits 4142 tok 7f len ffdd010000 dist 01 (d=2).
 f2 lits 41424344 tok ff len 00ffdb010000 dist 03 (d=4).
 f3 lits 00..0f tok ff len 0cffcf010000 dist 0f (sb1; lane0 byte
 02 bit0=0 => d=16 ✓). region 02 01000008: lens=[1,0,0,0,0,0,0];
 C=1 m=1 padbit0=bit1=1, assigned (0<1) => RULE-PAD1 ✓, hi 0 ✓.
 f4 lits 4142 tok-RAW 0747 len-REPEAT f6 (dc=0, no dist stream).
Tok modes at scale: REPEAT (f1,f2,f3 single-token) vs RAW (f4 two
distinct tokens 07/47). No multi-HUF-token framing seen; rollback n/a.
Prediction "container COMP all four": CONFIRMED. "tok-mode mix" data:
tok-RAW appears iff tokens differ (f4); single token => REPEAT.
hex f1 (29B): 01000200001200120041427fffdd0100000108020100050002000100ff
hex f2 (32B): 01000200001500150041424344ff00ffdb0100000308020100060004000100ff
hex f3 (49B): 010002000021002600000102030405060708090a0b0c0d0e0fff0cffcf0100000f020100000808020100060010000100ff
hex f4 (25B): 01000200000e000e0041420747f640000200020002000000ff
(full splits: res_q10f.json in this dir.)

## Leg (g) — entropy control (DONE, 3 encodes)

| vec | n | kind | outlen | rt | vs prediction |
|-----|---|------|--------|----|---------------|
| g1 00..FF x2 | 512 | COMP 285 | ok | MISS (said RAW) |
| g2 00..FF x8 | 2048 | COMP 289 | ok | MISS (said RAW) |
| g3 LCG-512 | 512 | RAW 518 verbatim | ok | HIT |

g1: modes 0208 (0101) tc1 lc2 litc256 dc1 bo269 fo274. body: lits
 00..ff + tok ff + len fcdf + dist 2f (sb5; lane0 byte 20 low5=0 =>
 d=256 ✓). region 20 01000008: C=5 m=5 padbit0=bit5=1 assigned ✓ hi 0 ✓.
g2: same shape, len fcffdf060000 (escape chain, ml~1791), d=256.
 g1/g2 = repeated-block inputs: 256 RAW lits + ONE match token. They
 are leg-(f)-family (match structure), NOT incompressible => COMP is
 size-correct (285<518, 289<2054). Controls mis-specified, not a
 framing falsification.
g3 (true entropy): RAW verbatim n+6, sha_in 396cf0b899c6. Framing
 CONFIRMED size-driven on the only true-entropy control.
Verdict-g: size-driven framing HOLDS (g3 RAW; g1/g2 COMP explained).
hex g1 (285B):
01000200000d011201000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f303132333435363738393a3b3c3d3e3f404142434445464748494a4b4c4d4e4f505152535455565758595a5b5c5d5e5f606162636465666768696a6b6c6d6e6f707172737475767778797a7b7c7d7e7f808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9fa0a1a2a3a4a5a6a7a8a9aaabacadaeafb0b1b2b3b4b5b6b7b8b9babbbcbdbebfc0c1c2c3c4c5c6c7c8c9cacbcccdcecfd0d1d2d3d4d5d6d7d8d9dadbdcdddedfe0e1e2e3e4e5e6e7e8e9eaebecedeeeff0f1f2f3f4f5f6f7f8f9fafbfcfdfefffffcdf2f200100000808020100020000010100ff
hex g2 (289B):
010008000011011601000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f303132333435363738393a3b3c3d3e3f404142434445464748494a4b4c4d4e4f505152535455565758595a5b5c5d5e5f606162636465666768696a6b6c6d6e6f707172737475767778797a7b7c7d7e7f808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9fa0a1a2a3a4a5a6a7a8a9aaabacadaeafb0b1b2b3b4b5b6b7b8b9babbbcbdbebfc0c1c2c3c4c5c6c7c8c9cacbcccdcecfd0d1d2d3d4d5d6d7d8d9dadbdcdddedfe0e1e2e3e4e5e6e7e8e9eaebecedeeeff0f1f2f3f4f5f6f7f8f9fafbfcfdfefffffcffdf0600002f200100000808020100060000010100ff
g3 RAW: tag00 + ds 00020000 + 512 LCG bytes + ff (verbatim; bytes in
res_q10g.json).

## Budget

Used: 17 (d) + 1 (n21 refine) + 1 (e5) + 4 (f) + 3 (g) = 26 / 60.
Unspent: e1-e4,e6 (5) + len[44]x2 provisions held for Q9-read grant.

## Final verdicts

- N* = 22 EXACT. Cmin = 23 > 16 => precedence PROVEN MOOT at
  container layer. First-COMP golden: d06 bytes (§leg d).
- Framing NOT pure min-size on alleq path (n=21 saves-4 stays RAW;
  flip at saves-5). Follow-up owns the gate rule.
- HUF emission: NONE in 26 encodes. e5 refutes "T5-at-scale forces
  HUF" for matchable layouts (44 RAW lits + 2 matches wins).
  H1 golden len[44]: STILL BLOCKED. H2: pads clean (RULE-PAD1 ✓,
  zero-hi ✓) in e5/f3/g1/g2; no stale window, no rollback residue.
- Tok-mode-at-scale: single-token => REPEAT; distinct tokens => RAW
  (f4 07/47). No HUF token framing seen.
- Size-driven framing HOLDS (g3 RAW; g1/g2 COMP = match structure,
  controls mis-specified as incompressible).
- GAPS: (1) e1-e4,e6 + len[44]x2 provisions need Q9 b1/b3 (wall);
  (2) no HUF vector exists yet => H1/H2-rollback still unpinned;
  forcing HUF needs low-match high-u content (Q9-b1 x-k may still
  match like e5 did — predict e1-e4 COMP-via-matches, HUF unlikely).
