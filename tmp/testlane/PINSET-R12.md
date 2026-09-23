# PINSET-R12 — durable pins for the refuse-equality era

Role: testlane pin record. Locks the frozen-overlong REFUSE boundary (Q8
30-shape census, oracle-arbitrated) + REV-8 standing + CC-legal ACCEPT set
(anti-regression vs future accept-ening) + u=18 cap-artifact twin.
Every pin: file in `vec-r12/`, sha256, expected verdict, TODAY redrive on
both trees. Cap 70000 unless noted (= full decode; ds-cap only in block 3).

Freeze (TODAY, verified, zero edits):
- `tmp/impldec/lzmesh_dec.c` 68842 B / 1879 lines
  sha256 `be43628b6a3633eebe35023c7b5cf9665e192b1d411c8dc3bb7465270f106aa2`
  cmp-identical to `u6y_work/dec_m36.c` (M36 copy).
- Tree LIVE = that file. Tree RECON = `u6z_work/dec_m35recon_z.c`
  (M35 strip-u6x copy, differs as expected).
- Redrives `redrive_live` / `redrive_recon` built `-std=c11 -O2 -Wall
  -Wextra`, zero warnings, own-rig main (`redrive_r12.c`), zero oracle
  contact. Scoring: `score_r12.py` (full log `out/score_full.txt`).
- Convention: ret 0 = REFUSE (no output). ret N = ACCEPT N bytes.

## Block 1 — REFUSE-PINS (26 pins, flushed first)

Q8 census: 18 pins / 17 distinct byte vectors (R01==R05 bytes, distinct
oracle legs) covering all 30 oracle refuse legs. All pins: lane TODAY
@70000 ret 0/0 (LIVE/RECON). Oracle rc 10 = refuse.

| pin | file (clen) | sha256 | oracle legs | lane 70000 |
| R12-R01 | r01-flip-rep.bin (35) | `44d4c1b3c67187f4173afb27799b97169ee1f8620f00cfdaa12a1534eed27499` | replicas.json FLIP rep e01+e05+e09 rc10 (3) | 0/0 |
| R12-R02 | r02-u19-rep.bin (29) | `12e05bc736c4c25467d875881f6cf9100513220cafc9e544a2217d55e5c1f6aa` | replicas.json u19n24 rep x3 rc10 (3, REPEAT-lane) | 0/0 |
| R12-R03 | r03-ol-u02.bin (35) | `cb9d33487c5ea50f43b8eebf169055bf759861b2cfca7d37d7e61326bc1ad4ae` | twins.json u2 ol x3 rc10 (3) | 0/0 |
| R12-R04 | r04-ol-u03.bin (35) | `81e7b79154d5542dc118d2be0e47a0c4aa3a8e1db4041e1a165f972c465329d3` | twins.json u3 ol x3 rc10 (3) | 0/0 |
| R12-R05 | r05-ol-u04.bin (35) | `44d4c1b3c67187f4173afb27799b97169ee1f8620f00cfdaa12a1534eed27499` | twins.json u4 ol x3 rc10 (3; ==R01 bytes) | 0/0 |
| R12-R06 | r06-ol-u18.bin (35) | `850faf53d60880af6233740760459ef170496a99a76027eb3e8cdd823e230098` | twins.json u18 ol x3 rc10 (3) | 0/0 |
| R12-R07 | r07-tw1b-u0.bin (31) | `500f9677125ca0106b22fcdd2fed9614f0caad4fec4bc1556cc5fb78b34a591c` | q8b agree_spots u0 twin rc10 (1, minimal-form) | 0/0 |
| R12-R08 | r08-tw1b-u1.bin (31) | `a068e2add4b847f56966362955d5199c276543375b63a5bc35b7530881c9f09e` | q8b agree_spots u1 twin rc10 (1) | 0/0 |
| R12-R09 | r09-tw1b-u5.bin (31) | `1fb55e6135c75aafcc5dedaebff10d090fba4379d033a7e186799c8bb95fdd1a` | q8b agree_spots u5 twin rc10 (1) | 0/0 |
| R12-R10 | r10-tw1b-u27.bin (31) | `ff106ab66bdd9d779c4468d8bf2e93b4605eebe3068823166f81a28d30826c69` | q8b agree_spots u27 twin rc10 (1) | 0/0 |
| R12-R11 | r11-tw1b-u254.bin (31) | `6186e4a61f4d92f719b7ad4f27f86d84f356e51285253de864e0ab349c426e99` | q8b agree_spots u254 twin rc10 (1) | 0/0 |
| R12-R12 | r12-ol-u0.bin (35) | `35cd9a2173e1b0e5fc80f33bf4c8ba573a54d88c24e28d8c7eaacdfe455e42d2` | q8b agree_spots u0 ol rc10 (1) | 0/0 |
| R12-R13 | r13-ol-u1.bin (35) | `dbdac46c15b4e89ea13b81e50f3fc87a65449c2d9bafadbc947ae38b3442d73c` | q8b agree_spots u1 ol rc10 (1) | 0/0 |
| R12-R14 | r14-ol-u5.bin (35) | `a1acecbc6553b88ddbfee6598bb9aa90d829579602f7199178d3c797260e81e6` | q8b agree_spots u5 ol rc10 (1) | 0/0 |
| R12-R15 | r15-ol-u27.bin (35) | `8da48378d6159c66dab427b3efd47b876d65a4f571e3dd056f1b230d58c67f67` | q8b agree_spots u27 ol rc10 (1) | 0/0 |
| R12-R16 | r16-ol-u254.bin (35) | `b6341e79e87d3adf791910f2d83a2401f21df6dd391928ed5eac6e531ce7c910` | q8b agree_spots u254 ol rc10 (1) | 0/0 |
| R12-R17 | r17-lit-ol.bin (35) | `7d4a1d8eec4fd5d191589efcf3f9d115a77c60c310260da7dfe0cad2cff75ef5` | q8b litpos_ol rc10 (1, len-pos1 u=0) | 0/0 |
| R12-R18 | r18-n44-ol.bin (36) | `2e909965cbeb842c3e6723bd20c4f58812803ba6884921e1f3ef760e30009f7f` | q8c n44 ol rc10 (1, u=8) | 0/0 |

