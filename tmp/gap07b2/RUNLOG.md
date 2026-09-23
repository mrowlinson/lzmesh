# GAP-07-B2 RUNLOG — transcripts + meas

scratch: SZ dec=65536 enc=1388428

## v01 sel=e05 in=v01.bin sha=e3b0c44298fc1c14 e=1 esha=a8100ae6aa1940d0
HD ff
DEC mok=1 same=1
SUM {'nblocks': '0', 'out': '0', 'exp': '0', 'mok-r': '1', 'huff': '0', 'toks': '0', 'fails': '0'}

## v02 sel=e05 in=v02.bin sha=559aead08264d579 e=7 esha=12350ded0afb8066
HD 00 01 00 00 00 41 ff
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '1', 'exp': '1', 'mok-r': '1', 'huff': '0', 'toks': '0', 'fails': '0'}

## v03 sel=e05 in=v03.bin sha=38164fbd17603d73 e=8 esha=d87b82e004a4325c
HD 00 02 00 00 00 41 42 ff
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '2', 'exp': '2', 'mok-r': '1', 'huff': '0', 'toks': '0', 'fails': '0'}

## run16 sel=e05 in=run16.bin sha=991204fba2b6216d e=22 esha=3726e56838651617
HD 00 10 00 00 00 41 41 41 41 41 41 41 41 41 41 41 41 41 41 41 41 ff
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '16', 'exp': '16', 'mok-r': '1', 'huff': '0', 'toks': '0', 'fails': '0'}

## run21 sel=e05 in=run21.bin sha=f48de1653fdfa9b6 e=27 esha=080664af4562d2c2
HD 00 15 00 00 00 41 41 41 41 41 41 41 41 41 41 41 41 41 41 41 41 41 41 41 41 41 ff
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '21', 'exp': '21', 'mok-r': '1', 'huff': '0', 'toks': '0', 'fails': '0'}

## run22 sel=e05 in=run22.bin sha=8a5bdb4cc1516412 e=23 esha=2e7b4d29283bd8dd
HD 01 16 00 00 00 0c 00 0c 00 41 07 0c 49 00 01 00 01 00 01 00 00 00 ff
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '22', 'exp': '22', 'mok-r': '1', 'huff': '0', 'toks': '1', 'fails': '0'}
LAST {'b': '0', 'tok': '07', 'new': '0', 'rep': '0', 'mlen': '21'}

## run23 sel=e05 in=run23.bin sha=1786ac1492c6c922 e=23 esha=9a88441b690ad980
HD 01 17 00 00 00 0c 00 0c 00 41 07 0d 49 00 01 00 01 00 01 00 00 00 ff
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '23', 'exp': '23', 'mok-r': '1', 'huff': '0', 'toks': '1', 'fails': '0'}
LAST {'b': '0', 'tok': '07', 'new': '0', 'rep': '0', 'mlen': '22'}

## run100 sel=e05 in=run100.bin sha=d82c6aa133a0fc25 e=23 esha=6f123198315fb3fe
HD 01 64 00 00 00 0c 00 0c 00 41 07 5a 49 00 01 00 01 00 01 00 00 00 ff
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '100', 'exp': '100', 'mok-r': '1', 'huff': '0', 'toks': '1', 'fails': '0'}
LAST {'b': '0', 'tok': '07', 'new': '0', 'rep': '0', 'mlen': '99'}

## run1000 sel=e05 in=run1000.bin sha=c2e686823489ced2 e=27 esha=afe58766242f723c
HD 01 e8 03 00 00 10 00 10 00 41 07 ff de 03 00 00 09 00 01 00 05 00 01 00 00 00 ff
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '1000', 'exp': '1000', 'mok-r': '1', 'huff': '0', 'toks': '1', 'fails': '0'}
LAST {'b': '0', 'tok': '07', 'new': '0', 'rep': '0', 'mlen': '999'}

## v08 sel=e05 in=v08.bin sha=e6c907c2d418fa03 e=27 esha=4a6f552581c6b212
HD 01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '16777216', 'exp': '16777216', 'mok-r': '1', 'huff': '0', 'toks': '1', 'fails': '0'}
LAST {'b': '0', 'tok': '07', 'new': '0', 'rep': '0', 'mlen': '16777215'}

## v14 sel=e05 in=v14.bin sha=153b445d4a7cd3cf e=29 esha=9c466e43a41c223b
HD 01 e8 03 00 00 12 00 12 00 41 42 7f ff c5 03 00 00 01 08 02 01 00 05 00 02 00 01 00 ff
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '1000', 'exp': '1000', 'mok-r': '1', 'huff': '0', 'toks': '1', 'fails': '0'}
LAST {'b': '0', 'tok': '7f', 'new': '1', 'rep': '-1', 'mlen': '998'}

## v15 sel=e05 in=v15.bin sha=ba2e4b72945cd169 e=30 esha=59b34e3eaf8673a1
HD 01 ea 03 00 00 13 00 13 00 41 42 43 bf ff c6 03 00 00 02 08 02 01 00 05 00 03 00 01 00 ff
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '1002', 'exp': '1002', 'mok-r': '1', 'huff': '0', 'toks': '1', 'fails': '0'}
LAST {'b': '0', 'tok': 'bf', 'new': '1', 'rep': '-1', 'mlen': '999'}

## v16 sel=e05 in=v16.bin sha=61cce23b92db7446 e=49 esha=2e45b7fd2cdb5a23
HD 01 00 04 00 00 21 00 26 00 00 01 02 03 04 05 06 07 08 09 0a 0b 0c 0d 0e 0f ff 0c ff cf 03 00 00
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '1024', 'exp': '1024', 'mok-r': '1', 'huff': '0', 'toks': '1', 'fails': '0'}
LAST {'b': '0', 'tok': 'ff', 'new': '1', 'rep': '-1', 'mlen': '1008'}

## v17 sel=e05 in=v17.bin sha=bb34c715c44d1b75 e=844 esha=ddf599cd976b028f
HD 01 00 10 00 00 0e 00 41 03 02 00 01 00 01 09 00 00 00 02 00 00 00 b6 c2 41 4b 72 03 6e 62 22 02
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '4096', 'exp': '4096', 'mok-r': '1', 'huff': '3', 'toks': '534', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '110', 'meta_max': '1', 'groups': '1', 'maxlen': '1'}
HUFF {'b': '0', 'sub': '1', 'count': '534', 'meta_max': '5', 'groups': '11', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '455', 'meta_max': '4', 'groups': '7', 'maxlen': '8'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## v18 sel=e05 in=v18.bin sha=71a72dfbe9ff9d28 e=4102 esha=9f34788ff1648981
HD 00 00 10 00 00 42 02 82 06 1a 23 59 b6 2a 3b ca 3d 09 24 3e fe bf ff 35 9b 88 e8 8a 99 e7 64 04
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '4096', 'exp': '4096', 'mok-r': '1', 'huff': '0', 'toks': '0', 'fails': '0'}

