# REP3SRC — why encoder rep slot 3 is never used (source-finder probe)
Style: terse fragments. TARGET = msh270.dylib (own extraction, TARGETS-own.md). Addrs = file VMA unless noted.

## VERDICT (task e)
- Encoder buffer = **4 slots, fully maintained** (init/MTF/shift/save/restore all 4-wide). Candidate search = **slots 0-2 ONLY** (3 hardcoded checks, unrolled, no loop). Slot3 = write-maintained, never selected. Class: **4-slot-unused**, NOT 3-slot.
- Exact mechanism: rep2-miss falls DIRECTLY to hash lookup. No 4th check exists (0 slot3-loads in 99121 sim instrs + 103667 host instrs). sel=-3 never produced (29 updates observed: sel4 x21/sel0 x4/sel1 x1/sel2 x1/sel3 x0). Update machinery is sel3-CAPABLE (x6[7] + shift window fit) but unreachable.
- Port-harness: encoder MAY use 3 slots (slot3 provably output-neutral: value never selected, never leaks to bitstream; bulk reads only move it to discarded temp/save). 4 slots = safest (zero-divergence, cheap). RECOMMEND 4. Decoder MUST implement 4 (accepts sel3, MTF-4 uniform; interop with sel3-bearing streams).

## (a) Encoder rep-buffer = 4 entries (msh270)
- Base x6 = sp+0xb8 (0x25d2a10bc add x6,x19,#0x80; x19 = sp+0x38). u32 array x6[0..8].
- Slots: [4] rep0 @sp+0xc8; [5] rep1 @sp+0xcc; [6] rep2 @sp+0xd0; [7] rep3 @sp+0xd4; [8] temp/sel @sp+0xd8. [0..3] aux @sp+0xb8 (const {1,1,1,1}).
- Init (0x25d2a0fe0): adrp x10,0x25d300000 (9000030a); add x10,#0x380 (910e014a); ldp q0,q1,[x10] (ad400540); stur q0,[sp,#0xb8] (3c8b83e0); stur q1,[sp,#0xc8] (3c8c83e1) = recent[4] := *0x25d300390 = {1,1,1,1} (const-parse.txt); str w9=1,[sp,#0xd8] (b900dbe9).
- Update x3 sites (L1 0x25d2a137c / L5 0x25d2a1738 / L9 0x25d2a24b8), identical shape, L5 bytes: cmp w21,#0 (710002bf); mov w8,#4 (52800088); csneg w26,w8,w21,gt (5a95c51a) [= gt?Rn:-Rm: new->4, rep0/1/2->0/1/2]; str w21,[sp,#0xd8] (b900dbf5); add w8,w26,#4 (11001348); ldr w8,[x6,w8,uxtw#2] (b86858c8) [= matched dist: self for rep, temp for new]; add x9,x6,w26,uxtw#2 (8b3a48c9); ldr q0,[x9] (3dc00120); stur q0,[x9,#4] (3c804120) [16B MTF shift]; str w8,[sp,#0xc8] (rep0 := d).
- MTF-4 live proof (run1 UPD#5/S3W#5): before [3840,292,2816,1152,1], after shift [3840,3840,292,2816,1152]: rep3 := old rep2. rep2 into slot3 observed.
- rz-ghidra used for structure hypotheses (enc-pdg.txt, tmp-only); every claim above re-grounded in disasm bytes (R3.39 hypothesis rule).

## (b) Candidate search = 3 unrolled checks, NO loop, NO bound constant (msh270 + host)
- Sweep: NO cmp #2/#3 in _msh_encode_buffer (1983-line disasm; only small cmp = level dispatch 0x25d2a1108 cmp w5,#4). Bound = structural (fallthrough), not a constant.
- L1 (rep0-only): 0x25d2a1210 ldr w8,[sp,#0xc8] (b940cbe8); sub w9; mov w8; ldrh/ldrh 2B prefix (0x25d2a1218-20); miss -> hash. Host mirror: 0x19631053c (dis4).
- L5 (x3): rep0 0x25d2a1610 ldr [sp,#0xc8] (b940cbe8...e9031c2a 8a4a7cb8), tst #0xffff 2B prefix (0x25d2a1628), hit -> count-from-2; rep1 0x25d2a1630 ldr [sp,#0xcc] (b940cfe8), 4B cmp (0x25d2a163c), hit -> count-from-4; rep2 0x25d2a16d4 ldr [sp,#0xd0] (b940d3e8), 4B cmp (0x25d2a16e0), hit -> count-from-4, MISS -> 0x25d2a17a8 HASH (no 4th check). Host mirror: edd0/edf0/ee94, miss -> ef6c (dis1).
- L9 (x3): rep0 0x25d2a2394 / rep1 0x25d2a23b4 / rep2 0x25d2a2458 (same opcodes, ev-enc-rep.txt E5). Host: fb68/fb88/fc2c.
- Lazy +1/+2 paths re-check rep0 ONLY (sim 0x25d2a1bd8/0x25d2a295c/0x25d2a2c28; host f3ac/10140/1042c): rep0-loads total 6+6, rep1-loads 2+2, rep2-loads 2+2 (msh frames).
- Exhaustive: ldr [sp,#0xd4] (mask 0xFFFFFFE0 == 0xB940D7E0): sim 0/99121, host 0/103667. sel3 (w21=-3, w26/28=3) never observed (29 updates, 5 inputs, 4 levels).
- sel encodings (live): w21 = 0 (rep0), -1 (rep1), -2 (rep2), d>0 (new). w28/w26 = 0/1/2/4 (csneg correct semantics gt?Rn:-Rm, NZCV-verified run10).

## (c) Decoder = 4 slots, uniform (msh270 + own behavior proof)
- Base x17 = sp+0x90 (0x25d2a0394 add x17,sp,#0x90, 910243f1). Slots rep0-3 @sp+0xa0/0xa4/0xa8/0xac (x17[4..7]).
- Init: 0x25d2a0010 ldp q0,q1,[0x25d300318] (ad400500); 0x25d2a0014 stp [sp,#0x90] (ad0487e0) = 8x u32 1 (const-decinit.txt; const unattributed).
- rep_index: 0x25d2a0948 ubfx w8,w12,#3,#2 (53031188), full 0-3, NO clamp/compare (only cmps nearby: flag + 2x #0xff escapes).
- sel: 0x25d2a0950 csel w8,w8,w3,eq (1a830108; w3=4 @0x25d2a0398, 52800083).
- MTF: 0x25d2a09a0 add x8,x17,w8,uxtw#2 (8b284a28); 0x25d2a09a4 ldr w23,[x8,#0x10] (b9401117) [sel3 -> rep3@0xac READ]; 0x25d2a09a8/9ac ldr/stur q0 (3dc00100/3c804100) [16B shift incl slot3]; 0x25d2a09b0 str w23,[sp,#0xa0] (b900a3f7) [rep0 := d]. sel3 path = uniform, no special-casing.
- Own accept proof: S3.13 27B vector (docs/02) token 0x07 -> 0x1F (rep3): both decode to IDENTICAL 16777216 x 'A' (cmp IDENTICAL-16M, run log).

## (d) Dynamics (own harness probe + lldb; transcripts lldb-run*.txt)
- Watchpoints on slot3 (sp+0xd4) + slot2 control (sp+0xd0), 14 runs, 4 levels, 6 inputs. Stop-pc = accessor+4 (verified).
- slot3 WRITE pcs: init stur (L0 runs), new-shift stur q0 (host 0x19630ef14 L5 / 0x19630fca8 L9; 1 per new-update), Flush-restore stp q0/q1 (0x196310c28, incl L0/rand), malloc noise (2/run, post-encode aliasing, module-attributed).
- slot3 READ pcs: new-shift ldr q0 (same addrs; rep1/rep2/rep0 shifts EXCLUDE slot3 by window), Flush-save ldp q1/q0 (0x196311360; sim 0x25d2a36b8 ldp q1,q0,[x19,#0x80] + 0x25d2a36bc stur q0,[x19,#0xb4]), malloc noise.
- NEVER: selective candidate read (no rep-check pc in s3r set across 14 runs; rep checks verified present via s2r control: 649/650/1216/289/2/0 = rep2-check counts by input).
- s2r positive control fires every match-evaluating run (L5 ee98 / L9 fc30 / counts scale with positions).
- rep1/rep2 LIVE (run10 rep3trig): UPD#4 w21=-1 w28=1 (rep1, d=640=recent[1]); UPD#5 w21=-2 w28=2 (rep2, d=256=recent[2]); MTF evolution exact.
- rep0 dirty-recent LIVE (run9 repchain): UPD#2/3 w21=0 w28=0, rep0=256 INTACT after (no corruption).
- Outputs under lldb byte-identical to clean 5/5 (repchain/rot/run10k/rot1/rep3trig): no perturbation.
- Caveats: (1) 1/3 silent-watchpoint runs partial delivery (run2 s2r=93 vs 649/650) + one spurious S3R (run2 #1, absent 4 other runs): use pc-sets, not abs counts. (2) run1 s3r void (same-addr wp overlap invalidates: wp id 0). Reran correctly (modes r/w split).

## Port-harness implications (task e, detail)
- MUST decoder implement 4? YES. sel3 decodes via uniform path (proven); Apple accepts sel3 (proven); a 3-slot decoder breaks on sel3-bearing (hand-crafted/future) streams. Keys: recent[4] init {1,1,1,1}; ubfx-equivalent (tok>>3)&3; MTF-4 (shift idx..idx+3, rep0 := d).
- MUST port encoder implement 3 slots? NO (either works): 4 = exact (recommended, zero-divergence); 3 = output-identical (slot3 unobservable: never selected; bulk reads feed only discarded temp/save; save/restore round-trip preserves but never selects). If 3: keep MTF-3 + save/restore-3; outputs identical on ALL inputs (no path conditions on slot3: proven by exhaustive load scan + s3r pc-set).
- WHY 3 checks (opinion, marked): cost/benefit (4th check rarely wins; rep3 distance usually re-found as new or not worth the probe). No dead-code remnants (0 slot3-loads anywhere). Could also be inherited LZMA-ism (rep0-2 fast path + hash) - SPECULATION.

## Self-corrections (audit trail)
- C1: csneg semantics were modeled inverted (gt?-Rm:Rn); TRUE: gt?Rn:-Rm. All "paradox" evidence now coherent (fresh flags everywhere; branch scan: no cmp-skips, no indirect br). NZCV-verified.
- C2: CKPT3 "Flush never reads slot3" was prologue-only; CORRECTED: Flush block-save (ldp) reads + restore (stp) writes slot3, both builds.
- C3: run1 s3r void (wp overlap); run2 partial delivery + 1 spurious hit: documented, mitigated, rerun.

## Evidence index (all under tmp/rep3src/)
TARGETS-own.md, CKPT2/3/4, enc-dis.txt, dec-dis.txt, flush-dis.txt, enc-pdg.txt (tmp-only decomp), ev-enc-rep.txt, ev-dec-rep.txt, const-*.txt, probe.c, probe, lldb_rep3.py, lldb-run1..14.txt, lldb-dis1..4.txt, lldb-map.txt, inputs (*.bin, s313*.lz), host-text.bin, msh270.dylib, pal265.dylib.

## Unresolved
- U1 (measurement): lldb silent-watchpoint partial delivery 1/3 runs + 1 spurious S3R; mechanism unknown; mitigated via pc-sets + repeats + static-exhaustive.
- U2 (scope): Pal (26.5) structure not re-verified (host+sim27 agree; rename-only assumed per docs).
- U3 (design): WHY 3 checks (no rationale in binary; no remnants). Performance tradeoff = speculation.
- U4 (static): host L0 region not disassembled (behaviorally inert: upd=csn=s2r=0, entry-armed run14).
- U5 (sibling-context, NOT verified here): black-box "60+ cells 0 emits" claim accepted as background; my runs add sel3 x0/29 updates + no-check-instruction proof (independent).