Census bytes (self-contained; sel-identical e01==e05==e09 where 3 legs):
- R01/R05: `011f00000018001800415858425907c740ff04000000000400000300030005000000ff`
- R02: `01180000001200120041420747ff0200000040000200020002000000ff`
- R03: `011f00000018001800415858425907c740ff02000000000400000300030005000000ff`
- R04: `011f00000018001800415858425907c740ff03000000000400000300030005000000ff`
- R06: `011f00000018001800415858425907c740ff12000000000400000300030005000000ff`
- R07: `011f00000014001400415858425907c74000000400000300030005000000ff`
- R08: `011f00000014001400415858425907c74001000400000300030005000000ff`
- R09: `011f00000014001400415858425907c74005000400000300030005000000ff`
- R10: `011f00000014001400415858425907c7401b000400000300030005000000ff`
- R11: `011f00000014001400415858425907c740fe000400000300030005000000ff`
- R12: `011f00000018001800415858425907c740ff00000000000400000300030005000000ff`
- R13: `011f00000018001800415858425907c740ff01000000000400000300030005000000ff`
- R14: `011f00000018001800415858425907c740ff05000000000400000300030005000000ff`
- R15: `011f00000018001800415858425907c740ff1b000000000400000300030005000000ff`
- R16: `011f00000018001800415858425907c740fffe000000000400000300030005000000ff`
- R17: `011f00000018001800415858425907c74004ff000000000400000300030005000000ff`
- R18: `012c0000001900190041585842595907c780ff08000000000c00000300030006000000ff`

Reconstruction note (R07-R16): q8b.json carries verdicts only, zero spot
bytes. Bytes rebuilt by diff-located single-byte substitution (twin: byte
17 = u; OL: byte 18 of FF+u32le = u, bo/fo +4), method proven 24/24:
rebuild == twins.json u=2,3,4,18 twin+OL AND == u6y vec v021-v032,
v057/v058, v075-v078 (`mint_b1.py` MINT-B1-ALL-OK, 47/47 checks). Also
Q8 FLIP/u19 nat+rep == u6y v001/v013/v010/v019 byte-exact (4/4).

