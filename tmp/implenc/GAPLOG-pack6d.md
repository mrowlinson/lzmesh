# GAPLOG-pack6d — packer PACK6d: GRAMMAR-HUNT + H1-DECODE-RETRY

Owner: enc-pack6d. Scope: HUNT + DECODE-RETRY iff grammar found, else Q14-design. No commits.
Wall: sibling ONLY. Reads: SPECFINAL-v2 FULL + Q11-ANSWERS + GAPLOG-u6z/u6y TEXT + GAPLOG-pack6. FORBIDDEN: LZMESH/, evidence, ALL .c, other rounds/pins.
Prior: pack6c BLOCKED (restricted read-allow: S5.6 pads-only + Q11 bytes, no grammar).

## FLUSH1 — task-1 HUNT => FOUND (SPEC S3.7+S3.8)

S3.7 Huffman tables (SPECFINAL-v2 L272-283): maxlen 10 symbols / 5 meta; package-merge quantum w23=min(34-clz(nSym),maxlen), overflow doubles+rebuilds; codes canonical ascending per-length, bit-reversed LSB-first; Kraft gate exact ==0x10000; decode tables 2^maxlen table-index, tree-walk forbidden. OPEN none.

S3.8 Two-level headers (L285-302) — the table wire grammar, quote:
"Per HUFFMAN substream from lane 0 MUST: refill -> 11x3b meta -> refill -> 32b group bitmap (LSB-first, nonzero) -> build meta table (Kraft 1024) -> decode used=8*popcount lengths via S3.5 batched round-robin across ALL 8 lanes (no re-align) -> scatter ascending (set bit g <- next 8 values -> length[8g..8g+7]) -> build 256-symbol table (Kraft 1024) -> decode count symbols. Codes canonical ascending, bit-reversed LSB-first, 2^maxlen table-index; maxlen 10/5. Decoder inputs = transmitted lengths (package-merge encoder-side only). Dissection: h_skew250 lane0 `09 00 00 00 00 02 00 00 0c` (meta0=1 meta1=1 rest 0; bitmap 0x100). [AMENDED Q4 PROVEN]"
Plus: bitmap nonzero; meta max 7; extra-zero-group tolerated; degenerate single-value meta -> two 1-bit codes; Kraft exact 1024 both levels. OPEN none.

Support: S3.3 lane framing+index (L223-244): index_bits=last_byte>>3 (1..23); index_size=max(4,(7*ib+12)>>3); 7 packed LSB-first fields=lane0..6 lens, lane7=remainder; substream bounds = lane bit-positions. S3.5 batch 40 RR over 8 lanes (L255-261). S3.6 headers chain fetch order (L263-270). S3.4 refill 64-bit LSB-first (L246-253). S2.5 footer modes/counts (L149-166).

Sibling GAPLOGs: u6z (B2/C16/C19 forge-drift, 111 lines, FULL read) + u6y (B2/HUNK-A/B1 mechanism, 122 lines, FULL read) => ZERO table-grammar description. No meta/bitmap/lengths/lane-split recipe. ABSENT there.

Sections searched: S1-S7 + Appx A-D (Appx D row28 = helper addrs only). Appx E tail (R-077+ OPEN list) pending, hit prob ~nil.
Task-1 DONE. Task-2 DECODE-RETRY mandatory (grammar FOUND).

## FLUSH2 — task-2 DECODE-RETRY (pending)

## FLUSH2 — task-2 DECODE-RETRY => COMPLETE (len[44] symbolic, Kraft EXACT 5/5)

Method (all in-wall: S3.3/S3.5/S3.8 + Q11 FULL hex): block split via fo/bo (lane region=[bo,fo), NOT body[0]=lane0 — body[0:6]=RAW/REPEAT pre-data: tok-REPEAT 1B + len-RAW 5B, rawpre=6B all 5 vecs; h6 cross-check: [9,bo)=59B=51+1+6+1 exact); index=region tail (ib=region[-1]>>3=6, idx_size=6, last byte 0x32 all 5); 7 LSB-first 6b fields -> L0..6, L7=remainder; lane0 bit0: 11x3b meta + 32b bitmap; used=8*popcount lengths via i%8 RR across 8 lanes (lane0 @bit65, others @bit0, no re-align); scatter ascending 8/group.
Units: c_code200k ib5 index -> 25,17,18,17,17,15,17 PASS; h_skew250 lane0 meta=[1,1,0..]+bitmap 0x100 PASS.
Script: tmp/pack6d/decode_h1.py (reads Q11 file, zero transcription).

