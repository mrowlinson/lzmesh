# Q19-ANSWERS — HUF-byte production probes for B-TAB + u35-gate (L1-only)

Rig: oq.py dlopen Apple libcompression, black-box; parse_comp + verdict +
rerun-ident per vector. Wall: sibling ONLY (U34-Q18-APPLY + Q18/Q17/Q16/Q15/
Q11-ANSWERS + run_q11.py/run_q17.py recipes + MAILBOX tail). No LZMESH/
contact. No commits. KEY RULE (kept): every leg files INPUT bytes alongside
OUTPUT (full hex in res_q19_{h,s,l,b,f}.json; recipe-notation in-text for
inputs; full out_hex in-text for all vecs <=750B, head/tail for 2 big vecs;
full lane_hex in-text for lanes <=100B, head/tail otherwise, full in JSON).
Status: FINAL — 5 legs (h/s/l/b/f), 14 vectors, budget spent 30/30.

## Budget

Used: 30 encodes / 30 = 2 rig-smoke (e01+e05 tiny roundtrip, both rt-ok)
+ 14 vecs x2 (initial + rerun-ident each, ALL 14 reruns byte-ident).
Headroom 0.

## Recipes (exact, in-wall)

C = bytes(list(range(1,8))*10 + list(range(1,0x2D))*10), n=510 u=44
(Q15 leg-p / run_q11.py). CT(n) = (C*ceil)[:n] (run_q17.py).
xs32/shuf/stride/runs = run_q11.py verbatim. H-h1 = shuf(C,7);
H-h4 = stride(C,37); H-j1 = shuf(runs([(1,7,10),(8,0x2C,5)]),7) n=255;
H-j2 = shuf(runs([(1,7,40),(8,0x2C,20)]),7) n=1020;
B-j4 = shuf(runs([(1,7,160),(8,0x2C,80)]),7) n=4080;
B-j5 = shuf(runs([(1,7,320),(8,0x2C,160)]),7) n=8160. All u=44.

## Leg (h) — E01 HUF re-file + small-HUF — DONE (5/5 HUF)

H-y4096 re-proves Q17 y4096 BYTE-EXACT (full sha match) + files the
lane_hex+ib+idx Q17 omitted. H-h1 re-proves Q15 h1 BYTE-EXACT (full sha
match) + files lane. H-h4 = small multi-HUF (m=2221, n=510). H-j1 =
smallest HUF (n=255, m=2110, ib=5). H-j2 = ib=7 listed-lane candidate.

