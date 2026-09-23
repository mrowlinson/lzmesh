# CEILINGSRC7_A — block-budget const hunt + ONE dynamic confirm

Style: terse fragments. Numbers first.
Wall: clean-room. LZMESH docs: KICKOFF full; 03 full (1-1200 + 1201 EOF);
02 lines 1-1001 only; 10 lines 133-298 one window only. No doc search.
Sibling: CONSISTENCY*.md heads only (A,B,B1a,B1b,B2a-d).
Binary: Apple libcompression iOS27 sim (stage0 copy, bytes only, no sibling notes).
No commits. Scratch: this dir only.

## Target gate (mechanical, own runs)

- path: cleanroom/tmp/stage0/libcompression-ios270-sim.dylib
- sha256: 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3
- size 6377472, arm64, nm 654, control _compression_decode_buffer 1
- Msh addrs: enc_scratch 0x25d2a0ea8, enc_buf 0x25d2a0edc,
  Flush 0x25d2a2dc0, AppendStream 0x25d2a36e8, HuffEncIO 0x25d2a37a0
- __text 0x25d29f640+0x60cc4 (396484), __const 486961, __cstring 311
- full disasm: xcrun llvm-objdump -d (100175 lines). scan.py: mnemonic-agnostic
  imm match (#0x4000/0x8000/0xf3f0 + #0x4/#0x8,lsl#12 + decimals).

## (a) Const hunt — Msh-attributed sites (10 of 58 binary-wide)

Enclosing func by nm bounds. Addrs = sim vaddr.

S01 0x25d2a0ea8 mov w8,#0x4000 — _msh_encode_scratch_size — NON-SPLIT (scratch).
S02 0x25d2a1004 mov w9,#0x4000 — _msh_encode_buffer — SPLIT (stop init 0x4000).
S03 0x25d2a1044 add x9,x10,#0x4,lsl#12 — _msh_encode_buffer — NON-SPLIT (ptr bump).
S04 0x25d2a1084 mov w1,#0x4000 — _msh_encode_buffer — NON-SPLIT (bzero len).
S05 0x25d2a15c8 cmp w10,#0x4,lsl#12 — _msh_encode_buffer — SPLIT (emit pred 1/3).
S06 0x25d2a1aa0 cmp w10,#0x4,lsl#12 — _msh_encode_buffer — SPLIT (emit pred 2/3).
S07 0x25d2a2820 cmp w10,#0x4,lsl#12 — _msh_encode_buffer — SPLIT (emit pred 3/3).
S08 0x25d2a2c9c mov w11,#0x4000 — _msh_encode_buffer — SPLIT (exit pred via ccmp).
S09 0x25d2a2e9c cmp w11,#0x4,lsl#12 — _MshEncoderFlush — SPLIT (term pred).
S10 0x25d2a35b4 mov w8,#0xf3f0 — _MshEncoderFlush — SPLIT (budget double+cap).

Whole-__TEXT: 58 sites; other 48 in lz4/Brotli/Rav/lzbitmap/smb/zlib/lzx/cosmix/cosl/
  compression_* (non-Msh, out of scope, full list sites.txt).
ZERO 0x8000 literals in Msh span: B1=32768 arises by doubling, never materialized.
Alt constructions in enc span: none (0 movn, 0 tbz/tbnz#14-15, 0 NOT-forms 3fff/7fff).
Only w-lsl#1 on budget path: 0x25d2a35bc (0x25d2a3050 is NEON table math).
Single 0xF3F0 binary-wide (Msh): S10. Single 0xF40: 0x25d2a2ed4 (bonus, see below).

## State map (measured, sp-frame == Flush struct via x0=sp+0x38)

- [sp,0x100]=struct+0xc8 budget; [sp,0x104]=+0xcc remaining
- [sp,0x108]=+0xd0 block-start (decoded_size = pos - it, @0x2f04)
- [sp,0x10c]=+0xd4 stop; [sp,0x110]=+0xd8 litpos
- [sp,0x98]=tok count; [sp,0x88]=lenc count
- init: budget=remaining=0x4000 (movi.2s+str d0 @0x100c/0x1010),
  stop=0x4000 (S02), litpos=1 (@0x10ec).

## (b) Triage — split predicates (all reachable from msh_encode_buffer)

Calls: enc->Flush x2 (0x2cbc w1=stop-arg; 0x2ce4 x1=input-len);
Flush->AppendStream x4, Flush->HuffEncIO x1. AppendStream: no const sites (neg).

P-EMIT x3 (S05/S06/S07, token-emit paths, byte-identical shape):
  max = tok> lenc ? tok : lenc (AFTER tok++); stop = litpos + (max<0x4000 ? remaining-1 : 0).
  Decomp renders as `0x3fff < max` (lines 779/1247/1592).
P-EXIT (S08, block-exit → Flush w1-arg):
  w1 = litpos + (remaining>=40 AND max<0x4000 ? remaining : 0).
  Disasm: cmp remaining,#0x27; ccmp max,#0x4000,gt; csel lo. Decomp line 383:
  `if (remaining < 0x28 || 0x3fff < max) w1base = 0`.
P-TERM (S09, Flush terminator path): same max<0x4000 stop update on struct fields.
P-BUDGET (S10, Flush end): new = min(2*budget, 62448); zero 4 counts (0x40/0x50/
  0x60/0x70); [0xc8,0xcc]=new; [0xd0]=pos; [0xd4]=new+pos; [0xd8]=pos.
  Disasm 0x35b4-0x35e4: mov; ldr; lsl#1; cmp; csel lo; str/stp.

TOP-1 decompiled: _msh_encode_buffer (r2 pdg, 1604 lines, files decomp-enc*.txt).
Decomp kept in workdir only; above is prose+values, no control-flow transcription.

Bonus (same span, corroborating): @0x2ed4 cmp w8,#0xF40 after
  (tok+lenc+lit+5*dist)>>4 with 5x via add w9,w9,lsl#2 — S5.4.d mirror, b.hi reject.
  @S01: scratch sizes derived: 0x4EF8C=323468 base; +0x100000 lvl>=1;
  +0x800000 lvl9; +0x4000 lvl>1 → 323468/1372044/1388428/8728460 exact.
  @0x1014-0x1038: hash_bits=min(clamp18/21, 36-clz(size+1)) exact.

## (c) ONE dynamic confirm (own harness, host macOS27 arm64e)

Harness: E00 250K zeros → enc=157, ds 16385/32768/62448/62448/62448/13503 + END.
Pattern 08 7e 9e 52 UNIQUE in host __TEXT (414668B) @host 0x196311388,
neighbors 69 ca 40 b9 (ldr w9,[x19,#0xc8]) — same shape as sim S10.
Bp @csel+16 (0x196311398): 6 hits, x19=0x16fdfe938 const, w8=0xF3F0 all hits:

| hit | [x19+0xc8] old | w9 (2xold) | new | caller |
| 1 (b0→b1) | 0x4000 16384 | 0x8000 32768 | 32768 dbl, no cap | enc+7744 |
| 2 (b1→b2) | 0x8000 32768 | 0x10000 65536 | 62448 CAP binds | enc+7744 |
| 3 | 0xF3F0 62448 | 0x1E7E0 124896 | 62448 cap | enc+7744 |
| 4 | 0xF3F0 | 0x1E7E0 | 62448 | enc+7744 |
| 5 | 0xF3F0 | 0x1E7E0 | 62448 | enc+7744 |
| 6 (partial) | 0xF3F0 | 0x1E7E0 | 62448 | enc+7808 (2nd call site, input-exhausted) |

bt all hits: MshEncoderFlush+2300 <- msh_encode_buffer+7744/+7808 (names
resolved by host lldb — noted, unexpected vs 54-export expectation).
old(N+1)==new(N) chain confirms stores. ds-B overshoot: +1/0/0/0/0/partial.
T1-cell mapping: hit1 = last-tier0→first-tier1 (b0→b1); hit2 = tier1→tier2 cap-on.

## Verdict

Split predicates (static ×4 sites + decomp + dynamic for P-BUDGET):
- V1 budget init 0x4000 (S02 + movi pair). V2 stop recompute gated on
  max(tok,lenc)<0x4000 (P-EMIT x3, P-TERM). V3 exit stop-arg additionally gated
  on remaining>=40 (P-EXIT). V4 budget update new=min(2*old,62448) single site
  S10; B1=32768 never a literal (doubled). V5 no split logic in AppendStream.

Port MUSTs:
- M1 init budget=remaining=stop=16384, litpos=1 (first-byte pre-emit).
- M2 after each token: if max(tok,lenc)>=16384 freeze stop (stop=litpos), else
  stop=litpos+remaining. Compare AFTER tok increment.
- M3 block-exit Flush arg: stop-arg=litpos unless remaining>=40 AND caps unmet.
- M4 after each block: budget=min(2*budget,62448); reset remaining=budget,
  zero 4 counts, stop=budget+pos, litpos=block-start=pos.
- M5 encoder-side reject iff (tok+lenc+lit+5*dist)>>4 > 0xF40 (3904).
- M6 level changes NOTHING in V1-V5 (no level test on split path; scratch and
  hash_bits are the only level-dependent values in enc span).

## Unresolved

- U1 stop==litpos Flush path (b.ls @sim 0x2e00 → 0x2eb0) skips terminator emit:
  unobserved (caps never hit black-box, max tok 11373). Need tox>=16384 probe.
- U2 remaining>=40 gate (P-EXIT) rationale: observed semantics only; no
  input-end vs budget-end discrimination run (ONE-run budget spent on P-BUDGET).
- U3 [sp,0x108] first-block init: no explicit store found pre-first-Flush;
  value flow into first decoded_size write needs one more static pass.
- U4 host lldb resolving Msh names: unexplained (dSYM? cache change?). No
  impact: site identity by unique bytes + shape, not by name.
- U5 parse-dependent overshoot +2..+59 (match levels): E00 shows +1/0 only;
  match-path spend accounting (S5.4.b weights) not dynamically traced.
- U6 second-build static: sim27 + host27 agree on S10 shape; 26.5 Pal budget
  consts not compared (R3.6 structure-only anyway).

## Files (this dir)

LOG.md TARGET.txt nm.txt funcs.txt full-dis.txt enc-dis.txt scan.py sites.txt
hits-raw.txt hits-lsl12.txt site-ctx.txt decomp-enc.txt decomp-enc-clean.txt
harness7a.c harness7a lldb7a.log find7a.py run7a.py CEILINGSRC7_A.md (this).
