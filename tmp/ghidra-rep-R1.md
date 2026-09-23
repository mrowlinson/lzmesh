# ghidra-rep-R1 — rep/offset state + update rules (27.0 addrs)

- status: FIRST-FLUSH. no fresh Ghidra runs (no project/dylib). every claim
  re-derived FIRST-HAND, READ-ONLY, from sibling transcripts
  LZMESH-cleanroom/tmp/ghidraenc/14-encdecomp-270.txt (D:nnn) and
  13-enclist-270.txt (E:nnn). emit-R1 + L9-R1 + hash-R1 read first; cites
  below are this run's own. no evidence dirs touched, no .c port sources
  read, no main-LZMESH reads.
- base: _msh_encode_buffer @0x25d2a0edc, imagebase 0x25d29f000.
- verdict: classic 3-deep rep rotation (rep0←taken, rep1←old rep0,
  rep2←old rep1) implemented as a 16-byte vector slide over a 9-entry
  u32 window; take blocks asm-identical at L1/L5/L9. rep hits take
  immediately (no lazy, no backward-extension, no maxDistance filter).
  backward-extension is hash-candidate-only and preserves the dist
  marker. CORRECTION to brief: @1140 is NOT shared — single caller
  (L1 @1374); each level owns its BE epilogue.

## 1. Rep storage: 9-entry u32 window at x6 = sp+0xb8

- take-block asm (all 3 levels): idx in w26/w22 (L5/L9/L1: E:557/1421/318);
  taken-dist load `ldr w8,[x6,w8,UXTW#2]` with w8=idx+4 (L1 @138c-1390
  E:320-321; L5 @1748-174c E:559-560; L9 @24c8-24cc E:1423-1424);
  16B slide `ldr q0,[x9]; stur q0,[x9,#4]`, x9=x6+idx*4 (L1 @1398-139c
  E:323-324; L5 @1754-1758 E:562-563; L9 @24d4-24d8 E:1426-1427);
  rep0 store `str w8,[sp,#0xc8]` (E:325/564/1428); marker store
  `str w21/w19,[sp,#0xd8]` (E:319/558/1422).
- sp+0xc8 = window entry[4] ⇒ x6 = sp+0xb8. layout (derived from the
  two str offsets 0x10 apart + decomp D:730-735 / D:1290-1295 /
  D:1649-1654):
  `[0]=A0 [1]=A1 (auStack_c8) [2]=L0 [3]=L1 (local_c0) [4]=R0=rep0
  [5]=R1=rep1 (uStack_b8) [6]=R2=rep2 [7]=B1 (local_b0) [8]=M (uStack_a8)`
- probe sources confirm: rep0 = [sp,#0xc8] (L5 @1610 E:481; L1 @1210
  E:225), rep1 = [sp,#0xcc] (L5 @1630 E:489), rep2 = [sp,#0xd0] (L5
  @16d4 E:530); decomp D:281/307/334, L9 D:368/394/421, L1 D:456.
- taken dist = entry[idx+4]: rep0→R0, rep1→R1, rep2→R2, hash(idx 4)→M,
  where M holds the just-stored hash dist (marker store precedes the
  load). slide moves entries idx..idx+3 → idx+1..idx+4, then rep0 ← taken.
- per-idx net effect (all verified against D:729-735):
  idx0: reps unchanged, aux churn only. idx1: R0↔R1 swap (R1←old R0
  via slide, R0←old R1 via load). idx2: rotate (R2←old R1, R1←old R0,
  R0←old R2). idx4: R1←old R0, R2←old R1, R0←dist; M clobbered with
  old B1.
- dead slots (no observable effect): A0 never written after init;
  A1/L0/L1 churn, never read; B1 written on hash takes, never read
  (rep2 reads lo32 only, D:334); M (uStack_a8) write-only — decomp
  shows writes only (init D:213, takes D:729/1289/1648), zero reads.
- init: A-window ← _DAT_25d300380, L-window ← _UNK_25d300388, R0/R1 ←
  _DAT_25d300390, R2 ← _UNK_25d300398, M ← 1 (D:209-213). NOTE 388/390
  overlap (L-window tail = R-window head in the image). actual bytes
  unknown — data section not in transcripts (G3).

## 2. Probe order + rep markers (first hit wins, rest skipped)

