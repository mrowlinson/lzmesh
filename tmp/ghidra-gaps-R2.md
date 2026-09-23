# ghidra-gaps-R2 — P1 + O2 CLOSED first-hand; O1/O3/O4 remain (27.0 addrs)

- status: GAP-ATTACK-FLUSH. no fresh Ghidra runs (no project/dylib).
  gaps-R1 + all 8 priors read first (lazy-R2, window-R1, hash-R1,
  L9-R1, emit-R1, rep-R1, L0-R1, L1L5-R1). every new claim re-derived
  FIRST-HAND, READ-ONLY, from sibling transcripts
  LZMESH-cleanroom/tmp/ghidraenc/ (14-encdecomp-270.txt = D:nnn,
  13-enclist-270.txt = E:nnn, 265 mirrors, GHIDRAENC.md = G:line).
  no evidence dirs touched, no .c port sources read, no main-LZMESH
  reads.
- base: _msh_encode_buffer @0x25d2a0edc, imagebase 0x25d29f000.
- verdict: P1-CLOSED, O2-CLOSED (with an R1 value-flow correction),
  O1/O3/O4 STILL-OPEN (1 rationale-only, 2 need fresh-Ghidra dumps —
  unavailable). ledger: 23 CLOSED + 3 OPEN (of 26; R1's "23 closed"
  was an arithmetic slip, see E1). no gap blocks encoder
  reimplementation; all opens are decoder-side, foreign-symbol, or
  design-intent.

## 0. Errata on R1 / G (found this run)

- E1. R1 verdict arithmetic: C1..C21 = 21 closes, not 23. R1 = 21
  closed + 1 partial + 4 open = 26 (matches §0 table rows G1..G26).
  R2 = 23 closed (21 + P1 + O2) + 3 open = 26. no closes lost.
- E2. R1-O2 value flow "len1 +1 only" is WRONG: len1 = +3 (D:1872
  +1, D:1878 reload, fall-through D:1867 +2; asm E:2452-2459
  @2e2c-2e60). uniform rule = litpos += litrun + 2, all 3 arms (§2).
- E3. R1-P1 "dist-suffix-stream magnitude (count-ish)" is WRONG:
  field is a write-once CONST capacity 0x2156c, never varies (§1).
  R1 porter advice "replicate the <0x100 branch" is superseded:
  treat gate as always-false; @2f38 code kept only as the
  complen>=rawlen back-edge target.
