# PARITY.md — sim-vs-host LZMESH encoder parity (03 R3.41 bitstream holds-on-both)

25/25 byte-identical at 0xE05. 0 divergences. Verdict: HOLDS-ON-BOTH. [MEASURED; verdict INFERRED chain: 25/25 cmp + 100/100 matrix + 9/9 selector file cmp + 18/18 selector cross]

## Builds (two distinct Apple builds) [MEASURED]

- host: macOS 27.0 26A428. dladdr(compression_encode_buffer) -> /usr/lib/libcompression.dylib. 83 dyld images.
- sim: iOS 27.0 (24A434), device cleanroom-re 5AA8FDFD-343E-4478-B090-3C2FCC6DA0A1 (already-booted, simctl spawn only, Simulator.app never launched). dladdr -> $DYLD_ROOT_PATH/usr/lib/libcompression.dylib (RuntimeRoot cryptex mount). 48 dyld images.
- both: dec_scratch 65536, enc_scratch 1388428. selectors E00/E01/E05/E09 all accepted.
- probe: parity_probe.c (own, deterministic in-process corpus), built host (macOS SDK) + sim (-target arm64-apple-ios27.0-simulator). sim reads/writes host scratch directly via spawn (verified). date 2026-09-16.

## 1. Byte-identity at 0xE05, 25 cases [MEASURED]

Corpus: degenerates (00-04), runs (05,17), periods (06-11), text (12), binary (13), random (14-16), sparse (18), distance-9K repeat (19), block-boundary mixed 16K/32K/64K/100K/200K (20-24). sha256 = shared value (host == sim). cmp + shasum + probe-SHA triple oracle.

| id | input shape | IN | ENC | sha256 (host == sim) | cmp |
|---:|---|---:|---:|---|---|
| 00 | empty | 0 | 1 | a8100ae6aa1940d0b663bb31cd466142ebbdbd5187131b92d93818987832eb89 | = |
| 01 | 1B 'A' | 1 | 7 | 12350ded0afb8066b2ed60515c53e98ccc0cfa8e023a0065ef9d229a0cb66195 | = |
| 02 | 2B 'AB' | 2 | 8 | d87b82e004a4325cdd44ca64741052c10a66937d23f677948d689324a15f1006 | = |
| 03 | 21B 'A' stored-side | 21 | 27 | 080664af4562d2c25cf30284a786455126b493591a4a2978ff3b5df3b3643aa7 | = |
| 04 | 22B 'A' compressed-side | 22 | 23 | 2e7b4d29283bd8dd38b68f289ef2e457c013fee23401520c50462574c0402e48 | = |
| 05 | 1K 'A' run | 1024 | 27 | a9326d1708856c85d7930647f42c971ee41f2474c60e4171ff8f8feab3636b6b | = |
| 06 | 1K period2 AB | 1024 | 29 | a533844a3b7571f4a3f263cf867aeb51bf2090adfc31f3297ec9b08d94b29095 | = |
| 07 | 1026B period3 | 1026 | 30 | b27bceff3741650b595adebc2c7445e81f290953f8b883a97502a9869c965a15 | = |
| 08 | 1K period4 | 1024 | 32 | 7ded1167e60df1d6e6c22c4d2c5c7e405262fcbad23e4ead861907b254dfd730 | = |
| 09 | 1K period8 | 1024 | 36 | 79663cc1ef004944d5250f62f689e254e0aae2c8ffa3a69f95dce523d69eacbe | = |
| 10 | 1K period16 | 1024 | 49 | 5dcf6e2653ca74dc6e9ae1e03a63d8f7aaa842178ebf7e3180433ecfdbe12574 | = |
| 11 | 1K period64 | 1024 | 97 | b5b378b4ef75199bb22ab04cf63324a200a6788ec82c004d9bbe1eb33b16ce77 | = |
| 12 | 4K English text | 4096 | 281 | 3581d0812adc471dfef0b2fc2b41aab88efe26acb048325478ab1046087ddfbc | = |
| 13 | 1K binary 0..255x4 | 1024 | 289 | 3f26fcae1607e10ed005ccfac4c7f6c8ca2c0e14ef6e7c820d6db57218f65bfd | = |
| 14 | 4K random256 | 4096 | 4102 | 09a00d85d06aa94f7007e24828bac6887344023d94a868c29da30ec130ab8679 | = |
| 15 | 4K alpha2 | 4096 | 797 | 41d1ac0f6c24c84b5e60c73fffc1224c05b31a9989a7cef74327674d7b8aa695 | = |
| 16 | 4K alpha4 | 4096 | 1432 | 5861eaff62062bc193d623273f92f8cb164342d3266be260562b09b0cfe3b6f1 | = |
| 17 | 4K zeros | 4096 | 27 | dd1078ad1a834dc821672e92ca778834db3ae2f35781c2a99ad81d7502cbe00a | = |
| 18 | 4K sparse | 4096 | 83 | 60c057c0f383670046ffea951462d354ba9e16f2a0a397adf24abe0646b0b690 | = |
| 19 | 10K dist-9K repeat | 10240 | 703 | 79bd47104f7a6f9b43362cb7b49bc3e2779feaa13e111df71c0a44d60c8f734b | = |
| 20 | 16K mixed | 16384 | 10224 | f7792555203991d5b1f7c0b021cb00fc686509cba0605183067df3498e010f93 | = |
| 21 | 32K mixed 2blk | 32768 | 23884 | 65a0f52e74a6c9b82a94c8115b410f05ed045d24545311e9415f7ba254074260 | = |
| 22 | 64K mixed 3blk | 65536 | 50911 | 9f640c0cc2e9d8f98ad2946ccbdcff7f9aa04c7167b73aa8115b491734240eea | = |
| 23 | 100K mixed 3blk | 100000 | 79456 | 14aeb9cf276e0f293c7679d6b162e2a91738bef8d82a399447794af1b4e296a8 | = |
| 24 | 200K mixed 5blk | 200000 | 162073 | fd43b563527c19865c24b15583a4f40a024205ada0aa2fcfccddb7ab0a2ae22f | = |