- L5 @1610 (E:481-552; D:280-361): rep0 2B-head (`ldr w; eor; tst #0xffff`
  @161c-1628 E:484-487; D:284) → marker 0 (`mov w21,#0` @16b8 E:523;
  D:297); else rep1 full-u32 (`ldr; cmp` @1638-163c E:491-492; D:308)
  → marker −1 (`mov w21,#0xffffffff` @1684 E:510; D:331); else rep2
  full-u32 (@16dc-16e0 E:532-533; D:335) → marker −2 (`mov w21,#0xfffffffe`
  @1728 E:551; D:358). extends: from-2/from-4/from-4 via 8B-compare
  loops + rbit/clz tail (E:493-550; D:285-355).
- L9 @2394, same shape (D:367-447 read this run): rep0 2B-head D:371
  marker 0 D:384; rep1 u32 D:395 marker −1 D:418; rep2 u32 D:422
  marker −2 D:445. asm per L9-R1 §1 (trusted).
- L1 @1210 rep0-ONLY (D:454-480 read): 2B-head via short compare
  (D:457; asm `ldrh/ldrh/cmp` @121c-1224 E:228-230), extend-from-2
  (D:459-478), marker uVar13 = 0 at take (D:1564). no rep1/rep2 probes.
- rep take gates (len≠0 → take immediately, hash probe skipped):
  L5 D:535-536 (`if len goto @1738`; asm `cbz w22,@17a8` @172c E:552);
  L9 D:994-995 (asm `cbz w21,@2528` @24b0 per L9-R1 §1.4); L1 D:1561-1566
  (`iVar5=len; if ≠0 { marker=0; goto @137c }`). heads (+9 loop guard)
  guarantee len ≥ 2; min-2 per window-R1 (trusted).
- lazy challengers (L5/L9) select rep0 ONLY, never rep1/2: +1 2B-head
  (L5 D:616 E:856; L9 D:1068), +2 3B-head (L5 D:688-689; L9 D:1235);
  winners set marker 0 (L5 D:645 @1cfc E:924 / D:716; L9 D:1097/1265).
- no lazy and no maxDistance filter on any rep path: reps bypass both.

## 3. Take-block rotation (asm-identical, 3 levels)

| level | take | cmp marker | idx=−marker/4 | marker store | dist load | q-slide | rep0 store |
|---|---|---|---|---|---|---|---|
| L1 | @137c | @137c E:316 | @1380-1384 E:317-318 | @1388 E:319 | @138c-1390 E:320-321 | @1398-139c E:323-324 | @13a0 E:325 |
| L5 | @1738 | @1738 E:555 | @173c-1740 E:556-557 | @1744 E:558 | @1748-174c E:559-560 | @1754-1758 E:562-563 | @175c E:564 |
| L9 | @24b8 | @24b8 E:1419 | @24bc-24c0 E:1420-1421 | @24c4 E:1422 | @24c8-24cc E:1423-1424 | @24d4-24d8 E:1426-1427 | @24dc E:1428 |

- idx rule (D:725-728 / D:1285-1288 / D:1644-1647): idx = 4; if
  (int)marker < 1, idx = −marker. marker var: uVar29 (L5/L9), uVar13 (L1).
- emit consumes idx: reps emit zero dist bytes, clamp 7; token low bits
  idx·8+field (emit-R1 §1b/§1e, trusted). L1 token idx ∈ {0,4} (rep0-only).
- rep history changes ONLY in take blocks (no other writers to the window).

## 4. Backward-extension (hash-only, marker-preserving)

