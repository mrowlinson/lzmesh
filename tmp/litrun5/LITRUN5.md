# LITRUN5 — R vs ds mechanism probe (T0-pad sweep at edge)
Style: terse fragments. Depth max.
Wall: clean-room; LZMESH docs read_file offset+limit only; docs10 one window 133/166; no search LZMESH docs; no writes LZMESH.
Scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/litrun5/
Oracle: black-box Apple decoder only. dlopen TARGET_DYLIB (unset → /usr/lib/libcompression.dylib), dlsym compression_decode_buffer, selector 0xE05. Host only.

## Design (2token all-RAW variable T0/T1, walk-clean)
- flags 0x0000 RAWx4. tokc2. distc1. litcR+1 (0x41). lenc var.
- T0: lit0 rep0 match T0_L (tok len_short or 07 esc; extra L-9). T1: lit R esc + new dist + match T1_L (tok E0|len5 or FF esc).
- lb order T0match+T1lit+T1match. ff+u32 iff extra>=255.
- dist S3.11.a: v=d+7 sb=floorlog2(v)-3 low3=v&7 suffix=(v>>3)&mask. sb0 → empty bs. sb5 (d256) → bs5B lane00+idx01000008.
- ds1+T0+R+T1L. bo9+litc+2+lenc+1. fo bo+bslen. blen fo+10. slen blen+1 END ff.
- replay 1+T0+R+T1L. C6 fo<ds. dstcap ds exact. expect 0x41xds. ACCEPT-EXACT ret==ds+all41. REJECT ret0.
- forge.py var R/t0/t1l/t1d + u16 checks + walk verify + FORGED/WALK/WHDR. FORGE-FAIL exit2 no bin.
- forge1.py 1tok supplement (R/L/d): tokc1 ds1+R+L, same RAW/scratch shape.
- harness.c walk + dlopen decode NULL scratch + fnv1a64 + all41/prefix16 + verdict.
- shas: harness bfb005b0586effe3ef03c42b626c8ddc953ce92fbfef5bd7811c0f7294339c88, harness.c ba32f4ae2589d392aa1d4c2fa80475468428d9267991883cf893dc73572032f1, forge.py 0b071ad5aadf606af0ebaf6dc2f64490aeec2b48cc9b120452b557df8c272cfe, forge1.py a22331e95907461d42967613eabacdd3c4fdfa2924ad1663175d15c83e029692.
- repro: R62815/R62816 t02 bins+outs shas match LITRUN4 exactly (e78caaab/4eda7e8f bins, e134698c out, fnv 37eb05ac02765927).

## (a) R62815 hold, T0 pad {2,1000,5000} ds +0/+998/+4998
| T0 | ds | litc | lenc | bo=fo | ret | verdict |
|---|---|---|---|---|---|---|
| 2 | 62834 | 62816 | 5 | 62833 | 62834 | ACCEPT-EXACT |
| 1000 | 63832 | 62816 | 10 | 62838 | 63832 | ACCEPT-EXACT |
| 5000 | 67832 | 62816 | 10 | 62838 | 67832 | ACCEPT-EXACT |
- all 3 ACCEPT. ds +4998 no flip. scratch same (lenc10→32). ds-ceiling excluded below 67832.

## (b) R62816 smaller T0 pad {0,1} + C6 floor
- pad0 FORGE-FAIL exit2 no bin (min match 2 S3.9.b). pad1 same. as-specified uncraftable.
- T1L2 attempt (ds62821) FORGE-FAIL C6 fo62834>ds62821. 2tok smaller-ds breaks C6 (fo~R+18 fixed, margin1).
- supplement 1tok R62816 L17 d8 ds62834 (=last-accept ds) REJECT ret0. smaller-ds still REJECT. (b) closed.

## (c) R62816 larger T0 pad5000
- R62816 t5000 ds67833 litc62817 lenc10 bo=fo62839 REJECT ret0.
- (a)+(c): R62815 ds67832 ACCEPT vs R62816 ds67833 REJECT. same ds ballpark, verdict flips on R.

