# ghidra-hash-R1 — hash functions / chain tables / probe caps / rep codes (27.0 addrs)

- status: FIRST-FLUSH. no fresh Ghidra runs (no project/dylib). every claim
  re-derived FIRST-HAND, READ-ONLY, from sibling transcripts
  LZMESH-cleanroom/tmp/ghidraenc/14-encdecomp-270.txt (D:nnn) and
  13-enclist-270.txt (E:nnn). no evidence dirs touched, no .c port sources
  read, no main-LZMESH reads. lazy-R2 + window-R1 read first; cites below
  are this run's own (W-/R2-trusted items marked as such).
- base: _msh_encode_buffer @0x25d2a0edc, imagebase 0x25d29f000. param_3 = src,
  param_4 = srclen (uVar11 = (uint)param_4, D:198), param_6 = level.

## 1. Hash functions (mult / shift constants)

shift register: x25 = uVar28 = 0x40 − uVar15 (D:264). all u64-hash shifts are
variable `lsr xN,xM,x25` in asm. uVar15 = 0x12 (18) default, 0x15 (21) iff
level > 8 (D:226-229), then clamped: uVar13 = 0x24 − LZCOUNT(srclen+1),
uVar15 = min(uVar15, uVar13) (D:230-233). so shift = 46 (bits 18) for L1/L5,
43 (bits 21) for L9, shrinking for small inputs (bits = bitlen(srclen+1)+4
when that is smaller, i.e. srclen < 0x3FFF shrinks L1/L5).

| path | load | mult (decomp) | mult (u64) | shift | index bits |
|---|---|---|---|---|---|
| L1 hash | u64 (D:1568) | 0x5d97cb4c1db10000 (D:1569) | same | >>x25 (E:256 @128c) | 18 |
| L5/L9 7B | u64 (D:538) | -0x66a26834b3e24f00 (D:539) | 0x995d97cb4c1db100 | >>x25 (E:585 @17b0) | 18/21 |
| L5/L9 5B | u64 (D:538) | -0x6834b3e24f000000 (D:540) | 0x97cb4c1db1000000 | >>x25 (E:587 @17b8) | 18/21 |
| L5/L9 3B | u32 (D:538) | 0x3779b100 (D:541) | same | >>0x14 fixed (E:591 @17c8) | 12 |

asm sites (mul + shift + probe). L1: x16 = 0x5d97cb4c1db10000 materialized
@127c/1280/1284 (E:252-254); mul @1288 (E:255), lsr x25 @128c (E:256);
backfill mul @12ac + lsr @12b0 (E:264-265). L5-main: muls @17ac/17b4/17c4
(E:584/586/590), shifts @17b0/17b8/17c8 (E:585/587/591), 3 single ldr probes
@17cc/17d0/17d4 (E:592-594, big table x5/x5 + small table x4); backfill
muls+shifts+stores @17ec-1814 (E:600-610), store-only loop to @1820
(E:611-613). 3B const w1 = 0x3779b100 @17bc/17c0 (E:588-589). L9-main:
muls @252c/2534/2544 (E:1448/1450/1454), shifts @2530/2538/2548
(E:1449/1451/1455); backfill @2570-2590 (E:1465-1473 + D:1012-1019). L9-lazy:
muls @29ec/29f4/2a04 (E:1752/1754/1758), shifts @29f0/29f8/2a08
(E:1753/1755/1759); backfill @2a2c-2a4c (E:1768-1776 + D:1115-1124).
L5-lazy peek: single 7B mul @1c5c + lsr x25 @1c60 (E:884-885; D:649-651).
7B/5B const regs x7/x30 low halves @10c8-10dc (E:143-148,
x7.lo=0x4c1db100 ✓, x30.lo48=0x4c1db1000000 ✓) + reload @2008-2018
(E:1119-1123); upper movks not captured this run (G3).

## 2. Chain-table sizes (no chains — single-slot direct-mapped tables)

| table | bytes | entries (u32) | index bits | base | bzero | gated |
|---|---|---|---|---|---|---|
| small (3B hash) | 0x4000 (D:251) | 0x1000 | 12 (>>0x14) | local_128+0x4eda0, pvVar19 (D:234) | D:251 | pvVar1, levels ≥2 (D:236-240) |
| big (L1/L5) | 4<<18 = 0x100000 (D:254) | 1<<18 = 256K | 18 (>>46) | align32(local_128+0x52da0), pvVar27 (D:235/241) | D:254 | pvVar2, level≠0 (D:242-245) |
| big (L9) | 4<<21 = 0x800000 (D:254) | 1<<21 = 2M | 21 (>>43) | same | D:254 | same |

