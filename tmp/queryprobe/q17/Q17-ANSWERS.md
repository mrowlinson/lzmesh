# Q17-ANSWERS — u34-held-lift probes: 43B-bounds + CERT/NCAP-scale goldens + 1B-axis2

Rig: oq.py dlopen Apple libcompression, alg 0xE01 all, rt=verdict roundtrip.
Wall: sibling ONLY (U34-VERIFY-R1 + Q16-REQUEST/ANSWERS/run_q16.py +
MAILBOX tail #98). No LZMESH/ contact. No tmp/u34 vec/gold reads
(scales cited ex VERIFY text only). No commits.
KEY RULE: every leg files INPUT bytes alongside OUTPUT (full hex in
res_q17_{x,y,z}.json; compacted by recipe-notation for 510B+ inputs).
Status: FINAL — all 3 probe legs x/y/z done; gaps recorded (0 encodes).

## Budget
Used: 26 encodes / 30 (13 vecs x2; determinism x1 + rerun-hash x1 each,
all reruns byte-ident). Headroom 4.

## Leg (x) — 43B-bounds widening — DONE (NOT FOUND in-wall)

C[:n], n in {32,34,36,38,48,50}. Combined in-wall searched set now
{32,34,36,38} + {40..46} (Q16) + {48,50}. No vector yields outlen or
body 43B (max out=31, max body=10). Verdict: (x) DONE. 43B-linkage
NOT present in-wall over the searched set; parent-owed cite stands.
Two findings: (a) n<=38 evens take a 30B/lc=1 shape (third member of
the 30B family: g43 is 30B/lc=2, x32-38 are 30B/lc=1 — same modes
0x0248/m=0111/tc=1/litc=7/dc=1/bo=fo=19/body=9B, lc differs);
(b) the 31B-neighbor body byte pins to byte=n-40 exactly across Q16+Q17
(g40..g46: 00/01/02/04/05/06; x48/x50: 08/0a). Shape boundary on the
even side lies between n=38 (30B) and n=40 (31B). x32-38 body byte
f7/f9/fb/fd tracks n (+2 per +2n).

x32: n=32 u=7 tag=01 COMP out=30 modes=0x0248 m=0111 tc=1 lc=1
litc=7 dc=1 bo=19 fo=19 body=9B rt-ok rerun-ident
sha256=21342cfca3894afe46e681a16782bcbe7c610ab8b087c84178e32b047cc4d0bd
IN_HEX[32B]: 0102030405060701020304050607010203040506070102030405060701020304
OUT_HEX[30B]: 01200000001300130001020304050607f7030648020100010007000100ff
x34: n=34 u=7 tag=01 COMP out=30 modes=0x0248 m=0111 tc=1 lc=1
litc=7 dc=1 bo=19 fo=19 body=9B rt-ok rerun-ident
sha256=7355d38c87d220a22da77f79708de5b726eb6c76f9f110e74a368bab5f48dac6
IN_HEX[34B]: 01020304050607010203040506070102030405060701020304050607010203040506
OUT_HEX[30B]: 01220000001300130001020304050607f9030648020100010007000100ff
x36: n=36 u=7 tag=01 COMP out=30 modes=0x0248 m=0111 tc=1 lc=1
litc=7 dc=1 bo=19 fo=19 body=9B rt-ok rerun-ident
sha256=f3ce67aae5641d5c0e4b2954a68ae941cae2018f0ffb7cb7cbf1eb77f2308287
IN_HEX[36B]: 010203040506070102030405060701020304050607010203040506070102030405060701
OUT_HEX[30B]: 01240000001300130001020304050607fb030648020100010007000100ff
x38: n=38 u=7 tag=01 COMP out=30 modes=0x0248 m=0111 tc=1 lc=1
litc=7 dc=1 bo=19 fo=19 body=9B rt-ok rerun-ident
sha256=0de4edbe5747646e2c57f58d7fba732ea7e5200e48e1d79c8cfec1427cdd3e91
IN_HEX[38B]: 0102030405060701020304050607010203040506070102030405060701020304050607010203
OUT_HEX[30B]: 01260000001300130001020304050607fd030648020100010007000100ff
x48: n=48 u=7 tag=01 COMP out=31 modes=0x0208 m=0101 tc=1 lc=2
litc=7 dc=1 bo=20 fo=20 body=10B rt-ok rerun-ident
sha256=4982ad7d63ed6e53acaaf6c7265aee30bc577e0d07ab2b4358363f9a80a006fe
IN_HEX[48B]: 010203040506070102030405060701020304050607010203040506070102030405060701020304050607010203040506
OUT_HEX[31B]: 01300000001400140001020304050607ff03080608020100020007000100ff
x50: n=50 u=7 tag=01 COMP out=31 modes=0x0208 m=0101 tc=1 lc=2
litc=7 dc=1 bo=20 fo=20 body=10B rt-ok rerun-ident
sha256=ae010f15bdf05e7249f4a9e54a496813d9b22f12b45bac5374b269532fdb1ed8
IN_HEX[50B]: 0102030405060701020304050607010203040506070102030405060701020304050607010203040506070102030405060701
OUT_HEX[31B]: 01320000001400140001020304050607ff030a0608020100020007000100ff

## Leg (y) — CERT-COMP/NCAP scale goldens — DONE (all COMP single-block)

CT(n) C-tiled, u=44 all. All 5 vectors COMP, single block
(multi=False, end_ok=True), uniform modes 0x0490 m=0222. NO
block-split at 4096/4097 or 65536 for CT inputs; ds echoes n exactly.
y4096->y4097 is linear (+1B out, +1 lc/litc/bo/fo, tc/dc steady) —
same linear-response class as Q16 w0->w1. y5000 (168B) + y65000 (787B)
are nonempty-COMP existence pins vs VERIFY-G3 0-byte golds at those
scales (ANALOG inputs — never u34 vec reads — NOT cross-legs).
dc==tc at y5000/y65000/y65536 (38/510/514); y4096/y4097 dc=tc-1.
Ratios: 4096->162 (25x), 65536->795 (82x).

y4096: n=4096 u=44 tag=01 COMP out=162 modes=0x0490 m=0222 tc=32 lc=57
litc=46 dc=31 bo=55 fo=151 body=141B blklen=161 end_ok rt-ok rerun-ident
sha256=673f193f9767d3414ac51aafb67e6e09da3c5b44ea92729e81fa2c97e15430d8
IN_HEX[4096B]: CT(4096) (full: res_q17_y.json y4096.in_hex)
OUT_HEX[162B]: head 0100100000370097000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f...
tail ...e010c42ba8aa06504500f1aaf89f73ce260c887815000421a21c0892309004200039002e001f00ff (full: res_q17_y.json)
y4097: n=4097 u=44 tag=01 COMP out=163 modes=0x0490 m=0222 tc=32 lc=58
litc=47 dc=31 bo=56 fo=152 body=142B blklen=162 end_ok rt-ok rerun-ident
sha256=5b064f7c9398106113eb9d6061f112a1cc52b84ddc8e1462c0b9513830e369c9
IN_HEX[4097B]: CT(4097) (full: res_q17_y.json y4097.in_hex)
OUT_HEX[163B]: head 0101100000380098000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f...
tail ...e010c42ba8aa06504500f1aaf89f73ce260c887815000421a21c089230900420003a002f001f00ff (full: res_q17_y.json)
y5000: n=5000 u=44 tag=01 COMP out=168 modes=0x0490 m=0222 tc=38 lc=71
litc=44 dc=38 bo=53 fo=157 body=147B blklen=167 end_ok rt-ok rerun-ident
sha256=41e29f04117aaf3ec03e7fb566d09b80dde4006cd12b93ac905c75faa0caa03a
IN_HEX[5000B]: CT(5000) (full: res_q17_y.json y5000.in_hex)
OUT_HEX[168B]: head 018813000035009d000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f...
tail ...e25580aaaa06a822807815c4ff9c73061a80885701000462c22049a2309004260047002c002600ff (full: res_q17_y.json)
y65000: n=65000 u=44 tag=01 COMP out=787 modes=0x0490 m=0222 tc=510 lc=893
litc=44 dc=510 bo=53 fo=776 body=766B blklen=786 end_ok rt-ok rerun-ident
sha256=4093160e18d0cd7365e82ea97dbde7a00cd93ffc2908b0065c6c446094184247
IN_HEX[65000B]: CT(65000) (full: res_q17_y.json y65000.in_hex)
OUT_HEX[787B]: head 01e8fd0000350008030102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f...
tail ...15c4ab205e050000000000000000000000000000000040f1683c9885be399004fe017d032c00fe01ff (full: res_q17_y.json)
y65536: n=65536 u=44 tag=01 COMP out=795 modes=0x0490 m=0222 tc=514 lc=900
litc=44 dc=514 bo=53 fo=784 body=774B blklen=794 end_ok rt-ok rerun-ident
sha256=2a52aa4ab1733477808a35505164fc3493cf67fa0aac8ee506cb37b8da33e58a
IN_HEX[65536B]: CT(65536) (full: res_q17_y.json y65536.in_hex)
OUT_HEX[795B]: head 0100000100350010030102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f...
tail ...885741bc0a000000000000000000000000000000000872a95c988dc6399004020284032c000202ff (full: res_q17_y.json)
Verdict: (y) DONE. Scale goldens filed; NCAP boundaries show no
split for CT inputs; G3-existence pins filed as analogs.

## Leg (z) — 1B-watch axis 2 — DONE (position matters, symbol absorbed)

z1 (tail flip, u=44): COMP 83B (+3 vs w0), but takes a NEW path —
modes 0x0000 m=0000, tc=3 (vs w0 0x0008/0100/tc=2), litc=45, dc=2,
bo=67 fo=72. Lit run gains trailing `01` then `ffff`. A tail flip
perturbs MORE than Q16's head flip (mode change + tc 2->3, not a
linear +1B). z2 (head flip to NEW symbol, u=45): COMP 81B, same
skeleton as Q16 w1 (0x0008/0100/tc=2/lc=8, litc=45, dc=2, bo=65
fo=70) with lead byte ff vs 02 — the u 44->45 shift is absorbed
linearly in the w1 class.

