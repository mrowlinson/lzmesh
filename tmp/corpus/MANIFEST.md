# Corpus manifest (differential-driver lane)

Generator: `python3 gen.py` run in this directory (stdlib only).
Regenerates inputs/ and this file deterministically.
NOT built here (sibling lanes): LxD sweep files, random-alphabet files.

Semantics: run_A len=N; run_AB len=2N; period minimal period exact;
structured families prefix-nested, byte-exact via truncation
(may end mid-token/row/line).

| file | bytes | sha256 | generator |
|---|---|---|---|
| code_004096.txt | 4096 | 0041908eb6ce1e231bfe01a30c26a47593432dc75112282a01e469e6482ea072 | token soup seed=0xC0DE01, prefix-nested |
| code_065536.txt | 65536 | dd72868acc6f875778ba96498936242d75556b190eb6e0812635c79bc7b31c41 | token soup seed=0xC0DE01, prefix-nested |
| code_1048576.txt | 1048576 | a340ddb69827288c0747de0b329f8d2ce7703ee91d55980e6c15540b3a4879b2 | token soup seed=0xC0DE01, prefix-nested |
| csv_004096.csv | 4096 | ea73d354fead63b86333d2ed38f458200ed97b4e58fce99e7494322789b24153 | csv rows seed=0xC57E77, prefix-nested |
| csv_065536.csv | 65536 | c8e325dfc21fd89df5eae81f95ed146b96e650ec2bf3d8391b85b0de1dd41a42 | csv rows seed=0xC57E77, prefix-nested |
| csv_1048576.csv | 1048576 | 2dc45778b14da15885dbc7f4cbe4545337f40d53f22407530bb2ef98dd0556c6 | csv rows seed=0xC57E77, prefix-nested |
| json_004096.ndjson | 4096 | c1a75b55e1b048ceddeba61a09b662357f228e2e1030619ec003d45bd8e9d1ec | ndjson docs seed=0x150909, prefix-nested |
| json_065536.ndjson | 65536 | 2a792dd0ebee70658e061f1a35203b6740689b43254c1aaf88d392cb95e51657 | ndjson docs seed=0x150909, prefix-nested |
| json_1048576.ndjson | 1048576 | 0444a1863d9c8c5ca95c5b9e770ec4a23fbd19a46d7cb9be34379bcc28a41e52 | ndjson docs seed=0x150909, prefix-nested |
| lit_1_00.bin | 1 | 6e340b9cffb37a989ca544e6bb780a2c78901d3fb33738768511a30617afa01d | fixed bytes (see filename) |
| lit_1_A.bin | 1 | 559aead08264d5795d3909718cdd05abd49572e84fe55590eef31a88a08fdffd | fixed bytes (see filename) |
| lit_1_FF.bin | 1 | a8100ae6aa1940d0b663bb31cd466142ebbdbd5187131b92d93818987832eb89 | fixed bytes (see filename) |
| lit_2_00.bin | 2 | 96a296d224f285c67bee93c30f8a309157f0daa35dc5b87e410b78630a09cfc7 | fixed bytes (see filename) |
| lit_2_AB.bin | 2 | 38164fbd17603d73f696b8b4d72664d735bb6a7c88577687fd2ae33fd6964153 | fixed bytes (see filename) |
| lit_2_FF.bin | 2 | ca2fd00fa001190744c15c317643ab092e7048ce086a243e2be9437c898de1bb | fixed bytes (see filename) |
| lit_3_00.bin | 3 | 709e80c88487a2411e1ee4dfb9f22a861492d20c4765150c0c794abd70f8147c | fixed bytes (see filename) |
| lit_3_ABC.bin | 3 | b5d4045c3f466fa91fe2cc6abe79232a1a57cdf104f7a26e716e0a1e2789df78 | fixed bytes (see filename) |
| lit_3_FF.bin | 3 | 5ae7e6a42304dc6e4176210b83c43024f99a0bce9a870c3b6d2c95fc8ebfb74c | fixed bytes (see filename) |
| lorem_004096.txt | 4096 | 1604a36f857b42083a54bc02e28a49a8e45f7eaf54767ab12f1cba57aabdce9f | lorem word-rotation, prefix-nested |
| lorem_065536.txt | 65536 | d3fbc1318f5980e20d821f504279fefc2c01cd2054c9e3b4d012d273f8efb308 | lorem word-rotation, prefix-nested |
| lorem_1048576.txt | 1048576 | 2501eb5a6e0867d2359642bea292b65930a1c4b6bdfc43fb66136480a9820301 | lorem word-rotation, prefix-nested |
| period_p03_len001024.bin | 1024 | 1bef876f90f9a6c5491204fccf304ba515047e2d9744987b6bb03353cf2f004b | unit=bytes(0x30+i), tiled+truncated |
| period_p03_len065536.bin | 65536 | 8f6c66517922644849588aa26465edf7be380198cdc274ff22323250247fdd4b | unit=bytes(0x30+i), tiled+truncated |
| period_p04_len001024.bin | 1024 | 16b0b7fd468cde4bf9ef0c2fbc05c5562fadabdfb8908c7095ce1a95aaed50d3 | unit=bytes(0x30+i), tiled+truncated |
| period_p04_len065536.bin | 65536 | 0a634f10fd608fafe8acbe9127ab329c733cc98b3e6170bd33842d5c6fc2941e | unit=bytes(0x30+i), tiled+truncated |
| period_p08_len001024.bin | 1024 | 31dee367bb94857403230dc343bff301488bc90f871d7bc413479454731d16b6 | unit=bytes(0x30+i), tiled+truncated |
| period_p08_len065536.bin | 65536 | 804f0b1aa717037c857d3524115e6456b2f91bae8393f9cce834286e3450c31a | unit=bytes(0x30+i), tiled+truncated |
| period_p16_len001024.bin | 1024 | 6bf92b60d7dc10d368e8195f3a05e6d651d7101cdcd2ccea773957de62b22c09 | unit=bytes(0x30+i), tiled+truncated |
| period_p16_len065536.bin | 65536 | 152f7706aa3a7f6f0aa05213a9a0da84f5792583c1a98ff7ffc08b9f681f5908 | unit=bytes(0x30+i), tiled+truncated |
| period_p64_len001024.bin | 1024 | f5a903fbe9b25c0dc5703a27b9383cbeca07bd4722f3bded4117e5c90b524afa | unit=bytes(0x30+i), tiled+truncated |
| period_p64_len065536.bin | 65536 | 873b491c81cbcd56c5dcb2fc116f43f0a40feac256032d1072087037bb093cff | unit=bytes(0x30+i), tiled+truncated |
| run_AB_n0000000.bin | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | b"AB"*N (len 2N) |
| run_AB_n0000001.bin | 2 | 38164fbd17603d73f696b8b4d72664d735bb6a7c88577687fd2ae33fd6964153 | b"AB"*N (len 2N) |
| run_AB_n0000002.bin | 4 | 741304c81459c3abb2f47b6d46de04f8be0b3dd9319e401fe1c0006e175323b7 | b"AB"*N (len 2N) |
| run_AB_n0000003.bin | 6 | d40442ca542e9c04f957a1fced9e9727391c2d2bf1458228d4d534a031e3c277 | b"AB"*N (len 2N) |
| run_AB_n0000004.bin | 8 | 06e39dc6170e54239d73836b0574a2482720539f91ed8ca308b9e3a1a51225d2 | b"AB"*N (len 2N) |
| run_AB_n0000005.bin | 10 | fdb4bb3257417896b8e313eaf4979255e74f141fa2ea76bcbe76fa70d3643c7d | b"AB"*N (len 2N) |
| run_AB_n0000006.bin | 12 | 515c2f31b51a02c3d8558f3f7cc897ecfbca9887d007576dc37d72c7190ff3fa | b"AB"*N (len 2N) |
| run_AB_n0000007.bin | 14 | 300450aabd62d7ece29de40eb9f810fc4c8127293a75718c8ddfcfe7e7139cb7 | b"AB"*N (len 2N) |
| run_AB_n0000008.bin | 16 | a76be11a5fcfa5302de6937a2cc5b16148a9f87530fd826ef497755c3035b37f | b"AB"*N (len 2N) |
| run_AB_n0000009.bin | 18 | 350f00ebbfcf617b5a26a34724186f994d6981f7e6327fb953879104a9986f96 | b"AB"*N (len 2N) |
| run_AB_n0000010.bin | 20 | 973df773aed41f2619068f8a96379945ab0f347dbef4ed37d6340fe80d35ab92 | b"AB"*N (len 2N) |
| run_AB_n0000011.bin | 22 | 5e7fcfcf2a0ca7bc588c0d18b108b2a478f9774ca4daca535feb8c64d3060703 | b"AB"*N (len 2N) |
| run_AB_n0000012.bin | 24 | 502c6a5d6a131304c378f99197a1e53a2266fbf334e1019da135fa8eb197776c | b"AB"*N (len 2N) |
| run_AB_n0000013.bin | 26 | 47225c8f9d725d3ab40efd70f5f9a3e502db969305c8f1324153837ae232f990 | b"AB"*N (len 2N) |
| run_AB_n0000014.bin | 28 | 66e4aa7418f1682d4450c5764cb1bba29ece291c5a30e204cbafbe755fbf8b4c | b"AB"*N (len 2N) |
| run_AB_n0000015.bin | 30 | 10c258e4ab5fd28a1f414d2a04d5c21770dd534b22b6dcd0a1a038b0ba943239 | b"AB"*N (len 2N) |
| run_AB_n0000016.bin | 32 | 843355d4a7728fd77dbe6d23c80cf8a436f5215e398be2914b143c38abc06673 | b"AB"*N (len 2N) |
| run_AB_n0000017.bin | 34 | d0ca0fe338b16c7c044d277b58d3248388e760f1892f130408999256190179f0 | b"AB"*N (len 2N) |
| run_AB_n0000018.bin | 36 | 993eb5bfaed68de92c9318cc365aba1a63436d97a7090491d77992d66d6f98c2 | b"AB"*N (len 2N) |
| run_AB_n0000019.bin | 38 | 624d6a8c2c932122e73eab3d302e6b35ddc1f5f93822639630ec4aac9c966786 | b"AB"*N (len 2N) |
| run_AB_n0000020.bin | 40 | 9075068f680e2528afc7b2015b51d7c5597c00cd9826319328432689e7bd54b3 | b"AB"*N (len 2N) |
| run_AB_n0000021.bin | 42 | eb8a33f0e694834b26b896f0a7f139873d3dee4a48e3f77e6e59f0427db89667 | b"AB"*N (len 2N) |
| run_AB_n0000022.bin | 44 | b0b0c4f3fadac553e486526d5777b6bacc7efc52e61ba8d71f2e18df76bf1273 | b"AB"*N (len 2N) |
| run_AB_n0000023.bin | 46 | 407053914a459cbb819b8ac99c3a77ea5447ed1b6ebd2a176794a0719a5de2e1 | b"AB"*N (len 2N) |
| run_AB_n0000024.bin | 48 | 43c961348d0cded3b61d4bfe778dfcfc36c23178aec7abf91a696f8cce1618c9 | b"AB"*N (len 2N) |
| run_AB_n0000025.bin | 50 | effe2d41d9f885b745f82e65822e2a8f576766f3342e77c22f71f3d8c2ecf54c | b"AB"*N (len 2N) |
| run_AB_n0000026.bin | 52 | c41226c4f1aead4d3267ad6c101e034f224b8189f464cc420adeae564ce67b48 | b"AB"*N (len 2N) |
| run_AB_n0000027.bin | 54 | 63ba5375a4f507f8902b1e261ed0f073d9b76ca0cc7298c65aa4c17f242df492 | b"AB"*N (len 2N) |
| run_AB_n0000028.bin | 56 | 4c3b1fa6a96c2a88d5109d9f4909b78e43e4ece20465723a013d82d45556f3d1 | b"AB"*N (len 2N) |
| run_AB_n0000029.bin | 58 | fd084d9b703cc9f08d0c67e130a46872009edebffdc09fdad06f9f5fdc38b810 | b"AB"*N (len 2N) |
| run_AB_n0000030.bin | 60 | 092fbe4e7a6597398932c26916081ce315469c1e49d8416f9929cd1bbb302653 | b"AB"*N (len 2N) |
| run_AB_n0000031.bin | 62 | b3fdb58dd1329b1ad240c31885f4154535daeb97dbb4fa382dc177c72219b4d9 | b"AB"*N (len 2N) |
| run_AB_n0000032.bin | 64 | 55bfeb1122c2a6c4bdd8ac22c8e811d6b0baeac6d6f0a3893e47e5c13aa2ee1c | b"AB"*N (len 2N) |
| run_AB_n0000033.bin | 66 | b143657560bb3213c08fad5a034fd03f4fec53a4a65b84c4c6af297e1cc4ffea | b"AB"*N (len 2N) |
| run_AB_n0000034.bin | 68 | e9c16fa41a94b4e0fdd51f803d662a0f889778d985f65ae3fc50c3d8f3a60c3c | b"AB"*N (len 2N) |
| run_AB_n0000035.bin | 70 | 40c9a0b13f045951b1244cf9ca585591ba575b0978c63d90b702323eb35a7ef9 | b"AB"*N (len 2N) |
| run_AB_n0000036.bin | 72 | 28a892b56ff29df6911b0bf0d316d3da33c1e216b312840b166eb6f2c9f51e2f | b"AB"*N (len 2N) |
| run_AB_n0000037.bin | 74 | 26da916254b79ca6c7cd060ed1b7dfcd315545b75ffc6c0c802ec994b9923cbe | b"AB"*N (len 2N) |
| run_AB_n0000038.bin | 76 | d750e137fea5dd937d1781615b9fba27b52a0fb2caedf44e7f9ddabd84ad014b | b"AB"*N (len 2N) |
| run_AB_n0000039.bin | 78 | a491c34e913dccc847b77d68beefbe238690a0b50a0115050856037861d0eebb | b"AB"*N (len 2N) |
| run_AB_n0000040.bin | 80 | 3113b746f540ab0fe50badf7d78e833198e11aac1eae73ad7c0b8fc271aabc66 | b"AB"*N (len 2N) |
| run_AB_n0000064.bin | 128 | d0793ecb56ec81e9e8db4bb616ff95b727b4b910e14a61df024356504030e9eb | b"AB"*N (len 2N) |
| run_AB_n0000256.bin | 512 | 2b20b883fe98047ca0889824de4db5e269766ce8a447c34985dd0066786af683 | b"AB"*N (len 2N) |
| run_AB_n0001024.bin | 2048 | 807023b8e2242c28a9f59aff16b706db508705b5de47e00c430b8395cb60b6ac | b"AB"*N (len 2N) |
| run_AB_n0065536.bin | 131072 | 6a5e1b93f23087e4f1b7916e8eb7157ac1655697f4950dce1360ee9c7e0cafc9 | b"AB"*N (len 2N) |
| run_AB_n1048576.bin | 2097152 | f2cf65602a7b114cc12336e68d4b676e8b7cb50edae8a99f77c0ecfb1596b394 | b"AB"*N (len 2N) |
| run_A_n0000000.bin | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | b"A"*N |
| run_A_n0000001.bin | 1 | 559aead08264d5795d3909718cdd05abd49572e84fe55590eef31a88a08fdffd | b"A"*N |
| run_A_n0000002.bin | 2 | 58bb119c35513a451d24dc20ef0e9031ec85b35bfc919d263e7e5d9868909cb5 | b"A"*N |
| run_A_n0000003.bin | 3 | cb1ad2119d8fafb69566510ee712661f9f14b83385006ef92aec47f523a38358 | b"A"*N |
| run_A_n0000004.bin | 4 | 63c1dd951ffedf6f7fd968ad4efa39b8ed584f162f46e715114ee184f8de9201 | b"A"*N |
| run_A_n0000005.bin | 5 | 11770b3ea657fe68cba19675143e4715c8de9d763d3c21a85af6b7513d43997d | b"A"*N |
| run_A_n0000006.bin | 6 | 69dc6c3210e25e62c5938ff4e841e81ce3c7d2cde583553478a77d7fcb389f30 | b"A"*N |
| run_A_n0000007.bin | 7 | 0f0cf9286f065a2f38e3c4e4886578e35af4050c108e507998a05888c98667ea | b"A"*N |
| run_A_n0000008.bin | 8 | c34ab6abb7b2bb595bc25c3b388c872fd1d575819a8f55cc689510285e212385 | b"A"*N |
| run_A_n0000009.bin | 9 | e5f9176ecd90317cf2d4673926c9db65475b0b58e7f468586ddaef280a98cdbd | b"A"*N |
| run_A_n0000010.bin | 10 | 1d65bf29403e4fb1767522a107c827b8884d16640cf0e3b18c4c1dd107e0d49d | b"A"*N |
| run_A_n0000011.bin | 11 | dd20088919031875b7bcca29995545dd40ca994be0558183f9b942b51b3b2249 | b"A"*N |
| run_A_n0000012.bin | 12 | 0592cedeabbf836d8d1c7456417c7653ac208f71e904d3d0ab37faf711021aff | b"A"*N |
| run_A_n0000013.bin | 13 | 3461164897596e65b79bc0b7bee8cc7685487e37f52ecf0b34c000329675b859 | b"A"*N |
| run_A_n0000014.bin | 14 | 14f99c4b0a6493e3a3f52022cd75276b4cff9a7c8eef74793267f687b600af96 | b"A"*N |
| run_A_n0000015.bin | 15 | 6f9f84c09a5950e1ea7888f17922a69e5292dcbcb1e682ddfc977a9b4ea1a8c0 | b"A"*N |
| run_A_n0000016.bin | 16 | 991204fba2b6216d476282d375ab88d20e6108d109aecded97ef424ddd114706 | b"A"*N |
| run_A_n0000017.bin | 17 | 444074d5328d52b4e0036d37b1b6ea0a9fe3b0c96872d1157fbf01b6fdb2ce8d | b"A"*N |
| run_A_n0000018.bin | 18 | d273c6b6de3f5260e123348e0feb270126fa06e164bb82818df7c71b30ab0ef5 | b"A"*N |
| run_A_n0000019.bin | 19 | 234b7f9389f9b521f407805760775940d79a48188338d02a1fe654e826a83f69 | b"A"*N |
| run_A_n0000020.bin | 20 | edfcaac579024f574adbcaa3c13e4fd2b7f1797826afe679f2144af2cb5c062d | b"A"*N |
| run_A_n0000021.bin | 21 | f48de1653fdfa9b637b7fb4da9c169a1f2be6a1ec001e3d2cca44c669a693ecf | b"A"*N |
| run_A_n0000022.bin | 22 | 8a5bdb4cc15164126c6ef2668de9dd240d299ce6397a42c95a9411b93d080ed8 | b"A"*N |
| run_A_n0000023.bin | 23 | 1786ac1492c6c922c2734e4d3d8e9b030cfba291a72bc135989c49fc31171ac2 | b"A"*N |
| run_A_n0000024.bin | 24 | 1bda9f0aed80857d43c9329457f28b1ca29f736a0c539901e1ba16a909eb07b4 | b"A"*N |
| run_A_n0000025.bin | 25 | 6724431fc312ba42c98b38b8595a49749419526aa89722c77a85c6c813dfdb5a | b"A"*N |
| run_A_n0000026.bin | 26 | 06f469c97c14e84c74853bb96aa79305eb4f6635291bf1202c4fdadb82706204 | b"A"*N |
| run_A_n0000027.bin | 27 | 568f214d529544bf4430513c2993495a5b434611533c63d1cf095b51c5e1f8af | b"A"*N |
| run_A_n0000028.bin | 28 | c84f7630cbe823fc4d80f605b98294592f15b14db1f78d6f18e686c1f8cb5ded | b"A"*N |
| run_A_n0000029.bin | 29 | a7951e0ca2e9612a985a36747309822a67a9b8c1a5abd848c03e82216c85f1b3 | b"A"*N |
| run_A_n0000030.bin | 30 | 37b9403cf88cc2639d0a118d757a43a0ff6d4871823707ab6a8bb56bc68e8e79 | b"A"*N |
| run_A_n0000031.bin | 31 | 55ee740f58335c97d42c32125218eb7c325fbe34206912f1aa7af7fd6580c9a1 | b"A"*N |
| run_A_n0000032.bin | 32 | 22a48051594c1949deed7040850c1f0f8764537f5191be56732d16a54c1d8153 | b"A"*N |
| run_A_n0000033.bin | 33 | 5d873590851b7b00b60490c8e6966b3409c385adcc9590d801f0e03e268b5ba5 | b"A"*N |
| run_A_n0000034.bin | 34 | 1e98a405718c430a4067d75125015a947a971449bc433b078418438c48bc6046 | b"A"*N |
| run_A_n0000035.bin | 35 | 015c50632207f69408c05d20e36facfad9bde74c727f933023f54cd6e8b87372 | b"A"*N |
| run_A_n0000036.bin | 36 | a3b99d59dbb025726312e812c2821cfbe55189f515414bdabd5e3d284c8ad6f9 | b"A"*N |
| run_A_n0000037.bin | 37 | 7d24c321bfb2a5b6d2c7a3c2948855cef421d08352dc296ed95c6f645fcce441 | b"A"*N |
| run_A_n0000038.bin | 38 | 876fc5bf6bde065afea543aceb645ce17ffe3c9d8df9c6073ab31f3a562f4257 | b"A"*N |
| run_A_n0000039.bin | 39 | b9b515854e040b8de31d85d597aba28db4467fd0a7d6eb77a31005f4a67a8fb3 | b"A"*N |
| run_A_n0000040.bin | 40 | f0a2fb80ac0699075fb6c7b0ee2bcc204a1d909ee3149571216ec9cc1d4b9f8e | b"A"*N |
| run_A_n0000064.bin | 64 | d53eda7a637c99cc7fb566d96e9fa109bf15c478410a3f5eb4d4c4e26cd081f6 | b"A"*N |
| run_A_n0000256.bin | 256 | e075f2f51cad23d0537186cfcd50f911ea954f9c2e32a437f45327f1b7899bbb | b"A"*N |
| run_A_n0001024.bin | 1024 | 6ab72eeb9e77b07540897e0c8d6d23ec8eef0f8c3a47e1b3f4e93443d9536bed | b"A"*N |
| run_A_n0065536.bin | 65536 | 156c38442089c1323d3e3ba549a6ac24341c47e8b6367bec4740c9b8c865826e | b"A"*N |
| run_A_n1048576.bin | 1048576 | 4e29ad18ab9f42d7c233500771a39d7c852b200baf328fd00fbbe3fecea1eb56 | b"A"*N |

FILES=123 BYTES=8154478
