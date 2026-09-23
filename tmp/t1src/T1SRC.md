# T1SRC — T1 budget-cut + tail-rule SOURCE identity (host Msh27 + sim Pal26.5)

- utc: 2026-09-17. own harness t1src.c (own xorshift seed C0FFEE, alpha64). no commits.
- wall: KICKOFF + 03full + 02:1-1001 + 10§10.2-one-window + T1TRIG.md only. Apple TEXT only.
- targets: host27 libcompression __text [0x1963037c0,0x196368b8c) (__text-file +0x7c0; B0=msh_encode_buffer file+0xBB40, F0=MshEncoderFlush file+0xDA9C); sim26.5 Pal arm64 (fileoff==vmaddr).

## census (addr + bytes + fn + disasm)
B0 = msh_encode_buffer:
- INIT +300 `09 00 88 52` mov w9,#0x4000; +304 str [sp,#0x10C]=stop; +308 `00 24 02 0f` movi.2s; +312 `e0 83 00 fd` str d0,[sp,#0x100] -> budget=rem=0x4000 (lanes!). (Pal: 0x1bc58/1bcd0/1bc5c/1bce4 same bytes mod Rd.)
- L5 SPEND +1056 sub#1(lit1), +1412 sub w24(litN), +1536 sub#5(newdist), +1604 sub#1, +1648 sub#4, +1716 sub#1, +1760 sub#4, +1820 sub#1(tok).
- RECOMP Betty: L5 +1812, L9 +5288, L1 +7608 — 48B IDENTICAL: `e9 07 41 b9 e8 13 41 b9 29 05 00 51 ea 9b 40 b9 eb 8b 40 b9 5f 01 0b 6b 4a 81 8b 1a 5f 11 40 71 2a 31 9f 1a 4a 01 08 0b e9 07 01 b9 ea 0f 01 b9` = ldr rem,ldr lit,sub#1,max(tok,len),cmp 0x4000,csel,stop=lit+gate,str,str. (Pal 0x1c230/0x1c708/0x1d488 byte-identical.)
- LOOP-CHECK (budget-cut branch): L5 +2520 `89 27 00 11 9f 03 0a 6b 22 31 43 7a` +2532 b.ls->+656; L9 +6444 b.ls->+4136; L1 +7660 b.ls->+6652; L0 +632 pos=lit+rem straight to CUT. semantic: loop iff pos<stop && pos+9<=size.
- CUTHEAD +7676 `3f 01 03 6b a8 03 00 54 ... 5f 9d 00 71 0b 00 88 52 22 c1 4b 7a 49 31 9f 1a ... 21 01 08 0b`: cmp p9,size; b.hi FINAL+7796 (TAIL-COMPARE); max; cmp rem,#0x27; ccmp gt; csel; end=C=lit+gate; bl Flush +7740; tbz ok -> block-top +568.
- FINAL +7796: Flush(ctx,size). L0 +632..+648.
F0 = MshEncoderFlush:
- terminator +60..+244 (token=min(run,3)<<6, rem-=run/len/tok, caps-gate +232).
- scratch-gate +260..+292: sum/16>0xF40 -> w0=-1 (`1f 01 3d 71` @+288, unique in TEXT).
- size-fallback: raw<=enc -> RAW path.
- DOUBLE+CAP +2284 `08 7e 9e 52` mov w8,#0xF3F0; +2288..+2300 lsl/min; +2304..+2332 reset counts, budget=rem=new, stop/blkstart/lit. (Pal 0x1dc48..0x1dc78.)

## est-enc cost model (exact, gate-trajectory proven)
- charged per token: run + lenbytes(1, or 1+4 if extra>=255) + 1 + (5 iff new-dist). first input byte FREE. e.g. L5split t2: 922+5+1+5=933 = rem delta; 39-token sum closes to the byte (loop 16341 + term 45 + first-free adj).
- L5 emits len-3 new-dist matches on random (w27=3 x36, =4 x3): short-match burn confirmed.

## T1 law (16/16 dynamic: 4 adjacent + 12 seeds)
- SPLIT iff size-pos_exit >= 9 (b.hi +7680). C = lit + (rem if rem>39 && max<0x4000 else 0).
- T(n-C) = 9 + (pos_exit - C). overshoot>=0 (no-match skip or last-token advance).
- rem39 FAIL (->C=lit) 5/12 seeds (rem 10..34); caps FAIL never hit (static-only).
- MY adjacents: L5 16200/16201 C16192 rem43 T9 ov0; L1 16402/16403 C16385 rem16384 T18 ov9 (zero-match parse, ZERO loop tokens).
- T1TRIG cross-check: their R64L5 T10 = ov1; A128 T24 = ov15; L0 T9 (pos=stop exact). consistent, no conflict.

## verdict
- T1-trigger source = loop-check b.ls (budget-cut) + CUTHEAD b.hi (tail-compare) + rem39/caps end-gate, all in msh_encode_buffer; budget doubling/cap in MshEncoderFlush tail. T is NOT a constant: T=9+overshoot.
- what T "is": 9 = hash lookahead floor (loop needs pos+9<=size); overshoot = pos_exit-C (parse granularity past stop).

## port-harness MUSTs
1. stop=lit+rem recompute AFTER every token; freeze stop on no-match steps (no spend, no recompute).
2. loop cond = pos<stop AND pos+9<=size (BOTH, ccmp order matters for flags but any equiv ok).
3. cut: pos+9>size -> FINAL end=size; else end=lit+(rem>39&&caps?rem:0); C==lit legal (re-parse overlap as literals).
4. no-match advance pos += 1+(pos-lit)/256 (skip shapes overshoot -> T).
5. spend exactly run+len+1+5*newdist; first byte free; term token min(run,3)<<6|0x00 (rep0/len2).
6. flush: scratch (sum/16>0xF40 -> fail), size-fallback (raw<=enc -> raw), budget min(2B,0xF3F0), counts reset.
7. byte-identity needs exact match-finder + lazy + skip + tie-breaks (opaque here) — budget/tail alone only frame blocks.

## unresolved
- U1: caps-gate FAIL side (max>=0x4000) never hit dynamically (needs 16K-token block; L5/L9 random max ~100s). static-only.
- U2: 39-gate rationale (why 39): fits terminator-cost theory loosely; exact derivation open. behavior nailed both sides.
- U3: lazy/short-match finder internals (how len-3 newdist found) — out of T1 scope, matters for byte-identity.
- U4: L9 dynamic (sites static-identical; no lldb run — task asked L1+L5).
- U5: Pal26.5 vs Msh27 layout deltas (level order L1/L5/L9 vs L5/L9/L1; regalloc) — cosmetic, all T1 bytes identical.

## files (this dir): CKPT1..6, T1SRC.md, decompile.txt, t1src.c/t1src, pal_*.dis, site-bytes.txt, host-bytes.log, lldb-step*.log, run_L*.log/txt, run_cut_*.log, seed-sweep.log, genruns.py, parse_*.py, memdump.py, lldb_scan*.py, dbg*.log.
