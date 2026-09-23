# HUFFSRC: E00 Huffman encoder source-find

Probe: static hunt + lldb confirm of Huffman table-build + encode sites.
Targets: Pal 26.5 sim (arm64, 621 syms, sha256 5b66dd28…f7d54e) +
live host macOS 27.0 26A428 (slide 0x4BBC000 this boot).
Harness: own `huffsrc_probe.c` (E00 cells: alpha8_1k, tail257/258,
zeros64k, mixed16385, ab5k; E05 control). All match=1 (`enc_huffsrc.log`).
Scratch: enc(E00)=323468 dec=65536 enc(E05)=1388428.

## (a) census — encoder TEXT (addr + bytes + function)

Chain (both builds, same shape):
`msh_encode_buffer` -> `MshEncoderFlush` (2 sites) ->
`MshEncoderAppendStream` (4 sites: lits/toks/lens/dists) ->
`HuffmanBufferEncodeIO` -> `CountsCreateWithBuffer` /
`HuffmanCreateTreeWithCounts` / `HuffmanBufferEncodeWithLenghts`.

Host unslid (slid = +0x4BBC000):
- msh_encode_buffer 0x191752B40 -> Flush @+7740 (0x19631097c) +7804 (0x1963109bc)
- MshEncoderFlush 0x191754A9c -> Append @+852/+876/+900/+924
  (slid 0x196310df0/08/20/38)
- MshEncoderAppendStream 0x191755440 -> EncodeIO bl @+52
  (slid 0x196311474: bytes 0x94000023)
- HuffmanBufferEncodeIO 0x191755500 (960B): Counts @+92, CreateTree @+156
  (maxlen 10) +496 (maxlen 5), EncodeLengths @+652 (meta) +688 (sym)
- CountsCreateWithBuffer 0x1917558C0 (400B)
- HuffmanCreateTreeWithCounts 0x191755A50 (1608B)
- HuffmanBufferEncodeWithLenghts 0x191756098 (2908B)

Pal file addrs (fileoff==vaddr): encode 0x1BB68 -> Flush 0x1DA44
(@0x1D940/0x1D968) -> Append 0x1E2CC (@0x1DD4C/64/80/98) ->
EncodeIO 0x1E384 (@0x1E2FC: bytes 22000094) -> Counts 0x1E680
(@0x1E3DC/@0x1E4C4), CreateTree 0x1E800 (@0x1E420/@0x1E510),
EncodeLengths 0x1EE14 (@0x1E5A8/@0x1E5CC).
Full-text bl census: Huffman helpers called ONLY from this chain
(Pal-exclusive; host bt confirms same 2 EncodeIO call sites).

Key-site bytes (Pal file / host mem — identical codegen):
- REPEAT test `cmp w8,w20`: Pal 0x1E3E8 6b14011f / host +104 0x6b14011f
- n<=10 `add w8,w20,#0x49`: Pal 0x1E3FC 88260111 / host +124 0x11012688
  (b.ls -> RAW rollback; 8n<=n+73)
- maxlen sym `mov w3,#10`: Pal 0x1E418 43018052 / host +148 0x52800143
- maxlen meta `mov w3,#5`: Pal 0x1E508 a3008052 / host +488 0x528000a3
- quantum `clz w8,w27; mov w9,#0x22`: Pal 0x1EC90 6813c05a /
  host +1200 0x5ac01368 0x52800449; `lsr w8,w4,w23`: host 0x1ad72488
- Kraft `cmp w10,#0x10000`: Pal 0x1F004 5f414071 / host +612 0x7140417f
- /40 magic `mov w9,#0xcccd`: Pal 0x1F00C a9999952 / host +620 0x529999a9
- workbuf: Pal 0x1BBF8 0a408452 (`mov w10,#0x2200` = 8704);
  host encbuf+164 0x528443ea (`mov w10,#0x221f` then round32-down =
  same 0x2200)
- rbit canonical: host EncodeLengths +564 `rbit w7,w11`
- batch loop `add w9,w9,#0x28` (40): Pal 0x1F7C8 / host (same idiom)

## (b) owning functions 1:1 (r2+rz-ghidra decomp_*.txt + manual)

`HuffmanBufferEncodeIO(work,lanes,bits,data,count)`:
counts(data,256); REPEAT if counts[data[0]]==count (ret 1);
RAW if 8n<=n+73 (ret -1); CreateTree(256,maxlen 10);
pack present groups-of-8 -> used=8*popcount, group_bitmap u32;
counts(packed,11); degenerate meta (all-equal -> two 1-bit codes)
else CreateTree(11,maxlen 5); write 11x3b meta + 32b bitmap to lane0;
EncodeLengths(meta); EncodeLengths(sym); RAW rollback if bits>=8n
(ret -1, lane state restored); else ret 0.
AppendStream maps -1/0/1 -> mode RAW/HUFFMAN/REPEAT (ret 0/2/1).