H-y4096: n=4096 u=44 alg=E01 COMP out=162 modes=0x0490 m=0222 tc=32 lc=57
litc=46 dc=31 bo=55 fo=151 ib=6 idx=6 laneB=96 rt-ok rerun-ident
sha256=673f193f9767d3414ac51aafb67e6e09da3c5b44ea92729e81fa2c97e15430d8
== Q17 y4096 FULL sha EXACT (full: res_q19_h.json)
IN_HEX[4096B]: CT(4096) (full: res_q19_h.json H-y4096.in_hex)
OUT_HEX[162B]: 0100100000370097000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c0102d904000020010200c9114c180060030c0070c08957411000008016000000a0fa1f70043caf0252550d5085bbbb0a82ff73ce19008f5805b1000400802f880755ff1f07e010c42ba8aa06504500f1aaf89f73ce260c887815000421a21c0892309004200039002e001f00ff
LANE_HEX[96B]: d904000020010200c9114c180060030c0070c08957411000008016000000a0fa1f70043caf0252550d5085bbbb0a82ff73ce19008f5805b1000400802f880755ff1f07e010c42ba8aa06504500f1aaf89f73ce260c887815000421a21c089230
H-h1: n=510 u=44 alg=E01 COMP out=402 modes=0x000a m=2100 tc=1 lc=5
litc=510 dc=0 bo=15 fo=391 ib=6 idx=6 laneB=376 rt-ok rerun-ident
sha256=71f3b152e01f5b8ca04f7b18e8c628b481b526066267ad91dd5989784c1fc221
== Q15 h1 FULL sha EXACT (full: res_q19_h.json)
IN_HEX[510B]: SHUF(C,7) (full: res_q19_h.json H-h1.in_hex)
OUT_HEX[402B]: 01fe0100000f008701c0fffa010000020005007e000000c283cbde07b62fabe05b207d4fb52ab78cc6b36c76008ab416554d570e19c9bf110156f0d6103c574d3b08c2da02e32b4a2b5774b1711fb881aded36d2eb29dd0493f28aade4fde931f62d25ce78b2330046b1c8415fbb7eb00b1be331de2ef02e056e69f94d3b04433bb8821f4f3a038e5f469891071e331eaf73fef369bfc7a36e7d231794950003e31b810e32f7a69d5f06db143f22dfa1224c9742b11926b42c604317a0951247a9a7bcc2b44e88fa46e19a2d11e365524d278d45fbb18896f595235d3f4f922108e7c66385e4f6ff9f8310a20715d4cca3f9b70dc0053d789708e3b05d1ea03adaafecd25d246c88be5b286e50ad7e4e77436c4f74dde3d56836ca8174af2cd02b0c12aee7df04e3704d07f24de759eca527ffe5ef859d373e6e8f429cc626e40c783dc2d04a3ae094cffb0bcdcf78c336905f0ae378798f7407fc4fdb706a0c8ae4db8fcc368848a06124900b3db36b4969d7fa1ebabeafaae360719f30a7f90476ebb66ddb320a0001000500fe010000ff
LANE[376B] head48: 020005007e000000c283cbde07b62fabe05b207d4fb52ab78cc6b36c76008ab416554d570e19c9bf110156f0d6103c57
LANE tail48: 8f7407fc4fdb706a0c8ae4db8fcc368848a06124900b3db36b4969d7fa1ebabeafaae360719f30a7f90476ebb66ddb32 (full: res_q19_h.json)
H-h4: n=510 u=44 alg=E01 COMP out=227 modes=0x0292 m=2221 tc=36 lc=53
litc=213 dc=1 bo=10 fo=216 ib=6 idx=6 laneB=206 rt-ok rerun-ident
sha256=ec679754485fbcfb492b3e65134eb5b196b16c61cb45d7164dd62fc55508bb2b
IN_HEX[510B]: stride(C,37) (full: res_q19_h.json H-h4.in_hex)
OUT_HEX[227B]: 01fe0100000a00d8000f032064007e00000006c07c38a5011f0789ffbc580e704e92ea86d90400000000002272924d000020010000e0be15031de8d363b2d4d30d4ba2bbc5800eaecd839e8962501d647f47ae45de9e23b934f36d1f3571658582a2b52a008167d82a4dec8122fc9d73a3fa0d54313f1d85280bd80081b5ec2976efb503072749e1c55262bd2d0f1c28aa26c1baa8903f2f9613706ddeb3f518fdafa535230216c1720c7fa42d06df3172222b14fca35933fc5e416d00c10276f09a35b39d2a75ada3d04169c07ff75180026f755d566531920224003500d5000100ff
LANE[206B] head48: 032064007e00000006c07c38a5011f0789ffbc580e704e92ea86d90400000000002272924d000020010000e0be15031d
LANE tail48: 720c7fa42d06df3172222b14fca35933fc5e416d00c10276f09a35b39d2a75ada3d04169c07ff75180026f755d566531 (full: res_q19_h.json)
H-j1: n=255 u=44 alg=E01 COMP out=223 modes=0x004a m=2110 tc=1 lc=1
litc=255 dc=0 bo=11 fo=212 ib=5 idx=5 laneB=201 rt-ok rerun-ident
sha256=c6fc1ebf06e08055705782d35b4ed4de5607b53fbc2404935207c130000f0f6b
IN_HEX[255B]: shuf(runs([(1,7,10),(8,0x2C,5)]),7) (full: res_q19_h.json)
OUT_HEX[223B]: 01ff0000000b00d400c0fb020005007e000000c2c33362825859dd6a1ac9c0a7730e81e11927b36cd41ce30f5b088a660b72d51e3f9af371bf0e9478ff9e290efb09e397e26714622d94386b40dff7fe32f45e211cf0484004e3a9181bfb8f8deadb116d79ba56cf1943ff520e6d25bd04e3f5fe5600e4762ba6c6f489a16705a59b2f7dad25a14402e3ee15c0a1a6507f6bb721a2585723cc522f98e1464a0ae3208ca92143d1dbf0f4ccc3fadabeb0ecd85d67030fe800e3e2475efd70e0baf6ef1e92ea9da30a2c84769816b7051f5f8c2f2e4a0001000100ff000000ff
LANE[201B] head48: 020005007e000000c2c33362825859dd6a1ac9c0a7730e81e11927b36cd41ce30f5b088a660b72d51e3f9af371bf0e94
LANE tail48: 2143d1dbf0f4ccc3fadabeb0ecd85d67030fe800e3e2475efd70e0baf6ef1e92ea9da30a2c84769816b7051f5f8c2f2e (full: res_q19_h.json)
H-j2: n=1020 u=44 alg=E01 COMP out=750 modes=0x000a m=2100 tc=2 lc=6
litc=1018 dc=0 bo=16 fo=739 ib=7 idx=7 laneB=723 rt-ok rerun-ident
sha256=6ed16103c2babd3480f24ee3ed5597012967cafd17558d55ac69bc01854d9888
IN_HEX[1020B]: shuf(runs([(1,7,40),(8,0x2C,20)]),7) (full: res_q19_h.json)
OUT_HEX[750B]: 01fc0300001000e302c0ff0b030000e8020005007e000000c257d8b683c184d072ee002c3e4fc61f7fbda51848b4a33c7e8fb0658a4d98f79b906d4901480e46bce08375f5f54fe95208a484e94ad80f5b55ca6c20edbd6c9ad3bd983238126b7d77c315d27d5c1bc884b47462a75e67e393bb2b5107cd59a6950dee3400d5f41d3a24a66c57b7edc9be73fbad6cc694f8cda5636811097c18f27e7fd3c8d209cebcde85628a014e90614d2b322ac89efaaba883658b85a4a5047e705df792bde3eb21eea77f8bcf04e3918f70a95bd28f356e77c97a5600bfd1bd995f04f9b43832c86a7ee6e8076928fc01971778aa2f6041416eb02ec897c100fa45885aff921253207b62d6dce57cd17269cac28d3a38a486a5fe7a88f18f760eebad69efd801e3890805da704f3ff02cc7567c1d9c505a1654aa2ab2ad65d3ff220c26461547b266903e57674cc9cee64a67a27f4d8052cfc200f288aab57b87403b6a5fd43d1d85a82bf041beb1ed0e67fcf567596c68dd61a67a602d1e01e3f176028c110c8f82e80d3fec9fc16f0f51ccc9a7692faa61e8d5fd200f4a6848a07820910317df5aa1e2370ae5f6b9f7c57868cad9addbf99595c7ebd858d80f7f45b72c1839d6c308f811df4c55f590bed55b4bdc7b06e38e0392ee8ab43b7594a9666f5d2728d55bba793b84d30f096353ceb71c585a788189effd81ebe3ea631b36ac8a73abfa15f079e4ab655be5801d07a4eebf2ef3af577a2e86b517a9af52ff783f50893429a771bea3055c53e3c66e581014ed6374246866179e76ffcea585c3fe4fb78007d63798e61ddc85776c5d93aacc02ff069f3ac7861f68fe04c1e90db831cdd7c90ba0f18a002c98e67011005885e009eb4fc0093c15a07da35bd3575ba67b04e3e0bda793850afba57e4921fb8975dfa8ab2bdd87ce473cf83fbf141e6764ef1d79c1f1bbac8e62611ff9e0e1ca276213365564f9b01c91ff2a849801f88ac90de3d7558c53c218200a9414edf486bda3429e3be264ba3be06c368bcd62390a0002000600fa030000ff
LANE[723B] head48: 020005007e000000c257d8b683c184d072ee002c3e4fc61f7fbda51848b4a33c7e8fb0658a4d98f79b906d4901480e46
LANE tail48: 6213365564f9b01c91ff2a849801f88ac90de3d7558c53c218200a9414edf486bda3429e3be264ba3be06c368bcd6239 (full: res_q19_h.json)
Verdict: (h) DONE. 5/5 HUF incl. 2 byte-exact re-proofs + ib=7 lane.