z1: n=510 u=44 tag=01 COMP out=83 modes=0x0000 m=0000 tc=3 lc=8
litc=45 dc=2 bo=67 fo=72 body=62B rt-ok rerun-ident
sha256=918ee147f38623b7ce9964e761933b6a1cf385ba1664d33cf27d0b8dbd1881df
IN_HEX[510B]: C[0:509] ++ 01 (full: res_q17_z.json z1.in_hex)
OUT_HEX[83B]: 01fe010000430048000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c01ffff40032522ff6a010000061306020000080000030008002d000200ff
z2: n=510 u=45 tag=01 COMP out=81 modes=0x0008 m=0100 tc=2 lc=8
litc=45 dc=2 bo=65 fo=70 body=60B rt-ok rerun-ident
sha256=eb648b276ebd529289aca66df130e33698c58509d7734a1c5f7867250352e2fa
IN_HEX[510B]: FF ++ C[1:] (full: res_q17_z.json z2.in_hex)
OUT_HEX[81B]: 01fe01000041004600ff0203040506070108090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff042422ff6b010000061306020000080800020008002d000200ff
Verdict: (z) DONE. Flip-position sensitivity filed (tail=new path);
new-symbol response filed (w1-class linear).

## Gaps (0 encodes; recorded with reasons)

