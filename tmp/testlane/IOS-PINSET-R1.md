# IOS-PINSET-R1 — absolute pins for the iOS DUT (DUT-absent-safe)

Role: testlane iOS pin record. Absolute (ret+bytes) pins staged for the
iOS DUT run; every pin redrove TODAY on frozen M36. DUT-absent-safe:
no DUT contact attempted, no DUT legs claimed — DUT-day recipe + rerun
inside. Format precedent: PINSET-R12 (124-pin layout, cap 70000).

Freeze (TODAY, verified):
- M36 = `tmp/impldec/u6y_work/dec_m36.c`
  sha256 `be43628b6a3633eebe35023c7b5cf9665e192b1d411c8dc3bb7465270f106aa2`
  (== R12 pinned hash; still frozen, zero drift).
- NOTE: `tmp/impldec/lzmesh_dec.c` moved since R12 (now `ae4a7e46…`,
  differs line 602) — NOT used. All IOSR1 expects are dec_m36.c.
- Rigs (own-rig, `-std=c11 -O2 -Wall -Wextra`, zero warnings):
  `redrive_iosr1` (redrive_r12.c + dec_m36.c; behavior-proven vs R12:
  R01→0, c000→31 + FLIP raw sha exact); `ios_golden_cli` (fresh build
  of portrepo src for enc goldens). Scoring: `score_iosr1.py`
  (full log `out-iosr1/score.txt`).
- Convention: ret 0 = REFUSE (no output). ret N = ACCEPT N bytes.
  DUT sel: e05 canonical (goldens sel-identical x3, see ENC block).

## Block OL — OVER-LONG-5B REFUSE (18 pins, 17 vectors)

Q8 census shapes (Q8-ANSWERS: oracle 30/30 refuse, M36 agrees).
Copies of R12 B1 census files; shas == R12 table verbatim.
M36 TODAY @70000: 18/18 ret 0.

| pin | file (clen) | sha256 | M36 |
| IOS1-OL01 | r01-flip-rep.bin (35) | `44d4c1b3c67187f4173afb27799b97169ee1f8620f00cfdaa12a1534eed27499` | 0 |
| IOS1-OL02 | r02-u19-rep.bin (29) | `12e05bc736c4c25467d875881f6cf9100513220cafc9e544a2217d55e5c1f6aa` | 0 |
| IOS1-OL03 | r03-ol-u02.bin (35) | `cb9d33487c5ea50f43b8eebf169055bf759861b2cfca7d37d7e61326bc1ad4ae` | 0 |
| IOS1-OL04 | r04-ol-u03.bin (35) | `81e7b79154d5542dc118d2be0e47a0c4aa3a8e1db4041e1a165f972c465329d3` | 0 |
| IOS1-OL05 | r05-ol-u04.bin (35) | `44d4c1b3c67187f4173afb27799b97169ee1f8620f00cfdaa12a1534eed27499` | 0 |
| IOS1-OL06 | r06-ol-u18.bin (35) | `850faf53d60880af6233740760459ef170496a99a76027eb3e8cdd823e230098` | 0 |
| IOS1-OL07 | r07-tw1b-u0.bin (31) | `500f9677125ca0106b22fcdd2fed9614f0caad4fec4bc1556cc5fb78b34a591c` | 0 |
| IOS1-OL08 | r08-tw1b-u1.bin (31) | `a068e2add4b847f56966362955d5199c276543375b63a5bc35b7530881c9f09e` | 0 |
| IOS1-OL09 | r09-tw1b-u5.bin (31) | `1fb55e6135c75aafcc5dedaebff10d090fba4379d033a7e186799c8bb95fdd1a` | 0 |
| IOS1-OL10 | r10-tw1b-u27.bin (31) | `ff106ab66bdd9d779c4468d8bf2e93b4605eebe3068823166f81a28d30826c69` | 0 |
| IOS1-OL11 | r11-tw1b-u254.bin (31) | `6186e4a61f4d92f719b7ad4f27f86d84f356e51285253de864e0ab349c426e99` | 0 |
| IOS1-OL12 | r12-ol-u0.bin (35) | `35cd9a2173e1b0e5fc80f33bf4c8ba573a54d88c24e28d8c7eaacdfe455e42d2` | 0 |
| IOS1-OL13 | r13-ol-u1.bin (35) | `dbdac46c15b4e89ea13b81e50f3fc87a65449c2d9bafadbc947ae38b3442d73c` | 0 |
| IOS1-OL14 | r14-ol-u5.bin (35) | `a1acecbc6553b88ddbfee6598bb9aa90d829579602f7199178d3c797260e81e6` | 0 |
| IOS1-OL15 | r15-ol-u27.bin (35) | `8da48378d6159c66dab427b3efd47b876d65a4f571e3dd056f1b230d58c67f67` | 0 |
| IOS1-OL16 | r16-ol-u254.bin (35) | `b6341e79e87d3adf791910f2d83a2401f21df6dd391928ed5eac6e531ce7c910` | 0 |
| IOS1-OL17 | r17-lit-ol.bin (35) | `7d4a1d8eec4fd5d191589efcf3f9d115a77c60c310260da7dfe0cad2cff75ef5` | 0 |
| IOS1-OL18 | r18-n44-ol.bin (36) | `2e909965cbeb842c3e6723bd20c4f58812803ba6884921e1f3ef760e30009f7f` | 0 |

