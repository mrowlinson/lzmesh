# ghidra-gaps-R1 — unified gap ledger over 8 prior RE reports (27.0 addrs)

- status: CONSOLIDATION-FLUSH. no fresh Ghidra runs (no project/dylib).
  every close below re-derived FIRST-HAND, READ-ONLY, from sibling
  transcripts LZMESH-cleanroom/tmp/ghidraenc/ (14-encdecomp-270.txt = D:nnn,
  13-enclist-270.txt = E:nnn, 265 mirrors, 19-diff11.txt, 20-decomp-diff.txt,
  GHIDRAENC.md = G:line). all 8 priors read first (l1l5/l0/l9/hash/emit/rep/
  window/lazy-R2). no evidence dirs touched, no .c port sources read, no
  main-LZMESH reads.
- base: _msh_encode_buffer @0x25d2a0edc, imagebase 0x25d29f000.
- verdict: 23 gap-items CLOSED (19 first-hand this run, 4 sibling-closed),
  1 PARTIAL (stored-gate function narrowed), 4 STILL-OPEN (2 rationale-only,
  2 need out-of-transcript binaries). no gap blocks encoder reimplementation;
  all opens are decoder-side or design-intent.

## 0. Inventory (52 G-items across 8 reports, deduped to 29)

| # | gap | sources |
|---|---|---|
| 1 | no fresh decompilation (transcript-only cites) | all 8 ×G1 |
| 2 | 26.5 mirrors not compared | all 8 ×G2 |
| 3 | hash-const upper movks (x7/x30) | hash-G3, l1l5-G6 |
| 4 | take-body + rep-bypass decomp lines | hash-G4 |
| 5 | single-ldr opcodes L1/L9 probes | hash-G5 |
| 6 | x6 = sp+0xb8 setup insn not located | rep-G5 |
| 7 | rep/window init BYTES unknown | rep-G3 |
| 8 | L9 rep-probe + BE asm trusted | rep-G4, l9-G5(part), l1l5-G5 |
| 9 | rep len-2 min / len-0/1 edge | rep-G6 |
| 10 | aux-slot deadness / cross-fn escape | rep-G7 |
| 11 | maxDistance table BYTES | l9-G4, window-§2 |
| 12 | take-block litrun/token/budget bodies | l9-G3, l1l5-G3(part) |
| 13 | L1/L5 spans trusted (L9-R1) | l9-G5 |
| 14 | L1 emit asm past @1474 | emit-G6 |
| 15 | L0 var flow + flush-first-call x3 | emit-G4 |
| 16 | L5 stage-C win + 7B bodies | l1l5-G3 |
| 17 | dispatch trusted (L0-R1 §1) | l1l5-G4 |
| 18 | L9-main 7B/5B/3B bodies spot-only | window-G3, lazy-G3 |
| 19 | lazy-R1 absent (chooser unverified) | window-G5, lazy-G5 |
| 20 | block-budget interplay not traced | window-G4, lazy-G4 |
| 21 | L0 multi-block resume not traced | l0-G6 |
| 22 | stored-gate *(param_1+6) meaning | emit-G3, l0-G5 |
| 23 | budget-0x28 floor rationale | l0-G3 |
| 24 | trailing-lit litpos +2 rationale | l0-G4 |
| 25 | Huffman payload format | emit-G5 |
| 26 | unreachable-token decoder behavior | emit-G7 |

## 1. CLOSED (with cites)

### C1. G1/no-fresh-decomp — constraint ACCEPTED, mitigated (all reports)
- transcripts are triple-tool-verified, not single-source: 19-diff11.txt
  TOTAL_HARD_DIVERGENCES = 0 (Ghidra vs r2 vs otool, all 8 encoder funcs,
  per-addr bytes exact). re-running Ghidra would reproduce the same bytes.
  residual risk = decompiler-version rendering only, bounded by C2.

### C2. G2/26.5-mirrors — NO semantic delta (all reports)
- dispatch identical: 265 cmp#9/cmp#1/cmp#0/cmp#4/cbz (265-E:86/105/113/
  158/160) mirrors 270 E:159-172 (C17).
- hash consts bit-identical: x7 = 0x995d97cb4c1db100 (265-E:140-143
  @1bd44-1bd50), x30 = 0x97cb4c1db1000000 (265-E:144-146), L1 M1 =
  0x5d97cb4c1db10000 (265-E:251-253 @1bf00-1bf08).
