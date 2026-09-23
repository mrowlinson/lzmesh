# DIVERGENCE — Stage 6 battery (behavior-only, Apple arbiter)

Host: macOS 27.0 26A428 (matches seed build). Probe: own apple_probe (public compression.h).

| seed | clause | input | cases | verdict | tiebreak | notes |
|---|---|---|---|---|---|---|
| ENC-001 | S2.7/S2.2/S2.9/S3.13 | EXACT | 1 | AGREE |  | SPEC-MATCH |
| ENC-002 | S2.7/S2.2/S2.9/S3.13 | EXACT | 1 | AGREE |  | SPEC-MATCH |
| ENC-003 | S2.7/S2.2/S2.9/S3.13 | EXACT | 1 | AGREE |  | SPEC-MATCH |
| ENC-004 | S2.7/S2.2/S2.9/S3.13 | EXACT | 1 | AGREE |  | SPEC-MATCH |
| ENC-005 | S2.7/S2.2/S2.9/S3.13 | EXACT | 1 | AGREE |  | SPEC-MATCH |
| ENC-007 | S2.7/S2.2/S2.9/S3.13 | EXACT | 1 | AGREE |  | SPEC-MATCH |
| ENC-008 | S2.7/S2.2/S2.9/S3.13 | EXACT | 1 | AGREE |  | SPEC-MATCH |
| ENC-009 | S2.7/S2.2/S2.9/S3.13 | EXACT | 1 | AGREE |  | SPEC-MATCH |
| ENC-010 | S2.7/S2.2/S2.9/S3.13 | EXACT | 1 | AGREE |  | SPEC-MATCH |
| ENC-011 | S2.7/S2.2/S2.9/S3.13 | EXACT | 1 | AGREE |  | SPEC-MATCH |
| ENC-012 | S2.7/S2.2/S2.9/S3.13 | EXACT | 1 | AGREE |  | SPEC-MATCH |
| ENC-013 | S2.7/S2.2/S2.9/S3.13 | EXACT | 1 | AGREE |  | SPEC-MATCH |
| ENC-016 | S5.7.c | EXACT | 1 | AGREE |  | SPEC-MATCH |
| ENC-006 | S2.7/S2.2 | EXACT | 2 | AGREE |  | SPEC-MATCH |
| ENC-014 | S3.9/S3.11 | EXACT | 1 | AGREE |  | recorded-shape MATCH |
| ENC-015 | S3.9/S3.11 | EXACT* | 1 | AGREE |  | unit-XYZ-INFERRED; shape MATCH |
| ENC-017 | L0-vs-L1+ split | EXACT | 3 | AGREE |  | apple-lens=[(1, 27), (5, 27), (9, 27)] (record: all len 27) |
| ENC-018 | cross-level identity | EXACT* | 3 | AGREE |  | input-ABCDEFGH-INFERRED; SPEC-MATCH |
| ENC-019 | L0/L5 split | EXACT | 2 | AGREE |  | partial-shape MATCH |
| ENC-020 | S5.7.b/c | EQUIV(lorem_004096) | 4 | AGREE |  | apple-sizes={0: 2176, 1: 457, 5: 480, 9: 480} E05==E09bytes:False (record 2403/1021/833 + E05!=E09bytes) |
| ENC-021 | S5.8 | EQUIV(period64-64K) | 4 | AGREE |  | apple-sizes={0: 49313, 1: 97, 5: 97, 9: 97} (record E01=67 const, E05/E09=722) |
| ENC-022 | S5.7.d | EQUIV(prng99-1M,repblk256K) | 4 | AGREE |  | apple=[(1048576, 5, 1048582), (1048576, 9, 1048582), (262144, 5, 556), (262144, 9, 556)] (record E09=E05+4 / +15) |
| ENC-023 | S5.7.c | EQUIV(prng7-AB16K) | 4 | AGREE |  | apple-sizes={0: 2099, 1: 2971, 5: 2904, 9: 2903} (record 2099/2964/2910/2912) |
| ENC-024 | S5.7 ordering | EQUIV(prng-Ax8K) | 24 | AGREE |  | table=[(2, 0, 1074), (2, 1, 1515), (2, 5, 1596), (2, 9, 1584), (4, 0, 2099), (4, 1, 2556), (4, 5, 2756), (4, 9, 2714), (16, 0, 4148), (16, 1, 4180), (16, 5, 4733), (16, 9, 4724), (64, 0, 6197), (64, 1, 6197), (64, 5, 625 |
| ENC-025 | S3-frame gate | EQUIV(A256-N+6-prop) | 3 | AGREE |  | N+6-exact:True lens=[(16384, 16390), (65536, 65542), (262144, 262150)] (record A2/64K=12056 etc PRNG-bound, skipped) |
| ENC-026 | S5.4.a/b | EQUIV(prng12345) | 3 | AGREE |  | apple-lens=[(200000, 59889), (200000, 91139), (100000, 87688)] (record splines PRNG-bound, skipped) |
| ENC-027 | S5.3-step3 C6 | EQUIV(search) | 4 | AGREE |  | OVER-inputs unknown; byte-compare on 4 structured inputs; walks kept in notes |
| ENC-028 | S5.3-step4 | EQUIV(sized-random) | 4 | AGREE |  | lens=[(1500, 1506), (1501, 1507), (23615, 23621), (5000, 5006)] (record ties PRNG-bound, skipped) |
| ENC-029 | S5.3 dst-fit | N/A(port-cli-no-cap) | 0 | UNRESOLVED |  | UNRESOLVED-PORT; apple-shape: full=50006; c50006->50006; c50005->0; c50004->0; c50003->0; c50002->0; c46921->0; c100->0; |
| ENC-030 | S5.3.a | EXACT(A100+Bt) | 9 | AGREE |  | (t,f1,tok2)=[(1, 2, '40'), (2, 2, '80'), (3, 2, 'c0'), (4, 2, 'c0'), (5, 2, 'c0'), (6, 2, 'c0'), (7, 2, 'c0'), (8, 2, 'c0'), (9, 2, 'c0')] (record last-tok c0: CONFIRMED t>=3; t1/t2=40/80 lit-count variants) |
| ENC-031 | S3.11/S3.2 | N/A(input-unknown) | 0 | UNRESOLVED |  | UNRESOLVED: h_tiny60 bytes not on record; sibling lanes corpus forbidden |
| ENC-032 | S3.10 | EXACT(A-runs) | 8 | AGREE |  | lenfield-present=[(263, True), (264, True), (265, True), (266, True), (310, True), (65536, True), (1000000, True), (1048576, True)] (record 1M=1000000; 1048576=extra, no record claim) |
| ENC-033 | S3.10 esc | EXACT(A-runs)+EQUIV(period) | 7 | AGREE |  | mids=[('A35', '4107194900'), ('A36', '41071a4900'), ('A60', '4107324900'), ('P4', '30313233ff007b'), ('P5', '3031323334ff01'), ('P10', '30313233343536'), ('P4-200', '30313233ff00a303')]; P4-200 shows new00+lenA3 (record  |
| ENC-034 | S3.9 layout | N/A(inputs-unknown) | 0 | UNRESOLVED |  | UNRESOLVED: per-token inputs not on record; token census folded into ENC-043/044 |
| ENC-035 | S3.9.c min9 | EXACT(A100+Bt)+EQUIV | 14 | AGREE |  | sizes=[(1, 25, '414207405a'), (2, 26, '41424207805a'), (3, 28, '4142424207c05a00'), (4, 29, '414242424207c05a01'), (5, 30, '41424242424207c05a02'), (6, 31, '4142424242424207c05a03'), (7, 32, '414242424242424207c05a04'),  |
| ENC-036 | S3.9.c thresh | EQUIV(own-gain) | 9 | AGREE |  | apple-lens=[(1, 2055), (5, 2059), (8, 2062), (9, 2063), (13, 2067), (14, 2068), (15, 2069), (16, 2070), (20, 2074)] (record gain-step @L14 D1024 NOT replicated on own input: linear; input-specific) |
| ENC-037 | S4.2.a/c | EQUIV(xblock+far) | 2 | AGREE |  | xblk-alen=74148 walk=# blk offset tag raw_size sA sB step |   0      0 00    16385     0     0 16390 |   1  16390 00    32768     0     0 32773 |   2  49163 01    29039 24968 24974 ; far-alen=4194703 |
| ENC-038 | S5.1.a | EQUIV(own-pat)+EXACT(A64K) | 3 | AGREE |  | apple-10x-determ=True |
| ENC-039 | S5.7.c L0 | EQUIV(lorem_1M) | 1 | AGREE |  | walk=# blk offset tag raw_size sA sB step |   0      0 01    16385    15  8506 8516 |   1   8516 01    32768    15 16957 16967 |   2  25483 01    62448    15 32267 32277 |   3  57760 01    62448    15 32265 32275 |   4   |
| ENC-040 | S2.2.b/S5.3-s4 | EQUIV(own-prng) | 16 | AGREE |  | stored-n+6-all:True |
| ENC-041 | S5.7.c L0-nomatch | EQUIV(repblk) | 12 | AGREE |  | table=[(4096, 0, 2176), (4096, 1, 457), (4096, 5, 480), (16384, 0, 8516), (16384, 1, 529), (16384, 5, 552), (65536, 0, 33997), (65536, 1, 529), (65536, 5, 555), (262144, 0, 135606), (262144, 1, 530), (262144, 5, 556)] |
| ENC-042 | S3.9.c L=9 | EQUIV(own-append) | 24 | AGREE |  | table=[(1, 0, 4103), (1, 1, 4103), (1, 5, 4103), (1, 9, 4103), (4, 0, 4106), (4, 1, 4106), (4, 5, 4106), (4, 9, 4106), (8, 0, 4110), (8, 1, 4110), (8, 5, 4110), (8, 9, 4110), (9, 0, 4111), (9, 1, 4111), (9, 5, 4111), (9, |
| ENC-043 | S2.5/S5.7 | CENSUS(own-streams) | 0 | NOTE-CENSUS |  | CENSUS nblk=430 f0subset-of-record=False f0s=[0, 8, 9, 10, 18, 64, 73, 74, 130, 146, 520, 530, 584, 1042, 1106, 1168, 1170] hinib-bad=0 E00prop=42/42 |
| ENC-044 | S3.2 | CENSUS(own-streams) | 0 | NOTE-CENSUS |  | CENSUS nblk=430 modes=[0, 1, 2] bad=[] ncombos=17 top=[((2, 2, 2, 2), 107), ((2, 1, 0, 0), 82), ((1, 1, 1, 0), 65), ((0, 1, 0, 1), 45), ((0, 0, 0, 0), 34), ((1, 1, 0, 0), 29)] |
| ENC-045 | S3.3 | N/A(parse-unavail) | 0 | UNRESOLVED |  | UNRESOLVED: ib/index formula needs lane-bitstream parse; no format record on this side |
| ENC-046 | S3.7.c/S3.8 | N/A(parse-unavail) | 0 | UNRESOLVED |  | UNRESOLVED: Kraft/table census needs table parse; no format record on this side |
| ENC-047 | S3.12.b | N/A(input-unknown) | 0 | UNRESOLVED |  | UNRESOLVED: sandwich input not on record |
| ENC-048 | S2.1.a/S2.4 | EQUIV(own-mixed200k) | 1 | AGREE |  | walk=# blk offset tag raw_size sA sB step |   0      0 01    80678 14752 15369 15379 |   1  15379 01    35387 19291 23980 23990 |   2  39369 01    52775     9 16822 16832 | END 3 @56201 total=168840 |
| DEC-001 | S2.1.b | EXACT(mutants) | 264 | AGREE |  | nblks-multi=3 |
| DEC-002 | S4.5 trunc | EXACT(cuts) | 40 | AGREE |  |  |
| DEC-003 | S2.4 C7 | EXACT(cuts) | 30 | AGREE |  | FO-BIG skipped (cap-form, see DEC-004 note) |
| DEC-004 | S4.5/S4.8.a | N/A(port-cli-no-cap)+EXACT(apple) | 4 | AGREE |  | port-full-only; apple-caps: smallc0->0; smallc1->1; smallc2->2; smallc50->50; smallc99->99; smallc100->100; smallc110->100; abc0->0; abc1->1; abc2->2; abc500->500; abc999->999; abc1000->1000; abc1010->1000; storedc0->0;  |
| DEC-005 | S2.8 walk | EXACT(trailing)+EQUIV(early) | 10 | AGREE |  | nblks=3 blk1raw=80800 aret=80800 |
| DEC-006 | S4.5 foreign | EQUIV(own-foreign) | 15 | AGREE |  |  |
| DEC-007 | S2.5.b flags | EXACT(flag-muts) | 12 | AGREE |  | 12/12 accept-exact |
| DEC-008 | S2.5.b modes | EXACT(mode-muts) | 40 | AGREE |  |  |
| DEC-009 | S2.4 C2 | EXACT(ds0) | 3 | AGREE |  |  |
| DEC-010 | S1.6/OF-02 | EXACT(bit31) | 6 | AGREE |  | dsMAX-cap1000 -> ret=0 (record: exact-dst ACCEPT-clamped; big-dst -> 0); bigcap -> ret=0 |
| DEC-011 | S4.3 C17 | EXACT(ds-plus) | 6 | AGREE |  | apple-caps: smallp1c100->100; smallp1c101->0; smallp1000c100->100; smallp1000c1100->0; smallmaxc100->100; smallmaxc100->100; abp1c1000->1000; abp1c1001->0; abp1000c1000->1000; abp1000c2000->0; abmaxc1000->1000; abmaxc100 |
| DEC-013 | S2.4 C6 | EQUIV(zeros-E00) | 23 | AGREE |  | f2=5; 0->0; 1->0; 2->0; 3->0; 4->0; 5->0; 6->0; 7->0; 8->0; 9->0; 10->0; 11->0; 12->0; 13->0; 14->0; 15->0; 16->0; 17->0; 18->0; 100->0; 1000->0; 5000->0; 9999->0; boundary stream-dependent (record F-zeros f2=16 differs  |
| DEC-012 | S4.5 regimes | EXACT(sweep) | 42 | AGREE |  | regimes=[('small', -5, 95, '41414141'), ('small', -4, 96, '41414141'), ('small', -3, 97, '41414141'), ('small', -2, 98, '41414141'), ('small', -1, 99, '41414141'), ('small', 0, 100, '41414141'), ('small', 1, 0, ''), ('sm |
| DEC-014 | S2.4 C4/C5 | EXACT(sA/sB-muts) | 18 | AGREE |  | small:sA=12,sB=12; ab:sA=18,sB=18; |
| DEC-015 | S2.6 C8 | EXACT(tc-muts,f1-map) | 8 | AGREE |  |  |
| DEC-016 | S4.1.a/b/c | EXACT(b9/litc0)+EQUIV(splice) | 8 | AGREE |  | small:ret=100 head=424242424242; ab:ret=1000 head=434243424342; p3:ret=1000 head=41595a41595a;  | SPECQ: both-ACCEPT splice sm+st ret=121 |
| DEC-017 | S4.3 C13 | EXACT(dist-muts) | 6 | AGREE |  | ab:0x0->ret=1000 head=41424242; ab:0x2->ret=0 head=; ab:0x7->ret=0 head=; ab12:0x0->ret=24 head=41424242; ab12:0x2->ret=0 head=; ab12:0x7->ret=0 head=; |
| DEC-018 | S4.3 C14/C15/C16 | EXACT(count-muts) | 4 | AGREE |  | C14-new_dist-on-distc0 folded into distc0 |
| DEC-019 | S4.3 C18-C21 | EXACT(count+1)+N/A(cap) | 5 | AGREE |  | carve-cap50 -> ret=50 prefix-ok=True |
| DEC-020 | S4.3 C17 | EXACT(ds-under) | 14 | AGREE |  | 99->99; 95->95; 90->90; 80->80; 70->70; 60->60; 50->50; 48->48; 40->40; 30->30; 20->20; 15->15; 101->0; 200->0; |
| DEC-021 | S4.4.a | EXACT(len/dist) | 4 | AGREE |  | len5b->ret=100 is100A=True; len5b+ds101->ret=101 is101A=True; ab-d1->ret=1000 head=414242424242; ab-d3->ret=0 head=; |
| DEC-022 | S4.4.b | N/A(port-cli-no-cap)+EXACT(apple) | 2 | AGREE |  | small:bad=0; ab:bad=0; |
| DEC-023 | S3.2.b/c | EQUIV(mode-forcing) | 3 | AGREE |  | dist-REPEAT:aret=0; lit-HUFFMAN:aret=0; len-HUFFMAN:aret=0; f0base=0x49 |
| DEC-024 | S4.1 global-off0 | EQUIV(own-multi) | 1 | AGREE |  | nblks=3; b2litc0->aret=0 (record: prefix-exact, litc>=1 only @off0); zeroing consistent f3->reject-both; record accept-case needs genuinely-litless splice blk2 (0/403 natural f3=0); SPECQ stands |
| DEC-025 | S4.6 | EQUIV(own-flips) | 6 | AGREE |  | f0:REJECT; f1:REJECT; mid:REJECT; footer:REJECT; lit:SILENT fd=0; len:REJECT; |
| DEC-026 | e2e gate | EXACT(corpus) | 1 | AGREE |  | 122 files xE05 + 12 xE00/E01/E09; bad=0 |
| DEC-027 | S5.7.b | EXACT(selectors) | 1 | AGREE |  | smallE00:ok; smallE01:ok; smallE05:ok; smallE09:ok; small0xE02:rej; small0xE03:rej; small0xE04:rej; small0xE06:rej; small0xE07:rej; small0xE0A:rej; small0xEFF:rej; small0x100:rej; abE00:ok; abE01:ok; abE05:ok; abE09:ok;  |
| DEC-028 | S4.7.a | N/A(port-no-dispatcher) | 0 | UNRESOLVED |  | UNRESOLVED-PORT; apple-zlib: stored-small:en=16 zret=0 outhead=; comp-small:en=23 zret=18 outhead=0c000c0041075a49; comp-ab:en=29 zret=24 outhead=1200120041427fff; en-5 rule + single-raw->0 CONFIRMED |
| DEC-029 | S2.7.a | EXACT(ff) | 1 | AGREE |  |  |

## Behavioral notes (selftest/walk/size/bound)

selftest exit=0:
```
lzmesh selftest
max_size=2147483647 scratch_align=16 decode_only=0 no_malloc=0
decode_scratch=65536
encoder_object=670392
size=       0 bound=       1 E00=670392 E01=670520 E05=670520 E09=670520
size=       1 bound=       7 E00=670392 E01=670648 E05=670648 E09=670648
size=     129 bound=     135 E00=670392 E01=686776 E05=686776 E09=686776
size=   65535 bound=   65541 E00=670392 E01=1718968 E05=1718968 E09=9059000
size=   65536 bound=   65542 E00=670392 E01=1718968 E05=1718968 E09=9059000
size=   65537 bound=   65543 E00=670392 E01=1718968 E05=1718968 E09=9059000
size= 1048576 bound= 1048582 E00=670392 E01=1718968 E05=1718968 E09=9059000
size= 4194304 bound= 4194310 E00=670392 E01=1718968 E05=1718968 E09=9059000
exports: lzmesh_decode_buffer lzmesh_decode_buffer_with_scratch
exports: lzmesh_decode_scratch_size lzmesh_decoded_size
exports: lzmesh_encode_bound lzmesh_encode_buffer
exports: lzmesh_encode_buffer_with_scratch lzmesh_encode_scratch_size
```

size(multi,50939B) exit=0 out='150000'

walk(multi):
```
# blk offset tag raw_size sA sB step
  0      0 01    80800 15624 15958 15968
  1  15968 01    34116     9 23955 23965
  2  39933 01    35084     9 10995 11005
END 3 @50938 total=150000
```

bound(0)=1 exit=0

bound(1)=7 exit=0

bound(21)=27 exit=0

bound(22)=28 exit=0

bound(100)=106 exit=0

bound(4096)=4102 exit=0

bound(65536)=65542 exit=0

bound(1048576)=1048582 exit=0

bound(16777216)=16777222 exit=0

apple-ESCRATCH=0xe00 323468

apple-DSCRATCH=0xe00 65536

apple-ESCRATCH=0xe01 1372044

apple-DSCRATCH=0xe01 65536

apple-ESCRATCH=0xe05 1388428

apple-DSCRATCH=0xe05 65536

apple-ESCRATCH=0xe09 8728460

apple-DSCRATCH=0xe09 65536

apple-ESCRATCH=0xe02 0

apple-DSCRATCH=0xe02 0