OL01/OL05 byte-identical (distinct oracle legs, per R12). Census hex
self-contained in PINSET-R12 (unchanged bytes, cmp-verified via sha).

## Block CC — CC-ACCEPT (64 pins)

Count-consistent forges (copies of R12 vec-cc). M36 TODAY @70000:
6/6 replicas byte-exact vs .raw; 29/29 twin pairs agree, accept set
EXACTLY u=2,3,4 @31B pair-out-identical (== R12, zero drift).

Replicas (raw refs: FLIP 31B `d302eaad…f9f51`, L2R5 44B `e7fe9fb4…22f1`):

| pin | file (clen/rawlen) | sha256 | M36 |
| IOS1-C000 | c000.bin FLIP/e01 (35/31) | `2714f8e5f960122dcc58535f35874dbb53a60ab7d72a2248de2d0a83a065f844` | 31 exact |
| IOS1-C001 | c001.bin FLIP/e05 (35/31) | `2714f8e5f960122dcc58535f35874dbb53a60ab7d72a2248de2d0a83a065f844` | 31 exact |
| IOS1-C002 | c002.bin FLIP/e09 (35/31) | `2714f8e5f960122dcc58535f35874dbb53a60ab7d72a2248de2d0a83a065f844` | 31 exact |
| IOS1-C003 | c003.bin L2R5/e01 (39/44) | `e08932c22faf6f8905c840e41ecb9ffd00039d01c2a0ad9ae45f640c0c4ebe20` | 44 exact |
| IOS1-C004 | c004.bin L2R5/e05 (39/44) | `e08932c22faf6f8905c840e41ecb9ffd00039d01c2a0ad9ae45f640c0c4ebe20` | 44 exact |
| IOS1-C005 | c005.bin L2R5/e09 (39/44) | `e08932c22faf6f8905c840e41ecb9ffd00039d01c2a0ad9ae45f640c0c4ebe20` | 44 exact |

Twins (1B = c006+2k, OL = c007+2k; sha16; full sha in MANIFEST-IOSR1):