## v18b sel=e05 in=v18b.bin sha=e6b1981ca49faf72 e=2847 esha=06cd12031622ff6e
HD 01 00 10 00 00 09 00 14 0b 03 30 20 02 02 00 80 ff 3f 2a 8a fd 52 9f f4 2d 60 79 ac d5 48 fe c3
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '4096', 'exp': '4096', 'mok-r': '1', 'huff': '4', 'toks': '481', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '2622', 'meta_max': '3', 'groups': '11', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '1', 'count': '481', 'meta_max': '4', 'groups': '7', 'maxlen': '6'}
HUFF {'b': '0', 'sub': '2', 'count': '265', 'meta_max': '4', 'groups': '8', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '3', 'count': '473', 'meta_max': '3', 'groups': '9', 'maxlen': '8'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## v19 sel=e05 in=v19.bin sha=de2f256064a0af79 e=27 esha=82b7c0e271bf9187
HD 01 00 00 01 00 10 00 10 00 00 07 ff f6 ff 00 00 09 00 01 00 05 00 01 00 00 00 ff
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '65536', 'exp': '65536', 'mok-r': '1', 'huff': '0', 'toks': '1', 'fails': '0'}
LAST {'b': '0', 'tok': '07', 'new': '0', 'rep': '0', 'mlen': '65535'}

## v20 sel=e05 in=v20.bin sha=d86fdbbc2f625353 e=131 esha=19b2835816c2737c
HD 01 b8 1a 00 00 22 00 78 00 e1 e1 e1 e1 e4 61 ff 1c 15 01 07 03 0d ff 25 1a 00 00 16 11 12 1b 1a
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '6840', 'exp': '6840', 'mok-r': '1', 'huff': '1', 'toks': '7', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '93', 'meta_max': '4', 'groups': '7', 'maxlen': '6'}
LAST {'b': '0', 'tok': 'ff', 'new': '1', 'rep': '-1', 'mlen': '6726'}

## v21 sel=e05 in=v21.bin sha=75e621a9248ae6e8 e=4102 esha=730d10c503d18c12
HD 00 00 10 00 00 29 09 ec 35 5d dc e6 65 d7 91 6b b8 4e fc 30 0e fc 2d 98 d2 a4 ba 76 6c d4 3c 4b
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '4096', 'exp': '4096', 'mok-r': '1', 'huff': '0', 'toks': '0', 'fails': '0'}

## v22 sel=e05 in=v22.bin sha=967fe6f42fe1cd2a e=28318 esha=0afb31fedc52aad5
HD 01 60 0b 01 00 09 00 4a 2a 00 00 92 0a ff ff ff ff d1 44 aa bd 22 5f af be 04 28 29 91 96 03 06
DEC mok=1 same=1
SUM {'nblocks': '2', 'out': '200000', 'exp': '200000', 'mok-r': '1', 'huff': '8', 'toks': '15916', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '5148', 'meta_max': '4', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '5614', 'meta_max': '5', 'groups': '20', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '3114', 'meta_max': '5', 'groups': '11', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '502', 'meta_max': '3', 'groups': '11', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '0', 'count': '7968', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '1', 'count': '10302', 'meta_max': '5', 'groups': '22', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '2', 'count': '5975', 'meta_max': '4', 'groups': '11', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '3', 'count': '182', 'meta_max': '5', 'groups': '13', 'maxlen': '7'}
LAST {'b': '0', 'tok': '40', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '1', 'tok': '47', 'new': '0', 'rep': '0', 'mlen': '16'}

## v23 sel=e05 in=v23.bin sha=ed980868cba3d0c6 e=134907 esha=31f49f4e15e91e9f
HD 01 8b ff 00 00 09 00 f2 29 00 00 92 0a ff ff ff ff c5 3c 52 bb 57 90 a2 f0 09 65 64 1e 20 08 00
DEC mok=1 same=1
SUM {'nblocks': '6', 'out': '1000000', 'exp': '1000000', 'mok-r': '1', 'huff': '24', 'toks': '78022', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '5132', 'meta_max': '4', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '5494', 'meta_max': '5', 'groups': '23', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '3000', 'meta_max': '5', 'groups': '10', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '552', 'meta_max': '3', 'groups': '12', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '0', 'count': '10431', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '1', 'count': '13369', 'meta_max': '5', 'groups': '26', 'maxlen': '10'}
HUFF {'b': '1', 'sub': '2', 'count': '7723', 'meta_max': '4', 'groups': '9', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '3', 'count': '249', 'meta_max': '5', 'groups': '14', 'maxlen': '8'}
HUFF {'b': '2', 'sub': '0', 'count': '12930', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '2', 'sub': '1', 'count': '16384', 'meta_max': '5', 'groups': '24', 'maxlen': '10'}
HUFF {'b': '2', 'sub': '2', 'count': '9561', 'meta_max': '4', 'groups': '11', 'maxlen': '9'}
HUFF {'b': '2', 'sub': '3', 'count': '332', 'meta_max': '5', 'groups': '14', 'maxlen': '8'}
HUFF {'b': '3', 'sub': '0', 'count': '12736', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '3', 'sub': '1', 'count': '16384', 'meta_max': '5', 'groups': '26', 'maxlen': '10'}
HUFF {'b': '3', 'sub': '2', 'count': '9437', 'meta_max': '4', 'groups': '12', 'maxlen': '9'}
HUFF {'b': '3', 'sub': '3', 'count': '328', 'meta_max': '5', 'groups': '16', 'maxlen': '8'}
HUFF {'b': '4', 'sub': '0', 'count': '12899', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '4', 'sub': '1', 'count': '16384', 'meta_max': '5', 'groups': '27', 'maxlen': '10'}
HUFF {'b': '4', 'sub': '2', 'count': '9290', 'meta_max': '5', 'groups': '11', 'maxlen': '9'}
HUFF {'b': '4', 'sub': '3', 'count': '437', 'meta_max': '5', 'groups': '15', 'maxlen': '9'}
HUFF {'b': '5', 'sub': '0', 'count': '7852', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '5', 'sub': '1', 'count': '10007', 'meta_max': '5', 'groups': '25', 'maxlen': '10'}
HUFF {'b': '5', 'sub': '2', 'count': '5742', 'meta_max': '4', 'groups': '11', 'maxlen': '9'}
HUFF {'b': '5', 'sub': '3', 'count': '273', 'meta_max': '5', 'groups': '15', 'maxlen': '7'}
LAST {'b': '0', 'tok': '0f', 'new': '0', 'rep': '1', 'mlen': '14'}
LAST {'b': '1', 'tok': '40', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '2', 'tok': '47', 'new': '0', 'rep': '0', 'mlen': '19'}
LAST {'b': '3', 'tok': '17', 'new': '0', 'rep': '2', 'mlen': '9'}
LAST {'b': '4', 'tok': '0a', 'new': '0', 'rep': '1', 'mlen': '4'}
LAST {'b': '5', 'tok': '47', 'new': '0', 'rep': '0', 'mlen': '21'}

