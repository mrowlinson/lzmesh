# COPYEDGE — gap-close probe COPYB U1-U7. match-copy edges. black-box Apple decoder only.
Style: terse fragments. Depth max.
Oracle: /usr/lib/libcompression.dylib (shared-cache resident) via copydec (dlopen CLI, built sh build.sh).
Host: macOS 27.0 26A428, xnu-13432.1.9 arm64. Single build. See host.txt.
Naive: replay() in cells.py — fwd byte-by-byte copy, MTF recent[4], first-byte rule. Craft self-checked vs naive BEFORE Apple run.
Raw logs: logs/u*.log (54 lines). Vectors: vec/. Rerun: python3 run_u?.py.

## U1 L-sweep d=8 new_dist. 6/6 ACCEPT-EXACT. memmove-exact all (overlap L>8, edge L=8, non-overlap L=4).
Lits A..H. tok1 lit_run 7; nT multi (C6 fo<ds forces T>5 @L4, T>=2 @L8).
| L | nT | ds | stream | ret | out_sha |
| 4 | 6 | 32 | 41 | 32 | caf15843a0d7d503f81769241e85ab5e6d1dd59dbaa2c821f216c2b7a0a43d63 |
| 8 | 2 | 24 | 33 | 24 | 209e577af704a1828fdd8057600df7f2306315fd6e0dc495b855096f496e59cc |
| 16 | 1 | 24 | 31 | 24 | 209e577af704a1828fdd8057600df7f2306315fd6e0dc495b855096f496e59cc |
| 64 | 1 | 72 | 32 | 72 | 49796b189dfb31fef142f330f6d9bb7b649ce20b0df79e9e0c9418e79139c7e7 |
| 128 | 1 | 136 | 32 | 136 | c629e83456cbc79e6c5fea3d49f2774e9872c68d8f598211a7358eaea7d5d86b |
| 256 | 1 | 264 | 32 | 264 | cac4c4156bbfe5c72738c0d3cfa5706202e9fe87587fc47aa01a62903f7345c5 |
Note: L8x2 == L16x1 bytes (same copy graph). All exp_sha == out_sha.

## U2 large-d L=64 + 16M window. 5/5 ACCEPT-EXACT.
tok1 rep0 d1 grow 1+d; tok2 new_dist d L64. Suffix-lane bitstream (1 dist, lane0 only, lanes1-7 empty, ib=2).
All-oracle sb/sfx: d=2^k => sfx=0 (v>>3 exact pow2).
| d | sb | sym | ds | stream | lanes | ret | out_sha |
| 4096 | 9 | 0x4f | 4161 | 36 | [2,0..] | 4161 | 39afa24c5890bf89d4068c01d2ff183302a1660376326256a3fdd4fa4cbf7009 |
| 65536 | 13 | 0x6f | 65601 | 36 | [2,0..] | 65601 | 9864c8d7d186f5df21eb3f8dc1173c8e19863f2ac8a9960d4e3f76206229d66a |
| 1048576 | 17 | 0x8f | 1048641 | 37 | [3,0..] | 1048641 | 00a2ec3a4a0abff4572840db4f49e738f50c3c143f2618dac72956c437f8c6cd |
| 8388608 | 20 | 0xa7 | 8388673 | 37 | [3,0..] | 8388673 | 9237865d256ff010259575e694ff837da2070953e29cb32ac98c14a1e167a4d9 |
| 16777216 | 21 | 0xaf | 16777281 | 37 | [3,0..] | 16777281 | 4e250b0d237ff955ba688a8ef9fe96c1b2847817466163790427a85bee73d389 |
Window 2^24 copy exact. No falloff probe (single length).

## U3 rep-path new_dist=0. 3/3 ACCEPT-EXACT. exact vs memmove all.
| cell | nT/nD | ds | stream | ret | out_sha |
| R0 rep0x2 L16 | 3/1 | 56 | 35 | 56 | a340d1ad0922cd9c6a5695933604e202b8abc09dba7d64cea002076450f4eb4c |
| R123 idx1/2/3, d8+d3 | 5/2 | 88 | 39 | 88 | 6f171ba0ab923e8cceb1a01452f0fa5c61bb00c4931833bef8c7facdf6914db1 |
| RMTF d5/d6 shifts | 4/2 | 48 | 37 | 48 | 46c83a1d7208f47667d20b74e3fd6f3eec8c92502ce9ce0b2b2a651cbbe132b4 |
MTF sel0 no-op + sel1/2/3 shifts + sel4 insert all match naive.