| u | 1B pin sha16 | OL pin sha16 | M36 verdict | pair-out (accepts) |
| 0 | C006 `500f9677125ca010` | C007 `1ed07d0b2dace28b` | 0 | — |
| 1 | C008 `a068e2add4b847f5` | C009 `083c5242d725068a` | 0 | — |
| 2 | C010 `842c96c23b73d328` | C011 `862bc1effddf345f` | 31 ident | `8311690bc1afc24c20013f7d70c11ef63441e7265058727f506db3f9d11b4b7e` |
| 3 | C012 `094996e1df2dab75` | C013 `04a51f9d19d412aa` | 31 ident | `f249a62d8f66c34a43e65c8fe8d6e7337410668fa4ae81f0ed98fe6c6a427d4a` |
| 4 | C014 `e6eeb6dd0452dfee` | C015 `2714f8e5f960122d` | 31 ident | `d302eaadabfbadb731337c065847ed783aa53f16d576c369286034510e6f9f51` (=FLIP) |
| 5 | C016 `1fb55e6135c75aaf` | C017 `e2eb02c1caebaaec` | 0 | — |
| 6 | C018 `4b562cd780dc750f` | C019 `e819ac522d814ea1` | 0 | — |
| 7 | C020 `b06d8f13ed639942` | C021 `8322644d7c5b1c3d` | 0 | — |
| 8 | C022 `e1d7a05aed959824` | C023 `8cd7c81b9688f91b` | 0 | — |
| 9 | C024 `6986dd77845ab1ff` | C025 `757d53f9b75e7b57` | 0 | — |
| 10 | C026 `1441f712c3649690` | C027 `1b2732825e5c9087` | 0 | — |
| 11 | C028 `2e45341bd3e3bed0` | C029 `0d0da5fab886a2a6` | 0 | — |
| 12 | C030 `3cd5662f2f647e42` | C031 `1857bb081fc3fdda` | 0 | — |
| 13 | C032 `056df090d083a4fb` | C033 `dcce806d5eeccae3` | 0 | — |
| 14 | C034 `995decfb605d30f1` | C035 `a1cf6bd469ce3edd` | 0 | — |
| 15 | C036 `2f89ca531297e73c` | C037 `78b0ddf40336286d` | 0 | — |
| 16 | C038 `a6b91cdfa476ae30` | C039 `5578cf1d97d3b993` | 0 | — |
| 17 | C040 `e238ac9ddb432784` | C041 `7c3a9f2b0c56f200` | 0 | — |
| 18 | C042 `37278abf5c7d4907` | C043 `6714bfde64fe9349` | 0 | — |
| 19 | C044 `91b0cc2c4781a9b4` | C045 `0f8c1c5252eeb462` | 0 | — |
| 20 | C046 `c6f427bdc5d6ac9f` | C047 `529036e82738824e` | 0 | — |
| 21 | C048 `cae44b1f8ac321e0` | C049 `6d7df781d0b9a7db` | 0 | — |
| 22 | C050 `34df2a6ca838664d` | C051 `7bd20df4ca17436e` | 0 | — |
| 23 | C052 `693785368e14350d` | C053 `3b8727e6a5441305` | 0 | — |
| 24 | C054 `356fa4c2eb839f6b` | C055 `def4e91b0e538878` | 0 | — |
| 25 | C056 `f7f8bbc0926a03a5` | C057 `ac6daf8215bdcd83` | 0 | — |
| 26 | C058 `bb4a013f656e872e` | C059 `e865f8130ecd9679` | 0 | — |
| 27 | C060 `ff106ab66bdd9d77` | C061 `5fd431ce2c557ac3` | 0 | — |
| 254 | C062 `6186e4a61f4d92f7` | C063 `993ad5cfa640c16d` | 0 | — |

Files `c006.bin`-`c063.bin` (+`.raw`) in vec-iosr1/cc/; C015 == C000 bytes.
Accept pair-outs re-verified TODAY: all 3 IDENT + R12-MATCH.

## Block R19 — R19-CC-ACCEPT (32 pins)

R19 count-consistent forges (copies of R12 r19/). M36 TODAY @70000:
6/6 replicas byte-exact vs .raw; 13/13 twin pairs agree, accept set
EXACTLY u=18,19,20 @45B pair-out-identical (== R12, zero drift).