## Leg (s) — small-0222 scale hunt E01 — DONE (onset bounded)

CT(1024) (2 C-copies) = m=0000 non-HUF. CT(2048) (4 copies) = m=0020
PARTIAL HUF (dist-HUF digit, ib=4). Full 0222 needs leg-f follow-up.

S-ct1024: n=1024 u=44 alg=E01 COMP out=99 modes=0x0000 m=0000 tc=6 lc=15
litc=44 dc=6 bo=80 fo=88 ib=1 idx=4 laneB=8 rt-ok rerun-ident
sha256=dbf9bf838eca22bf666ce4781627925c571e9e1f2189a78930a9566020b543f2
IN_HEX[1024B]: CT(1024) (full: res_q19_s.json)
OUT_HEX[99B]: 0100040000500058000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cffff253f3f3f032522ff720100001e0bff6801000006132a06191306330f0636000008000006000f002c000600ff
LANE_HEX[8B]: 06330f0636000008
S-ct2048: n=2048 u=44 alg=E01 COMP out=135 modes=0x0080 m=0020 tc=15 lc=29
litc=45 dc=14 bo=83 fo=124 ib=4 idx=5 laneB=41 rt-ok rerun-ident
sha256=04b10ba4a8fa5bd8d1ac4fc52f0612f1b6e8c5379ca77a4263c4c57dd4f35229
IN_HEX[2048B]: CT(2048) (full: res_q19_s.json)
OUT_HEX[135B]: 010008000053007c000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c01ffff253f3f3f253f3f3f253f3f3f4006132a0619132a0619132a061913c184010036c00000079c780f01cfab06b8bbabe60c8f5845802ff80338041a04901940c44c3534032080000f001d002d000e00ff
LANE_HEX[41B]: c184010036c00000079c780f01cfab06b8bbabe60c8f5845802ff80338041a04901940c44c35340320
Verdict: (s) DONE. 0222 absent at 2 copies, partial (0020) at 4 copies.