REV-8 standing (carried: u6y pool-stream recon, sha16 stream+mut verified
vs .metas; TODAY redrive both trees @70000, all refuse):

| pin | file (clen) | sha256 | lane 70000 |
| R12-V01 | v01-s01-n100-sparse-0xe00-m13.bin (51) | `b6dd395739a94a1267bd17078bfda8dff8457c014f5ca5ce073358842590d01e` | 0/0 |
| R12-V02 | v02-s02-n65-sparse-0xe00-m31.bin (51) | `3e933d30f85d5e27784d2af2ecdea86edad434db40e5b1b74b2cc353b3da2cf5` | 0/0 |
| R12-V03 | v03-s04-n63-sparse-0xe00-m31.bin (51) | `e3d348934e3fa59195fdcf9bc1d085eb98a45fee687cf7b8cbaa9284a1715288` | 0/0 |
| R12-V04 | v04-s07-n100-sparse-0xe00-m39.bin (51) | `ff03f277b256eb44685370b25cead7e14fdf95e1c92e5250242020d894fc868b` | 0/0 |
| R12-V05 | v05-s07-n128-period-0xe00-m13.bin (59) | `9073936a440dc406b2eb5f1827cd8ab57669eb152d9ccddda2aa3ee9b78de2ff` | 0/0 |
| R12-V06 | v06-s09-n64-sparse-0xe00-m31.bin (51) | `28e61a033d7167c63453f4f1676eba4f23e54178947f89c1018120b1cd7b2d83` | 0/0 |
| R12-V07 | v07-s11-n256-alphabet-0xe00-m38.bin (75) | `15c220689bb9478a39d96f2a5134496334fca8afdcdb09922cb50f43063038a1` | 0/0 |
| R12-V08 | v08-s15-n64-sparse-0xe00-m38.bin (51) | `211247a38696e2a93465d61d2e961b613bcce2de17b22772ac12c7500b0acdf2` | 0/0 |

Block-1 verify: 26/26 refuse both trees TODAY (score lines B1-refuse-both).

## Block 2 — CC-ACCEPT-PINS (96 pins, flushed second)

Count-consistent forges (lenc+=4, grammar-legal). Replicas ACCEPT
byte-exact (out == .raw) both trees; twin pairs AGREE both trees with
1B-out == OL-out byte-identical on every accept pair. Anti-regression:
any future accept-ening of frozen shapes must not move these; any
tightening must not break them. All @70000 TODAY, LIVE/RECON.

Raw refs (expected outputs, files beside pins):
- FLIP raw 31B: `d302eaadabfbadb731337c065847ed783aa53f16d576c369286034510e6f9f51`
- L2R5 raw 44B: `e7fe9fb487ba24ca6c688f0778e2219113e2b82dda7a8cd5da33eaddac2e22f1`
- D1 raw 45B: `49e3aed362ab64a0af84be497f79b615d6d71167dda91dead9731972de1115c3`
- D2 raw 46B: `b22d36253444e57214471aa79dcc8c6bec82358fbd9af11af5b19207701c5dbc`
- D3 raw 47B: `ac2a17cdc1a991ca00f97dfc889847b5af927f02fd4af089a494b69663bf648d`
- D4 raw 68B: `a92fd4558ba21657b587ab3aea609ae2a2b58aab0303880f77823fbc6aa5a6a8`
- D5 raw 65B: `0ef0302c14200dc318e4318e7bcc3c38fce25992e712ad046f5af8bc41d74eb5`

CC replicas (6/6 byte-exact both trees; sel-identical bytes x3):

