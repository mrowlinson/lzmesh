# rep3src CHECKPOINT 4 — dynamics (host arm64e, own harness+lldb)
Style: terse fragments. Host base 0x1963037c0 (stable all runs). Watchpoint stop-pc = accessor+4 (ARM skew).

## Method
- probe.c (own): enc/dec/gen/s313. inputs: rot(9472B,5-chunk), run10k, abab(20KB), rand20k, repchain(960B), rep3trig(2240B).
- lldb_rep3.py: sig-mapped bps (host layout differs from sim; rep0-check 16B sig x2: off 0xb610 L5, 0xc3a8 L9).
- slot3 = encode-frame sp+0xd4 (frame sp 0x16fdfe810 ALL runs); armed via rep0-hit, later via entry+0 (off 0xB380, prologue-verified).
- 1 watchpoint per addr per run (same-addr overlap INVALIDATES: run1 s3r void).
- outputs under lldb BYTE-IDENTICAL to clean (5/5: repchain/rot/run10k/rot1/rep3trig) -> no perturbation.

## Counts (authoritative pcs; absolute counts: 1/3 runs lossy, see caveat)
| run | input lvl mode | s3r pcs | s3w pcs | s2r | upd (sels) |
| 1 | rot5 w | void | 8 shift+2 malloc | 650 | 8 new |
| 2 | rot5 r | 8 shift+1 SPUR+1 Flush+2 malloc | - | 93* drops | 8 new |
| 3 | run10k5 r | 1 Flush+2 malloc | - | 0 | 1 rep0 |
| 4 | rot5 r | 8 shift+1 Flush+2 malloc | - | 649 | 8 new |
| 5 | rot1 r | VOID unarmed | - | 0 | 5 new (L1 site) |
| 6/7 | run10k5 r | 1 Flush+2 malloc | - | 0 | 1 rep0 (token 0x07 OUTPUT) |
| 8 | abab5 r | 1 shift+1 Flush+2 malloc | - | 2 | 1 new d=2 |
| 9 | repchain5 r | 1 shift+1 Flush+2 malloc | - | 289 | new+rep0+rep0 (rep0 recent INTACT) |
| 10 | rep3trig5 r | 3 shift+1 Flush+2 malloc | - | 289 | 3 new+rep1+rep2 (sel1/sel2 LIVE) |
| 11 | rot9 r | 8 shift+1 Flush+1 malloc | - | 649 | 8 new (L9 site) |
| 12 | rot0 r | VOID unarmed | - | 0 | 0 |
| 13 | rand5 w | - | 2 restore+2 malloc | 1216 | 0 |
| 14 | rot0 w | - | 2 init+1 restore+2 malloc | 0 | 0 (ENTRY-armed OK) |
SPUR = run2 S3R#1 (single ee94 event, absent runs 4/9/10/11: HW/wp glitch, documented).
Caveat: run2 s2r=93 vs 649/650 (same input): lldb silent-callback delivery occasionally lossy. pc-sets stable; use presence, not abs counts.

## Sel values (all runs): sel4 x29, sel0 x4, sel1 x1, sel2 x1, sel3 x0. w21=-3 NEVER produced.

## csneg semantics self-correction (was: paradox; now: resolved)
- L5: cmp w21,#0; mov w8,#4; csneg w28,w8,w21,gt. TRUTH: csneg = gt ? Rn : -Rm (negate on FALSE branch).
- new (w21=d>0, gt TRUE): w28 = w8 = 4. rep0 (0,FALSE): 0. rep1 (-1,FALSE): 1. rep2 (FALSE): 2.
- NZCV-verified run10 (CMP#n/CSN#n pairs). Branch scan: NO entries skip cmp/csneg; NO indirect br in range.
- Update formula (sel s): w8 = x6[s+4] (matched dist: self-read for rep, temp for new); shift x6[s..s+3]->[s+1..s+4]; rep0 := w8. sel3 WOULD work (x6[7], shift [3..6]->[4..7]) - machinery 4-complete.

## slot3 lifecycle (proven)
- WRITE: init stur q1 (16B {1,1,1,1}); new-shift stur q0 (16B, old rep2 -> slot3); Flush-restore stp q0/q1 (32B).
- READ: new-shift ldr q0 (16B); Flush-save ldp q1/q0 (32B). malloc noise post-encode (aliased stack).
- NEVER: selective/cache-candidate read. No ldr [sp,#0xd0+4] exists: host __text 0 hits / 103667 instrs; sim __text 0 hits / 99121 instrs.