- F3/F4: unchanged from Q16 — the ONLY in-wall F3/F4 are R60-F3 +
  R60-F4 audit INFO items (DISPOSED, checks ride next-verdict);
  file-read scope items, NOT oracle-probeable. 0 encodes.
- tc14: still no in-wall definition (max tc seen Q17 is 514 on
  y65536; no tc=14 target defined). 0 encodes. Parent-owed.
- gap-i proper: GAPLOG-pack7 still walled; probed only under the
  labeled 43B-linkage hypothesis (leg x). 0 encodes beyond x.
- u34-bar-gate / H3 / BODY / L106 / generalization-u34: no in-wall
  definitions (pack9 + SPEC walled); not probeable from sibling
  reads. 0 encodes. Parent-owed definitions.
- VERIFY-G2 (prebuilt-only litcheck/audit_exact/e5probe): build
  provenance, not oracle-probeable. 0 encodes.
- Parity caveat: odd-n outside 40..46 unsearched (leg x used
  even steps; headroom 4 insufficient for the odd-side pairs).
- Above-cap: n>65536 (NCAP-above behavior) unprobed; owed follow-up.

## Final verdicts

- 3/3 probe legs filed, 13/13 vectors rt-ok, 13/13 reruns byte-ident.
- 13/13 vectors COMP (0 RAW, 0 refused, 0 multi-block).
- New pins: 30B/lc=1 sub-shape (x32-38); body-byte=n-40 rule (31B
  family, Q16+Q17); NCAP-boundary single-block (CT inputs);
  G3-scale existence (168B/787B COMP analogs); tail-flip path change
  (z1 modes 0x0000/tc=3); u-shift linear absorb (z2 w1-class).
- Input+output hex TOGETHER for every vector (full bytes in
  res_q17_{x,y,z}.json; compacted by recipe-notation for 510B+
  inputs above, full hex in JSON).
- ib column: not derived in-lane (derivation rule out-of-wall);
  fo-bo region sizes filed instead (x: 0 all; y: 96/96/104/723/731;
  z1: 5; z2: 5). Parent-side decode from filed bytes.

## Budget final
26 encodes / 30 (13 vecs x2). Headroom 4. No commits per brief.
Logs: run_q17_x.log + run_q17_y.log + run_q17_z.log (this dir).
