# W1 PRED — BEHAV-FORGE-A (22 cells). Committed pre-run.
Carrier: 1-token block N=20 (lit=3,tok=1,len=1,dist=0) unless noted. HUFFMAN on literals except where noted.
MOK = ret==decoded_size + out==expected. All ACCEPT preds expect MOK PASS.

## K =10 2-level Kraft (10)
- K00 control max2: main {41:1,42:2,43:2} Kraft 1024, meta {0:1,1:2,2:2}. Pred ACCEPT+MOK.
- K01 =10 valid: main 11-sym {1,2,3,4,5,6,7,8,9,10,10} Kraft 1024, meta 11-sym {1x1,1x2,1x3,8x6} incl meta[10]!=0. Lits use 3 of the 11 syms. Pred ACCEPT+MOK.
- K02 meta10-nomain10: meta incl 10 (buddy table), main max8 (256x8 trimmed to 3 syms? use {1,2,2} max2). Pred ACCEPT+MOK (meta10 harmless).
- K03 main10-nometa10: meta lacks 10 (meta[10]=0) but packed lens incl 10 → decoder misreads → Pred REJECT ret0.
- K04 meta-Kraft-break: meta sum 512 (single len1, no buddy). Pred REJECT ret0.
- K05 main-over: main sum 1280 (3x len1: 512*3=1536? use {1,1,1} =1536>1024). Pred REJECT.
- K06 main-under: main sum 768 (1x len1 +1x len2 =768). Pred REJECT.
- K07 max9 valid: main {1..8,9,9} max9. Pred ACCEPT+MOK.
- K08 =10 2-group minimal: groups 8+9, 16 lens. Pred ACCEPT+MOK.
- K09 =10 +extra-zero-group: bitmap 3 groups, 3rd all-zero. Pred ACCEPT+MOK (zeros Kraft-neutral).

## D degenerate HUFFMAN-forced (8)
- D00 lit single-val x11 HUFFMAN: main {00:1,41:1} groups 0+8. N=20 carrier widened lit=11? use N=28 (1+10+17? recompute per cell at forge time). Pred ACCEPT+MOK.
- D01 tok single-val HUFFMAN: tok_count=2 (need 2 tokens for HUFFMAN? count1 HUFFMAN header cost ok). Tokens [0x87,0x87]. Pred ACCEPT+MOK.
- D02 len single-val x5 HUFFMAN: length_bytes [8]*5. Pred ACCEPT+MOK.
- D03 dist-sym single-val sb0 x4 HUFFMAN: 4 dists d=1 (sym 0x00? v=8,sb=0,low3=0 → sym 0x00). count4. Pred ACCEPT+MOK.
- D04 count0-HUFFMAN: distances HUFFMAN count0 + header present. Pred ACCEPT+MOK (header read, 0 syms).
- D05 two-val minimal sanity. Pred ACCEPT+MOK.
- D06 degenerate-meta buddy: main lens single distinct (all lens in groups =0 except two 1s? distinct transmitted {0,1} → meta {0:1,1:1}). Pred ACCEPT+MOK.
- D07 dist single-val sb>0 HUFFMAN: 4 dists d=9 (v=16,sb=1,low3=0 → sym 0x08) + suffix bits [0,0,0,0]. Pred ACCEPT+MOK.

## M maxlen edges (4)
- M00 maxlen1: main {41:1,42:1}. Pred ACCEPT+MOK.
- M01 tok-HUFFMAN max10: same 11-sym table on tokens. Pred ACCEPT+MOK.
- M02 meta-max7: meta lens incl 7 (use 8x len7 buddy-heavy: 1x1+1x2+1x3+... adjust to incl 7: replace one len6 (16) with two len7 (8+8) keeps sum, adds sym → 12 syms >11 alphabet? meta alphabet has exactly 11 syms 0..10, all used already → instead use meta {len1,len2,len3,7x len6,1x len7}? sum 512+256+128+112+8=1016 ≠1024. recompute at forge time via solver; fallback OPINION if unsolvable). Pred ACCEPT+MOK if solvable else UNCRAFTABLE-record.
- M03 max10-1024-entry footprint: same as K01, assert table entries 1024 + scratch delta. Pred ACCEPT+MOK + footprint bytes recorded.

## Reject-PC hook
Each REJECT cell: record ret0 + (W3 maps PC). No PC in W1.
