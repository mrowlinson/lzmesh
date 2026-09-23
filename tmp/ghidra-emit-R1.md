# ghidra-emit-R1 — token emission / block packing / end-of-stream (27.0 addrs)

- status: FIRST-FLUSH. no fresh Ghidra runs (no project/dylib). every claim
  re-derived FIRST-HAND, READ-ONLY, from sibling transcripts
  LZMESH-cleanroom/tmp/ghidraenc/14-encdecomp-270.txt (D:nnn) and
  13-enclist-270.txt (E:nnn). L9-R1 + hash-R1 + window-R1 read first; cites
  below are this run's own. no evidence dirs touched, no .c port sources
  read, no main-LZMESH reads.
- base: _msh_encode_buffer @0x25d2a0edc, imagebase 0x25d29f000.
  take blocks: L5 @1738, L9 @24b8, L1 @137c. flush: _MshEncoderFlush
  @0x25d2a2dc0 (E:2429). epilogue @2c7c (E:1916).
- verdict: take-block emit is OP-IDENTICAL at L1/L5/L9 (all 3 bodies
  read: L5 D:724-838, L9 D:1286-1398, L1 D:1643-1758). reps emit NO dist
  bytes. token = lit<<6 | idx<<3 + match (ADDITION). len-2 never stored
  bare: small lens fold into token, excess-over-clamp goes to len-extra
  stream as u8 / 0xff+u32. every stream ends with a single 0xff byte.

## 1. Per-match emit (take block; L1/L5/L9 identical)

register/var names differ per level; op sequence identical. L9 asm addrs
first-hand below; L5/L1 anchors in §5.

### 1a. Literal-run copy (litlen = pos − litpos)

- L5 D:737, L9 D:1297, L1 D:1656. len 0 → skip (D:739/1299/1658).
- len 1: single-byte copy, budget−1 (L5 D:740-747; L9 D:1300-1307;
  L1 D:1659-1666). asm L5: ldrb @1784 (E:574), strb @1794 (E:578).
- len ≥2: memcpy if pos+15 > srclen else 16B/iter unrolled copy
  (L5 D:748-767; L9 D:1308-1327; L1 D:1667-1686); budget −= litlen;
  litpos = pos (D:764/1324/1683).

### 1b. Dist packing — hash matches ONLY

- rep (marker<1 i.e. 0/−1/−2): clamp=7, ZERO dist bytes (L5 D:771-773;
  L9 D:1331-1333; L1 D:1690-1692). asm L9: mov w8,#7 @2714 (E:1570).
