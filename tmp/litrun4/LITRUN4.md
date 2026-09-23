# LITRUN4 — edge-resolver lit_run ceiling (FORGE-FAIL vs REJECT + exact bisect)
Style: terse fragments. Depth max.
Wall: clean-room; LZMESH docs read_file offset+limit only; no search LZMESH docs; no writes LZMESH.
Scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/litrun4/
Oracle: black-box Apple decoder only. dlopen TARGET_DYLIB (unset → /usr/lib/libcompression.dylib), dlsym compression_decode_buffer, selector 0xE05. Host only.

## Design (2-token all-RAW, long form, walk-clean rebuilds)
- flags 0x0000 (RAWx4). tokc2. distc1. litcR+1. lenc5 (extraR-3>=255).
- T0 0x00: lit0 rep0 mc0→L2. T1 0xEE: lit esc new1 len14→L16.
- dist 0x07: sb0 low37 → d8. No suffix. Empty bitstream.
- lits 0x41×(R+1). lb ff+u32le(extra). dsR+19. bofoR+18. blenfo+10. slenblen+1 (ff END).
- replay 1+0+2+R+16ds. C6 fods-1. C7 blenslen-1. dstcapds exact.
- expect out 0x41×ds. ACCEPT-EXACT iff retds + all41 full-memcmp. REJECT iff ret0.
- forge.py: u16 range checks litc/tokc/lenc/distc/bo/fo. walk verify pos0 tag01 → posfo+10 END ff final. prints FORGED + WALK + WHDR/WFTR/WEND. FORGE-FAIL exit2 no bin.
- harness.c: walks input (tag/ds/bo/fo, sumds), dstcapsumds, dlopen decode NULL scratch 0xE05, full-ret memcmp all41 + fnv1a64, prints walk_ok/w_tag/w_ds/w_bo/w_fo + ret/ds + fnv/all41 + verdict.
- harness sha256 02b1ab28719eb3174918063109ac21bd89ac561fb3dc9ae398cd83673bbdc509 (harness.c), e515ff22e526174b38864a3d019655a4b90372e970256b0d2f0d3d49bad85c5b (forge.py), 8f665db57c7d494e05bcf7664f304c62f7089037294532814b43c93a4bf733ab (harness bin).

## (a) FORGE-FAIL re-probe (LITRUN3 grid 2 cells, fixed harness)
| R | litc | bo=fo would-be | result | true verdict |
|---|---|---|---|---|
| 65535 | 65536 | 65553 | FORGE-FAIL litc>65535 exit2 no bin | true FORGE-FAIL (container u16). no decoder verdict. |
| 65536 | 65537 | 65554 | FORGE-FAIL litc>65535 exit2 no bin | true FORGE-FAIL (container u16). no decoder verdict. |
- both overflow litc + bo + fo. unforgeable all-RAW. REPEAT-literals would still need litcR+1 → still overflow. not REJECT.
- container max confirmed: R65517 FORGED fo65535 REJECT true decoder (see below). R65518 FORGE-FAIL bo65536 (litc65519 holds). grid 65535/65536 beyond container by 17/18.

## (b) Exact ceiling bisect (binary-search lo60000 ACCEPT hi65000 REJECT, fixed harness, ±0)
- path: 62500A → 63750R → 63125R → 62812A → 62968R → 62890R → 62851R → 62831R → 62821R → 62816R → 62814A → 62815A. lo/hi adjacent close.
- last-accepting R62815. first-rejecting R62816. adjacent. ±0 closed.
- matches LITRUN3 62815/62816 exactly. shas match L3 on all overlapping cells (60000,62813-62818,65000,65517 bins + 60000,62813-62815 outs).
- scratch formula holds: total2704+round32(R+1). R62815: 2704+6281665520≤65536 pass. R62816: 2704+6284865552>65536 fail. no other constraint explains (C6/C9-C11/fo/litc hold at edge, walkOK all).

## (c) Edge shape (clean threshold? 4 each side)
| R | ds | litc | fo | ret | verdict |
|---|---|---|---|---|---|
| 62812 | 62831 | 62813 | 62830 | 62831 | ACCEPT-EXACT |
| 62813 | 62832 | 62814 | 62831 | 62832 | ACCEPT-EXACT |
| 62814 | 62833 | 62815 | 62832 | 62833 | ACCEPT-EXACT |
| 62815 | 62834 | 62816 | 62833 | 62834 | ACCEPT-EXACT |
| 62816 | 62835 | 62817 | 62834 | 0 | REJECT |
| 62817 | 62836 | 62818 | 62835 | 0 | REJECT |
| 62818 | 62837 | 62819 | 62836 | 0 | REJECT |
| 62819 | 62838 | 62820 | 62837 | 0 | REJECT |
- clean threshold 8/8. all R≤62815 accept, all R≥62816 reject in tested window. no flap. no partial.
- bisect mids corroborate monotonic: ACCEPT 60000,62500,62812 | REJECT 62816,62821,62831,62851,62890,62968,63125,63750,65000,65517. no inversion 60000..65517 (19 forged cells).