Replicas (raw refs: D1 45B `49e3aed3…115c3`, D2 46B `b22d3625…cdbc`,
D3 47B `ac2a17cd…648d`, D4 68B `a92fd455…5a6a8`, D5 65B `0ef0302c…74eb5`):

| pin | file (clen/rawlen) | sha256 | M36 |
| IOS1-R006 | r006.bin D1/u20 (35/45) | `0c490cca0fbe3cc9b8a07b2918fbc460ae8a3381327d62d109d23982a2252699` | 45 exact |
| IOS1-R007 | r007.bin D2/u20 (36/46) | `4445135171a5d934e512b6e40c3ed0e8fce73214d26f9b48367bf5d276eea5fe` | 46 exact |
| IOS1-R008 | r008.bin D3/u10 (40/47) | `cde24450c2682d86520dd9c9becb53a3fcf828c907ad620722998968789adf6e` | 47 exact |
| IOS1-R009 | r009.bin D4/u20 (41/68) | `0250de67d1e8d0e37d075b8ad8efdf0cc8bc956bf7e105f2a0ca034d1f211fb6` | 68 exact |
| IOS1-R010 | r010.bin D5/u20 (37/65) | `2b7fca0e29e13e64c7cebcf4b0f7339b33d38461837091f36bc10ee5ff2c3af8` | 65 exact |
| IOS1-R011 | r011.bin FLIP/u4 (35/31) | `2714f8e5f960122dcc58535f35874dbb53a60ab7d72a2248de2d0a83a065f844` | 31 exact |

Twins (1B = r018+2k, OL = r019+2k; sha16; full sha in MANIFEST-IOSR1):

| u | 1B pin sha16 | OL pin sha16 | M36 | pair-out (accepts) |
| 0 | R018 `93d1b81042eab6ee` | R019 `68e936355acf52ef` | 0 | — |
| 1 | R020 `0507eb7778ae72a7` | R021 `73efb1c1fce116fe` | 0 | — |
| 2 | R022 `2020783d70847f55` | R023 `5a5b0d3d24058a02` | 0 | — |
| 7 | R024 `23bfcf87ac6a2605` | R025 `3f58a2e04684a27c` | 0 | — |
| 8 | R026 `9eaad3c998ee09f5` | R027 `23129fa0a045242c` | 0 | — |
| 14 | R028 `da159d0602846407` | R029 `f569061a864d5d96` | 0 | — |
| 16 | R030 `b791d531ada139f2` | R031 `7000d2ab5b442eed` | 0 | — |
| 18 | R032 `2f23818ec1ca626d` | R033 `7c4421efbfa854d5` | 45 ident | `342390e0fd00d787e9b25d18cc50e0e59cb6a672986c165acf5cab24b3ddb4d0` |
| 19 | R034 `ecdb7f32b2624162` | R035 `9f22b8322857b8ac` | 45 ident | `994caa6f2777878f7b40cf7030ec2f6a502732cf1cfd9ce98273f6f0bfa0ae92` |
| 20 | R036 `a1d05120312b1e68` | R037 `0c490cca0fbe3cc9` | 45 ident | `49e3aed362ab64a0af84be497f79b615d6d71167dda91dead9731972de1115c3` (=D1) |
| 21 | R038 `4286370ca326e20a` | R039 `65c32ac8d5ad9cca` | 0 | — |
| 27 | R040 `c72da1dc7488b140` | R041 `e3df3516a19a9c27` | 0 | — |
| 254 | R042 `ec46b3374fca62bc` | R043 `0d188befa9a10b13` | 0 | — |

Files `r006.bin`-`r043.bin` (+`.raw`) in vec-iosr1/r19/;
`r000.raw` carried as unpinned D1-raw ref (not a pin).
Accept pair-outs re-verified TODAY: all 3 IDENT + R12-MATCH.

## Block W — R7R1-29 WATCH (29 pins)

u7 r7r1 vectors (all 51B, tag-01 containers). No oracle verdict:
M36 behavior is the baseline, DUT-day watches for delta.
M36 TODAY @70000: 29/29 ret 0 (all refuse). Full sha in MANIFEST.