## Leg (l) — L5/L9 HUF bytes — DONE (h1-ident + CT-DIFFERS)

h1-class at E05/E09: BYTE-IDENTICAL to E01 h1 (full sha match x2) —
h1 L5/L9 bytes ARE the h1 bytes (alg-irrelevant, filed). CT(4096) at
E05/E09: 91B m=0000 shape, E05==E09 byte-identical, but DIFFERS from
E01 162B m=0222 — FIRST L5/L9-distinct bytes in-wall (Q18 smooth-input
identity does NOT generalize to CT inputs).

L-h1e05: n=510 u=44 alg=E05 COMP out=402 modes=0x000a m=2100 tc=1 lc=5
litc=510 dc=0 bo=15 fo=391 ib=6 idx=6 laneB=376 rt-ok rerun-ident
sha256=71f3b152e01f5b8ca04f7b18e8c628b481b526066267ad91dd5989784c1fc221
== H-h1 FULL sha EXACT (OUT/LANE identical to H-h1 above; full: res_q19_l.json)
IN_HEX[510B]: SHUF(C,7) (full: res_q19_l.json)
L-h1e09: n=510 u=44 alg=E09 COMP out=402 modes=0x000a m=2100 tc=1 lc=5
litc=510 dc=0 bo=15 fo=391 ib=6 idx=6 laneB=376 rt-ok rerun-ident
sha256=71f3b152e01f5b8ca04f7b18e8c628b481b526066267ad91dd5989784c1fc221
== H-h1 FULL sha EXACT (OUT/LANE identical to H-h1 above; full: res_q19_l.json)
IN_HEX[510B]: SHUF(C,7) (full: res_q19_l.json)
L-y4096e05: n=4096 u=44 alg=E05 COMP out=91 modes=0x0000 m=0000 tc=4 lc=14
litc=44 dc=3 bo=74 fo=80 ib=1 idx=4 laneB=6 rt-ok rerun-ident
sha256=28b1da8e086928c622c2f9ca619b1dcc2673919a7b079739cce26a7a1a9365b5
IN_HEX[4096B]: CT(4096) (full: res_q19_l.json)
OUT_HEX[91B]: 01001000004a0050000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cffff0f3f032522ff720100003dff940d0000061335064006000008000004000e002c000300ff
LANE_HEX[6B]: 064006000008
L-y4096e09: n=4096 u=44 alg=E09 COMP out=91 modes=0x0000 m=0000 tc=4 lc=14
litc=44 dc=3 bo=74 fo=80 ib=1 idx=4 laneB=6 rt-ok rerun-ident
sha256=28b1da8e086928c622c2f9ca619b1dcc2673919a7b079739cce26a7a1a9365b5
== L-y4096e05 FULL sha EXACT (OUT/LANE identical to L-y4096e05 above)
IN_HEX[4096B]: CT(4096) (full: res_q19_l.json)
Verdict: (l) DONE. h1@L5/L9 = h1 bytes; CT@L5/L9 = new 91B m=0000 shape.