- hash: d' = dist+7 (L5 D:775; L9 D:1335; L1 D:1694;
  asm @26ac add#7, E:1544).
  nbits = 0x1c − clz(d') (D:776/1336/1695; @26b0 clz E:1545,
  @26b4-26b8 sub E:1546-1547). range: dist≥1 → d'≥8 → nbits 0..28.
  sym = (d'&7) | (nbits<<3) (D:777/1337/1696; @26bc and#7 E:1548,
  @26c0 orr/lsl#3 E:1549; strb → dist-sym stream @26cc E:1552).
  suffix = ((d'>>3) & ((1<<nbits)−1)) + (1<<nbits) (D:780-782 /
  D:1340-1342 / D:1699-1701; @26d0 lsr#3 E:1553, @26d4-26dc mask
  E:1554-1556, @26e0-26e8 +1<<n E:1557-1559; str u32 → dist-suffix
  array @26fc E:1564). suffix ∈ [2^n, 2^(n+1)) → top bit implicit.
  budget −= 5; clamp=0x1f (@270c E:1568).
- decoder inverse: v = rawbits | (1<<nbits); d' = (v<<3)|(sym&7);
  dist = d'−7. sym max 0xE7 (nbits 28).

### 1c. Litlen field (v = litlen−3)

- iff litlen ≥ 3 (L5 D:786-787; L9 D:1346-1347; L1 D:1705-1706;
  @2718 subs#3 E:1571, @271c b.cc skip E:1572): emit byte min(v,0xff)
  → len-extra stream (D:788-794; @2720 cmp#0xff E:1573, @2728 csel
  E:1575, @273c strb E:1580), budget−1; iff v ≥ 0xff (i.e. v>0xfe)
  append u32 v LE inline (D:795-799; @2750 b.cc E:1585, @275c str
  E:1588), budget−4 more. token lit field = 3 (D:802; @2778 E:1595).
- else token lit field = litlen (0/1/2), no extra bytes.

### 1d. Matchlen field (m = matchlen−2, excess = m − clamp)

- clamp = 7 (rep) / 0x1f (hash) from §1b.
- iff clamp ≤ m (L5 D:804-806; L9 D:1364-1366; L1 D:1723-1725;
  @277c sub#2 E:1596, @2780 subs E:1597, @2784 b.cc E:1598): emit
  byte min(excess,0xff) → len-extra stream (D:807-812; @2788 cmp
  E:1599, @27a4 strb E:1606), budget−1; iff excess ≥ 0xff append u32
  excess LE inline (D:814-818; @27b8 b.cc E:1611, @27c4 str E:1614),
  budget−4 more. token match field = clamp (D:821; @27e0 E:1621).
- else token match field = m. fits: rep len 2..8 (m 0..6), hash
  len 2..33 (m 0..30).
- NOTE on brief phrase "len-2-as-u8": no bare len-2 u8 exists. the u8
  in len-extra = (matchlen−2) − clamp; full len−2 = excess + clamp.
  small lens live ONLY in token low bits.

### 1e. Token byte

- token = litfield·0x40 + idx·8 + matchfield, ADDITION (L5 D:826;
  L9 D:1386; L1 D:1745; @27e4 lsl#6 E:1622, @27e8 add idx,lsl#3
  E:1623, @27ec add match E:1624, strb → token stream @2800 E:1629).
- idx = −marker for reps (0/1/2), 4 for hash (D:725-728 L5;
  same L9/L1). low-6-bit ranges: rep0 0x00-0x07, rep1 0x08-0x0F,
  rep2 0x10-0x17, 0x18-0x1F UNUSED, hash 0x20-0x3F (0x20+m).
  top 2 bits: litlen 0/1/2/3+.
- stream-cap gate: max(tokcount, lenextracount) > 0x3fff → block-end
  = current pos (forces flush at next guard) (D:827-835; @2818-2828
  max/cmp#0x4000/csel/add E:1635-1639). budget−1 (D:834).

## 2. Streams per block (5 logical, 4 Huffman-coded)

- _MshEncoderAppendStream calls (D:2062-2065): [7]=literals,
  [0xb]/count[0xc]=tokens, [9]/count[10]=len-extra,
  [0xd]/count[0xe]=dist-sym. dist-suffix u32 array [0xf]/count[0xe]
  is bit-packed RAW, never Huffman (D:2066-2068, loops D:2082-2161).
- AppendStream modes (D:2294-2327): 0 = stored-raw / empty
  (Huffman fail → memcpy, D:2303-2310; empty → 0, D:2326),
  1 = single-symbol (1 byte, D:2316-2322), 2 = Huffman-coded
  (D:2312-2313). packed u16 = lit | tok<<3 | len<<6 | dist<<9
  (D:2188), followed by 4 count u16s: tok[0xc], len[10], lit[8],
  dist[0xe] (D:2189-2192). 10 bytes total (D:2183).
- dist-suffix bitpack: 8-way interleaved lanes (D:2082-2142) + tail
  lane-cycle (D:2145-2161); each val written in 0x1f−clz(val) =
  bitlen−1 bits, top 1 implicit (always set per §1b). shape only;
  lane table init D:2040-2061, compaction D:2200-2260, spot-read.

## 3. Block headers + stored fallback

- budget/est gate: (lenextra + lit + tok + dist·5)>>4 < 0xf41 else
  flush FAILS (returns 0xffffffff, D:1941/2264-2266).
- compressed block (D:1946-1949): byte 1 + u32 rawlen (= block src
  span). then u16 complen @+5 (D:2162-2164), u16 @+7 (D:2181), then
  §2 mode/count words + [lit][tok][len][distsym] streams in
  AppendStream call order + dist bitplane memcpy (D:2255).
- stored block (D:2004-2010): byte 0 + u32 rawlen + raw bytes.
  chosen iff small-input gate [param+6]<0x100 (D:1997-1999; field
  meaning NOT resolved, gap G3) OR complen ≥ rawlen (D:2186).
- block reset (D:2011-2026): 4 counts zeroed, budget =
  min(2·oldbudget, 0xf3f0), blockstart = litpos = param_2.

## 4. End-of-stream (epilogue @2c7c)

- @2c7c cmp (E:1916): mid-stream → @2c84 flush loop, bl flush @2cbc
  (E:1932); ret ≥ 0 → resume matcher @10fc (E:1938 tbz).
  near-end → @2cdc final flush, bl @2ce4 with x1=srclen (E:1941-1942).
- final-flush ret ≥ 0 (E:1944-1946 tbnz) AND outpos ≤ srclen
  (E:1947-1948 b.ls) → @2d64 (D:511-516): outcap check (E:1974-1976,
  fail → return 0 @2d8c E:1984); out[outpos] = 0xff (mov @2d7c
  E:1980, strb @2d80 E:1981); return outpos+1 (E:1982, ret @2dac
  E:1992).
- else (flush fail OR outpos > srclen) → @2d00 stored-WHOLE-input
  fallback (D:497-510; E:1949-1972): outcap ≥ srclen+5 check
  (E:1949-1952); out[0]=0 (E:1960), (u32)(out+1)=srclen (E:1961),
  memcpy out+5 ← src (bl @2d5c E:1972); then @2d64 0xff + return.
- net: EVERY stream ends with single 0xff block-type byte; return =
  total bytes incl 0xff. block-type bytes: 0=stored, 1=compressed,
  0xff=end.

## 5. Level-dependent emit differences

| level | match emit (§1) | dist/len/token asm anchors |
|---|---|---|
| L0 | NONE — literals only (below) | cbz level @1110→@15f4 (E:161); @15f4→@2c7c (E:2075); @15f0→@2c7c (E:2074) |
| L1 | identical body D:1643-1758 | clz @1458 (E:371), sym strb @1474 (E:378) |
| L5 | identical body D:724-838 (@1738) | clz @1930 (E:681), sym strb @194c (E:688), lit strb @19bc (E:716), len strb @1a24 (E:742), tok strb @1a80 (E:765); lit-1 fast path ldrb/strb @1784/@1794 (E:574/578), b→@1918 (E:582) |
| L9 | identical body D:1286-1398 (@24b8) | §1 cites: @26ac-2800 (E:1544-1629), gate @2818-2828 (E:1635-1639), b→@2c6c @2838 (E:1643) |

- L0 path: zero match tokens; all input flows through flush trailing-
  literal block (D:1859-1940): same copy shape (1-fast D:1871-1879 /
  bulk D:1881-1899), same litlen−3 + 0xff+u32 escape (D:1900-1917),
  token = litfield<<6 (idx 0, match 0): len0 → 0x00 (D:1868),
  len1 → 0x40 (D:1868), len2 → 0x80 (D:1902), len≥3 → 0xC0 (D:1918);
  token store D:1923, asm strb @2e78 (E:2476). then SAME §2-§4 block
  packing + 0xff end. L0 decomp-level var states not traced (G4).
- rep markers: 0/−1/−2 → idx 0/1/2 all levels (take D:725-728 et al;
  marker consts per hash-R1 §4). L1 probes rep0 only (hash-R1 §4,
  trusted) → L1 token idx ∈ {0, 4}; L5/L9 idx ∈ {0,1,2,4}.
- min lens reaching emit (window-R1 W7/W8, trusted): rep len 2 all
  levels → token matchfield 0 reachable ONLY via reps; hash min
  L1 = 6 / L5/L9 = 3 → (hash, m=0/1[,2]) tokens unencodable but
  decoder must still parse the fields.

## 6. Emit format table (decoder summary)

```
token byte:  LL = litlen(min 3) | low6 = idx*8+matchfield(min clamp)
  lit extra iff LL==3: u8 min(litlen-3,0xff); 0xff → +u32 LE litlen-3
  match extra iff field==clamp(7 rep/0x1f hash): u8 min(excess,0xff);
    0xff → +u32 LE excess.  full matchlen = 2 + field-or-(clamp+excess)
  rep: no dist bytes. hash per token in order:
    sym = (dist+7)&7 | nbits<<3, nbits = 28-clz(dist+7)
    suffix rawbits: nbits bits; dist = ((((raw|(1<<n))<<3)|(sym&7))-7)
block: [u8 type][u32 rawlen] (0=stored:+raw / 1=packed §2-§3)
stream: blocks... + [0xff] end byte. ret = total out bytes.
```

## 7. Gaps

- G1 no fresh decompilation; cites are transcript lines (D:/E:).
- G2 26.5 mirrors not compared (20-decomp-diff.txt unread).
- G3 stored-gate field *(uint*)(param_1+6) (D:1997) meaning unresolved.
- G4 L0 decomp-level var flow (pos/budget into @2c7c) not traced; asm
  path only (E:161/2074-2075). flush-first-call param_4 (literal
  count, D:2062 3-arg call) not resolved — x3 carry-over, needs asm.
- G5 Huffman stream payload format (inside _HuffmanBufferEncodeIO)
  out of scope; dist-bitplane lane/compact details shape-only.
- G6 L1 emit asm past @1474 (len/token stores) not located; L1 emit
  identity rests on decomp D:1643-1758.
- G7 0x18-0x1F token range + (hash,m<min) combos: encoder-
  unreachable, decoder behavior unknown.
