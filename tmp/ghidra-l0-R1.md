# ghidra-l0-R1 — L0 literals-only path (27.0 addrs)

- status: FIRST-FLUSH. no fresh Ghidra runs (no project/dylib). every claim
  re-derived FIRST-HAND, READ-ONLY, from sibling transcripts
  LZMESH-cleanroom/tmp/ghidraenc/14-encdecomp-270.txt (D:nnn) and
  13-enclist-270.txt (E:nnn). rep-R1 + emit-R1 read first; cites
  below are this run's own. no evidence dirs touched, no .c port sources
  read, no main-LZMESH reads.
- base: _msh_encode_buffer @0x25d2a0edc, imagebase 0x25d29f000.
- verdict: L0 = zero match machinery. dispatch `cbz level,@15f4`
  (E:161) skips the entire L1 matcher (D:450 `if (param_6 != 0)` wraps
  D:451-480). the @15f4 stub sets pos = budget + litpos and falls into
  the SHARED @2c7c epilogue; all bytes flow through flush's trailing-
  literal block. CORRECTION to brief: @15f4 is 5 insns (20B), not 4.

## 1. Dispatch: L0 branches before any matcher

- @10fc loop head (E:156-158): pos+9 vs srclen; `b.hi @2cdc`
  final-flush (E:158). small inputs (srclen < pos+9) go DIRECTLY to
  final flush — @15f4 never executes (D:269-272).
- @1108 `cmp level,#4` (E:159) → `b.gt @1124` (E:160): level>4 arm.
- @1110 `cbz w5,@15f4` (E:161): level==0 → L0 stub. fallthrough
  @1114: `cmp #1` (E:162), `b.ne @2d8c` return-0 (E:164) — levels
  2/3/4 die here; level==1 → `b @1210` L1 matcher (E:165).
- @1124 arm (E:166-172): level==5 → @1608 (E:167), level==9 → @2394
  (E:172), else → @2d8c return-0 (E:171).
- decomp mirror: D:277 `if (4 < level)` (L5/L9) / D:450
  `if (param_6 != 0) { if (param_6 != 1) return 0; ...L1... }` —
  L0 skips D:451-480 whole.
- block records: E:2010 (@1110 dst @15f4/@1114), E:2008 (@10fc dst
  @2cdc/@1108), E:2011/2014 (invalid-level → @2d8c).

## 2. L0 stub @15f4 (5 insns, 20 bytes, E:474-478)

```
@15f4 ldr w8,[sp,#0x110]   E:474  w8 = litpos
@15f8 ldr w9,[sp,#0x104]   E:475  w9 = budget
@15fc add w28,w9,w8        E:476  pos = budget + litpos
@1600 add w9,w28,#0x9      E:477  w9 = pos + 9 (epilogue guard arg)
@1604 b @2c7c              E:478
```

- slot ids (this run, from L1 take asm): sp+0x110 = litpos
  (E:326-327 litlen = pos−litpos; E:332/361-367 updates); sp+0x104 =
  budget (E:340-343/363/392 decrements; init 0x4000 via d0 store
  E:96-97); sp+0x10c = block-end (E:280/467; init 0x4000 E:94-95).
- decomp mirror D:482-484: `pos = iStack_7c + local_70` (budget +
  litpos), `uVar13 = +9`, `iVar5 = litpos` (w8 carried into @2c7c).
- first-iteration values: budget=0x4000, litpos=1 (eager first byte,
  E:151-155; D:265-268) → pos = 0x4001. w8=litpos is the @2c7c
  flush-arg component (E:1928 `add w1,w9,w8`; D:495).
- B-record E:2075: @15f4..@1607 nops=20 dst @2c7c. sibling L1-tail
  block @15f0 (E:2074) converges on same @2c7c.

## 3. Literal-run chunking: pos jumps a full budget per block

- L0 never emits per-position. each @15f4 visit advances pos by the
  whole current budget: pos_{k+1} = litpos_k + budget_k.
- @2c7c (E:1916-1917 `cmp w9,w3; b.hi @2cdc`; D:486): pos+9 ≤ srclen
  → mid-stream flush @2c84; else final flush @2cdc.
- mid-stream flush arg (E:1918-1929; D:487-495): litpos + (budget if
  budget ≥ 0x28 AND max(tokcount,lenextra) ≤ 0x3fff else 0). L0 first
  block: 1 + 0x4000 = 0x4001 (counts are 0).
- flush block reset (D:2011-2026, first-hand): counts zeroed;
  budget = min(2·old, 0xf3f0) (D:2013-2016/2021-2022); blockstart =
  litpos = block-end−budget = param_2 (D:2023-2025).
- net L0 chunking: block k covers budget_k bytes (0x4000, 0x8000,
  0xf3f0, 0xf3f0, ...); matcher resumes @10fc (E:1938 tbz) with
  pos = litpos = old param_2, dispatch re-hits @15f4.
