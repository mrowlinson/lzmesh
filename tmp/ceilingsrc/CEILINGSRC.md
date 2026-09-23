# CEILINGSRC — R62816 ceiling source: VERDICT

Wall: KICKOFF full; 03 full; 02 L1-1001; 10 L133-298 (1 window, closed).
Sibling: CONSISTENCY heads x80 lines only. No other sibling contact.
Target: iOS27 sim libcompression extracted here (extract/libcompression.dylib)
 sha 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3
 size 6377472 arm64 nm 654. Dynamic: host macOS27 arm64e via own harness only.

## Verdict
No R-vs-62816 compare exists anywhere. Zero 0xF560/0xF55F/62815/62816
immediates in __TEXT (99,627-line disasm grep: only address artifacts).
Zero such u32 words in file bytes. Zero movz/movk in _msh_decode_buffer.
Ceiling EMERGES from scratch-allocator bound. Predicate class: R+K>limit.

## Site (single, unique in library)
Func _msh_decode_buffer (entry 0x25d29ffac, sim27 unslid). Inline, not callee.
Reached straight-line after footer parse, before 4x _MshDecoderFetchStream.
- 0x25d2a017c sub x11,x11,x12 | bytes cb0c016b | fileoff 0x117c
- 0x25d2a0180 add x11,x11,#0xa10 | bytes 9128416b | fileoff 0x1180
- 0x25d2a0184 cmp x11,#0x10,lsl#12 | bytes f140417f | fileoff 0x1184
- 0x25d2a0188 b.gt 0x25d2a0d18 | bytes 54005c8c | fileoff 0x1188
Uniqueness: cmp-word f140417f 1 hit __TEXT; add-word 9128416b 1 hit;
8B pair 1 hit @0x25d2a0180. cmp-lsl#12 1 hit lib-wide. add#0xa10
arithmetic 1 hit (other 0xa10 = ldr/str offsets, unrelated).
Decompile (rz-ghidra pd:g, output deleted per R3.45): accept-branch
`((nested_end - scratch) + 0xa10 < 0x10001)`. Agrees.

## Exact predicate (static, sim27)
Nested r32-up layout, order dist_u32(4dc), dist_sym(dc), len(lc), lit(litc),
tok(tc), each step (cursor+count+31)&~31, 0-count adds 0:
REJECT iff (tokEnd - scratch) + 2576 > 65536 (signed b.gt; values small).
Matches docs/02 S4.2.e formula (r32 sums + HUFFMAN_SCRATCH 2576 <= 65536).
ds appears only in earlier count checks (C9-C12), never in this sum.

## Why 62816 (dc=1 shape: tc1 lc~6 dc1 litc=R+1)
Overhead = 32+32+32+32+2576 = 2704. Bound r32up(litc) <= 62832.
litc=R+1 (first-byte pre-emit + run R). R+1<=62816 ⟺ R<=62815.
R=62815: litc 62816 r32 62816 total 65520 <= 65536 ACCEPT.
R=62816: litc 62817 r32 62848 total 65552 > 65536 REJECT.
62816 = 65536 - 2576(table) - 128(regions), down to 32-align, minus first byte.
Second shape (dc=0 rep0): overhead 2640, predicts 62879/62880. Both hit.

## Dynamic (host arm64e, own ceil_probe, all-RAW 1-token streams)
Host site found per-session by unique 8B pattern scan (host layout != sim:
site at msh_decode_buffer+460 vs sim +0x1d8; reject block +3480).
- R62815 nd1: x11=0xfff0 (65520), x12=scratch 0x7802c20000 (32-aligned),
  cmp; b.gt NOT taken -> fallthrough +468; ret=62916 accept, bytes exact.
- R62816 nd1: x11=0x10010 (65552), b.gt TAKEN -> +3480 mov w7,#0; ret=0.
- R62879 nd0: x11=0xfff0 accept ret=62980. R62880 nd0: x11=0x10010 reject 0.
  Same site, same trip values, K differs. ds-independence: boundary fixed
  across ds 62916/63816/67816 (M=100/1000/5000) + lc 6 vs 10 same bound.
Transcripts: lldb_r62815.txt lldb_r62816.txt lldb_rep0.txt sitefind.py sweep.txt.

## Differential Pal (26.5, _pal_decode_buffer 0x1ac50)
Same nested layout, same cmp x11,#0x10,lsl#12 @0x1ae28 + b.gt — but NO
add #0xa10. Pal charges regions only (bound 65536); Msh adds 2576 table
window (bound 62960). Ceiling moved exactly 2576 across rename. Pal-shape
Rmax would be 65407 (dc1) — untested (Pal not runnable on host).

## Triage notes
- _MshDecoderFetchStream: only mode/cursor compares (cmp #1/#2, reg compares).
  No size ceiling. 57 lines, MshDecoderFetchStream.txt.
- Other decode-entry immediates (#0xff tag, #0x1, #0x9 C4, #0x4/#0xb7 lane?,
  #0x11/#0x10/#0x20 meta?, #0x0): unrelated small-field checks, no R path.

## Unresolved
- U1: #0xb7(183)/#0x11/#0x10/#0x20 compares unattributed (outside R path).
- U2: Pal 65407 boundary predicted, not measured (needs 26.5 runtime exec).
- U3: b.gt signed vs hs: identical for in-range values; wraparound untested.
- U4: misaligned-scratch rounding (|0x1c base) exactness untested; lib scratch
  observed 32-aligned, boundaries exact.

## Files
ceil_probe.c (own harness, docs/02 shapes) + ceil_probe bin; sweep.txt (20
cases); lldb_*.txt (3 transcripts); sitefind.py; msh_decode_buffer.txt (904);
disasm.txt (full TEXT); MshDecoderFetchStream.txt; pal_decode_buffer.txt;
extract/libcompression.dylib (Apple binary, tmp only, never commit).
Decompiler output created + read + DELETED (R3.45). No commits. No writes
outside this dir.