| pin | file | sha16 | M36 |
| IOS1-W00 | s00-n000057-runs.bin | `c6757894a0097a3a` | 0 |
| IOS1-W01 | s01-n000063-edge-v1.bin | `b841060367bc2854` | 0 |
| IOS1-W02 | s02-n000059-zeros-v1.bin | `c44c83a0b3d485bb` | 0 |
| IOS1-W03 | s05-n000064-runs.bin | `8b2f3c668f0e2529` | 0 |
| IOS1-W04 | s06-n000074-random.bin | `bc316dd5f47a6966` | 0 |
| IOS1-W05 | s06-n000100-zeros.bin | `5506fb6d5d328b63` | 0 |
| IOS1-W06 | s08-n000060-zeros.bin | `edce3a18805343ac` | 0 |
| IOS1-W07 | s10-n000056-random-v1.bin | `4da1c07ff9f6672e` | 0 |
| IOS1-W08 | s12-n000057-runs.bin | `ce2ec39e746b0549` | 0 |
| IOS1-W09 | s12-n000100-zeros.bin | `3dcc01687776850a` | 0 |
| IOS1-W10 | s16-n000054-edge-v1.bin | `631ca7a3abc1753b` | 0 |
| IOS1-W11 | s17-n000063-runs-v1.bin | `16d2a108594085f2` | 0 |
| IOS1-W12 | s22-n000058-zeros.bin | `4428e265aa86c6a0` | 0 |
| IOS1-W13 | s25-n000060-random.bin | `e20b3a415ae04218` | 0 |
| IOS1-W14 | s27-n000056-edge.bin | `574d0e2d481ca97d` | 0 |
| IOS1-W15 | s30-n000062-runs-v1.bin | `4f343d3fd80d028b` | 0 |
| IOS1-W16 | s32-n000058-random-v1.bin | `d6da0a1631664ac8` | 0 |
| IOS1-W17 | s36-n000100-zeros.bin | `075b6248f7718ef6` | 0 |
| IOS1-W18 | s37-n000050-runs.bin | `02fdf782f88abb06` | 0 |
| IOS1-W19 | s37-n000060-random.bin | `7eaf669d088b55a9` | 0 |
| IOS1-W20 | s38-n000073-zeros.bin | `ba12161ece052858` | 0 |
| IOS1-W21 | s40-n000064-zeros.bin | `936ffa16cf013e4e` | 0 |
| IOS1-W22 | s51-n000058-random.bin | `a638e8c824e60215` | 0 |
| IOS1-W23 | s52-n000059-runs.bin | `e37277fe51a876d3` | 0 |
| IOS1-W24 | s55-n000058-edge.bin | `6dc64a930bfc1b32` | 0 |
| IOS1-W25 | s57-n000059-zeros.bin | `597d16f4eb6e04d0` | 0 |
| IOS1-W26 | s57-n000064-random.bin | `f9c76469631c989b` | 0 |
| IOS1-W27 | s58-n000055-edge.bin | `a011bef15ed1e458` | 0 |
| IOS1-W28 | s59-n000057-zeros.bin | `40483334aab5b702` | 0 |

## Block E — PORT-ENC GOLDENS (18 pins, u32-record fallback)

u32-golden record: ENOENT (zero `*golden*` files cleanroom-wide).
Fallback per brief: port-enc goldens minted TODAY from the
DUT-identical encoder — portrepo `lzmesh_enc.c` == R3 M35-DUT enc
verbatim on all 4 markers (5735 lines / 206343 B / sha `c605ad41…` /
md5 `4a99a054…`). CLI: rebuilt `ios_golden_cli`, `enc <sel>` on stdin.
6 raw inputs × 3 sels (e01/e05/e09); all rc=0, stderr silent.
Provenance: flip/u19 goldens byte-exact vs Q8 oracle natives x3 sels;
all 6 inputs sel-identical (1 golden sha per input).
M36 TODAY @70000: 18/18 decode roundtrip-exact vs .raw.
CAVEAT: u32-fire UNCONFIRMED on these inputs (trigger doc out-of-wall);
pins are enc-byte goldens + decode expects, not proven u32-shape covers.