## (d) Mechanism hint (ret/ds pattern near edge)
- ACCEPT: ret==ds exact. all41=1 full-ret. prefix16=1. fnv varies per ds (distinct). out written ds bytes.
- REJECT: ret0 exact. no out file. fnv empty cbf29ce484222325. all41 -1 (N/A). no partial writes observed.
- ret!=ds nonzero: 0 across 19 decodes. CORRUPT 0. MISMATCH 0.
- no gradual degradation: R62815 ret62834 full, R62816 ret0 immediate. single-step cliff. consistent with pre-decode scratch-size gate (fail before output), not replay truncation.
- walkOK 19/19 forged (harness + forge agree). walk bytes recorded per cell (hdr/ftr/END). REJECT not walk-caused.

## Evidence lines (raw log LITRUN4_raw.log, 304 lines)
- R65535 ds65554 ret— FORGE-FAIL litc65536 bo65553 fo65553 overflow u16 (no bin, no decode)
- R65536 ds65555 ret— FORGE-FAIL litc65537 bo65554 fo65554 overflow u16 (no bin, no decode)
- R60000 ds60019 ret60019 ACCEPT-EXACT fnv2e8271e952ffbb52 out41x16 sha-outc1f37249ed6416a39c7aff37d632942d848e804fe3d693246a8935d7cea4dbb3 sha-binc9390a637006732cc1aaeaf630b277cf594be9aa0aa8bf64a41cf977d317d671 walk hdr0173ea000072ea72ea ftr00000200050061ea0100 endff pos60028 walkOK
- R65000 ds65019 ret0 REJECT fnvcbf29ce484222325(empty) out-N/A sha-binc65a09fbd44f1a241c63c8f64ec0a7db3da2fd02261cd424cd57ce7d36f4239a walk hdr01fbfd0000fafdfafd ftr000002000500e9fd0100 endff pos65028 walkOK
- R62500 ds62519 ret62519 ACCEPT-EXACT fnv2baccef90224900e sha-out1d1a435c7e5417dbad42fc841f6c8c54d2d1d2dcde68073f5ee50a3206009cd7 sha-bine3869eaa6078a56d928a93b882d6646e7b53805ad6e750dc0c20641c490f6f6e walk hdr0137f4000036f436f4 ftr00000200050025f40100 walkOK
- R63750 ds63769 ret0 REJECT fnvempty sha-bina8f80f4f7b1830fcda6d818993133a1885e18142448440c88b26edb3cb4256d0 walk hdr0119f9000018f918f9 ftr00000200050007f90100 walkOK
- R63125 ds63144 ret0 REJECT fnvempty sha-binf86526ecf224f0cfce62d3dd0c742ec1cc96af17fc24dbb7c4bd2fb02a3771dd walk hdr01a8f60000a7f6a7f6 ftr00000200050096f60100 walkOK
- R62812 ds62831 ret62831 ACCEPT-EXACT fnv5d5915c877d2b096 sha-out5184b4c41aee87d70817fc744080a567594a0a045ec5ba9322164b279579ebb9 sha-bin2bd41e80b1232cd827560e940468f4e9f714d26a401462a6004a5413f440e405 walk hdr016ff500006ef56ef5 ftr0000020005005df50100 walkOK
- R62968 ds62987 ret0 REJECT fnvempty sha-bin8205aacff1cc79e7612b51dffde89cb270b22b3f0c7d646a420d4e99281e9f30 walk hdr010bf600000af60af6 ftr000002000500f9f50100 walkOK
- R62890 ds62909 ret0 REJECT fnvempty sha-bin30f3c14817ec9362210142b0fe745d210097a2f575e4cc2456f4a3bc22c7621a walk hdr01bdf50000bcf5bcf5 ftr000002000500abf50100 walkOK
- R62851 ds62870 ret0 REJECT fnvempty sha-bindde03941af9426b2134b5b52a72e3ed3bbaedf5c05158460c33a719116db38bb walk hdr0196f5000095f595f5 ftr00000200050084f50100 walkOK
- R62831 ds62850 ret0 REJECT fnvempty sha-bin8fcefc5618cf2933591f024d00d316427fef863a15a2262b783694336b77c27a walk hdr0182f5000081f581f5 ftr00000200050070f50100 walkOK
- R62821 ds62840 ret0 REJECT fnvempty sha-bin224f73cb318a4227b746c16a33b1a2489d2448ccf8138943c4a1d7e6db984407 walk hdr0178f5000077f577f5 ftr00000200050066f50100 walkOK
- R62816 ds62835 ret0 REJECT fnvempty sha-bin4eda7e8fb99f2f528dbaa6652b14b017b4b8d8e35254e259701c93540d8106b9 walk hdr0173f5000072f572f5 ftr00000200050061f50100 walkOK
- R62814 ds62833 ret62833 ACCEPT-EXACT fnv22209800653a88fc sha-outed667180b732369f4e03bbfdd345d1368d51bf0a432ce4200ba72925e817cc48 sha-bin1029875608b1d3499cbeee192f9e0717b869f72518a5648b90d85fc76de17c58 walk hdr0171f5000070f570f5 ftr0000020005005ff50100 walkOK
- R62815 ds62834 ret62834 ACCEPT-EXACT fnv37eb05ac02765927 sha-oute134698c9a1488d4eaade53d03592d705e3f5cd215c75ab935213671987f106a sha-bine78caaab87ea9c9fed86f5f378ab29ef8146dc6fb9f9ef3d5e558ebaace3c0e3 walk hdr0172f5000071f571f5 ftr00000200050060f50100 walkOK
- R62813 ds62832 ret62832 ACCEPT-EXACT fnv7110daa39b027d55 sha-out9b102ea75374460a4294fe6b499735c1e2fc4807be9091462f43e32c1865b3cb sha-bin887edf2523697a6e4ff0e727d9ef386a32a065a8448d06da4b85ba61c56e17cf walk hdr0170f500006ff56ff5 ftr0000020005005ef50100 walkOK
- R62817 ds62836 ret0 REJECT fnvempty sha-bin926fca86121c466e2a7b8a1720a5662206e9942166b30da6cf7e418e24338991 walk hdr0174f5000073f573f5 ftr00000200050062f50100 walkOK
- R62818 ds62837 ret0 REJECT fnvempty sha-bin7db263ee2026a8a270965c24d67bdde7d19e83aafef5db9434ae8da1533cc659 walk hdr0175f5000074f574f5 ftr00000200050063f50100 walkOK
- R62819 ds62838 ret0 REJECT fnvempty sha-bin3d8bfabfc9002eafbac2e05b401ae16ba39b7a975f8ed49709f904ace5131434 walk hdr0176f5000075f575f5 ftr00000200050064f50100 walkOK
- R65517 ds65536 ret0 REJECT fnvempty sha-bin239868418d84e7ebb2a8bc40919b2e2187421c54e05811a23b07f6c93b5d8f09 walk hdr0100000100ffffffff ftr000002000500eeff0100 (fo65535 max) walkOK
- R65518 ds65537 ret— FORGE-FAIL bo65536>65535 litc65519 holds (no bin)