- E4. G:69 lane-scale arithmetic slip: (0x2156c-0x20)>>3 = 0x42A9
  (17065), not 0x42ac (17068). D:2032-2033 semantics (u32 lsr#3).
- E5. R1 cited the 0x2156c init as D:200; file line is D:201
  (`uStack_118 = 0x2156c`, ≡ sp+0x68 under Ghidra stack naming).

## 1. P1-CLOSED: stored-gate field = lane-buf capacity const 0x2156c

### 1.1 Slot identity (byte 0x30, not 0x18)

- gate load is byte-offset: E:2520 @2f28 `ldr w11,[x19,#0x30]`,
  E:2522 @2f30 `cmp w11,#0x100`, E:2523 @2f34 `b.cs @3020`.
  x19 = param_1 (state base): Flush prologue E:2439 @2de4
  `mov x19,x0`. so the field is state+0x30.
- decomp `*(uint *)(param_1 + 6)` (D:1997/D:2032) is consistent:
  Flush param_1 is long* (8B slots): slot 6 = byte 0x30.
  cross-checks: `*(uint *)(param_1 + 3)` (D:2007, out cursor) =
  byte 0x18 = E:2566 @2f68 `str w13,[x19,#0x18]` ✓; `param_1[2]`
  (D:1942, out base) = byte 0x10 = AppendStream's
  `*(long *)(param_1 + 0x10)` (D:2303/2308) ✓.

### 1.2 Sole writer: prologue const store, never modified after

- E:64-66 @0f64-0f6c: `mov w8,#0x156c; movk w8,#0x2,LSL#16`
  (= 0x2156c); E:56-line E:66 `str w8,[sp,#0x68]`.
  sp+0x68 = state+0x30 (state = sp+0x38 per call sites E:1927
  @2ca8 / E:1940 @2cdc `add x0,sp,#0x38`) ✓.
- full-enclist grep: `[x19,#0x30]` occurs exactly ONCE (the gate
  load E:2520); `[sp,#0x68]` stores exactly ONCE (E:66); no
  `[x0,#0x30]` store between `add x0,sp,#0x38` and either `bl
  Flush` (E:1927-1932, E:1940-1942 — only w1-add + reg saves).
  AppendStream touches +0x10/+0x18/+0x1c/+0x20/+0x28 only
  (D:2294-2327). ⇒ write-once const.
- meaning: 0x2156c = lane/scratch-buffer capacity (G:48 scratch
  layout; D:201 init). corroborates GHIDRAENC E17 (G:68 "DEAD
  GATE ... lane-size field, constant 0x2156c — written once,
  never modified") — re-derived here first-hand from E/D before
  consulting G:68.
- 26.5 mirror: const mov/movk 265-E:52-53 @1bbe4-1bbe8, store
  265-E:62 @1bc0c `str w8,[sp,#0x68]` (same opcode e86b00b9),
  gate 265-E:2535-2537 @1dbec-1dbf4
  `ldr w10,[x19,#0x30]; cmp #0x100; b.cs`. identical.

### 1.3 Gate always-false; @2f38 live ONLY via back-edges

- `cmp w11,#0x100` + `b.cs @3020`: carry set iff w11 >= 0x100
  (unsigned). w11 = 0x2156c always ⇒ b.cs ALWAYS taken ⇒
  fall-through @2f38 (LAB_25d2a2f38, D:1998 direct/stored path)
  unreachable from the gate. the `<0x100` disjunct is dead —
  legacy/small-buffer guard for a size that is now fixed.
- @2f38 stays LIVE via two back-edges (full-enclist `2a2f38`
  xref grep): E:2934 @35a0 `b @2f38` (unconditional; B-rec
  E:3062) and E:2990/2993 @3680 `b.eq` / @368c `b.le` (B-recs
  E:3069-3070) = D:2186-2187 `complen >= rawlen (or cap-fail)
  → goto LAB_25d2a2f38`. net: stored blocks arise ONLY from
  the complen>=rawlen fallback (which rewinds the out cursor
  at D:2004-2007 then memcpys raw), never from the gate.
- else-branch lane scale is const: uVar22 = (0x2156c-0x20)>>3
  = 0x2154c>>3 = 0x42A9 = 17065 (D:2032-2033); iVar31 =
  0x42A9-0x10 = 0x4299 = 17049 (D:2034). multiplies
  _DAT_25d300370 {0,1,2,3} (D:2035-2038). (E4: G:69's 0x42ac
  is an arithmetic slip.)

### 1.4 P1 close statement

- struct slot identity RESOLVED: state+0x30 = lane-buffer
  capacity, write-once 0x2156c. no live Flush call needed;
  transcript-closable and now closed. porters: hard-code the
  gate false (or keep the compare — same result), keep @2f38
  emission as the complen>=rawlen target, hard-code lane
  scale 0x42A9.

## 2. O2-CLOSED: litpos +2 is uniform, dead, compiler artifact

### 2.1 Value-flow CORRECTION (E2): uniform litpos += litrun + 2

- len0: @2e18 subs → b.eq @2e5c (E:2447-2448); w8 still =
  entry litpos (loaded E:2445 @2df8, untouched between) →
  @2e5c `add w8,#0x2` (E:2458) → str [x19,#0xd8] (E:2459).
  net: +0+2 ✓ (D:1866-1867).
- len1: @2e2c-2e30 litpos+1 store (E:2452-2454; D:1872), byte
  copy + litcount+1 + budget-1 (E:2455-2456 @2e34-2e54),
  @2e58 reload w8 = entry+1 (E:2457; D:1878), FALLS THROUGH
  @2e5c add#2 → str. net: +1+2 = +3 = litrun(1)+2. (R1's
  "+1 only" missed the fall-through.)
- len≥2: D:1899 `litpos += litrun + 2` (own add; b.ne @2fb0
  E:2450).
- shared epilogue @2e5c-2e60 (E:2458-2459) serves len0
  (branch-in) + len1 (fall-through); token = litrun<<6
  follows at @2e64 (E:2460; D:1868).

### 2.2 Deadness proof (first-hand, decomp-range greps)

- D:1880-1935: only litpos/block_end refs are D:1899 (write)
  and D:1935 `block_end(0xd4) = litpos(0x1b) + (budget-1|0)`
  (read litpos, write block_end; asm E:2461-2467 @2e88-2ea8
  incl. the max(tok,lenextra)>0x3fff → 0 csel).
- D:1936-2062: ZERO reads of 0x1b/0xd4/0xd8 (only reset
  writes D:2024-2025 + one unrelated auStack_148 local).
- D:2062-2200 (AppendStream calls, bitpack, complen check):
  ZERO refs to 0x1b/0xd4/0xd8.
- reset D:2023-2025 unconditionally overwrites litpos =
  param_2, block_end = budget+param_2 before return on BOTH
  success paths (stored-ok falls in D:2011; compressed-ok
  `goto LAB_35b0` D:2198). enc_buffer's post-Flush litpos/
  budget/block-end reads (e.g. L0 stub E:474-475 @15f4-15f8,
  loop guards E:280/467) all see reset values (same slots:
  sp+0x110 = state+0xd8, sp+0x104 = state+0xcc,
  sp+0x10c = state+0xd4).
- gate-fail path (D:1941 false → return -1, no reset):
  enc_buffer's fallback (E:1949-1972 @2d00, stored-whole-
  input) reads src/srclen/outcap only — no state reads.
- ⇒ the +2-adjusted litpos feeds ONLY D:1935, whose result
  is never read before overwrite ⇒ +2 stores are DEAD.

### 2.3 O2 close statement

- rationale RESOLVED as dead computation (compiler artifact
  of a block_end estimate that reset always overwrites; the
  +2's origin — e.g. stale epilogue from an earlier litpos
  convention — is unrecoverable but also unobservable).
  transcript-closable and now closed. porters: replicate
  `litpos += litrun + 2` exactly (harmless), or omit the +2
  (unobservable either way — outputs identical since reset
  overwrites before any read).

## 3. STILL-OPEN (3)

### O1. l0-G3 budget-0x28 floor — RATIONALE only (unchanged)

- value flow closed (R1): D:491-494 `if (budget < 0x28 ||
  0x3fff < maxcount) contribution = 0` (mid-stream flush
  arg); asm E12 `cmp #0x27 @2c98`.
- mechanism note (this run, D:1858-1859 + D:2013-2016):
  contribution-0 ⇒ param_2 = litpos ⇒ empty trailing-lit;
  reset still doubles budget (min 2·old, 0xf3f0), so repeated
  sub-0x28 flushes ratchet budget up until the floor passes —
  floor + doubling = amortized progress, never stuck.
- open: WHY 40 specifically. transcript-exhausted: no intent
  evidence in any transcript (no comments, no only-other-40
  use — the 40-gate matchlen is a different site/unit per
  R1). needs: design intent (unrecoverable) — no behavioral
  uncertainty. replicate the value.

### O3. emit-G5 Huffman payload — needs FRESH GHIDRA DUMP

- confirmed absent: transcript holds exactly 4 DECOMPs
  (scratch/buffer/Flush/Append — `grep DECOMP` D:1/35/1765/
  2276); _HuffmanBufferEncodeIO @25d2a37a0 (872B) is
  IMPORTED (present in Ghidra project image, never dumped;
  inventory-270:19/554-557) with zero body lines anywhere
  in ghidraenc/. 26.5 mirror @0001e384 likewise IMPORTED
  (inventory-265:521).
- needs: decompile+list dump of _HuffmanBufferEncodeIO
  (and _HuffmanCreateTreeWithCounts @25d2a3c88 /
  _HuffmanBufferEncodeWithLenghts @25d2a429c for the full
  payload path) from the EXISTING Ghidra project (dylib
  SHAs + acq notes G:§1; dump scripts under tmp/ghidraenc/
  scripts/ + tmp/ghidraprep/) — a re-run/dump nobody on
  this box can do (no project/dylib on hand). encoder-side
  contracts (modes/counts/10B header, emit-R1 §2)
  unaffected. transcript-UNCLOSABLE; stays open.

### O4. emit-G7 unreachable tokens / decoder — needs FRESH GHIDRA DUMP

- confirmed absent: _msh_decode_buffer @25d29ffac (3612B) +
  _MshDecoderFetchStream @25d2a0dc8 (224B, calls
  _HuffmanBufferDecodeIO @25d2a4d74) IMPORTED, never dumped
  (inventory-270:13-14/23-24/544); no decoder body lines in
  any transcript. 26.5 Pal mirrors exist, also IMPORTED
  (inventory-265:146-148/515-517: _pal_decode_buffer
  @0001ac50 3584B, _PalDecoderFetchStream @0001ba50).
- needs: decoder decompile from the existing Ghidra project
  (same unavailable re-run as O3). transcript-UNCLOSABLE;
  stays open.

## 4. Carried closes (R1 C1-C21, not re-derived)

- C1 transcript-triple-verified (19-diff11 TOTAL_HARD_
  DIVERGENCES = 0); C2 26.5 = 27.0 semantically; C3 hash
  upper movks; C4 take/rep-bypass lines; C5 probe ldrs;
  C6 x6 = sp+0xb8; C7 init words all-ones; C8 L9 asm legs;
  C9 rep len≥2 structural; C10 no window escape; C11
  maxDistance bytes; C12 take bodies op-identical; C13
  L1/L5 trust; C14 L1 emit asm leg; C15 x3 real loads +
  L0 varflow; C16 stage-C + 7B bodies; C17 dispatch;
  C18 L9-main paths; C19 lazy-R2 supersedes R1; C20 budget
  interplay mechanism; C21 L0 resume derived. full cites
  in ghidra-gaps-R1.md §1. E2/E3 narrow two R1 value
  claims (O2-len1, P1-slot); no carried close overturned.

## 5. Notes for porters (supersedes R1 §4 where noted)

- stored-gate: hard-code FALSE (state+0x30 ≡ 0x2156c const,
  gate `<0x100` never taken). keep the @2f38 emission block
  ONLY as the complen>=rawlen back-edge target (D:2186-2187;
  E:2990/2993 + E:2934). lane scale const 0x42A9 (E4:
  not G:69's 0x42ac). (supersedes R1 "opaque magnitude"
  advice.)
- trailing-lit: `litpos += litrun + 2` uniformly (len0/len1/
  len≥2 — len1 totals +3, E2). the +2 is dead (overwritten
  by reset before any read, §2.2): replicate for fidelity
  or omit; outputs identical.
- O1 floor: replicate `budget < 0x28 → contribution 0`
  exactly (progress via budget doubling, §3-O1).
- rest per R1 §4: init words all-ones; x6 lifecycle;
  26.5 = 27.0; literals Append count is a real load.