## (d) R-fixed branch: (L,d) variants at edge + controls
| R | (L,d) | ds | tok | dsym/sb | bs | ret | verdict |
|---|---|---|---|---|---|---|---|
| 62816 | (16,8) | 62835 | ee | 07/0 | empty | 0 | REJECT |
| 62816 | (32,1) | 62851 | fe | 00/0 | empty | 0 | REJECT |
| 62816 | (64,256) | 62883 | ff | 2f/5 | 5B | 0 | REJECT |
| 62815 | (32,1) | 62850 | fe | 00/0 | empty | 62850 | ACCEPT-EXACT |
| 62815 | (64,256) | 62882 | ff | 2f/5 | 5B | 62882 | ACCEPT-EXACT |
| 60000 | (64,256) | 60067 | ff | 2f/5 | 5B | 60067 | ACCEPT-EXACT (suffix-bs positive control) |
- threshold clean across params: R62815 ACCEPT x3, R62816 REJECT x3. no flap.
- suffix-bs valid (R60000 ACCEPT). cell10 REJECT = R-gate not malformed.
- ds-bisect branch not taken (edge fixed at R). no ds ceiling found ≤67833.

## Evidence lines (raw log LITRUN5_raw.log, 144 lines)
- R62815 t02 ds62834 ret62834 ACCEPT-EXACT fnv37eb05ac02765927 sha-out e134698c9a1488d4eaade53d03592d705e3f5cd215c75ab935213671987f106a sha-bin e78caaab87ea9c9fed86f5f378ab29ef8146dc6fb9f9ef3d5e558ebaace3c0e3 hdr0172f5000071f571f5 ftr00000200050060f50100 walkOK
- R62816 t02 ds62835 ret0 REJECT fnvempty sha-bin 4eda7e8fb99f2f528dbaa6652b14b017b4b8d8e35254e259701c93540d8106b9 hdr0173f5000072f572f5 ftr00000200050061f50100 walkOK
- R62815 t1000 ds63832 ret63832 ACCEPT-EXACT fnv0b1c2e28cf2d7b5d sha-out ccd60b393b33f856aaedbfce6c401f529d9a778a9921b2be1fee961ed4eeca86 sha-bin ec04e0c72341fd2be906cfbdb395fc00945fb2c5870fa266cf48f8d488c93604 hdr0158f9000076f576f5 ftr000002000a0060f50100 lbffdf030000ff5cf50000 walkOK
- R62815 t5000 ds67832 ret67832 ACCEPT-EXACT fnvbaa480040f7c3b7d sha-out bd17d9efe0c299b98a01fc753c4d48de9cb6e67ef49afe435c254c7b85c82b44 sha-bin 911fee052c7b7551a1d5ac6c7a400131a5f14257e1d4772fbe331e71185c1318 hdr01f808010076f576f5 ftr000002000a0060f50100 lbff7f130000ff5cf50000 walkOK
- R62816 t00 FORGE-FAIL min-match2 exit2 no bin
- R62816 t01 FORGE-FAIL min-match2 exit2 no bin
- R62816 t02l02 ds62821 FORGE-FAIL C6 fo62834>ds62821 no bin
- R62816 t5000 ds67833 ret0 REJECT fnvempty sha-bin bd0c85c204b3b7fec1c54a80837970dcd407fffa4f30994eb77de35bac743dbb hdr01f908010077f577f5 ftr000002000a0061f50100 lbff7f130000ff5df50000 walkOK
- R62816 l32d01 ds62851 ret0 REJECT fnvempty sha-bin fc1c0860cc28fd43e38ea168e83b4c73a2374d0a7db853bc493744e75cfd515d hdr0183f5000072f572f5 ftr00000200050061f50100 tokfe dsym00 walkOK
- R62816 l64d256 ds62883 ret0 REJECT fnvempty sha-bin d4c74501faff5ec26350ed381de7ea6055d12cdae7173cd39d8d2def14c42b65 hdr01a3f5000073f578f5 ftr00000200060061f50100 tokff dsym2f sb5 bs5B walkOK
- R60000 l64d256 ds60067 ret60067 ACCEPT-EXACT fnv9069b9776b516422 sha-out 34d78184d3d351afc67227695d556fe25c94c693da092f65af519c8cd2f42aea sha-bin fd6e42627df0cd3fb9fc7f35f4e67e652994aeac7ae8560a718474b0029af18a hdr01a3ea000073ea78ea ftr00000200060061ea0100 walkOK
- 1tok R62816 L17 ds62834 ret0 REJECT fnvempty sha-bin 221f2e3310ae6a932da36991bcf73d97c7dd07b979877d582ef2d334a2860cc9 hdr0172f5000071f571f5 ftr00000100050061f50100 tokef walkOK
- R62815 l32d01 ds62850 ret62850 ACCEPT-EXACT fnv0de09cd4dfdacb77 sha-out 0853f97f76e185d21818fca15454a10c37802e3a639eb5860872da9ac168e2b3 sha-bin 86ff34af5ed47096e8287c46f5d7e22d2ba87c4b254d0442dc479fd8160c8d58 hdr0182f5000071f571f5 ftr00000200050060f50100 walkOK
- R62815 l64d256 ds62882 ret62882 ACCEPT-EXACT fnv75b86e4017d2c517 sha-out 3bb6e38d5f28bb9906af275bb665743bc9f710716d9df71025c2b37d484d460b sha-bin 9c372d0de5a3791b73ebafa16bee8c7632e32f2c34cbef7c37b0d14418a2c36e hdr01a2f5000072f577f5 ftr00000200060060f50100 walkOK