## Leg (b) — ib sweep for B-TAB-listed lanes — DONE (ib=9 + ib=10 HIT)

Lit-HUF ib tracks litc~=n exactly as extrapolated (1018->7, 2040->8 was
Q11; now 4080->9, 8156->10). Full out+lane in JSON (2846B/5640B too big
for full in-text; head/tail below).

B-j4: n=4080 u=44 alg=E01 COMP out=2846 modes=0x000a m=2100 tc=1 lc=5
litc=4080 dc=0 bo=15 fo=2835 ib=9 idx=9 laneB=2820 rt-ok rerun-ident
sha256=0d918718142e9f45cb8f2363db96413cd5856a414bf173172799012a50decf20
IN_HEX[4080B]: shuf(runs([(1,7,160),(8,0x2C,80)]),7) (full: res_q19_b.json)
OUT[2846B] head64: 01f00f00000f00130bc0ffec0f0000020005007e000000c28b1b80136fb083948df0ef8701884aadb12a513e295cd818152354aa98f7041653dc707b6fbc35f6
OUT tail64: bc1cfb0d3151ac2fafe969a9fd85bc77d00cc33db5bcc523dfb142064674eed89bbd32dbd8b664b144d603b164bd7efd0a166c57480a0001000500f00f0000ff (full: res_q19_b.json)
LANE[2820B] head48: 020005007e000000c28b1b80136fb083948df0ef8701884aadb12a513e295cd818152354aa98f7041653dc707b6fbc35
LANE tail48: 51ac2fafe969a9fd85bc77d00cc33db5bcc523dfb142064674eed89bbd32dbd8b664b144d603b164bd7efd0a166c5748 (full: res_q19_b.json)
B-j5: n=8160 u=44 alg=E01 COMP out=5640 modes=0x000a m=2100 tc=3 lc=11
litc=8156 dc=0 bo=21 fo=5629 ib=10 idx=10 laneB=5608 rt-ok rerun-ident
sha256=9649a5a0005b9a6dd88c00e205b0c78d8ac37d79b45e01821ad0401c8af8fbb2
IN_HEX[8160B]: shuf(runs([(1,7,320),(8,0x2C,160)]),7) (full: res_q19_b.json)
OUT[5640B] head64: 01e01f00001500fd15c0ff2703000012ff991c0000020005007e000000c27747c9881fafbebb6f8a42f1b36547ffd27c7553cf918c1e8e7fbaf051c8504db340
OUT tail64: a9fd5584c7d3d206ca988133bcd82fca6188d7febc734d6e9c689c3dd9b6302e927d63c5f60d2b7ad4df87c5f2baabaebbf28a2b500a0003000b00dc1f0000ff (full: res_q19_b.json)
LANE[5608B] head48: 020005007e000000c27747c9881fafbebb6f8a42f1b36547ffd27c7553cf918c1e8e7fbaf051c8504db3405fcb3b8d33
LANE tail48: d3d206ca988133bcd82fca6188d7febc734d6e9c689c3dd9b6302e927d63c5f60d2b7ad4df87c5f2baabaebbf28a2b50 (full: res_q19_b.json)
Verdict: (b) DONE. Listed-lane set {7,9,10} now fully covered (7=H-j2).

## Leg (f) — headroom: 0222-onset split — DONE (onset bounded)

CT(3072) (6 C-copies) = FULL m=0222. Onset lies in (2048,3072], i.e.
between 4 and 6 C-copies (5-copy CT(2550) would split further; 0 budget).