## v24p sel=e05 in=v24p.bin sha=e1ad2b6564b69c25 e=15243 esha=ba07544bd4c84432
HD 01 e6 08 01 00 09 00 4a 2a 00 00 92 0a ff ff ff ff a9 01 b1 17 4a 50 11 a0 52 60 16 30 2a 4e 88
DEC mok=1 same=1
SUM {'nblocks': '2', 'out': '100000', 'exp': '100000', 'mok-r': '1', 'huff': '8', 'toks': '7963', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '5137', 'meta_max': '4', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '5486', 'meta_max': '5', 'groups': '24', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '3062', 'meta_max': '5', 'groups': '10', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '540', 'meta_max': '3', 'groups': '11', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '0', 'count': '2004', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '1', 'sub': '1', 'count': '2477', 'meta_max': '5', 'groups': '20', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '2', 'count': '1400', 'meta_max': '5', 'groups': '11', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '3', 'count': '52', 'meta_max': '4', 'groups': '11', 'maxlen': '6'}
LAST {'b': '0', 'tok': 'c3', 'new': '0', 'rep': '0', 'mlen': '5'}
LAST {'b': '1', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## v24px sel=e05 in=v24px.bin sha=3b16f45f3608a97f e=16653 esha=d8f8693a83aabe1a
HD 01 e6 08 01 00 09 00 4a 2a 00 00 92 0a ff ff ff ff a9 01 b1 17 4a 50 11 a0 52 60 16 30 2a 4e 88
DEC mok=1 same=1
SUM {'nblocks': '2', 'out': '110000', 'exp': '110000', 'mok-r': '1', 'huff': '8', 'toks': '8748', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '5137', 'meta_max': '4', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '5486', 'meta_max': '5', 'groups': '24', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '3062', 'meta_max': '5', 'groups': '10', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '540', 'meta_max': '3', 'groups': '11', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '0', 'count': '2685', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '1', 'sub': '1', 'count': '3262', 'meta_max': '5', 'groups': '21', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '2', 'count': '1838', 'meta_max': '4', 'groups': '11', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '3', 'count': '71', 'meta_max': '3', 'groups': '12', 'maxlen': '6'}
LAST {'b': '0', 'tok': 'c3', 'new': '0', 'rep': '0', 'mlen': '5'}
LAST {'b': '1', 'tok': '80', 'new': '0', 'rep': '0', 'mlen': '2'}

## v30a sel=e05 in=v30a.bin sha=072d7ff3a137de91 e=1296 esha=424cd453f2196ce8
HD 01 00 08 00 00 09 00 05 05 01 40 b6 14 fe ff ff ff 61 a0 ab f7 7e 44 09 72 61 1a 34 01 dd 9e 28
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '2048', 'exp': '2048', 'mok-r': '1', 'huff': '4', 'toks': '326', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '826', 'meta_max': '5', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '1', 'count': '326', 'meta_max': '5', 'groups': '7', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '2', 'count': '115', 'meta_max': '4', 'groups': '4', 'maxlen': '6'}
HUFF {'b': '0', 'sub': '3', 'count': '316', 'meta_max': '3', 'groups': '7', 'maxlen': '7'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## v30b8 sel=e05 in=v30b8.bin sha=e47a9b99deb623e4 e=1302 esha=33a684303306d34c
HD 01 08 08 00 00 09 00 0b 05 01 40 b6 14 fe ff ff ff 61 a0 ab f7 7e 44 09 b2 3e 0d 9a 80 6e 4d 94
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '2056', 'exp': '2056', 'mok-r': '1', 'huff': '4', 'toks': '327', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '829', 'meta_max': '5', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '1', 'count': '327', 'meta_max': '5', 'groups': '7', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '2', 'count': '116', 'meta_max': '4', 'groups': '4', 'maxlen': '6'}
HUFF {'b': '0', 'sub': '3', 'count': '317', 'meta_max': '3', 'groups': '7', 'maxlen': '7'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## v30b9 sel=e05 in=v30b9.bin sha=ffc9931e2b6b76c9 e=1301 esha=6c7604779724a585
HD 01 09 08 00 00 09 00 0a 05 01 40 b6 14 fe ff ff ff 61 a0 ab f7 7e 44 09 b2 3e 0d 9a 80 6e 4d 94
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '2057', 'exp': '2057', 'mok-r': '1', 'huff': '4', 'toks': '327', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '822', 'meta_max': '5', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '1', 'count': '327', 'meta_max': '5', 'groups': '7', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '2', 'count': '115', 'meta_max': '4', 'groups': '4', 'maxlen': '6'}
HUFF {'b': '0', 'sub': '3', 'count': '318', 'meta_max': '2', 'groups': '8', 'maxlen': '7'}
LAST {'b': '0', 'tok': 'a6', 'new': '1', 'rep': '-1', 'mlen': '8'}

## v31 sel=e05 in=v31.bin sha=8c8832ed3993f196 e=102 esha=657792ee2e565a87
HD 01 00 00 00 01 54 00 5b 00 31 53 d4 da 65 04 86 b3 30 24 73 71 69 a3 72 28 98 61 c5 3d ed 44 3b
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '16777216', 'exp': '16777216', 'mok-r': '1', 'huff': '0', 'toks': '2', 'fails': '0'}
LAST {'b': '0', 'tok': '3f', 'new': '1', 'rep': '-1', 'mlen': '64'}

## h01 sel=e05 in=h01.bin sha=6b4c3249bab082b9 e=2689 esha=45e7e3c2e7ae63ab
HD 01 00 20 00 00 09 00 76 0a 04 40 92 5c fe ff ff ff 49 35 2a 64 e6 52 08 2a a1 cc 6b 49 36 70 67
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '8192', 'exp': '8192', 'mok-r': '1', 'huff': '4', 'toks': '878', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '1512', 'meta_max': '4', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '878', 'meta_max': '5', 'groups': '14', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '391', 'meta_max': '4', 'groups': '8', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '447', 'meta_max': '4', 'groups': '10', 'maxlen': '9'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h02 sel=e05 in=h02.bin sha=01337b85226981cd e=3857 esha=bfeedd3972158ecc
HD 01 00 40 00 00 09 00 06 0f 04 40 92 cc fe ff ff ff 2b be 3f 89 67 f7 a9 57 24 55 e1 f3 a2 af 2b
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '16384', 'exp': '16384', 'mok-r': '1', 'huff': '4', 'toks': '1558', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '1983', 'meta_max': '4', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '1558', 'meta_max': '5', 'groups': '20', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '746', 'meta_max': '4', 'groups': '8', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '455', 'meta_max': '4', 'groups': '11', 'maxlen': '9'}
LAST {'b': '0', 'tok': '0f', 'new': '0', 'rep': '1', 'mlen': '10'}