| pin | file (clen/rawlen) | sha256 | ret |
| R12-C000 | c000.bin FLIP/e01 (35/31) | `2714f8e5f960122dcc58535f35874dbb53a60ab7d72a2248de2d0a83a065f844` | 31/31 exact |
| R12-C001 | c001.bin FLIP/e05 (35/31) | `2714f8e5f960122dcc58535f35874dbb53a60ab7d72a2248de2d0a83a065f844` | 31/31 exact |
| R12-C002 | c002.bin FLIP/e09 (35/31) | `2714f8e5f960122dcc58535f35874dbb53a60ab7d72a2248de2d0a83a065f844` | 31/31 exact |
| R12-C003 | c003.bin L2R5/e01 (39/44) | `e08932c22faf6f8905c840e41ecb9ffd00039d01c2a0ad9ae45f640c0c4ebe20` | 44/44 exact |
| R12-C004 | c004.bin L2R5/e05 (39/44) | `e08932c22faf6f8905c840e41ecb9ffd00039d01c2a0ad9ae45f640c0c4ebe20` | 44/44 exact |
| R12-C005 | c005.bin L2R5/e09 (39/44) | `e08932c22faf6f8905c840e41ecb9ffd00039d01c2a0ad9ae45f640c0c4ebe20` | 44/44 exact |

CC twins (29/29 agree; accept-pairs EXACTLY u=2,3,4 @31B, pair-outs
byte-identical; rest both-refuse 0/0 both trees):

| u | 1B pin/file sha16 | OL pin/file sha16 | verdict | pair-out sha256 (accepts) |
| 0 | C006 `500f9677125ca010` | C007 `1ed07d0b2dace28b` | 0/0 both | — |
| 1 | C008 `a068e2add4b847f5` | C009 `083c5242d725068a` | 0/0 both | — |
| 2 | C010 `842c96c23b73d328` | C011 `862bc1effddf345f` | 31/31 both, ident | `8311690bc1afc24c20013f7d70c11ef63441e7265058727f506db3f9d11b4b7e` |
| 3 | C012 `094996e1df2dab75` | C013 `04a51f9d19d412aa` | 31/31 both, ident | `f249a62d8f66c34a43e65c8fe8d6e7337410668fa4ae81f0ed98fe6c6a427d4a` |
| 4 | C014 `e6eeb6dd0452dfee` | C015 `2714f8e5f960122d` | 31/31 both, ident | `d302eaadabfbadb731337c065847ed783aa53f16d576c369286034510e6f9f51` (=FLIP raw) |
| 5 | C016 `1fb55e6135c75aaf` | C017 `e2eb02c1caebaaec` | 0/0 both | — |
| 6 | C018 `4b562cd780dc750f` | C019 `e819ac522d814ea1` | 0/0 both | — |
| 7 | C020 `b06d8f13ed639942` | C021 `8322644d7c5b1c3d` | 0/0 both | — |
| 8 | C022 `e1d7a05aed959824` | C023 `8cd7c81b9688f91b` | 0/0 both | — |
| 9 | C024 `6986dd77845ab1ff` | C025 `757d53f9b75e7b57` | 0/0 both | — |
| 10 | C026 `1441f712c3649690` | C027 `1b2732825e5c9087` | 0/0 both | — |
| 11 | C028 `2e45341bd3e3bed0` | C029 `0d0da5fab886a2a6` | 0/0 both | — |
| 12 | C030 `3cd5662f2f647e42` | C031 `1857bb081fc3fdda` | 0/0 both | — |
| 13 | C032 `056df090d083a4fb` | C033 `dcce806d5eeccae3` | 0/0 both | — |
| 14 | C034 `995decfb605d30f1` | C035 `a1cf6bd469ce3edd` | 0/0 both | — |
| 15 | C036 `2f89ca531297e73c` | C037 `78b0ddf40336286d` | 0/0 both | — |
| 16 | C038 `a6b91cdfa476ae30` | C039 `5578cf1d97d3b993` | 0/0 both | — |
| 17 | C040 `e238ac9ddb432784` | C041 `7c3a9f2b0c56f200` | 0/0 both | — |
| 18 | C042 `37278abf5c7d4907` | C043 `6714bfde64fe9349` | 0/0 both | — |
| 19 | C044 `91b0cc2c4781a9b4` | C045 `0f8c1c5252eeb462` | 0/0 both | — |
| 20 | C046 `c6f427bdc5d6ac9f` | C047 `529036e82738824e` | 0/0 both | — |
| 21 | C048 `cae44b1f8ac321e0` | C049 `6d7df781d0b9a7db` | 0/0 both | — |
| 22 | C050 `34df2a6ca838664d` | C051 `7bd20df4ca17436e` | 0/0 both | — |
| 23 | C052 `693785368e14350d` | C053 `3b8727e6a5441305` | 0/0 both | — |
| 24 | C054 `356fa4c2eb839f6b` | C055 `def4e91b0e538878` | 0/0 both | — |
| 25 | C056 `f7f8bbc0926a03a5` | C057 `ac6daf8215bdcd83` | 0/0 both | — |
| 26 | C058 `bb4a013f656e872e` | C059 `e865f8130ecd9679` | 0/0 both | — |
| 27 | C060 `ff106ab66bdd9d77` | C061 `5fd431ce2c557ac3` | 0/0 both | — |
| 254 | C062 `6186e4a61f4d92f7` | C063 `993ad5cfa640c16d` | 0/0 both | — |