## Counts
- attempted 22. forged 19. decoded 19. ACCEPT-EXACT 6. REJECT 13. FORGE-FAIL 3. ret!=ds (nonzero) 0. CORRUPT 0. MISMATCH 0.
- (a) 2F (65535/65536). (b) bisect 12 cells (60000A/65000R + 10 mids → 62815/62816 ±0). (c) ±4 8/8 (62812-62815A, 62816-62819R). (d) ret/ds binary only.
- checkpoints: 02/04/06/08/10/12/14/16/18/20/22 flushed.
- L3 overlap shas match 11/11 (bins 60000,62813,62814,62815,62816,62817,62818,65000,65517 + outs 60000,62813,62814,62815). new bins 62500,62812,62819,62821,62831,62851,62890,62968,63125,63750 + outs 62500,62812.

## Verdict
- Decoder ceiling (all-RAW 2token): last ACCEPT R62815, first REJECT R62816. single-step. bisected ±0 independent fixed harness. clean threshold ±4 confirmed.
- Container ceiling (all-RAW 2token): max FORGE R65517 (true REJECT), first FORGE-FAIL R65518. grid R65535/65536 true FORGE-FAIL beyond container. FORGE-FAIL vs REJECT distinguished.
- Mechanism: binary ret (ds or 0). no partial. cliff at scratch edge. pre-decode gate predicted.

## Unresolved
- U1: REPEAT/HUFFMAN lit_run ceiling unprobed (same scratch predicted, fo small). lit_run>65534 needs multi-block (litc u16 per block). not attempted.
- U2: big-cap/undersize on edge forgeries unprobed (exact-cap only).
- U3: second Apple build absent (host only, R3.41 unmet).
- U4: HUFFMAN_SCRATCH 2576 + round32 layout assumed from 02 S4.2.e; alternative layouts same edge not excluded.
- U5: R65535/65536 no decoder verdict possible single-block (litc u16). multi-block REPEAT design could probe lit_run semantic ceiling beyond scratch (u32 extra). open.
- U6: ret0 error code not distinguished (no errno/scratch probe). partial-write probe (oversize dstcap) not run.

## Files
- harness.c, harness, harness.dSYM/, forge.py, LITRUN4_raw.log (304 lines), LITRUN4.md, CHECKPOINT_*.md (02-22 even)
- bins: r60000 r62500 r62812 r62813 r62814 r62815 r62816 r62817 r62818 r62819 r62821 r62831 r62851 r62890 r62968 r63125 r63750 r65000 r65517 (.bin; .out only for ACCEPT 6)
- no r65535/r65536/r65518 bins (forge-fail, no file).