- L0-vs-other: L1/L5/L9 advance pos by +1/merge steps with per-take
  block-end gate @15e0/@2c6c (E:468-473/1907-1915: pos < block-end
  AND pos+9 ≤ srclen → continue matching); L0 has NO such gate —
  unconditional `b @2c7c`, one flush per visit.

## 4. Block framing: flush trailing-literal block (D:1857-1940)

- entry (D:1858-1859): litrun = param_2 − litpos; skip if empty.
- len 0 (D:1865-1868): no copy; token 0x00 (`litlen*'@'`, D:1868).
- len 1 (D:1871-1879): single-byte copy + budget−1 (D:1877); token
  0x40 via shared D:1868 (`'@'` = 0x40).
- len ≥2 (D:1881-1899): memcpy if param_2+15 > srclen else 16B/iter
  unrolled (D:1883-1895); litcount += litrun (D:1897); budget −=
  litrun (D:1898).
- litlen−3 escape (D:1900-1917): len 2 → token 0x80 (D:1902, no
  extra); len ≥3 → token 0xC0 (D:1918) + u8 min(litlen−3,0xff) →
  len-extra (D:1905-1912, budget−1) + u32 LE iff >0xfe (D:1913-1916,
  budget−4). same shape as take-block emit (emit-R1 §1c).
- token store (D:1921-1923): token stream + budget−1 (D:1924-1925);
  asm: token = litfield<<6 @2e64 (E:2462), strb @2e78 (E:2476).
- stream-cap gate (D:1926-1935): max(tok,lenextra) > 0x3fff →
  block-end contribution 0 (same rule as take blocks, emit-R1 §1e).
- litpos += litrun + 2 (D:1867/1872+1878/1899; asm @2e58-2e60
  E:2458-2460). the +2 is absorbed by reset (= param_2, D:2025) on
  mid-stream flushes; on final flush it leaves litpos = srclen+2,
  harmless (encoding done). rationale not resolved (G4).
- after trailing-lit: SAME §2-§4 pipeline as all levels — budget/est
  gate (D:1941), compressed/stored block (D:1942-2010), reset
  (D:2011-2026). NO L0-vs-other framing difference downstream of
  the trailing-lit block. L0 blocks always carry: tokcount ≥ 1,
  lenextra ≥ 0, dist-sym count 0, zero dist-suffix words.

## 5. End-of-stream handling (shared, level-independent)

- final flush @2cdc: `bl flush(x1=srclen)` (E:1940-1942; D:272).
- ret ≥ 0 (E:1944-1946) AND outpos ≤ srclen (E:1947-1948) → @2d64:
  outcap check (E:1974-1976) → out[outpos] = 0xff (E:1980-1981) →
  return outpos+1 (E:1982/1992). D:511-516.
- else → @2d00 stored-WHOLE-input fallback (E:1949-1972; D:497-510):
  byte 0 + u32 srclen + memcpy, then 0xff + return.
- net: EVERY L0 stream ends with single 0xff (emit-R1 §4, trusted;
  asm re-verified this run E:1916-1992).
- empty input (srclen 0, any level incl L0): prologue `cbz x3,@2db0`
  (E:138) → w8=w9=0, tbz→@2cf8 (E:1993-1995) → 0 ≤ 0 → @2d64 →
  single 0xff, return 1. decomp D:257-260.

## 6. L0-vs-other level differences (complete list)

| area | L0 | L1/L5/L9 |
|---|---|---|
| hash tables | none: scratch 0x4ef8c (E:12-13 `csel eq`); both bz CFLs zeroed (D:237-245; asm E:111-118) | 0x4000 bzero (L>1, E:113) + hash bzero 4<<bits (L≠0, E:118; D:250-255) |
| matcher | skipped entirely (D:450) | rep/hash probes + lazy + BE |
| pos advance | +budget per @15f4 visit | +1/merge per step, gated by block-end |
| tokens | trailing-lit only: 0x00/0x40/0x80/0xC0 (idx 0, match 0) | + match tokens idx 0/1/2/4 |
| dist streams | always empty (count 0) | populated on hash takes |
| block pack / stored / 0xff end | IDENTICAL (shared flush + epilogue) | same |

## 7. Gaps

- G1 no fresh decompilation; cites are transcript lines (D:/E:).
- G2 26.5 mirrors not compared (20-decomp-diff.txt unread).
- G3 budget-0x28 floor (E:1923 `cmp #0x27`; D:492) rationale
  unresolved — L0-relevant only for tiny-budget tail blocks.
- G4 trailing-lit litpos +2 (D:1867/1899) rationale unresolved.
- G5 stored-gate field *(param_1+6) < 0x100 (D:1997) meaning
  unresolved (emit-R1 G3, shared).
- G6 L0 multi-block resume (2nd+ @15f4 visit values) derived from
  reset code, not traced through a live loop iteration.