Files `c006.bin`-`c063.bin` (+`.raw`) in vec-r12/; full sha256 in
`MANIFEST-R12-CC.txt`. Notes: C042 bytes == block-3 u18 twin;
C015 bytes == C000 (u=4 OL == FLIP CC replica).

R19 CC replicas (6/6 byte-exact both trees):

| pin | file (clen/rawlen) | sha256 | ret |
| R12-R19-006 | r19/r006.bin D1/u20 (35/45) | `0c490cca0fbe3cc9b8a07b2918fbc460ae8a3381327d62d109d23982a2252699` | 45/45 exact |
| R12-R19-007 | r19/r007.bin D2/u20 (36/46) | `4445135171a5d934e512b6e40c3ed0e8fce73214d26f9b48367bf5d276eea5fe` | 46/46 exact |
| R12-R19-008 | r19/r008.bin D3/u10 (40/47) | `cde24450c2682d86520dd9c9becb53a3fcf828c907ad620722998968789adf6e` | 47/47 exact |
| R12-R19-009 | r19/r009.bin D4/u20 (41/68) | `0250de67d1e8d0e37d075b8ad8efdf0cc8bc956bf7e105f2a0ca034d1f211fb6` | 68/68 exact |
| R12-R19-010 | r19/r010.bin D5/u20 (37/65) | `2b7fca0e29e13e64c7cebcf4b0f7339b33d38461837091f36bc10ee5ff2c3af8` | 65/65 exact |
| R12-R19-011 | r19/r011.bin FLIP/u4 (35/31) | `2714f8e5f960122dcc58535f35874dbb53a60ab7d72a2248de2d0a83a065f844` | 31/31 exact |

R19 CC twins (13/13 agree; accept-pairs EXACTLY u=18/19/20 @45B;
u=20 out == D1 raw; rest both-refuse):

| u | 1B pin/file sha16 | OL pin/file sha16 | verdict | pair-out sha256 (accepts) |
| 0 | R018 `93d1b81042eab6ee` | R019 `68e936355acf52ef` | 0/0 both | — |
| 1 | R020 `0507eb7778ae72a7` | R021 `73efb1c1fce116fe` | 0/0 both | — |
| 2 | R022 `2020783d70847f55` | R023 `5a5b0d3d24058a02` | 0/0 both | — |
| 7 | R024 `23bfcf87ac6a2605` | R025 `3f58a2e04684a27c` | 0/0 both | — |
| 8 | R026 `9eaad3c998ee09f5` | R027 `23129fa0a045242c` | 0/0 both | — |
| 14 | R028 `da159d0602846407` | R029 `f569061a864d5d96` | 0/0 both | — |
| 16 | R030 `b791d531ada139f2` | R031 `7000d2ab5b442eed` | 0/0 both | — |
| 18 | R032 `2f23818ec1ca626d` | R033 `7c4421efbfa854d5` | 45/45 both | `342390e0fd00d787e9b25d18cc50e0e59cb6a672986c165acf5cab24b3ddb4d0` |
| 19 | R034 `ecdb7f32b2624162` | R035 `9f22b8322857b8ac` | 45/45 both | `994caa6f2777878f7b40cf7030ec2f6a502732cf1cfd9ce98273f6f0bfa0ae92` |
| 20 | R036 `a1d05120312b1e68` | R037 `0c490cca0fbe3cc9` | 45/45 both | `49e3aed362ab64a0af84be497f79b615d6d71167dda91dead9731972de1115c3` (=D1 raw) |
| 21 | R038 `4286370ca326e20a` | R039 `65c32ac8d5ad9cca` | 0/0 both | — |
| 27 | R040 `c72da1dc7488b140` | R041 `e3df3516a19a9c27` | 0/0 both | — |
| 254 | R042 `ec46b3374fca62bc` | R043 `0d188befa9a10b13` | 0/0 both | — |

