# HUFFEDGE2 — HUFFN U1-U3 gap-close probe

Oracle: Apple decoder only. `he2_decode` dlopens TARGET_DYLIB
(default `/usr/lib/libcompression.dylib`), calls
`compression_decode_buffer(dst,cap,src,len,NULL,0xE05)`.
Host scratch(0xE05)=65536. Positive controls: RUN-27 (S3.13)
ret=16777216 all41; vec_control_len/dist ret=70 all41.

Base blocks (decoded_size=70, expect 70x41, fnv cc06a03796db78b9):
- len: lit RAW[41] tok RAW[07] len HUFFMAN[60] dist RAW0.
  tok07=reuse rep0, escape len; extra=60 -> match 69; total 70.
- dist: lit RAW[41] tok RAW[3F] len RAW[36] dist HUFFMAN[00].
  tok3F=new_dist len31 escape; extra=36 -> match 69; total 70; d=1.

Walk: every crafted vector walk-clean (term on final byte, 0 trailing).
ACCEPT=ret 70 all41. REJECT=ret 0. No partials observed.

## (a) U1 degenerate LENGTHS — ACCEPT iff Kraft==1024. YES.

| cell | k | lens | Kraft | walk (boff/foff/blk/tot) | ret | verdict |
|---|---|---|---|---|---|---|
| len_k1_L4 | 1 | 4 | 64 | 11/32/42/43 | 0 | REJECT |
| len_k1_L3 | 1 | 3 | 128 | 11/32/42/43 | 0 | REJECT |
| len_k1_L2 | 1 | 2 | 256 | 11/32/42/43 | 0 | REJECT |
| len_k1_L1 | 1 | 1 | 512 | 11/32/42/43 | 0 | REJECT |
| len_k2_k128 | 2 | 4,4 | 128 | 11/32/42/43 | 0 | REJECT |
| len_k2_k512 | 2 | 2,2 | 512 | 11/32/42/43 | 0 | REJECT |
| len_k2_k1024 | 2 | 1,1 | 1024 | 11/32/42/43 | 70 | ACCEPT |
| len_k2_over2048 | 2 | — | 2048 uncraftable (k=2 max 1024) | — | — | UNCRAFTABLE |
| len_k3_k128 | 3 | 5,5,4 | 128 | 11/32/42/43 | 0 | REJECT |
| len_k3_k512 | 3 | 3,3,2 | 512 | 11/32/42/43 | 0 | REJECT |
| len_k3_k1024 | 3 | 1,2,2 | 1024 | 11/32/42/43 | 70 | ACCEPT |
| len_k3_k1536over | 3 | 1,1,1 | 1536 | 11/32/42/43 | 0 | REJECT |
| len_k4_k2048over (supp) | 4 | 1,1,1,1 | 2048 | 11/32/42/43 | 0 | REJECT |

12 cells: 11 crafted + 1 theory (k=2 over impossible).
k=1 max 512 — never complete, always REJECT. k=3 max 1536.
2048 needs k>=4 (supp cell confirms REJECT).

## (a) U1 degenerate DISTANCES — same rule. YES.

| cell | k | lens | Kraft | walk | ret | verdict |
|---|---|---|---|---|---|---|
| dist_k1_L4..L1 | 1 | 4/3/2/1 | 64/128/256/512 | 12/33/43/44 each | 0 | REJECT x4 |
| dist_k2_k128 | 2 | 4,4 | 128 | 12/33/43/44 | 0 | REJECT |
| dist_k2_k512 | 2 | 2,2 | 512 | 12/33/43/44 | 0 | REJECT |
| dist_k2_k1024 | 2 | 1,1 | 1024 | 12/33/43/44 | 70 | ACCEPT |
| dist_k2_over2048 | 2 | — | uncraftable, same reason | — | — | UNCRAFTABLE |
| dist_k3_k128 | 3 | 5,5,4 | 128 | 12/33/43/44 | 0 | REJECT |
| dist_k3_k512 | 3 | 3,3,2 | 512 | 12/33/43/44 | 0 | REJECT |
| dist_k3_k1024 | 3 | 1,2,2 | 1024 | 12/33/43/44 | 70 | ACCEPT |
| dist_k3_k1536over | 3 | 1,1,1 | 1536 | 12/33/43/44 | 0 | REJECT |
| dist_k4_k2048over (supp) | 4 | 1,1,1,1 | 2048 | 12/33/43/44 | 0 | REJECT |