## Counts
- attempted 14. forged 11. decoded 11. ACCEPT-EXACT 6. REJECT 5. FORGE-FAIL 3. ret!=ds nonzero 0. CORRUPT 0. MISMATCH 0.
- (a) 3A. (b) 2F grammar + 1F C6 + 1R 1tok supplement. (c) 1R. (d) 3R @62816 + 2A @62815 + 1A control.
- checkpoints 04/06/08/10/12/14 flushed. walkOK 11/11 forged. L4 overlap 2/2 shas match.

## Verdict
- R-ceiling. constant first-reject R62816 (last-accept R62815). ds irrelevant ≤67833.
- pairs: ds67832A vs ds67833R (R flips); ds62834A(R62815 2tok) vs ds62834R(R62816 1tok) (same ds, R flips).
- mechanism: pre-decode scratch gate on litc=R+1. total 2704+round32(R+1). R62815 2704+62816=65520 pass. R62816 2704+62848=65552 fail. T0 growth lenc5→10 still round32 same. T1 (L,d)+suffix bs5B same. binary ret ds/0 cliff, no partial. fo/C6/C9-C12 hold at all REJECTs, walkOK.
- ds-bisect not run (branch condition false). no ds ceiling observed.

## Unresolved
- U1: ds ceiling above 67833 unprobed (R62815 + T0 huge? fo u16 caps T0? lenc stays 10, fo fixed, ds grows free — could probe ds >>67833 at R62815 until REJECT/C6? C6 holds, fo fixed. open).
- U2: REPEAT/HUFFMAN R-ceiling same scratch predicted, unprobed here.
- U3: second Apple build absent (host only).
- U4: scratch layout alternatives same edge not excluded (round32 order assumed S4.2.e).
- U5: 1tok supplement outside 2tok brief — valid scratch-identical but different tokc; 2tok smaller-ds strictly impossible (grammar floor + C6 margin1 proof above).
- U6: ret0 code/errno unprobed. oversize-dst partial-write unprobed.

## Files
- harness.c, harness, forge.py, forge1.py, run_all.sh, LITRUN5_raw.log (144 lines), LITRUN5.md, CHECKPOINT_04/06/08/10/12/14.md
- bins 11: r62815t02 r62816t02 r62815t1000 r62815t5000 r62816t5000 r62816l32d01 r62816l64d256 r60000l64d256 r62816_1tok17 r62815l32d01 r62815l64d256 (.bin; .out only 6 ACCEPT)
- no bins for t00/t01/t02l02 (forge-fail).