Results (meta=[2,0,0,0,0,2,1,0,0,0,0] Kraft10=1024 EXACT, bitmap=0x3f groups 0-5 used=48 — IDENTICAL all 5; values in {0,5,6}):
- h1: L=[54,45,46,45,45,45,45,45] nsym=44 Kraft16=0x10000 PASS
- h2: L=[54,45,45,45,45,45,44,45] nsym=44 Kraft16=0x10000 PASS, len[] == h1 EXACT (replicate agree)
- i1: L=[52,44,44,44,43,43,43,44] nsym=44 Kraft16=0x10000 PASS
- l1: L=[52,43,43,44,44,43,43,43] nsym=44 Kraft16=0x10000 PASS, len[] == i1 EXACT (replicate agree)
- i2: L=[53,46,45,46,46,44,44,45] nsym=44 Kraft16=0x10000 PASS
len[0]=0, len[45..47]=0, len[48..255]=0 (untransmitted) all 5. All mixes 20x5+24x6 (only Kraft-exact 44-sym mix at 5/6: forced).

len[44] symbolic (symbols 1..44, value=length):
- h1/h2 (skew n510): 1-7:5; 8-31:6; 32-44:5
  [5,5,5,5,5,5,5,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,5,5,5,5,5,5,5,5,5,5,5,5,5]
- i1/l1 (uniform n484): 1-24:6; 25-44:5
  [6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5]
- i2 (mild n510): 1-14:5; 15-38:6; 39-44:5
  [5,5,5,5,5,5,5,5,5,5,5,5,5,5,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,5,5,5,5,5,5]

Notes: i2 BODY[14] edge (c2/1a) = lane0[8] = bitmap-bit31 + first length bits — meta/bitmap same, length VALUES differ (profile tail). Q11 "15B table-head" = 6B pre-data + 9B lane head (meta+bitmap=65b fits 9B). Uniform tie-break assigns len5 to HIGHER symbols (25-44) — package-merge tie order observable, parent-side. Q14-design NOT needed (decode succeeded). No commits.

## Gaps (parent-side, ordered)
1. Coded-payload decode (lit symbols from lanes) — not attempted; needs main-table canonical code build (lengths known, construction per S3.7/S3.8 straightforward) + batch-40 RR symbol read. H1-symbolic COMPLETE without it.
2. 2nd-HUF-header chaining (S3.6, h4/h5 mixed shapes) — untested here (all 5 vecs single-HUF lit + RAW/REPEAT rest).
3. Meta degenerate single-value case + meta-max-5-vs-7 wording tension (S3.7 maxlen5 vs S3.8 "meta max 7") — unobserved (all metas 3-symbol {0,5,6}).
4. Uniform tie-break rule (len5 -> syms 25-44) — needs package-merge port comparison, encoder-side.
5. bo-semantics writeup ([9,bo)=RAW/REPEAT fetch-order data, lane region=[bo,fo)) — derived here from h6/h1 byte counts; deserves spec-fold (Q11 lists bo semantics as gap).

## VERDICT-line (pack6d)
- HUNT: FOUND (S3.7 L272-283 + S3.8 L285-302 + S3.3/S3.4/S3.5/S3.6 support; u6z/u6y ABSENT; Appx E tail + section-G searched, no second grammar).
- H1-DECODE: COMPLETE. len[44] symbolic pinned x3 profiles + x2 replicate-exact; Kraft==0x10000 5/5; meta Kraft10 5/5.
- H-gate: H1 BYTE-YES + SYMBOLIC-PINNED (was HELD); H2-rollback still HELD (not this atomic); H3 Q11-consumed-pending (payload decode owed, gap 1).