Mirror of lengths exactly. Substream-independent Kraft gate.

## (b) U2 meta_max 6 vs 7 — both ACCEPT. 8 uncraftable.

| cell | meta lens | meta Kraft | main max | walk | ret | verdict |
|---|---|---|---|---|---|---|
| len_metamax6 | 1,2,3,4,5,6,6 (max6) | 64/64 | 5 | 11/32/42/43 | 70 | ACCEPT |
| len_metamax7 | 1..6,7,7 (max7) | 128/128 | 5 | 11/32/42/43 | 70 | ACCEPT |
| len_metamax7_use7 | same max7, packed incl 7 | 128/128 | 7 | 11/36/46/47 | 70 | ACCEPT |
| len_metamax8 | — | 3-bit cap, value 8 not encodable | — | — | — | UNCRAFTABLE |
| len_meta_under (supp) | [1] only | 1 vs 2 under | 1 | 11/32/42/43 | 0 | REJECT |
| len_meta_over (supp) | 1,1,1 | 3 vs 2 over | 1 | 11/32/42/43 | 0 | REJECT |

Meta gate: Kraft-complete required (under/over both REJECT).
Max 6 and 7 both fine. 8 not representable — no test possible.

## (c) max-length edges — 10 ACCEPT; 11/12 uncraftable.

| cell | main | Kraft | meta_max | walk | ret | verdict |
|---|---|---|---|---|---|---|
| len_maxlen10 | 60:10 + dummies lens 1..9,10 | 1024 | 7 | 11/36/46/47 | 70 | ACCEPT |
| len_maxlen11 | value 11 outside meta alphabet 0..10 | — | — | — | — | UNCRAFTABLE |
| len_maxlen12 | same | — | — | — | — | UNCRAFTABLE |

Length-10 symbol decodes fine. 11/12 cannot be transmitted
(meta decodes values 0..10 only) — format cap, not decoder choice.

## (d) all-same-length — all ACCEPT.

| cell | k x len | Kraft | walk | ret | verdict |
|---|---|---|---|---|---|
| len_same16x4 | 16x4 | 1024 | 11/32/42/43 | 70 | ACCEPT |
| len_same256x8 | 256x8 | 1024 | 11/58/68/69 | 70 | ACCEPT |
| dist_same16x4 | 16x4 | 1024 | 12/33/43/44 | 70 | ACCEPT |
| dist_same256x8 | 256x8 | 1024 | 12/59/69/70 | 70 | ACCEPT |

Degenerate-meta path (S3.8.d: 1-bit codes to value+0) confirmed
working for both 16- and 256-symbol flat tables, both substreams.

## Files

- he2_decode.c / he2_decode — dlopen CLI harness.
- he2_craft.py — lane/bitstream/block builder + walk + runner.
- he2_control_len.py / he2_control_dist.py — positive controls.
- he2_grid_u1.py / he2_grid_u2.py — grid drivers.
- grid_u1.json / grid_u2u3u4.json — machine records (walk+ret+bytes).
- logs/*.log — raw per-cell logs. vec_*.bin — vectors.

## Unresolved

- CONSISTENCY heads not consulted (no explicit paths; search forbidden).
- Second Apple build not tested (single host dylib only).
- k=2 over-subscribed main table: impossible by Kraft arithmetic
  (max 1024), not a decoder gap — no further test exists.
- meta_max 8, main len 11/12: unencodable, same status.
- Tokens/distances suffix interplay with degenerate tables untested
  (suffix_bits=0 only here); distances with nonzero suffix + Kraft
  edges remain open.