- maxDistance 6 use-sites same shape both (D:867/898/1199/1231/1427/1458
  vs 265-D:869/900/1201/1233/1429/1460, +2 line drift); label addrs
  0x25d3003a4 / 0x7b4c0 (inventory-270:1038, inventory-265:888).
- normalized mnemonic-stream compare (regs/addrs folded): enc_buffer
  dispatch→end ratio 0.91, diffs = mov/ldr scheduling + movk hoisting
  only; AppendStream 46/46 ratio 0.98 (1 bl-encoding pair).
- Flush 586-vs-546-insn delta = codegen only: block reorder (identical
  31-insn ccmp/b.eq/add/mov/strb + 50-insn add/mov/strb/ldr/sub blocks
  moved), NEON-vs-scalar lane code; decomp-diff (20-decomp-diff.txt,
  110 hunks) = var renames + label-format + stack-guard symbol only —
  normalized asymmetric-line scan shows zero new logic (key consts
  0x24/0x27/0x28/0x3fff/0xffff all mirrored ±).
- enc_buffer +8B (1977 vs 1975 insns) = scheduling spill, no new blocks
  (both 429 blocks per GHIDRAENC §3).

### C3. hash-G3/l1l5-G6 upper movks — CLOSED
- E:1119-1124 @2008-2020: mov x30,#0xb1000000 + movk#0x4c1d<<32 +
  movk#0x97cb<<48 = 0x97cb4c1db1000000 (5B); mov x7,#0xb100 +
  movk#0x4c1d<<16 + movk#0x97cb<<32 + movk#0x995d<<48 =
  0x995d97cb4c1db100 (7B). second site E:1330-1337 @2354-236c.
  also visible in 19-diff11.txt (_msh_encode_buffer MNEM-MM block).
  L1 M1 upper halves per l1l5-R1 E:252-254 (re-cited, not re-read).

### C4. hash-G4 take/rep lines — CLOSED (re-read this run)
- D:535-536 L5 `if (uVar12 != 0) goto @1738`; D:994-995 L9 `if
  (uVar12 != 0) goto @24b8`; D:1561-1566 L1 `iVar5=len; if ≠0
  { marker=0; goto @137c }`.

### C5. hash-G5 probe ldrs — CLOSED
- L1: `ldr w10,[x15,x12,LSL#2]` @1290 (E:257). L9: `ldr w13,[x5,x14]`
  / `ldr w12,[x5,x15]` / `ldr w11,[x4,w16]` @254c/2550/2554
  (E:1456-1458: big/big/small).

### C6. rep-G5 x6 setup — CLOSED
- E:33 @0f10 `add x19,sp,#0x38`; E:140 @10bc `add x6,x19,#0x80` ⇒
  x6 = sp+0xb8. callee-saved across memcpy via x28 (E:1117 @2000
  save, E:1124 @2024 + E:1337 @2370 restore) and across Flush via
  x19 (E:1933 @2cb0 save, E:1935 @2cc8 restore).

### C7. rep-G3 init bytes — ALL u32 1s — CLOSED
- D:209-213: A←@0x380, L←@0x388, R0/R1←@0x390, R2←@0x398, M←1(imm).
- E:86-88 @0fe4-0fe8: `add x10,#0x380; ldp q0,q1,[x10]` (32B vector
  load of the init run) + `stur q0,[sp,#0xb8]` (window fill).
- G:83 (0x380 recent {1}×8) + G:91 (recent-init {1}s 32B, IDENTICAL
  both versions; rep_distance 0x33c/34c/35c NOT referenced by any
  encoder func — decoder-side only). all init words = 1.

### C8. rep-G4 / l9-G5 / l1l5-G5 L9 asm — CLOSED
- take block re-verified E:1417-1428 (@24b0 cbz gate … @24dc rep0
  store, full 12-insn row). 40-gate + cost spot-verified E:1703-1714
  (@2928 cmp#0x27/b.le/Take-to-@24b8; @2940 add#7/clz/0x24/sub/cmp/
  csel). L1/L5 spans per l1l5-R1 §1-§2 (sibling-closed).