## h03 sel=e05 in=h03.bin sha=90692b04bcf4a0f1 e=6064 esha=9522fa9fc96ec15b
HD 01 00 80 00 00 09 00 a5 17 05 50 92 cb fe ff ff ff 1b fd da 26 cd 5e 48 fb 52 10 12 5d ba 30 a7
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '32768', 'exp': '32768', 'mok-r': '1', 'huff': '4', 'toks': '2773', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '2976', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '2773', 'meta_max': '5', 'groups': '23', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '1458', 'meta_max': '4', 'groups': '9', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '484', 'meta_max': '4', 'groups': '11', 'maxlen': '9'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h04 sel=e05 in=h04.bin sha=b39dc92ae1125dc6 e=10530 esha=48e3e5329f227f16
HD 01 00 00 01 00 09 00 17 29 00 00 92 0a ff ff ff ff 3f 46 d4 db 4d 25 09 11 aa 52 24 32 00 42 15
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '65536', 'exp': '65536', 'mok-r': '1', 'huff': '4', 'toks': '5360', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '4974', 'meta_max': '4', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '5360', 'meta_max': '4', 'groups': '23', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '3031', 'meta_max': '5', 'groups': '11', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '529', 'meta_max': '3', 'groups': '13', 'maxlen': '8'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h05 sel=e05 in=h05.bin sha=6ffc70e1b5899f2e e=5493 esha=00fe91b6073808d7
HD 01 1f 25 00 00 09 00 6a 15 01 10 00 00 06 00 00 00 be c5 68 76 b1 ac 89 b2 35 e0 12 de 07 8c 34
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '9503', 'exp': '9503', 'mok-r': '1', 'huff': '4', 'toks': '2034', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '3234', 'meta_max': '1', 'groups': '2', 'maxlen': '4'}
HUFF {'b': '0', 'sub': '1', 'count': '2034', 'meta_max': '4', 'groups': '7', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '2', 'count': '392', 'meta_max': '5', 'groups': '7', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '3', 'count': '2017', 'meta_max': '4', 'groups': '10', 'maxlen': '9'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h06 sel=e05 in=h06.bin sha=f2a3c9a00f17218a e=12821 esha=35d7ff52823f982c
HD 01 a4 26 00 00 09 00 59 16 01 10 00 00 06 00 00 00 a6 6e 1f ef 8f 61 00 a6 b0 27 17 f7 7f 67 86
DEC mok=1 same=1
SUM {'nblocks': '2', 'out': '22028', 'exp': '22028', 'mok-r': '1', 'huff': '8', 'toks': '5088', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '3325', 'meta_max': '1', 'groups': '2', 'maxlen': '4'}
HUFF {'b': '0', 'sub': '1', 'count': '2129', 'meta_max': '4', 'groups': '7', 'maxlen': '6'}
HUFF {'b': '0', 'sub': '2', 'count': '376', 'meta_max': '4', 'groups': '6', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '3', 'count': '2111', 'meta_max': '3', 'groups': '11', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '0', 'count': '2864', 'meta_max': '1', 'groups': '2', 'maxlen': '4'}
HUFF {'b': '1', 'sub': '1', 'count': '2959', 'meta_max': '5', 'groups': '7', 'maxlen': '7'}
HUFF {'b': '1', 'sub': '2', 'count': '364', 'meta_max': '4', 'groups': '2', 'maxlen': '5'}
HUFF {'b': '1', 'sub': '3', 'count': '2941', 'meta_max': '5', 'groups': '12', 'maxlen': '9'}
LAST {'b': '0', 'tok': '61', 'new': '1', 'rep': '-1', 'mlen': '3'}
LAST {'b': '1', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h07 sel=e05 in=h07.bin sha=8312daa1c1f4790f e=28243 esha=63de19516554105f
HD 01 b9 26 00 00 09 00 5d 16 01 10 00 00 06 00 00 00 e6 e3 06 e6 09 3f ab d6 95 93 ba 20 f0 82 8d
DEC mok=1 same=1
SUM {'nblocks': '3', 'out': '48503', 'exp': '48503', 'mok-r': '1', 'huff': '12', 'toks': '11417', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '3309', 'meta_max': '1', 'groups': '2', 'maxlen': '4'}
HUFF {'b': '0', 'sub': '1', 'count': '2139', 'meta_max': '4', 'groups': '7', 'maxlen': '6'}
HUFF {'b': '0', 'sub': '2', 'count': '372', 'meta_max': '5', 'groups': '8', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '3', 'count': '2114', 'meta_max': '3', 'groups': '11', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '0', 'count': '4530', 'meta_max': '1', 'groups': '2', 'maxlen': '4'}
HUFF {'b': '1', 'sub': '1', 'count': '4635', 'meta_max': '4', 'groups': '7', 'maxlen': '6'}
HUFF {'b': '1', 'sub': '2', 'count': '575', 'meta_max': '3', 'groups': '2', 'maxlen': '6'}
HUFF {'b': '1', 'sub': '3', 'count': '4606', 'meta_max': '4', 'groups': '12', 'maxlen': '9'}
HUFF {'b': '2', 'sub': '0', 'count': '4604', 'meta_max': '1', 'groups': '2', 'maxlen': '4'}
HUFF {'b': '2', 'sub': '1', 'count': '4643', 'meta_max': '5', 'groups': '7', 'maxlen': '7'}
HUFF {'b': '2', 'sub': '2', 'count': '583', 'meta_max': '4', 'groups': '2', 'maxlen': '6'}
HUFF {'b': '2', 'sub': '3', 'count': '4599', 'meta_max': '4', 'groups': '13', 'maxlen': '9'}
LAST {'b': '0', 'tok': '61', 'new': '1', 'rep': '-1', 'mlen': '3'}
LAST {'b': '1', 'tok': '61', 'new': '1', 'rep': '-1', 'mlen': '3'}
LAST {'b': '2', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h08 sel=e05 in=h08.bin sha=7ef3a3179c24460f e=30807 esha=cb665c5429379169
HD 01 b4 26 00 00 09 00 6d 16 01 10 00 00 06 00 00 00 06 94 03 a3 40 96 a9 72 7b 4e df ca d3 52 18
DEC mok=1 same=1
SUM {'nblocks': '3', 'out': '53000', 'exp': '53000', 'mok-r': '1', 'huff': '12', 'toks': '12480', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '3307', 'meta_max': '1', 'groups': '2', 'maxlen': '4'}
HUFF {'b': '0', 'sub': '1', 'count': '2134', 'meta_max': '4', 'groups': '7', 'maxlen': '6'}
HUFF {'b': '0', 'sub': '2', 'count': '393', 'meta_max': '5', 'groups': '6', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '3', 'count': '2110', 'meta_max': '3', 'groups': '11', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '0', 'count': '4629', 'meta_max': '1', 'groups': '2', 'maxlen': '4'}
HUFF {'b': '1', 'sub': '1', 'count': '4615', 'meta_max': '5', 'groups': '7', 'maxlen': '7'}
HUFF {'b': '1', 'sub': '2', 'count': '595', 'meta_max': '4', 'groups': '2', 'maxlen': '6'}
HUFF {'b': '1', 'sub': '3', 'count': '4586', 'meta_max': '5', 'groups': '12', 'maxlen': '9'}
HUFF {'b': '2', 'sub': '0', 'count': '5489', 'meta_max': '1', 'groups': '2', 'maxlen': '4'}
HUFF {'b': '2', 'sub': '1', 'count': '5731', 'meta_max': '5', 'groups': '8', 'maxlen': '7'}
HUFF {'b': '2', 'sub': '2', 'count': '682', 'meta_max': '4', 'groups': '2', 'maxlen': '6'}
HUFF {'b': '2', 'sub': '3', 'count': '5690', 'meta_max': '4', 'groups': '13', 'maxlen': '9'}
LAST {'b': '0', 'tok': 'a1', 'new': '1', 'rep': '-1', 'mlen': '3'}
LAST {'b': '1', 'tok': '21', 'new': '1', 'rep': '-1', 'mlen': '3'}
LAST {'b': '2', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h09 sel=e05 in=h09.bin sha=a90c16bdb4903cc2 e=7360 esha=fdfc951c8ae2c580
HD 01 4d 41 00 00 09 00 b5 1c 00 d0 b6 8b fe ff ff ff 6b 3b 82 7a 6f c3 20 89 24 bf a5 18 04 c1 a3
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '16717', 'exp': '16717', 'mok-r': '1', 'huff': '4', 'toks': '2372', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '4904', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '2372', 'meta_max': '5', 'groups': '23', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '839', 'meta_max': '5', 'groups': '7', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '3', 'count': '600', 'meta_max': '4', 'groups': '11', 'maxlen': '8'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h10 sel=e05 in=h10.bin sha=c217258cd347ecc1 e=13309 esha=412d9f957194194e
HD 01 c0 6a 00 00 09 00 7b 2b 00 40 92 cb fe ff ff ff 89 81 a8 fb 28 08 08 89 1e 5d 18 1a 78 68 00
DEC mok=1 same=1
SUM {'nblocks': '2', 'out': '33101', 'exp': '33101', 'mok-r': '1', 'huff': '8', 'toks': '4738', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '7166', 'meta_max': '4', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '3932', 'meta_max': '5', 'groups': '22', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '2', 'count': '1305', 'meta_max': '5', 'groups': '7', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '3', 'count': '796', 'meta_max': '5', 'groups': '12', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '0', 'count': '1251', 'meta_max': '5', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '1', 'count': '806', 'meta_max': '4', 'groups': '20', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '2', 'count': '281', 'meta_max': '4', 'groups': '3', 'maxlen': '6'}
HUFF {'b': '1', 'sub': '3', 'count': '96', 'meta_max': '5', 'groups': '11', 'maxlen': '7'}
LAST {'b': '0', 'tok': '4f', 'new': '0', 'rep': '1', 'mlen': '12'}
LAST {'b': '1', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h11 sel=e05 in=h11.bin sha=f8b9154ec0833782 e=19524 esha=a8fccfeb46278c91
HD 01 b4 64 00 00 09 00 c4 2a 00 40 92 cb fe ff ff ff 85 29 e0 3e 02 20 10 9f 68 29 db 04 42 12 21
DEC mok=1 same=1
SUM {'nblocks': '2', 'out': '49485', 'exp': '49485', 'mok-r': '1', 'huff': '8', 'toks': '7092', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '7074', 'meta_max': '4', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '3719', 'meta_max': '4', 'groups': '22', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '1317', 'meta_max': '4', 'groups': '7', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '3', 'count': '855', 'meta_max': '5', 'groups': '12', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '0', 'count': '5343', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '1', 'sub': '1', 'count': '3373', 'meta_max': '5', 'groups': '22', 'maxlen': '10'}
HUFF {'b': '1', 'sub': '2', 'count': '1141', 'meta_max': '4', 'groups': '3', 'maxlen': '7'}
HUFF {'b': '1', 'sub': '3', 'count': '365', 'meta_max': '5', 'groups': '12', 'maxlen': '8'}
LAST {'b': '0', 'tok': '26', 'new': '1', 'rep': '-1', 'mlen': '8'}
LAST {'b': '1', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h12 sel=e05 in=h12.bin sha=0359b8026e22be4f e=25392 esha=a17024e5ae08d795
HD 01 14 68 00 00 09 00 3e 2b 00 40 92 cb fe ff ff ff 61 20 e5 2e 00 08 ec 77 1b 92 02 f3 61 83 02
DEC mok=1 same=1
SUM {'nblocks': '2', 'out': '65869', 'exp': '65869', 'mok-r': '1', 'huff': '8', 'toks': '9453', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '7137', 'meta_max': '4', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '3791', 'meta_max': '4', 'groups': '24', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '1336', 'meta_max': '4', 'groups': '4', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '3', 'count': '824', 'meta_max': '4', 'groups': '11', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '0', 'count': '8909', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '1', 'sub': '1', 'count': '5662', 'meta_max': '5', 'groups': '23', 'maxlen': '10'}
HUFF {'b': '1', 'sub': '2', 'count': '1829', 'meta_max': '5', 'groups': '4', 'maxlen': '7'}
HUFF {'b': '1', 'sub': '3', 'count': '677', 'meta_max': '5', 'groups': '12', 'maxlen': '9'}
LAST {'b': '0', 'tok': '43', 'new': '0', 'rep': '0', 'mlen': '5'}
LAST {'b': '1', 'tok': '40', 'new': '0', 'rep': '0', 'mlen': '2'}

## h13 sel=e05 in=h13.bin sha=26d29ade645fc287 e=36 esha=0b0897aa8d442d59
HD 01 c0 5d 00 00 19 00 19 00 52 55 4e 21 63 6f 6d 70 ff 04 ff 97 5d 00 00 07 08 02 01 00 06 00 08
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '24000', 'exp': '24000', 'mok-r': '1', 'huff': '0', 'toks': '1', 'fails': '0'}
LAST {'b': '0', 'tok': 'ff', 'new': '1', 'rep': '-1', 'mlen': '23992'}

## h14 sel=e05 in=h14.bin sha=c5982c12a87837cc e=3949 esha=1b81d4760c0d3164
HD 01 c0 5d 00 00 14 00 62 0f 04 ff b7 2e 00 00 05 05 00 00 01 c1 06 08 00 22 ec 00 00 06 ba a8 0c
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '24000', 'exp': '24000', 'mok-r': '1', 'huff': '3', 'toks': '2043', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '295', 'meta_max': '3', 'groups': '7', 'maxlen': '6'}
HUFF {'b': '0', 'sub': '1', 'count': '2043', 'meta_max': '5', 'groups': '12', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '1993', 'meta_max': '4', 'groups': '11', 'maxlen': '9'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h15 sel=e05 in=h15.bin sha=9d064c401ab522e2 e=4433 esha=455ab2e2d03c51bb
HD 01 20 67 00 00 09 00 46 11 04 40 8e 93 fe ff ff ff 0b 2c 85 8a 49 29 00 80 a2 14 c7 6d c5 80 ac
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '26400', 'exp': '26400', 'mok-r': '1', 'huff': '4', 'toks': '1836', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '2258', 'meta_max': '4', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '1836', 'meta_max': '5', 'groups': '21', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '927', 'meta_max': '5', 'groups': '11', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '462', 'meta_max': '3', 'groups': '11', 'maxlen': '9'}
LAST {'b': '0', 'tok': '7f', 'new': '1', 'rep': '-1', 'mlen': '6399'}

## h16 sel=e05 in=h16.bin sha=91724624a009e64e e=97 esha=beda6b7a34a54500
HD 01 40 9c 00 00 51 00 56 00 00 01 02 03 04 05 06 07 08 09 0a 0b 0c 0d 0e 0f 10 11 12 13 14 15 16
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '40000', 'exp': '40000', 'mok-r': '1', 'huff': '0', 'toks': '1', 'fails': '0'}
LAST {'b': '0', 'tok': 'ff', 'new': '1', 'rep': '-1', 'mlen': '39936'}

## h17 sel=e00 in=h17.bin sha=a2648fe47d8f7718 e=164165 esha=bea518752f622dea
HD 01 01 40 00 00 0f 00 2b 28 c0 ff fd 3f 00 00 01 80 00 00 1e 00 00 00 fe 19 da 34 a5 86 af 79 24
DEC mok=1 same=1
SUM {'nblocks': '6', 'out': '262144', 'exp': '262144', 'mok-r': '1', 'huff': '6', 'toks': '6', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '16385', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '1', 'sub': '0', 'count': '32768', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '2', 'sub': '0', 'count': '62448', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '3', 'sub': '0', 'count': '62448', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '4', 'sub': '0', 'count': '62448', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '5', 'sub': '0', 'count': '25647', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '1', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '2', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '3', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '4', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '5', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h18 sel=e00 in=h18.bin sha=08c24ca5b6b616b8 e=328226 esha=cb7e81c2bcf4243e
HD 01 01 40 00 00 0f 00 2b 28 c0 ff fd 3f 00 00 01 80 00 00 1e 00 00 00 fe e2 84 37 20 03 b6 a0 fe
DEC mok=1 same=1
SUM {'nblocks': '10', 'out': '524288', 'exp': '524288', 'mok-r': '1', 'huff': '10', 'toks': '10', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '16385', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '1', 'sub': '0', 'count': '32768', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '2', 'sub': '0', 'count': '62448', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '3', 'sub': '0', 'count': '62448', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '4', 'sub': '0', 'count': '62448', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '5', 'sub': '0', 'count': '62448', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '6', 'sub': '0', 'count': '62448', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '7', 'sub': '0', 'count': '62448', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '8', 'sub': '0', 'count': '62448', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
HUFF {'b': '9', 'sub': '0', 'count': '37999', 'meta_max': '1', 'groups': '4', 'maxlen': '5'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '1', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '2', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '3', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '4', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '5', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '6', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '7', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '8', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}
LAST {'b': '9', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h19 sel=e01 in=h19.bin sha=878d8956ae6bc4b9 e=138243 esha=8305696ce428d6b3
HD 01 e5 82 00 00 09 00 03 26 00 5a b6 8c fe ff ff ff d1 01 78 6f 81 80 d4 2d e1 9b c0 e3 1f 4a cd
DEC mok=1 same=1
SUM {'nblocks': '6', 'out': '524288', 'exp': '524288', 'mok-r': '1', 'huff': '24', 'toks': '54206', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '6163', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '3224', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '1074', 'meta_max': '5', 'groups': '14', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '1184', 'meta_max': '5', 'groups': '11', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '0', 'count': '8422', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '1', 'count': '7302', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '2', 'count': '2067', 'meta_max': '4', 'groups': '6', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '3', 'count': '2995', 'meta_max': '4', 'groups': '13', 'maxlen': '9'}
HUFF {'b': '2', 'sub': '0', 'count': '16127', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '2', 'sub': '1', 'count': '13818', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '2', 'sub': '2', 'count': '3933', 'meta_max': '5', 'groups': '6', 'maxlen': '8'}
HUFF {'b': '2', 'sub': '3', 'count': '5715', 'meta_max': '5', 'groups': '14', 'maxlen': '9'}
HUFF {'b': '3', 'sub': '0', 'count': '15833', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '3', 'sub': '1', 'count': '13824', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '3', 'sub': '2', 'count': '3964', 'meta_max': '4', 'groups': '6', 'maxlen': '8'}
HUFF {'b': '3', 'sub': '3', 'count': '5766', 'meta_max': '5', 'groups': '15', 'maxlen': '9'}
HUFF {'b': '4', 'sub': '0', 'count': '15460', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '4', 'sub': '1', 'count': '13749', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '4', 'sub': '2', 'count': '3816', 'meta_max': '5', 'groups': '5', 'maxlen': '8'}
HUFF {'b': '4', 'sub': '3', 'count': '5885', 'meta_max': '5', 'groups': '15', 'maxlen': '9'}
HUFF {'b': '5', 'sub': '0', 'count': '2652', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '5', 'sub': '1', 'count': '2289', 'meta_max': '5', 'groups': '18', 'maxlen': '9'}
HUFF {'b': '5', 'sub': '2', 'count': '683', 'meta_max': '5', 'groups': '5', 'maxlen': '7'}
HUFF {'b': '5', 'sub': '3', 'count': '985', 'meta_max': '5', 'groups': '15', 'maxlen': '9'}
LAST {'b': '0', 'tok': '64', 'new': '1', 'rep': '-1', 'mlen': '6'}
LAST {'b': '1', 'tok': '25', 'new': '1', 'rep': '-1', 'mlen': '7'}
LAST {'b': '2', 'tok': '27', 'new': '1', 'rep': '-1', 'mlen': '9'}
LAST {'b': '3', 'tok': '27', 'new': '1', 'rep': '-1', 'mlen': '9'}
LAST {'b': '4', 'tok': 'c7', 'new': '0', 'rep': '0', 'mlen': '9'}
LAST {'b': '5', 'tok': '27', 'new': '1', 'rep': '-1', 'mlen': '9'}

## h20 sel=e01 in=h20.bin sha=d29707eddd67f26b e=277648 esha=d30bffa2133e614d
HD 01 a8 81 00 00 09 00 29 26 00 5a b2 8d fe ff ff ff 95 93 a0 dd 1f aa 02 e4 a7 7c 13 78 77 11 03
DEC mok=1 same=1
SUM {'nblocks': '10', 'out': '1048576', 'exp': '1048576', 'mok-r': '1', 'huff': '40', 'toks': '109053', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '6286', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '3179', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '1022', 'meta_max': '5', 'groups': '17', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '1180', 'meta_max': '5', 'groups': '11', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '0', 'count': '8475', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '1', 'sub': '1', 'count': '7419', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '2', 'count': '2128', 'meta_max': '5', 'groups': '6', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '3', 'count': '2950', 'meta_max': '5', 'groups': '13', 'maxlen': '9'}
HUFF {'b': '2', 'sub': '0', 'count': '16082', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '2', 'sub': '1', 'count': '13871', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '2', 'sub': '2', 'count': '3926', 'meta_max': '4', 'groups': '6', 'maxlen': '8'}
HUFF {'b': '2', 'sub': '3', 'count': '5714', 'meta_max': '5', 'groups': '14', 'maxlen': '9'}
HUFF {'b': '3', 'sub': '0', 'count': '15842', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '3', 'sub': '1', 'count': '13806', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '3', 'sub': '2', 'count': '3803', 'meta_max': '4', 'groups': '6', 'maxlen': '8'}
HUFF {'b': '3', 'sub': '3', 'count': '5799', 'meta_max': '5', 'groups': '15', 'maxlen': '9'}
HUFF {'b': '4', 'sub': '0', 'count': '15818', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '4', 'sub': '1', 'count': '13699', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '4', 'sub': '2', 'count': '3895', 'meta_max': '4', 'groups': '7', 'maxlen': '8'}
HUFF {'b': '4', 'sub': '3', 'count': '5807', 'meta_max': '5', 'groups': '15', 'maxlen': '9'}
HUFF {'b': '5', 'sub': '0', 'count': '15325', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '5', 'sub': '1', 'count': '13687', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '5', 'sub': '2', 'count': '3780', 'meta_max': '5', 'groups': '6', 'maxlen': '8'}
HUFF {'b': '5', 'sub': '3', 'count': '5932', 'meta_max': '5', 'groups': '16', 'maxlen': '9'}
HUFF {'b': '6', 'sub': '0', 'count': '15325', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '6', 'sub': '1', 'count': '13637', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '6', 'sub': '2', 'count': '3751', 'meta_max': '5', 'groups': '9', 'maxlen': '8'}
HUFF {'b': '6', 'sub': '3', 'count': '5948', 'meta_max': '5', 'groups': '16', 'maxlen': '9'}
HUFF {'b': '7', 'sub': '0', 'count': '15283', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '7', 'sub': '1', 'count': '13615', 'meta_max': '5', 'groups': '19', 'maxlen': '10'}
HUFF {'b': '7', 'sub': '2', 'count': '3752', 'meta_max': '5', 'groups': '7', 'maxlen': '8'}
HUFF {'b': '7', 'sub': '3', 'count': '5960', 'meta_max': '5', 'groups': '16', 'maxlen': '9'}
HUFF {'b': '8', 'sub': '0', 'count': '15145', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '8', 'sub': '1', 'count': '13686', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '8', 'sub': '2', 'count': '3708', 'meta_max': '5', 'groups': '6', 'maxlen': '8'}
HUFF {'b': '8', 'sub': '3', 'count': '5982', 'meta_max': '5', 'groups': '16', 'maxlen': '9'}
HUFF {'b': '9', 'sub': '0', 'count': '2667', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '9', 'sub': '1', 'count': '2454', 'meta_max': '4', 'groups': '18', 'maxlen': '9'}
HUFF {'b': '9', 'sub': '2', 'count': '682', 'meta_max': '4', 'groups': '5', 'maxlen': '7'}
HUFF {'b': '9', 'sub': '3', 'count': '1077', 'meta_max': '5', 'groups': '16', 'maxlen': '9'}
LAST {'b': '0', 'tok': '24', 'new': '1', 'rep': '-1', 'mlen': '6'}
LAST {'b': '1', 'tok': '65', 'new': '1', 'rep': '-1', 'mlen': '7'}
LAST {'b': '2', 'tok': '28', 'new': '1', 'rep': '-1', 'mlen': '10'}
LAST {'b': '3', 'tok': '45', 'new': '0', 'rep': '0', 'mlen': '7'}
LAST {'b': '4', 'tok': '24', 'new': '1', 'rep': '-1', 'mlen': '6'}
LAST {'b': '5', 'tok': '6e', 'new': '1', 'rep': '-1', 'mlen': '16'}
LAST {'b': '6', 'tok': '3d', 'new': '1', 'rep': '-1', 'mlen': '31'}
LAST {'b': '7', 'tok': '25', 'new': '1', 'rep': '-1', 'mlen': '7'}
LAST {'b': '8', 'tok': 'ef', 'new': '1', 'rep': '-1', 'mlen': '17'}
LAST {'b': '9', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h21 sel=e01 in=h21.bin sha=6fe4686185a94eb9 e=276933 esha=d71b9bf6b375af5d
HD 01 56 7d 00 00 09 00 8e 25 00 da b2 8c fe ff ff ff c5 41 d4 cc 86 c8 2a ca c9 f5 4d e8 f1 5c a9
DEC mok=1 same=1
SUM {'nblocks': '10', 'out': '1048576', 'exp': '1048576', 'mok-r': '1', 'huff': '40', 'toks': '108613', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '6095', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '3167', 'meta_max': '4', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '1035', 'meta_max': '5', 'groups': '15', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '1218', 'meta_max': '5', 'groups': '11', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '0', 'count': '8453', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '1', 'sub': '1', 'count': '7365', 'meta_max': '4', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '2', 'count': '2086', 'meta_max': '4', 'groups': '5', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '3', 'count': '2973', 'meta_max': '5', 'groups': '13', 'maxlen': '9'}
HUFF {'b': '2', 'sub': '0', 'count': '15886', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '2', 'sub': '1', 'count': '13834', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '2', 'sub': '2', 'count': '4001', 'meta_max': '4', 'groups': '6', 'maxlen': '8'}
HUFF {'b': '2', 'sub': '3', 'count': '5746', 'meta_max': '5', 'groups': '14', 'maxlen': '9'}
HUFF {'b': '3', 'sub': '0', 'count': '15654', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '3', 'sub': '1', 'count': '13792', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '3', 'sub': '2', 'count': '3882', 'meta_max': '4', 'groups': '7', 'maxlen': '8'}
HUFF {'b': '3', 'sub': '3', 'count': '5825', 'meta_max': '5', 'groups': '15', 'maxlen': '9'}
HUFF {'b': '4', 'sub': '0', 'count': '15753', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '4', 'sub': '1', 'count': '13816', 'meta_max': '5', 'groups': '19', 'maxlen': '10'}
HUFF {'b': '4', 'sub': '2', 'count': '3841', 'meta_max': '4', 'groups': '5', 'maxlen': '8'}
HUFF {'b': '4', 'sub': '3', 'count': '5808', 'meta_max': '5', 'groups': '15', 'maxlen': '9'}
HUFF {'b': '5', 'sub': '0', 'count': '15702', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '5', 'sub': '1', 'count': '13646', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '5', 'sub': '2', 'count': '3905', 'meta_max': '4', 'groups': '6', 'maxlen': '8'}
HUFF {'b': '5', 'sub': '3', 'count': '5839', 'meta_max': '5', 'groups': '16', 'maxlen': '9'}
HUFF {'b': '6', 'sub': '0', 'count': '15371', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '6', 'sub': '1', 'count': '13696', 'meta_max': '5', 'groups': '19', 'maxlen': '10'}
HUFF {'b': '6', 'sub': '2', 'count': '3742', 'meta_max': '4', 'groups': '7', 'maxlen': '8'}
HUFF {'b': '6', 'sub': '3', 'count': '5927', 'meta_max': '5', 'groups': '16', 'maxlen': '9'}
HUFF {'b': '7', 'sub': '0', 'count': '15288', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '7', 'sub': '1', 'count': '13570', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '7', 'sub': '2', 'count': '3762', 'meta_max': '4', 'groups': '6', 'maxlen': '8'}
HUFF {'b': '7', 'sub': '3', 'count': '5966', 'meta_max': '5', 'groups': '16', 'maxlen': '9'}
HUFF {'b': '8', 'sub': '0', 'count': '15433', 'meta_max': '4', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '8', 'sub': '1', 'count': '13594', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '8', 'sub': '2', 'count': '3792', 'meta_max': '4', 'groups': '6', 'maxlen': '8'}
HUFF {'b': '8', 'sub': '3', 'count': '5926', 'meta_max': '5', 'groups': '16', 'maxlen': '9'}
HUFF {'b': '9', 'sub': '0', 'count': '2419', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '9', 'sub': '1', 'count': '2133', 'meta_max': '4', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '9', 'sub': '2', 'count': '604', 'meta_max': '4', 'groups': '5', 'maxlen': '7'}
HUFF {'b': '9', 'sub': '3', 'count': '940', 'meta_max': '4', 'groups': '16', 'maxlen': '9'}
LAST {'b': '0', 'tok': 'e4', 'new': '1', 'rep': '-1', 'mlen': '6'}
LAST {'b': '1', 'tok': 'e4', 'new': '1', 'rep': '-1', 'mlen': '6'}
LAST {'b': '2', 'tok': '28', 'new': '1', 'rep': '-1', 'mlen': '10'}
LAST {'b': '3', 'tok': '2c', 'new': '1', 'rep': '-1', 'mlen': '14'}
LAST {'b': '4', 'tok': '2a', 'new': '1', 'rep': '-1', 'mlen': '12'}
LAST {'b': '5', 'tok': 'c7', 'new': '0', 'rep': '0', 'mlen': '17'}
LAST {'b': '6', 'tok': '24', 'new': '1', 'rep': '-1', 'mlen': '6'}
LAST {'b': '7', 'tok': '28', 'new': '1', 'rep': '-1', 'mlen': '10'}
LAST {'b': '8', 'tok': 'c7', 'new': '0', 'rep': '0', 'mlen': '15'}
LAST {'b': '9', 'tok': '80', 'new': '0', 'rep': '0', 'mlen': '2'}

## h22 sel=e01 in=h22.bin sha=95a73ae129130203 e=13443 esha=4bd9d5a08c7ece8d
HD 01 9c a6 00 00 09 00 ad 23 00 50 b2 8c fe ff ff ff b9 9e 3b 64 f7 72 52 00 33 e3 b6 72 2d 1a e7
DEC mok=1 same=1
SUM {'nblocks': '2', 'out': '65536', 'exp': '65536', 'mok-r': '1', 'huff': '8', 'toks': '4948', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '5072', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '3176', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '2', 'count': '1193', 'meta_max': '5', 'groups': '14', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '3', 'count': '1389', 'meta_max': '5', 'groups': '11', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '0', 'count': '1600', 'meta_max': '4', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '1', 'sub': '1', 'count': '1772', 'meta_max': '5', 'groups': '19', 'maxlen': '9'}
HUFF {'b': '1', 'sub': '2', 'count': '638', 'meta_max': '5', 'groups': '9', 'maxlen': '8'}
HUFF {'b': '1', 'sub': '3', 'count': '774', 'meta_max': '5', 'groups': '12', 'maxlen': '8'}
LAST {'b': '0', 'tok': 'c7', 'new': '0', 'rep': '0', 'mlen': '12'}
LAST {'b': '1', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h23 sel=e00 in=h23.bin sha=9a38173afa474bac e=92 esha=821b3af654d7dc6f
HD 01 6a 00 00 00 0b 00 51 00 c0 66 00 16 0d 00 06 00 00 00 d0 7d 43 fc 8d 00 e9 93 0d db bc 8f f9
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '106', 'exp': '106', 'mok-r': '1', 'huff': '1', 'toks': '1', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '106', 'meta_max': '3', 'groups': '2', 'maxlen': '6'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## h24 sel=e00 in=h24.bin sha=eead8ad77ac2f891 e=133 esha=45ad3026d2b1b905
HD 01 ba 00 00 00 0b 00 7a 00 c0 b6 00 14 01 00 06 00 00 00 b6 92 1b 1a 13 99 22 79 10 63 f8 a4 01
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '186', 'exp': '186', 'mok-r': '1', 'huff': '1', 'toks': '1', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '186', 'meta_max': '2', 'groups': '2', 'maxlen': '5'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## v10-e00 sel=None in=v10.bin sha=9507a5c63af575ab e=2560 esha=003cf3dc15ee0fb0
HD 01 00 10 00 00 0f 00 f5 09 c0 ff fc 0f 00 00 02 da b2 6d fe ff ff ff a5 15 c8 99 07 52 a8 ba 7a
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '4096', 'exp': '4096', 'mok-r': '1', 'huff': '1', 'toks': '1', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '4096', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## v10-e01 sel=None in=v10.bin sha=9507a5c63af575ab e=1994 esha=fbdd432318dcf997
HD 01 00 10 00 00 09 00 bf 07 02 da b6 65 fe ff ff ff a5 15 c8 b9 1f 34 85 aa 03 ab de 62 f7 05 05
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '4096', 'exp': '4096', 'mok-r': '1', 'huff': '4', 'toks': '202', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '2329', 'meta_max': '5', 'groups': '32', 'maxlen': '10'}
HUFF {'b': '0', 'sub': '1', 'count': '202', 'meta_max': '5', 'groups': '13', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '2', 'count': '132', 'meta_max': '5', 'groups': '15', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '3', 'count': '109', 'meta_max': '4', 'groups': '8', 'maxlen': '7'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## v10-e05 sel=None in=v10.bin sha=9507a5c63af575ab e=1972 esha=a93de5444f10e7b8
HD 01 00 10 00 00 09 00 a9 07 02 50 b2 0c fe ff ff ff a5 17 c8 ec 07 5d a1 6a 5d 33 0f 46 bf 84 b1
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '4096', 'exp': '4096', 'mok-r': '1', 'huff': '4', 'toks': '560', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '1145', 'meta_max': '5', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '1', 'count': '560', 'meta_max': '5', 'groups': '12', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '2', 'count': '201', 'meta_max': '5', 'groups': '6', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '3', 'count': '448', 'meta_max': '3', 'groups': '9', 'maxlen': '8'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## v10-e09 sel=None in=v10.bin sha=9507a5c63af575ab e=1963 esha=ff97e884b52a6cb6
HD 01 00 10 00 00 09 00 a0 07 02 50 b2 0c fe ff ff ff a5 17 c8 ec 07 5d a1 6a 5d 33 0f 46 bf 84 b1
DEC mok=1 same=1
SUM {'nblocks': '1', 'out': '4096', 'exp': '4096', 'mok-r': '1', 'huff': '4', 'toks': '550', 'fails': '0'}
HUFF {'b': '0', 'sub': '0', 'count': '1155', 'meta_max': '5', 'groups': '32', 'maxlen': '9'}
HUFF {'b': '0', 'sub': '1', 'count': '550', 'meta_max': '5', 'groups': '12', 'maxlen': '8'}
HUFF {'b': '0', 'sub': '2', 'count': '203', 'meta_max': '5', 'groups': '6', 'maxlen': '7'}
HUFF {'b': '0', 'sub': '3', 'count': '438', 'meta_max': '3', 'groups': '9', 'maxlen': '8'}
LAST {'b': '0', 'tok': 'c0', 'new': '0', 'rep': '0', 'mlen': '2'}

## specials
- scratch: SZ dec=65536 enc=1388428
- zero-e02: 0
- zero-e04: 0
- zero-e06: 0
- zero-e0f: 0
- v24b0: ('01 e6 08 01 00 09 00 4a 2a 00 00 92 0a ff ff ff ff a9 01 b1 17 4a 50 11 a0 52 60 16 30 2a 4e 88 e4 59 95 a0 c1 c4 58 e4 24 1c 42 db 16 43 25 c3 22 19 0f 20 85 18 b9 84 42 02 84 1c 02 80 d9 05', '01 e6 08 01 00 09 00 4a 2a 00 00 92 0a ff ff ff ff a9 01 b1 17 4a 50 11 a0 52 60 16 30 2a 4e 88 e4 59 95 a0 c1 c4 58 e4 24 1c 42 db 16 43 25 c3 22 19 0f 20 85 18 b9 84 42 02 84 1c 02 80 d9 05')
- v32nofb: REJECT C13
- v41file: v22
- v41reset: {'nblocks': '2', 'out': '200000', 'exp': '200000', 'mok-r': '0', 'huff': '8', 'toks': '15916', 'fails': '0'}
- v30: (1296, 1302, 1301)
- D1: (3902, True)
- D2: (3902, True)
- agg_tok: (459937, 0, 44162, 459937, 0, 16777152)
- agg_last: (102, 45)
- agg_huff: (298, 5, 0, 0)
- mokfail: ([], [])