(R019-CC pins read R018 = r19/r018.bin, etc.) R037 bytes == R006
(D1 CC replica); R011 bytes == C000 (u6z XCHECK, independent forges agree).

Block-2 verify: 6+6 replicas byte-exact, 29+13 twin pairs agree with the
exact accept sets above, all on BOTH trees TODAY (score B2a/B2b, 0 fail).

## Block 3 — U18-PINS (2 pins, flushed third)

One vector, two caps. Minimal 1B form, value 18 — port-ACC at ds-cap is
a ds-cap prefix artifact, NOT a full-decode accept. Lane@70000 ==
oracle (both-refuse, Q8 §e, twins.json u18 twin_rc=10 x3 sels).
Bytes == block-2 C042 == u6y v057 (triple-agree).

Vector `u18-tw1b.bin` (31B):
`011f00000014001400415858425907c74012000400000300030005000000ff`
sha256 `37278abf5c7d49072cc9927138880d64bc15449fc4a28177edaa9e1c06f756bf`

| pin | cap | LIVE ret | RECON ret | output |
| R12-U18a | 31 | 31 | 31 | 31B prefix, byte-identical both trees, sha256 `7fe76d376d783fcd874a82fae9c3c48528aa28a3699201d047c374b94a414a81`, hex `41414141414141414141414141414141414141414141414141414141585842` (A28 X2 B1 — prefix, != raw) |
| R12-U18b | 70000 | 0 | 0 | REFUSE both (full decode fails end checks) |

Block-3 verify: cap31 ACC-identical + cap70000 refuse, both trees TODAY
(score B3, 0 fail).

## Block 4 — verify-all + counts (flushed last)

- Pins total: 124 = 26 refuse (18 census + 8 REV-8) + 96 CC-accept
  (64 vec-cc + 32 R19-CC) + 2 U18. Oracle legs covered: 30/30 census
  refuse + u18 twin-refuse x3 (block 3).
- Redrive TODAY: `score_r12.py` 90/90 OK, 0 FAIL, exit 0, on
  M36-live (frozen 68842B file, cmp-identical) + M35-recon. Every pin
  ret+bytes identical across trees except where pinned otherwise (none:
  all pins agree across trees; cap is the only verdict axis, block 3).
- Hash per pin: sha256 in tables above; full file hashes in
  `vec-r12/MANIFEST-R12.txt` (221 lines); CC twins full hashes in
  `vec-r12/MANIFEST-R12-CC.txt`.
- Repro: `redrive_live|redrive_recon <cap> <outbase> <vec-r12 files...>`;
  `python3 score_r12.py` (exit 0 = all green). Files in `vec-r12/`:
  27 top-level .bin (18 census + 8 rev8 + u18) + 128 CC (.bin+.raw) +
  65 r19 (.bin+.raw + unpinned D1-raw ref).
- Gaps / non-pins: R19 frozen mirror + floors + natives staged in
  u6z_work only (out of R12 scope: census block covers frozen-refuse,
  CC block covers accepts); CC-vs-oracle leg still untested (u6z owed
  item i, needs queryprobe follow-up); m24/unit rerun needs port repo
  (out of wall); M35-T5 exact re-measure impossible (bases rm'd).
  No gaps inside R12 scope: every named pin redrove TODAY.