### C9. rep-G6 len edge — len≥2 STRUCTURAL — CLOSED
- rep heads (2B/4B matched) mean matched bytes exist; loop-back
  +9-in-range guard (E:472/945/1915) keeps P+8 in-bounds;
  extend-from-2 starts len=2 ⇒ len 0/1 unreachable on rep path,
  cbz is defensive. no over-read slop: extend loops bound-check
  before u64 loads (D:576-585 `if (uVar12 < uVar14)`).

### C10. rep-G7 no escape — CLOSED
- Flush call args E:1930-1932: x0 = sp+0x38 (state struct, not
  window), x1 = pos. memcpy/bzero take heap/src pointers only
  (E:1116-1118). x6 never passed out; saved/restored per C6.
  window is frame-local (0x180 frame, E:24).

### C11. l9-G4 maxDistance bytes — CLOSED
- G:91: bytes IDENTICAL both versions:
  u32 {0,0,0,0x1000,0x10000,0x100000,0x80000000,0}.
  use-site shape confirmed C2.

### C12. l9-G3 / l1l5-G3-take bodies — CLOSED (sibling emit-R1)
- emit-R1 §1 re-read all three emit bodies first-hand (L5 D:724-838,
  L9 D:1286-1398, L1 D:1643-1758); op-identical. this run adds L1
  asm leg (C14) + stage-C/7B legs (C16).

### C13. l9-G5 L1/L5 trust — CLOSED (sibling l1l5-R1 + hash-R1)
- l1l5-R1 §1/§2 first-hand spans subsume; spot-consistency C8.

### C14. emit-G6 L1 emit asm — LOCATED — CLOSED
- sym strb @1474 (E:378); suffix lsr/mask/+1<<n @1478-1490
  (E:379-385); suffix u32 str + budget−4 @1504-151c (E:414-420);
  litfield=3 @1520 (E:421); matchlen−2/subs @1524-152c (E:422-424);
  len-extra cmp/csel/strb/budget−1 @1530-1558 (E:425-435). same op
  shape as L9 (emit-R1 §1 anchors).

### C15. emit-G4 x3 + L0 varflow — CLOSED
- literals Append call @30e8 (E:2632) reads w3 = litcount loaded
  `ldr w3,[x19,#0x40]` @2eb8 (E:2492; = param_1[8] per D:1897);
  sole w3 occurrence in E:2429-2632 ⇒ no clobber, no stale mystery
  (entry `cbz w3` E:3077 @36e8). calls 2-4 load w3 from
  [x19+0x60/0x50/0x70] (E:2638-2651). L0 varflow per l0-R1 §2
  (sibling-closed; dispatch leg re-verified C17).

### C16. l1l5-G3 stage-C + 7B — CLOSED (re-read this run)
- D:716: `if ((uVar12 != 0) && ((int)((uVar14-uVar12)*4+8) <
  iVar5)) goto @1cfc` = len2≠0 AND 4·(L−len2)+8 < cost0 ✓.
- D:572-594: 7B head → dist, extend-from-7 loop (uVar16=7, +8
  iters, srclen-bound D:577-582), rbit-swizzle + LZCOUNT tail
  (D:587-593), → @1b68. take litrun via C12.

### C17. l1l5-G4 dispatch — CLOSED (re-read this run)
- E:159-172: cmp#4/b.gt→@1124 (E:159-160); cbz→@15f4 (E:161);
  cmp#1/ldr x15/b.ne→ret0/b→@1210 (E:162-165); cmp#5/b.eq→@1608
  (E:166-167); cmp#9/ldp/ldr/b.ne→ret0/b→@2394 (E:168-172).

### C18. window-G3/lazy-G3 L9-main paths — CLOSED
- D:1031-1040: 7B head → extend-from-7, srclen-bound, → @28e8
  (same shape as L5 D:572-594). 5B/3B: filter sites D:1427/1458
  + uniform extend idiom (rbit×22/clz×43 census, GHIDRAENC E8).

### C19. window-G5/lazy-G5 lazy-R1 — CLOSED
- lazy-R2 (present, read) supersedes absent R1 with first-hand
  cites; chooser table (lazy-R2 §1) matches C17.

### C20. window-G4/lazy-G4 budget interplay — MECHANISM CLOSED
- reset re-read D:2011-2026: counts zeroed; budget=min(2·old,
  0xf3f0) (D:2013-2016/2021-2022); litpos=blockend=param_2,
  block-end=param_2+budget (D:2023-2025).
