# ghidra-l9-R1 — L9 (@2394) optimal-parse structure (27.0 addrs)

- status: FIRST-FLUSH. no fresh Ghidra runs (no project/dylib). every claim
  re-derived FIRST-HAND, READ-ONLY, from sibling transcripts
  LZMESH-cleanroom/tmp/ghidraenc/14-encdecomp-270.txt (D:nnn) and
  13-enclist-270.txt (E:nnn). lazy-R2 + hash-R1 read first; cites below
  are this run's own. no evidence dirs touched, no .c port sources read,
  no main-LZMESH reads.
- base: _msh_encode_buffer @0x25d2a0edc, imagebase 0x25d29f000.
- entry/dispatch: L9 @2394 (E:1346); dispatch @112c cmp#9, @1138 b.ne→@2d8c,
  @113c b→@2394 (E:168-172). loop-back label @2c6c (D:1468, E:1912 add);
  branch @2c78 b.ls→@2394 (E:1915). guard pos+9>srclen→flush (E:1912-1915).
- one-line verdict: L9 is NOT optimal/DP — greedy 1-step lazy-eval, max
  lookahead 2 positions (P+1, P+2), 3 ordered challengers, first-win takes.
  no Viterbi/backward pass; only "backward" step is pre-lazy
  backward-extension (§4).

## 1. Candidate enumeration at P (order = priority)

1. rep0 2B-head: @2394-23b0 ldr/sub/ldr/eor/tst #0xffff/b.eq→@2410
   (E:1346-1353; D:367-371). extend-from-2 loop @2410 (E:1377-1387;
   D:372-391). marker w19=0 @243c (E:1388; D:384).
2. rep1 full-4B u32: sub/ldr/cmp/b.ne→@2458 (E:1354-1358; D:394-395).
   extend-from-4, marker −1 @2408 (E:1375; D:418).
3. rep2 full-4B u32: b.ne→@2528 (E:1399; D:421-422). extend-from-4,
   marker −2 @24ac (E:1416; D:445).
4. rep TAKE gate @24b0 cbz w21→@2528 (E:1417; D:994-995): ANY rep hit
   with len≠0 TAKEN immediately at @24b8 — no lazy, no filter, no
   extension check on rep path (extension §4 is hash-candidate-only).
5. 3-hash probe @2528 (only if no rep hit): muls/shifts @252c/2530 (7B),
   @2534/2538 (5B), @2544/2548 (3B, >>0x14 fixed) (E:1448-1455;
   D:997-1000); 3 single reads @254c/2550/2554 (E:1456-1458; D:1001-1003);
   backfill loop @256c-25a0 (E:1464-1477; D:1010-1023); store P @25b4/25b8/
   25bc (E:1482-1484; D:1028-1030). mults −0x66a26834b3e24f00 /
   −0x6834b3e24f000000 / 0x3779b100 (D:998-1000; full u64 forms per
   hash-R1 §1).
6. STRICT head cascade (else-if, first match wins, rest skipped):
   7B tst @25c4 b.eq→@283c (E:1486-1487; D:1031) → extend-from-7 @283c
   (E:1644-1660; D:1032-1052), UNFILTERED → @28e8.
   5B tst @25d0 b.eq→@2884 (E:1489-1490; D:1401) → extend-from-5 @2884
   (E:1662-1677; D:1402-1421), clamp len→6 @28c4 cmp#6/csel (E:1678-1680;
   D:1424-1426), maxDistance load @28d0-28d8 (E:1681-1683; D:1427),
   dist=P−cand @28dc (E:1684; D:1429), b.cs→@2c58 reject (E:1686; D:1430),
   else → @28e8.
   3B tst @25dc b.ne→@2c58 (E:1492-1493; D:1432) → extend-from-3 @25e4
   (E:1494-1509; D:1433-1452), clamp→6 + maxDistance @2624-263c
   (E:1510-1516; D:1454-1458) → shared compare @28e0 (E:1685; D:1428-1430).
   maxDistance base @0x25d3003a4 via adrp+add#0x3a4 (E:1514/1682; lazy
   copies E:1819/1875).

