# rep3src CHECKPOINT 2 — encoder static (msh270)
Style: terse fragments. All addrs = file VMA (cache slid).

## Entry / dispatch
- _msh_encode_buffer 0x25d2a0edc +0x1ee4. prologue: sub sp,#0x180; x19=sp+0x38; x6=x19+0x80=sp+0xb8 (recent-array base)
- 0x25d2a10fc: pos+9 vs len (9B lookahead gate, b.hi tail)
- level dispatch: 0x25d2a1108 cmp w5,#4 (LEVEL, not rep!); 0→0x718; 1→0x334; 5→0x72c; 9→0x14b8; else reject

## Recent-distance buffer (task a, static part)
- base x6 = sp+0xb8. slots: [4]=sp+0xc8 rep0; [5]=sp+0xcc rep1; [6]=sp+0xd0 rep2; [7]=sp+0xd4 rep3; [8]=sp+0xd8 sel-temp
- init: stur q1,[sp,#0xc8] (16B, line 76, addr 0x25d2a0ff0) + str w9=1,[sp,#0xd8]
- q1 loaded from consts *0x25d300390 (rep0/1) + *0x25d300398 (rep2/3) per decomp; CONST BYTES PENDING (dump next)
- size: 4 u32 slots in memory. slot3 (sp+0xd4): ZERO refs in whole fn (no ldr, no str). VERIFY via grep (done: 0 refs).

## Rep-candidate checks (task b, static part) — UNROLLED x3, no loop, no bound constant
- L1 path: ONE check (rep0): 0x25d2a1210 ldr w8,[sp,#0xc8]; sub pos-rep0; 4B? prefix; miss→hash. (rep0-only at L1)
- L5 path: THREE checks:
  - rep0: 0x25d2a1610 ldr w8,[sp,#0xc8]; 0x25d2a1628 tst #0xffff (2B prefix); hit→0x25d2a168c (count from 2)
  - rep1: 0x25d2a1630 ldr w8,[sp,#0xcc]; 0x25d2a163c cmp w10,w11 (4B prefix); hit→0x25d2a1644 (count from 4)
  - rep2: 0x25d2a16d4 ldr w8,[sp,#0xd0]; 0x25d2a16e0 cmp (4B); hit→0x25d2a16e8 (count from 4); MISS→0x25d2a17a8 HASH (no 4th check)
- L9 path: THREE checks (same shape):
  - rep0: 0x25d2a2394 ldr [sp,#0xc8]; rep1: 0x25d2a23b4 ldr [sp,#0xcc]; rep2: 0x25d2a2458 ldr [sp,#0xd0]; miss→hash
- sel encodings: w21 = 0 (rep0), -1 (rep1), -2 (rep2); new-dist w21 = distance d>0 (0x25d2a1b5c sub w21,w28,w11)
- NO cmp #2/#3 anywhere in fn (sweep done). Bound is structural (3rd miss→hash), not a constant.

## MTF update (3 identical sites) — STATIC PARADOX OPEN, dynamics will resolve
- L1: 0x25d2a137c; L5: 0x25d2a1738; L9: 0x25d2a24b8 (sel in w19 at L9)
- shape (L5, bytes verified): cmp w21,#0 (710002bf); mov w8,#4 (52800088); csneg w26,w8,w21,gt (5a95c51a);
  str w21,[sp,#0xd8] (b900dbf5); add w8,w26,#4 (11001348); ldr w8,[x6,w8,uxtw#2] (b86858c8);
  add x9,x6,w26,uxtw#2 (8b3a48c9); ldr q0,[x9] (3dc00120); stur q0,[x9,#4] (3c804120); str w8,[sp,#0xc8]
- token emit uses w26<<3 (0x25d2a1a68): w26 must be 0/1/2/4, but csneg yields 4-or-negative → STATIC MODEL INCOMPLETE.
  Suspect: dynamics (w21 values at update) differ from static read. RESOLVE via lldb, not more staring.
- shift writes 16B @x9+4: IF x9=sp+0xc8 (w26=4) covers rep1/rep2/rep3(sic 0xd4!)/temp → slot3 WRITTEN by shift.
  Confirm dynamically (watchpoint).

## Next
1. const dump 0x25d300380-0x25d3003a4 (init vals + owning syms)
2. decoder static (task c)
3. own harness + lldb (task d) + own decoder-rep3-accept check via S3.13 vector
