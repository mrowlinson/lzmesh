# CHECKPOINT-3 — triage + TOP-1 decompile verdict
## (b) Triage: all 6 maxDistance sites match-take-path. Zero OUT.
Shared idiom (inlined MshFilterMatch): len=len(candidate); idx=min(len,6);
bound=maxDistance[idx]; d=cur-cand; TAKE iff d<bound (unsigned b.hs/b.lo).
- Pair A (fresh-hash path): S1 0x18b0 + S2 0x1b50 → shared cmp @0x1b60
  (cmp w21,w9; b.hs reject@0x1d2c; cbz w8 reject). Pre-lazy (39/#0x27, clz-cost, 4x/+4 below).
- Pair B (second-hash path): S3 0x2630 + S4 0x28d0 → shared cmp @0x28e0
  (cmp w19,w9; b.hs reject@0x2c58; cbz w8 reject). Same lazy prelude.
- S5 0x2af4 (+1/+2 chooser): cmp w10,w12 @0x2b04; b.lo take@0x2bec else skip@0x2c24.
- S6 0x2bd4 (+1/+2 chooser): cmp w10,w11 @0x2be4; b.hs skip@0x2c24; cbz w21 skip; else take@0x2bec.
E1-E4 immediate hits all OUT (scratch/align/2B-probe). Decoder: no maxDistance ref (encoder-only).

## TOP-1 decompile: _msh_encode_buffer via r2+rz-ghidra (top1-pdg.txt 1604 lines, tmp-only)
Renders filter at pdg L628-636 + L658-665:
  uVar13=len; if (5<uVar13) uVar13=6;
  uVar13=*(sym.MshFilterMatch_unsigned_int__unsigned_int___clone_maxDistance_+uVar13*4);
  uVar25=cur-cand; if (uVar25<uVar13) goto take;
Table symbol literally MshFilterMatch...maxDistance ("clone" = inlined clone).
Clamp shape: `if (5<len) idx=6` ⟺ idx=min(len,6). u32 idx0-2 → bound 0 → d>=1 always rejects.
Caveat: goto-heavy, 1 unreachable-block warning @0x2dbc (tail pad, harmless).

## Exact predicates (static, pending dynamic confirm)
- TAKE_fresh(d,len) ⟺ d < maxD[min(len,6)], maxD=[0,0,0,4096,65536,1048576,0x80000000]
- L3: d<=4095; L4: d<=65535; L5: d<=1048575; L6+: d<2^31 (unbounded); L<3 fresh: never.
- Port MUSTs (draft): enforce as encoder-side candidate filter ONLY; decoder MUST accept any
  d>=1 within written bytes (C13); bound values are exclusive-upper (4096/65536/1048576/2^31),
  indexed by min(len,6); len<3 fresh rejected.

## (c) Dynamic plan (ONE lldb session)
Harness (own, boundsrcA/harness.c): N=8192 xorshift base, ABC@0 + ABC@d, d in {4095,4096},
E05. Static pre-check sizes/roundtrip (no lldb). Then ONE `lldb -b` scripted session:
slide-resolve host libcompression, bp 6 host-idiom sites + take/skip targets,
python-filter (idx==3,d in {4095,4096}), print case+regs+TAKE/SKIP.
Host prep: extract host libcompression (ipsw, my extraction), find table by bytes,
find 6 idiom instances by pattern → file offsets.