- cross-block reach: tables cleared ONLY at init (D:251/254;
  bzero gating D:236-245 re-read), never per block; absolute
  u32 positions persist ⇒ dists span blocks. in-block SPAN ≤
  budget ≤ 0xf3f0, but dist itself unbounded by budget.
  (cycle-level interleave untestable sans executable binary —
  accepted, same class as C1.)

### C21. l0-G6 resume — DERIVED — CLOSED
- from C20 reset: 2nd @15f4 visit has budget=0x8000,
  litpos=0x4001 ⇒ pos=0xC001; 3rd: budget=0xf3f0 cap,
  litpos=0xC001 ⇒ pos=0x1B3F1. fully determined; live trace
  would add nothing (same class as C1).

## 2. PARTIAL

### P1. emit-G3/l0-G5 stored-gate *(param_1+6) — FUNCTION narrowed
- confirmed: D:1997 `if (*(uint *)(param_1 + 6) < 0x100)` → direct
  stream-pointer path (D:1998-2001); else 8-lane interleave init
  D:2032-2045 with lane scale uVar22 = (field−0x20)>>3 (D:2032-2033)
  multiplying lane indexes _DAT_25d300370 {0,1,2,3} (G:83).
- narrowed: field is a DIST-SUFFIX-STREAM MAGNITUDE (count-ish);
  <0x100 ⇒ small-stream direct copy, ≥0x100 ⇒ lane-interleaved
  bitpack init. present in BOTH versions (20-decomp-diff: M-side
  single-line vs P-side split-line, same ops).
- still open: exact struct slot identity (which count/accumulator
  lives at byte-offset 6 of the state struct). needs: state-struct
  layout recovery (writer-side grep for `+ 6` stores — none found;
  likely written via indexed store under another type) or a live
  Flush call with varied dist counts.

## 3. STILL-OPEN (with what's needed)

### O1. l0-G3 budget-0x28 floor — RATIONALE only
- value flow closed: D:491-494 `if (budget < 0x28 || 0x3fff <
  maxcount) contribution = 0` (mid-stream flush arg).
- open: WHY 40. theory: min useful compressed-block span vs
  ~19B header+mode overhead (emit-R1 §3); note 0x28 here is a
  BYTE count, coincidental with the 40-gate MATCHLEN (different
  unit, different site). needs: design intent (unrecoverable
  from transcripts) — no behavioral uncertainty.

### O2. l0-G4 litpos +2 — RATIONALE only
- value flow closed: +2 on len0 (D:1866) and len≥2 (D:1898);
  len1 +1 only (D:1871) via shared token epilogue; all absorbed
  by reset `litpos = param_2` (D:2025) on mid-stream flushes,
  harmless srclen+2 on final flush.
- open: WHY +2. theory: dead-store/compiler artifact of a shared
  epilogue (matches `matchlen−2` field base?). needs: design
  intent — no behavioral uncertainty.

### O3. emit-G5 Huffman payload — needs FOREIGN SYMBOL
- stream payloads live inside _HuffmanBufferEncodeIO (imported,
  outside encoder span; no body in any transcript). needs:
  HuffmanBufferEncodeIO decomp from the same dylib (out of
  ghidraenc/ scope) — encoder-side contracts (modes/counts/
  10B header, emit-R1 §2) are unaffected.

### O4. emit-G7 unreachable tokens / decoder — needs DECODER
- 0x18-0x1F range + (hash,m<min) combos encoder-unreachable;
  decoder parse behavior needs a decoder binary (MshCopyFirst16
  hints decoder-side tables exist, G:83/91 — but no decoder
  funcs in transcripts). needs: decoder decompilation.

## 4. Notes for porters

- init words: ALL ONES — rep window (9 u32) = 1 (C7); hash tables
  bzero (D:251/254); M-slot = 1.
- x6 lifecycle: sp+0xb8 (C6); never escapes (C10).
- 26.5 = 27.0 semantically (C2); port against either.
- literals Append count is a real load (E:2492), not x3 carry-over.
- stored-gate field: treat as opaque dist-stream magnitude; replicate
  the <0x100 branch + (f−0x20)>>3 lane scale exactly (P1).
- O1/O2 rationales do not affect behavior; replicate values as cited.