- L0: no tables (pvVar1=pvVar2=NULL, D:237-244); L1: big only; L5/L9: both.
- tables store absolute u32 positions, cleared once at init only (D:251/254),
  never cleared per block (window-R1 W3, trusted). small-input bit clamp
  (sect 1) shrinks big-table bzero + index range together.
- scratch-size query fn D:18-30: L0 0x4ef8c; L1-8 0x14ef8c+0x4000;
  L9 0x84ef8c+0x4000 (matches lazy-R2 §1).

## 3. Probe-depth caps per level (depth = 1 everywhere, no chain walk)

| level | probes per position | reads | backfill/store |
|---|---|---|---|
| L0 | 0 (literals only) | none | none |
| L1 @1210 | rep0 2B-head compare, then ONE hash read (D:1570; mul/lsr E:255-256) | 1 | backfill loop + store (D:1577-1584; mul/lsr E:264-265) |
| L5-main @1610 | rep0/1/2 head compares, then 3 single reads (D:542-544; E:592-594) | 1 per hash | backfill loop, 3 stores/iter, write-only (D:553-560; E:600-613) |
| L5-lazy @P+1 | rep0@P+1, ONE 7B peek read (D:649-651; E:884-885), rep0@P+2 | 1 | none on peek (D:648-686, lazy-R2 §3) |
| L9-main @2394 | same shape as L5 (D:1001-1003; muls/shifts E:1448-1455) | 1 per hash | same (D:1012-1019; E:1465-1473) |
| L9-lazy @P+1 | FULL 3-hash probe, 3 reads (D:1104-1106; E:1752-1759) | 1 per hash | full backfill+store (D:1115-1135; E:1768-1776) |

- NO chain walking at any level: every probe is a single indexed u32 load;
  loaded values are used as candidate positions and never re-used as table
  indices. only loops in finder spans are write-only backfill stores and
  8B-compare extend loops (window-R1 W6, re-verified at E:600-613 this run).
- head masks (asm tst, first-hand): L1 6B 0xffffffffffff @12d4 (E:274);
  L5-main 7B 0xffffffffffffff @1844 / 5B 0xffffffffff @1850 / 3B 0xffffff
  @185c (E:622/625/628); L5-lazy 7B peek @1c70 (E:889), rep0@P+2 3B @1c8c
  (E:896); L5 rep0 2B tst @1628 (E:487).

## 4. Rep-code handling

- probe order + heads (L5, first-hand D:280-344): rep0 2B-head
  `((u32^u32)&0xffff)==0` (D:284) → rep1 full-4B u32 compare (D:307-308) →
  rep2 full-4B u32 compare (D:334-335). extend-from-2/4/4 via 8B-compare
  loops (D:287-296 / D:311-321 / D:338ff). L1 rep0-only + L9 reps per
  lazy-R2 §2 (not re-read, G4).
- distance sources: rep0 = uStack_b8.lo32 (D:281), rep1 = uStack_b8.hi32
  (D:307), rep2 = (int)local_b0 (D:335). init from data section
  _DAT_25d300390/_UNK_25d300398 (D:211-212).
- rep markers in uVar29: rep0 = 0 (D:297), rep1 = −1 (D:331),
  rep2 = −2 (w21 = 0xfffffffe @1728, E:551; also E:1036/1070).
- take-block rotation (L5 @1738, D:726-735): idx = −marker for reps
  (uVar13 = 4 for hash takes); uStack_a8 ← marker (D:729); history arrays
  at auStack_c8/local_c0 shifted by idx (D:730-734);
  uStack_b8 ← CONCAT44(old rep1, taken dist) i.e. rep0 ← new, rep1 ← old
  rep0 (D:735). L9 same shape (D:1289/1295); L1 same (D:1648/1654) —
  use-site lines located by search, bodies not re-read (G4).
- rep hits TAKE immediately with no lazy and no maxDistance filter at
  L5/L9 (D:535-536 → @1738; D:994-995 → @24b8) and L1 takes len≥2 incl
  len 2 (D:1561-1566) — per lazy-R2 §2/R1-W8, not re-read (G4).

## 5. Gaps

- G1 no fresh decompilation; all cites are transcript lines (D:/E:).
- G2 26.5 mirrors not compared (20-decomp-diff.txt unread).
- G3 upper-half movks for x7 (7B const) / x30 (5B const) not captured;
  full u64 values rest on decomp D:539-540 + low-half asm match.
- G4 take-body + rep-bypass lines trusted from lazy-R2/R1-W8 without
  re-read: D:535-536, D:994-995, D:1561-1566, D:454-480 (L1 rep), D:371ff
  (L9 reps), D:1289-1295 / D:1648-1654 bodies.
- G5 single-ldr opcodes for L1 probe / L9 probes not individually cited
  (mul+lsr+D-read cited; pattern matches L5 E:592-594 exactly).