- common preconditions (all 3 levels, same 4 tests): len≠0; dist+8 ≤ pos;
  litlen = pos−litpos ≥ 1; u64xor(src[P−8], src[P−8−dist])>>0x38 == 0
  (byte P−1 matches). L5 D:596-599, asm @1b68-1ba4 (E:823-838, hit→@1d04);
  L9 per L9-R1 §4 (trusted: @28e8-2924, hit→@2b10); L1 D:1631-1634, asm
  @1338-1374 (E:299-314: `cbz len→@12e0`, add#8/cmp, litlen cmp#1,
  ldr/ldr/eor/lsr#0x38, `cbz→@1140` E:314, else fall @1378→take).
- common epilogue: backlen = clz(xor|1)>>3 capped by litlen; len += backlen;
  pos −= backlen; dist marker UNTOUCHED → hash take with same dist, lazy
  skipped. L5 D:600-606 + restore D:718-721 (uVar29=uVar25=dist),
  asm @1d04-1d1c orr/clz/lsr/cmp/csel/add/sub (E:926-932) → @1d20 restore
  → `cbnz→@1738` @1d28 (E:935); L9 D:1272-1279 (uVar29=uVar25),
  asm @2b10 (E:1825-1831 per L9-R1); L1 D:1635-1640 (uVar13=dist kept),
  asm @1140-1160 orr/clz/lsr/cmp/csel/sub/mov/add (E:173-180) +
  `cbz len→@12e0` @1160 (E:181) + `b @137c` @1164 (E:182).
- @1140 CORRECTION: out-of-line L1-only epilogue, exactly ONE caller
  (@1374 E:314; full-target grep hits only E:173/314/2016/2051). not
  shared across levels: L5 BE is inline @1b68/@1d04, L9 inline @28e8/@2b10.
- reps NEVER backward-extend: rep hits take before the hash probe + BE
  gate at every level (§2 gates). BE-hit takes also skip lazy entirely.

## 5. Marker-selection summary (marker value at take entry)

| path | marker | take target |
|---|---|---|
| rep0 hit at P (L1/L5/L9) | 0 | @137c/@1738/@24b8 |
| rep1 hit at P (L5/L9) | −1 | @1738/@24b8 |
| rep2 hit at P (L5/L9) | −2 | @1738/@24b8 |
| hash candidate (all match levels) | dist = P−cand (≥1) | same |
| BE hit (hash only) | unchanged (dist) | same, pos−=back |
| 40-gate (L≥40, L5/L9) | unchanged (dist) | same, no lazy |
| lazy +1 rep0 win (L5/L9) | 0 (+1 pos/len) | same |
| lazy +1 hash win (L5 peek 7B / L9 full) | dist1 (+1 values) | same |
| lazy +2 rep0 win (L5/L9) | 0 (+2 pos/len) | same |
| all-lose restore (L5/L9) | dist0, P0, L0 | same |

- L5 cites: 40-gate D:608-610 + asm @1ba8-1bb8 (E:839-843); +1 rep win
  D:642-645, asm win test @1c40-1c4c+ (E:877-880) → @1cfc marker 0 (E:924)
  → @1738 (E:925); +1 hash win D:679-684; +2 rep win D:715-716, asm
  @1ce4-1cf8 (E:918-923); restore D:718-723. L9 per L9-R1 §3 (trusted).
  L1: no lazy, no 40-gate — hash goes BE-check → take directly (D:1629-1643).

## 6. Level-dependent rep differences

| level | reps probed | heads | lazy | BE | take |
|---|---|---|---|---|---|
| L0 | none (literals only) | — | — | — | n/a (flush trailing-lit block) |
| L1 | rep0 only | 2B (ldrh) | none | L1-only @1140 epilogue | @137c, marker=uVar13 |
| L5 | rep0/1/2 | 2B / u32 / u32 | rep0-only challengers + 7B peek | inline @1d04 | @1738, marker=uVar29 |
| L9 | rep0/1/2 | 2B / u32 / u32 | rep0-only challengers + full 3-hash | inline @2b10 | @24b8, marker=uVar29 |

## 7. Gaps

- G1 no fresh decompilation; cites are transcript lines (D:/E:).
- G2 26.5 mirrors not compared (20-decomp-diff.txt unread).
- G3 rep/window init BYTES unknown (_DAT_25d300380/390, _UNK_25d300388/398):
  data section absent from transcripts; inventory grep for 25d30038/39 empty.
- G4 L9 rep-probe + BE asm trusted from L9-R1 (decomp D:367-447 + D:1272-1279
  re-read this run; asm E: cites not re-verified).
- G5 x6 = sp+0xb8 derived from str-offset arithmetic (entries [4]→0xc8,
  [8]→0xd8), x6 setup insn not located.
- G6 rep len-2 minimum rests on +9 loop guard + window-R1 (trusted); len-0/1
  rep edge (over-read slop) not traced.
- G7 aux slots A0/A1/L0/L1/B1/M-deadness rests on full-file decomp grep
  (writes-only); no cross-function escape checked (window is stack-local).