| pin | raw input | golden (clen) | golden sha256 | M36 dec |
| IOS1-E-flip | A14 X2 B14 Y (31B) | e-flip (31) | `e6eeb6dd0452dfee6da59d338f6c7de6e03a5319489d00aa8d2949c324b0c4b9` | 31 exact |
| IOS1-E-u19 | A12 B12 (24B) | e-u19 (25) | `3f83cac231f3dc678ff3155eba1b459f7bb5884d8ff6b8b1be8c2dbc95f2fe6e` | 24 exact |
| IOS1-E-n44 | A18 X2 B22 Y2 (44B) | e-n44 (32) | `aa2a3c8c4a656ce2618a8bad337470c3a572ed2a53b217e7505204136e8e1a66` | 44 exact |
| IOS1-E-run100 | A100 (100B) | e-run100 (23) | `6f123198315fb3fe3e5ed8e04b06f0c21437d9c098a29bd1bbeba19028575fea` | 100 exact |
| IOS1-E-zero64 | 00x64 (64B) | e-zero64 (23) | `eb6f4405c6cbc563cb50efcdd0be9e0896d717841fa8fa4ba653f427df5ba110` | 64 exact |
| IOS1-E-abc100 | (ABC)x34[:100] (100B) | e-abc100 (26) | `1a6506319e698248761829fbdfefce8f52bb227cfab98edffa4dc48220002151` | 100 exact |

(Each row = 3 staged files, one per sel, byte-identical:
`e-<input>-e01/e05/e09.bin` + `e-<input>.raw` in vec-iosr1/enc/.
Flip golden sha == R12 C014 sha: FLIP nat triple-agree holds.)

## Counts + repro (task 1 close)

- Pins: 161 = 18 OL + 64 CC + 32 R19 + 29 WATCH + 18 ENC.
- M36 TODAY: `score_iosr1.py` 161/161 OK, 0 FAIL, exit 0.
- Files: `vec-iosr1/` (264-line MANIFEST-IOSR1.txt covers staged
  .bin/.raw); `out-iosr1/score.txt` full per-pin log.
- Repro: `./redrive_iosr1 70000 <outbase> <files...>`;
  `python3 score_iosr1.py` (exit 0 = green). Enc goldens:
  `./ios_golden_cli enc <e01|e05|e09> < e-<input>.raw`.

## Task 2 — DUT-STATE: HELD (no DUT, no contact)

- iOS-DUT record: ABSENT (no DUT-named record under ios/ or iostarget/).
- R3 record (allowed) corroborates: "no physical-device run (none
  attached)" (§5a), "no physical old device attached, same as R1–R2"
  (§3); R3 executed on booted iPhone 17 Pro sim, not a device.
- Verdict: DUT-day HELD. Zero DUT contact attempted (per brief).
  All expects in this file are M36-TODAY; no DUT legs claimed.

DUT-DAY RERUN RECIPE (for the DUT-present run):
1. Pre-reqs: device attached; re-verify DUT merge-state FIRST
   (enc 5735L/206343B sha `c605ad41…`, dec 1767L sha `e181dbf0…`
   per R3 §0 — if DUT moved past M35, Task-3 caveat changes).
2. Stage: copy `vec-iosr1/` verbatim to the runner dir (no edits;
   verify `MANIFEST-IOSR1.txt` before + after transfer).
3. Host dry-run first (host_cli, same sources/flags), then sim/device
   (`sim_cli dec|enc`, shell stdio redirect, explicit UDID in log).