`HuffmanCreateTreeWithCounts(work,out,alphabet,maxlen,total)`:
gather present syms (nSym=w27, OR=w26); 4-pass LSD radix sort by
count bytes (early-out via w26 vs 0xff/0xffff/0xffffff);
limit w23=min(34-clz(nSym),maxlen); quantum w24=(total>>w23)+1;
raise counts<quantum; two-queue package-merge build (leaves +
internals from slot 256, children pairs to work+0x600);
descending depth walk; ANY depth>w23 -> quantum<<=1, rebuild;
memcpy(out,depths,alphabet). Outputs LENGTHS only (u8/sym).

`HuffmanBufferEncodeWithLenghts(work,lanes,bits,data,count,lens,alpha)`:
histogram lengths (8-at-a-time); prefix sums; counting-sort syms;
canonical codes MSB-aligned step 1<<(16-len), stored bit-reversed
packed u16 (len<<12)|revcode; Kraft gate code==0x10000 else ret -1;
nBatches=count/40 (magic 0xCCCCCCCD); unrolled 40/batch writes
sym i -> lane i%8 (bic/lsl/add/str 8B, bitcount+=len); scalar tail;
ret 0.

Table construction: YES (two-level transmitted). Canonical: YES
(rbit + ascending step + Kraft gate). Length-limit: 10 sym / 5 meta
(param + quantum-rebuild enforce; NO 15 anywhere). round32: NO in
Huffman path (counts exact, sums verified); workbuf 0x2200 both
builds (host via round32(+0x221F) idiom, same value); 32B align is
scratch partitioning only.

## (c) lldb confirm (own harness, E00 cells)

12 CreateTree hits (bt: EncodeIO+160 sym x6, +500 meta x6):
- alpha8_1k: (256,10,1000)+(11,5,16); tail257: (256,10,257)+(11,5,16);
  tail258: (256,10,258)+(11,5,16); zeros64k: ZERO hits (REPEAT);
  mixed16385: (256,10,16385)+(11,5,56); ab5k: (256,10,5000)+(11,5,8);
  E05 mixed: (256,10,42)+(11,5,56). (`lldb_runA.log`)
- 255-boundary: same Huffman path both sides (257/258 identical shape).
- budget-cut: zeros64k 3 blocks, no table builds (all REPEAT).

Counts (runD, sum==total_arg all 12, exact): alpha8 8x125;
tail257 33+7x32; tail258 2x33+6x32; mixed space 3277/e 1093/o 1456;
ab 2500/2500; E05 lits 42 over 29 bytes.

Lengths (runB2): alpha8 A-H all L=3; mixed 0x20 L=2, 0x65 L=4,
maxlen 6; ab L=1/1; meta a8 [1,0,0,1,0..] (matches E00HUFF blkB),
mix maxlen 4, ab [1,1,0..]. Kraft=1 EXACT (Fraction) all 4 sym +
all 4 meta tables.

Codes (runB3, all w0=0): alpha8 syms 65-72 L=3 revcodes
000/100/010/110/001/101/011/111 = canonical 000..111 ascending;
meta (0:L1C0, 3:L1C1); ab (65:L1C0, 66:L1C1); mixed 0x20 L2C00.
Stale L=0 entries persist in reused workbuf (never read).

## (d) verdict — HUFFMAN-SOURCE identity + port-harness MUSTs

IDENTITY: E00 Huffman = generic `HuffmanBufferEncodeIO` path, no
E00-specific code. Table-build = `HuffmanCreateTreeWithCounts`
(radix-sorted package-merge + quantum length-limit, maxlen 10/5).
Encode = `HuffmanBufferEncodeWithLenghts` (canonical rbit codes,
Kraft gate, 40-batches over 8 lanes). Mode select =
REPEAT/single-value, RAW n<=10 or bits>=8n, else HUFFMAN.
E00 = match finder disabled; lits substream through this path.

Port-harness MUSTs:
- MUST build lengths via package-merge w/ quantum limit (10/5),
  NOT plain Huffman + clamp: overflow doubles quantum + rebuilds.
- MUST emit canonical codes ascending in symbol order per length,
  bit-reversed LSB-first; MUST Kraft-gate (ret -1 if !=0x10000).
- MUST replicate mode tests exactly: REPEAT iff all-equal;
  RAW iff 8n<=n+73 (n<=10); speculative-write + rollback iff
  bits>=8n (lane bytes stale-but-overwritten).
- MUST write meta as 11x3b + 32b group_bitmap to lane0, packed
  lengths + symbols round-robin i%8, batches of 40.
- MUST handle degenerate meta (single value -> two 1-bit codes).
- MUST size Huffman workbuf 8704 (0x2200); counts exact (no round).
- MUST test E00 vectors: ab (L=1 pair), alpha8 (L=3 x8), mixed
  (L2 space), tail257/258 (same tables), zeros64k (zero tables).

## Unresolved
- 26.5-vs-27.0 codegen drift beyond Huffman cluster (sizes differ:
  Flush 2184->2468, EncodeIO 764->960; algorithms identical here).
- E00 match-finder disable site (level dispatch in
...[truncated 541 chars]