## 2. Cost model (all win tests)

- 40-gate FIRST: cmp#0x27 @2928, b.le→@2940 (E:1703-1704; D:1061). L≥40
  (0x28) → TAKE current @24b8 immediately (@2930-293c, E:1705-1708),
  no lazy.
- cost(d) = 0 if d==0 else 0x24 − clz(d+7): add#7/clz/sub/csel @2940-2954
  (E:1709-1714; D:1062-1065). = bitlen(d+7)+4. rep0 challengers pay no
  dist cost; hash challengers pay cost1.
- literal price: 4 per byte (lsl#2), +4 for one skipped byte (P+1 wins),
  +8 for two (P+2 win). losing bytes become literals via litrun in take
  block (D:1296-1328, spot-read).

## 3. Lazy challengers (hash candidate L=len0, D=dist0, P=pos; cost0)

- lookahead depth: 2 (P+1, P+2). 3 stages, FIRST WIN takes, order A→B→C.
- stage A — rep0@P+1, 2B head: ldrh/cmp/b.ne→@29e8 @2958-2970
  (E:1715-1721; D:1066-1068); extend-from-2 @2984 (E:1726-1741;
  D:1069-1092). win test @29c4 cbz→@29e8 (E:1742), sub/lsl#2/add#4/cmp/
  b.ge (E:1743-1747; D:1094-1095). WIN iff len1≠0 AND 4·(L−len1)+4 < cost0
  → mov#0 + b→@24b8 TAKE +1 rep0 (E:1748-1750; D:1095-1097).
- stage B — FULL 3-hash probe@P+1 (L9-only depth; L5 peeks 7B only per
  lazy-R2 §4): muls/shifts @29ec-2a08 (E:1752-1759; D:1101-1103), reads
  @2a0c-2a14 (E:1760-1762; D:1104-1106), backfill @2a2c-2a5c (E:1768-1780;
  D:1115-1128), store P+1 @2a70-2a78 (E:1785-1787; D:1133-1135).
  cascade: 7B tst @2a80→@2b30 (E:1789-1790; D:1136), extend @2b30
  (E:1833-1851; D:1137-1159) unfiltered; 5B tst @2a8c→@2b80 (E:1791-1793;
  D:1170), extend @2b80 + clamp/filter @2bc8-2be8, b.cs→@2c24 reject
  (E:1853-1879; D:1171-1200); 3B tst @2a98 b.ne→@2c24 (E:1794-1796;
  D:1202), extend @2aa0 + clamp/filter @2ae8-2b08, b.cc→@2bec accept
  (E:1797-1824; D:1203-1232). converge @2bec: cbz→@2c24 (E:1880; D:1162),
  cost1 @2bf4-2c08 (E:1882-1887; D:1163-1165), WIN iff len1≠0 AND
  cost1 + 4·(L−len1)+4 < cost0 (E:1888-1891; D:1167) → TAKE @24b8 with
  +1 values (E:1892-1893; D:1167). NOTE: no extension re-run and no
  40-gate on the +1 candidate.
- stage C — rep0@P+2, 3B head: add#2/probe/tst/b.eq→@2048 @2c24-2c40
  (E:1894-1901; D:1234-1236); extend-from-3 @2048 (E:1135-1154;
  D:1237-1260). win test @2098 cbz→@2c44 (E:1155), sub/lsl#2/add#8/cmp/
  b.ge→@2c44 (E:1156-1160; D:1263). WIN iff len2≠0 AND
  4·(L−len2)+8 < cost0 → mov#0 + b→@24b8 (E:1161-1162; D:1263-1265).
- all-lose → @2c44/@2c48 restore (P, dist0, L) (E:1902-1906; D:1278-1282)
  → TAKE current (cbnz @2c54, E:1906; D:1282).
- no-match skip @2c58: P += (P−litpos)>>8, P+=1 (@2c5c-2c68, E:1908-1911;
  D:1463-1465) → loop check @2c6c.

## 4. Backward-extension (BEFORE lazy, hash-candidate-only)

- gate @28e8 cbz→@2c58 (E:1687; D:1055): L==0 skips everything.
- preconditions @28ec-2924 (E:1688-1702; D:1056-1058): dist+8 ≤ pos
  (add#8/cmp, E:1688-1690), litlen=P−litpos ≥ 1 (E:1691-1694),
  u64xor(src[P−8], src[P−8−dist])>>0x38 == 0 (E:1695-1702; top byte of
  the 8B window equal ⇒ byte P−1 matches).
- hit → @2b10: backlen = clz(xor|1)>>3 capped by litlen (@2b10-2b20,
  E:1825-1829; D:1272-1275); L+=backlen, P−=backlen (@2b24-2b28,
  E:1830-1831; D:1276-1277) → @2c48 TAKE, lazy skipped. this is the
  ONLY backward motion in L9 — no DP traceback.

## 5. Take block + state side-effects (§1.4/§3 targets)

- @24b8: idx=−marker (reps) / 4 (hash): cmp/csneg @24b8-24c0 (E:1419-1421;
  D:1285-1288); marker store (E:1422; D:1289); history-array shift
  (E:1423-1427; D:1290-1294); rep0←new, rep1←old-rep0 CONCAT44 (E:1428;
  D:1295).
- side-effect notes: stage-B backfill/stores pollute tables with P+1
  even when current wins (E:1768-1787; D:1115-1135); rep history changes
  ONLY in take block. litrun copy + token emit follow (D:1296-1398,
  E:1429-1643: dist-encode clz @26ac-26e8, litlen/matchlen fields,
  budget checks — spot-read, shape only, NOT re-derived here).

## 6. Constants

- 40-gate 0x27/0x28 (E:1703-1704; D:1061); cost base 0x24, dist bias +7,
  zero-dist cost 0 (E:1709-1714; D:1062-1065).
- literal price ×4 (lsl#2), +4 / +8 (E:1743-1747/1888-1891/1156-1160).
- heads: rep0-main/rep0+1 0xffff (E:1352/1720 — ldrh cmp E:1718-1720),
  rep1/rep2 full u32 (E:1357/1398), rep0+2 0xffffff (E:1900), 7B
  0xffffffffffffff (E:1486/1789), 5B 0xffffffffff (E:1489/1792), 3B
  0xffffff (E:1492/1795).
- hash mults D:998-1000 + D:1101-1103 (same both probes); shifts >>x25
  var / 3B >>0x14 (E:1449/1451/1455, E:1753/1755/1759).
- maxDistance table @0x25d3003a4, index clamp 6 (E:1510-1516, E:1678-1686,
  E:1815-1824, E:1871-1879; D:1424-1430, D:1195-1200, D:1227-1232).
- skip (P−litpos)>>8 + 1 (E:1908-1911; D:1463-1465); loop guard +9
  (E:1912-1915).

## 7. Gaps

- G1 no fresh decompilation; cites are transcript lines (D:/E:).
- G2 26.5 mirrors not compared (20-decomp-diff.txt unread).
- G3 take-block litrun/token/budget bodies spot-read only (D:1296-1398,
  E:1429-1643); dist/len field encodings NOT claimed here.
- G4 maxDistance table BYTES trusted from window-R1 (not re-read).
- G5 L1/L5 spans + hash-const upper movks trusted from lazy-R2/hash-R1
  (not re-read this run); L5-vs-L9 stage-B diff (lazy-R2 §4) consistent
  with L9-full-probe cites above but L5 side not re-verified here.