S-ct3072: n=3072 u=44 alg=E01 COMP out=153 modes=0x0490 m=0222 tc=23 lc=44
litc=49 dc=22 bo=58 fo=142 ib=6 idx=6 laneB=84 rt-ok rerun-ident
sha256=65fd09891a807478c97bfd3f4a00fa8b9f2e498510f5222c31e5a5938eec0a98
IN_HEX[3072B]: CT(3072) (full: res_q19_f.json)
OUT_HEX[153B]: 01000c00003a008e000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c0102030405d904000020010002c909288c00b001060078c01faf0a020000d002000000d41f7002ae5741aa1a503d336715e03fe70c808f58059f0000c01304aaff0730086250d550238078f173062680885780e09118867130900417002c0031001600ff
LANE_HEX[84B]: d904000020010002c909288c00b001060078c01faf0a020000d002000000d41f7002ae5741aa1a503d336715e03fe70c808f58059f0000c01304aaff0730086250d550238078f173062680885780e09118867130
Verdict: (f) DONE. Smallest full-0222 in-wall: 153B out at n=3072.

## Coverage vs the 2 held lifts (honest ledger)

- B-TAB (small-HUF + listed lane L in {7,9,10} + L00 + lastL): BYTES
  DELIVERED — 11/14 vecs carry HUF substreams ('2' digit: 0222 x2,
  2100 x6, 2221 x1, 2110 x1, 0020 x1), each with lane_hex+ib+idx.
  Small-HUF: H-j1 (n=255, 223B, ib=5), H-h4 (n=510, 227B, m=2221),
  H-h1 (402B, ib=6), S-ct3072 (153B 0222). Listed lanes: ib=7 (H-j2),
  ib=9 (B-j4), ib=10 (B-j5) — full set {7,9,10} + neighbors 4/5/6.
  L00-path discriminator + lastL def ride parent-side from filed lanes.
- L1-only / u35-gate (h1+e5-class at L5/L9): BYTES DELIVERED —
  h1-class at E05 AND E09 byte-identical to E01 h1 (full-sha x2, lane
  ib=6/idx=6 filed). 0222-inputs at E05/E09 take a NEW 91B m=0000 path
  (E05==E09, differs from E01) — first L5/L9-distinct bytes in-wall.
  e5-class E05/E09-identical already filed ex Q18 c-leg.
- META-DEGENERATE: CONFIRMED-DECLINE ex Q18-APPLY, not re-probed.

## Gaps (0 encodes left; recorded with reasons)

- 0222 onset exact copy-count (5-copy CT(2550) split unprobed).
- ib=8 lane in-text (Q11 j3 cited, not re-filed; neighbors 7/9 filed).
- CT(4096)@E05/E09 91B-shape token-level decode (parent-side from bytes).
- VIS-triple floor pin 3-vs-4: unprobed (needs token-level ml decode def).
- Above-cap n>65536; E00-shape; odd-n parity; F3/F4; tc14; gap-i proper;
  u34-bar-gate/H3/BODY/L106 (defs or budget owed).

## Final verdicts

- 5/5 legs filed, 14/14 vectors rt-ok, 14/14 reruns byte-ident.
- 14/14 vectors COMP (0 RAW, 0 refused, 0 multi-block, 0 verdict-FAIL).
- 11/14 vectors HUF (vs Q18 0/13); ib ladder filed 1/4/5/6/7/9/10.
- New pins: y4096+h1 byte-exact re-proofs; 0222-onset (2048,3072];
  m=0020 partial-HUF at 4 copies; ib=litc-track rule (4080->9,
  8156->10); h1@E05/E09 = h1 bytes; CT@E05/E09 = new 91B m=0000
  (first L5/L9-distinct bytes); ib {7,9,10} listed-lane coverage.
- lane_hex+ib+idx filed on all 14 (ib=1/idx=4 on non-HUF too).
- Input+output hex TOGETHER for every vector (full bytes in
  res_q19_{h,s,l,b,f}.json; full out_hex in-text for 12/14, head/tail
  for B-j4/B-j5 with full in JSON).

## Budget final

30 encodes / 30 (2 smoke + 14 vecs x2). Headroom 0. No commits per brief.
Logs: run_q19_smoke.log + run_q19_{h,s,l,b,f}.log (this dir).
Runners: run_q19.py (this dir). Request: Q19-REQUEST.md (this dir).