4. Decode legs (161 files): `sim_cli dec e05 < pin.bin > got.bin`;
   record rc + output bytes per pin. Compare vs M36 expects herein:
   OL → EXPECT DIVERGE (Task 3); CC/R19 → expect exact match;
   W → record-only (delta vs M36-0 baseline); ENC .bin → expect
   roundtrip-exact. Optional: repeat at e01/e09 (sel-ident assert).
5. Encode legs (18): `sim_cli enc <e01|e05|e09> < e-<in>.raw`;
   expect byte-exact golden sha (table E) + silent stderr.
6. Score: append DUT-DAY section to this file (per-pin DUT ret +
   out-sha + delta-vs-M36 verdict). Healthy-at-M35 gate: OL diverge
   pattern present + CC/R19 exact + ENC exact + W recorded.

## Task 3 — R3-NOTE: one-tree-behind caveat (DUT=M35 vs M36)

DUT (R3 §0) = M35 CLOSED: enc-u32 SHAPE-R-TC2 + dec-c19 B2-accept leg.
Lane = M36: per Q8 §c, c19 accept-ening was oracle-DIVERGENT (fail-open)
and u6x/M36 restored refuse-agreement with the oracle (30/30 refuse).
So the decode-side delta is DIRECTIONAL: M35-c19 ACCEPTS shapes M36
(and the oracle) REFUSE. R3 §5 quantifies the merge fallout: 8 stale
unit pins, = 5 over-long-5B + 3 D1-COMP flips. R3 §2: the 558-suite
never feeds the DUT an over-long-5B forge (c19 target shape absent) —
this pinset is the FIRST absolute over-long probe of the DUT.
Per-set DUT-day predictions (M36 expects above stay normative):

- OL (18): EXPECT SPLIT — the c19 signature. Over-long members
  (OL01–OL06, OL12–OL16, OL17 lit-pos, OL18 n44; 13 pins) → DUT
  PREDICTED ACCEPT (fail-open witness; M35-T5 claimed 12/12 ACC,
  oracle-refuted but code-plausible). Minimal-form 1B twins
  (OL07–OL11; 5 pins, NOT over-long) → c19 should not fire,
  predict DUT == M36 refuse. Any other pattern = investigate.
- CC/R19 (96): predict DUT == M36 exact (minimal-form forges, not
  over-long; c19 has no target). CAVEAT A: R12's cross-tree agree was
  M35-RECON (strip-u6x copy), not the M35-DUT binary — recon≠DUT, so
  agree is predicted, not proven. CAVEAT B: R3's 3 D1-COMP flips —
  R19 D-family pins (R006–R010, R036/R037) touch the flipped shape
  class; DUT-day must eyeball these even under predict-agree.
- WATCH (29): predict PROBABLY refuse (M36 baseline all-0); shapes
  unknown, record-only. Any DUT accept → check over-long-5B form
  first (c19 fire?) before assuming a new delta.
- ENC (18): encode legs IMMUNE to behind-ness (goldens minted from
  the DUT-identical enc verbatim — same code, must match byte-exact).
  Decode-of-golden legs (minimal-form natives) → predict DUT == M36
  roundtrip-exact; a miss here would implicate non-c19 M35/M36
  decode drift (u6x-group changes are out-of-wall detail).
- Enc-side delta: NONE (u32 closed in M35, in DUT; no M36 enc change
  evidenced in allowed reads). Behind-ness is decode-side only.

## Gaps (not pin-blockers)

- u32-fire unconfirmed on ENC inputs (trigger doc out-of-wall);
  pins are enc-byte goldens, not proven u32-shape covers. True
  u32-TC2 shape pins need the merge-lane trigger (forbidden here).
- DUT-day held (Task 2). OL DUT-ACCEPT predictions untested.
- R12-scope carries (REV-8, U18 cap-artifact) intentionally unstaged:
  not in the tasked 4 sets; DUT-day can add them from vec-r12.
- `tmp/impldec/lzmesh_dec.c` drifted past M36 (ae4a7e46…, line 602);
  future pinners must keep using `u6y_work/dec_m36.c` (`be43628b…`).