## U4 HUFFMAN-mode matches. 12/12 HUFFMAN cells ACCEPT-EXACT (+4 bonus REPEAT/RAW exact).
matchy = comp block ds>lic (matches produced output). huff = mode2 present.
| pat | n | sel | enc | blks/comp/huff/matchy | ret | out_sha |
| eng | 1000 | e05 | 81 | 1/1/1/1 | 1000 | 8b79eff50be8fd32d13b64dad0bea48143e7074a80db0db802f463b2716ac1fe |
| eng | 10000 | e09 | 81 | 1/1/1/1 | 10000 | efd13d1d26fd6648b2176d353d98a87b72decccd1ff3306ff345a19443b6c97c |
| eng | 60000 | e05 | 81 | 1/1/1/1 | 60000 | a4c64ff2c255820e1d38f2647ac6481e9dcfe2d617888c6d0f96708518844824 |
| a4 | 1000 | e05 | 411 | 1/1/1/1 | 1000 | 427802a7988aae13416eea3d6d5e3551979fa0399b08f9cdb0473768f2de8108 |
| a4 | 10000 | e09 | 3266 | 1/1/1/1 | 10000 | d81829c4cd5c773cf9074199d9f2030412e45b8136cae8d71284ee18126c26d3 |
| a4 | 60000 | e05 | 18203 | 3/3/3/3 | 60000 | 345f3caa7a648a8539e438194112c302c43760015e63bb25c45c170ea11507a3 |
| sp | 10000 | e05 | 248 | 1/1/1/1 | 10000 | 91f2dfc88f24a3bb6a681d3d4947efc31851d51ac6e618a1647a6b136d524328 |
| sp | 60000 | e09 | 486 | 1/1/1/1 | 60000 | 8f180886c620efec8628f2a4c738881c11a6123459e994bfbe712dfa3fe72030 |
| a4b | 2000 | e09 | 730 | 1/1/1/1 | 2000 | 52489381ab69632d4d388c8fc830c8662b69bf85e8210eed9708697f389dd96d |
| a4c | 40000 | e05 | 12531 | 2/2/2/2 | 40000 | 7e20c4e610ea07ff4d0dd06c03dcfed1a90f8ad34e406c2a67af1cfc1364c731 |
| egn | 10000 | e05 | 365 | 1/1/1/1 | 10000 | ca02489744d29b8e42673745454aaa61b8a4bfa11b2f19ce8e925c984aa2283e |
| mix | 20000 | e09 | 3358 | 1/1/1/1 | 20000 | 88600cfc32c5f174a2cde6aded2d22ea4036a6c1c920694e08d10c378e569708 |
Bonus non-Huffman (REPEAT/RAW, still matchy, still exact): per1k/10k/60k (29B, huff0), sp1k (63B, huff0). shas in logs/u4.log.
Naive = input bytes. Multi-block: a4-60k (3 comp), a4c-40k (2 comp).

## U5 lit_run>0 incl first-byte-path. 12/12 ACCEPT-EXACT vs naive.
R x {first (offset0, litc=1+R, pre-emit), second (after raw100, litc=R, cross-block d8)}.
d: first R<7 -> d2 (C13); else d8. R>=258: +tok2 rep0 L64 (C6).
| R | pos | d | nT | lenB | ds | stream | ret | out_sha |
| 1 | first | 2 | 1 | 0 | 18 | 24 | 18 | a5902818cc89da152b12b48a05d270685e527542d4ebdb8817ffc57beabffc1b |
| 1 | second | 8 | 1 | 0 | 117 | 128 | 117 | 944d293d1831bac936b0abef0966ef148e155065c1c4113222bff04af212274e |
| 2 | first | 2 | 1 | 0 | 19 | 25 | 19 | af546162e27676b2ae4999e3fc2f87d2e315550ec26a01257e5c4417df55b62f |
| 2 | second | 8 | 1 | 0 | 118 | 129 | 118 | 32f88832862da765eb654693edcccc6eadb9db7c400bcab3f2d7a83813ec74c9 |
| 3 | first | 2 | 1 | 1 | 20 | 27 | 20 | aca2a5ed45a47a17c4e0a336cfb0c1791cacd8d3aa7a4379a0e21a4538acf4ff |
| 3 | second | 8 | 1 | 1 | 119 | 131 | 119 | 1e2175a1725fb60b4bae72f4340dbee5fcf051386e1250b5d74b1c8a731adb2c |
| 10 | first | 8 | 1 | 1 | 27 | 34 | 27 | 634c9ca5779b683192f5f34783c6970adeb2cca01dac7505b2487353e401db9d |
| 10 | second | 8 | 1 | 1 | 126 | 138 | 126 | 9ee6798b509e8c02cec27fe41b77327676b5db3827e010a6a5b5847411364424 |
| 258 | first | 8 | 2 | 6 | 339 | 288 | 339 | 8760765b275be4a58d380f69a135cbddee59194abe1f59299804154822e5a26f |
| 258 | second | 8 | 2 | 6 | 438 | 392 | 438 | 7c71bd86c0ddac93d3f1cb6d948af3cf321b2fd935ef15d1cab623be3eabe101 |
| 3000 | first | 8 | 2 | 6 | 3081 | 3030 | 3081 | 33cd7a067fd577400e22d98e595abda5d38f6a5e65e34ebbbc63cb98ec6f74a3 |
| 3000 | second | 8 | 2 | 6 | 3180 | 3134 | 3180 | 2dbba90ef82e392e949f22737f7d48a1e67fa871bdb7af1a4e2c17a83b8293ae |
R=3 esc E=0 (1B 00). R=258 esc E=255 (5B ff+ff000000 redundancy). R=3000 esc u32. Second-block matches source raw-block bytes (cross-block window).