IDENTICAL 25/25. DIVERGENCES none. No diffs (nothing to attach).

## 2. Selector spot-check E00/E01/E09 x cases 05/12/14 [MEASURED]

Encode parity (table SHA + file cmp): 9/9 identical. Decode: all 9 decode under E05 decoder both sides (RT 1 in tables).

| sel | case05 ENC/SHA= | case12 ENC/SHA= | case14 ENC/SHA= |
|---|---|---|---|
| E00 | 27 03da918a…17dee5 | 2509 8d50f003…84571 | 4102 09a00d85…8679 (==E05) |
| E01 | 27 a9326d17…6b6b (==E05) | 260 14d39798…7ac66 | 4102 09a00d85…8679 (==E05) |
| E09 | 27 a9326d17…6b6b (==E05) | 281 3581d081…dfbc (==E05) | 4102 09a00d85…8679 (==E05) |

host==sim per cell 9/9 (file cmp). Cross-decode file matrix: host-dec-sim 9/9, sim-dec-host 9/9.

Side observation [MEASURED]: E01 case12 260B < E05/E09 281B. Non-monotonic level ratio on this input. Touches prior "monotonically better E00<E01<E05<E09" claim; parity unaffected (both sides agree).

## 3. Decoder cross-check matrix (decode always 0xE05) [MEASURED]

| decoder \ bytes | host bytes | sim bytes |
|---|---|---|
| host decode | 25/25 MATCH | 25/25 MATCH |
| sim decode | 25/25 MATCH | 25/25 MATCH |

100/100. Plus selector cross 18/18 (9 per direction). Local RT 25/25 both tables.

## Supporting validations [MEASURED]

- degenerates exact: 00 `ff`, 01 `000100000041ff`, 02 `00020000004142ff`. match.
- threshold tags: 21B run tag 0x00 (stored), 22B tag 0x01 (compressed). match.
- determinism (table-run vs file-run, separate encodes): host 25/25, sim 25/25.
- block walk (S2.8 grammar) 50/50 OK, terminator exact, decoded-sum == input. multi-block: 21:2, 22:3, 23:3, 24:5, identical counts both sides. case14 single raw (incompressible fallback).

## Verdict

HOLDS-ON-BOTH: yes for encoder bitstream at 0xE05 over 25-case corpus + selector spot E00/E01/E09 + full decode cross-matrix. Closes CR-035 OPEN limb (sim-vs-host parity). [INFERRED chain above; all inputs MEASURED]

## Logs (this dir)

host-E05.txt sim-E05.txt host-E00/E01/E09-3.txt sim-E00/E01/E09-3.txt hostenc/ simenc/ host-shasum.txt sim-shasum.txt x-host-dec-host.log x-host-dec-sim.log x-sim-dec-host.log x-sim-dec-sim.log selhost/ selSim/ sel-host.log sel-sim.log sel-xhs.log sel-xsh.log parity_probe.c probe-host probe-sim linkcheck.c link-host link-sim probe-env.c HOSTVIS.txt. Device left booted (not mine to shut down).