## U6 host build. RECORDED. single-build caveat STAYS.
macOS 27.0 26A428; Darwin 27.0.0 xnu-13432.1.9 arm64; dylib shared-cache resident (no on-disk file); scratch dec65536 e00/323468 e01/1372044 e05/1388428 e09/8728460.

## U7 OUT_CAP sweep {exact, exact-1, exact/2} x4 streams. 12/12 ret==cap, prefix_ok=1. No error signal.
| stream | streamlen | exact | cap | ret | out_sha |
| u1L256 | 32 | 264 | 264 | 264 | cac4c4156bbfe5c72738c0d3cfa5706202e9fe87587fc47aa01a62903f7345c5 |
| u1L256 | 32 | 264 | 263 | 263 | 50eeaab61ad744c3f68fa433d38f904b3033ec25f95c6b3f2499efffbf4993d1 |
| u1L256 | 32 | 264 | 132 | 132 | 2ef2eb123ae02808e1c6c94890c0f6c805a196052e24e5c1ca941aa731cbdb6f |
| u2D64k | 36 | 65601 | 65601 | 65601 | 9864c8d7d186f5df21eb3f8dc1173c8e19863f2ac8a9960d4e3f76206229d66a |
| u2D64k | 36 | 65601 | 65600 | 65600 | 8654373c20b052cdf13cd7ba3054afa5c2860a039fcb994298be3b1bc3cefcd9 |
| u2D64k | 36 | 65601 | 32800 | 32800 | e6025f607feab9fb9c93ec34be31d7c95bbad3b78e0db87d45d5e3c64168ba5f |
| u3R123 | 39 | 88 | 88 | 88 | 6f171ba0ab923e8cceb1a01452f0fa5c61bb00c4931833bef8c7facdf6914db1 |
| u3R123 | 39 | 88 | 87 | 87 | 8ac384aeb8e546cd3c2de911a1d5e434eb11373ecdffeae5ca054148cccb5756 |
| u3R123 | 39 | 88 | 44 | 44 | 016ae773c79db1afc94a31179f650c2b479723e0cc0baa2c072c4e49f08723b4 |
| u4bmix | 3358 | 20000 | 20000 | 20000 | 88600cfc32c5f174a2cde6aded2d22ea4036a6c1c920694e08d10c378e569708 |
| u4bmix | 3358 | 20000 | 19999 | 19999 | 279f8d9cdeeb4f64fa5ac4a91b88ab226f15d84d7bab17b0171730fc1fe8a905 |
| u4bmix | 3358 | 20000 | 10000 | 10000 | 817be2ea79d5ca7c8787bf413084ae1e9fe85dcc2a0583f80804b2e44769df0c |
full_sha == exact-cap out_sha each stream. Clamp mid-match yields correct prefix (u1L256 cap132 cuts inside match).

## Totals
Cells: U1 6 + U2 5 + U3 3 + U4 12 (+4 bonus) + U5 12 + U7 12 = 50 (+4). ACCEPT-EXACT 50/50 (+4/4). No REJECT observed on any well-formed cell.

## Unresolved
- Second Apple build cross-check (U6 caveat). Nothing validated outside 26A428.
- Hand-crafted HUFFMAN substream headers (meta/group-bitmap/Kraft) not probed; U4 uses Apple-encoder Huffman only.
- Nonzero distance suffix values unprobed (all U2 d=2^k => sfx=0). Non-pow2 d (e.g. 5000) still open.
- d>2^24 (above 16M) not probed. C13-boundary d==written+1 (expect reject) not probed.
- L=2/L=3 format-min edge + L=9 encoder-step interaction not in this sweep (owned by other probes).
- Suffix multi-distance lane interleave (dc>1, i%8 lanes) not probed; U2 dc=1 only.
- Small-L C6 floor documented (single-token new_dist needs L>11+lenB) but reject-side (fo>=ds => 0) not asserted here.
