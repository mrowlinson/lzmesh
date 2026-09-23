# LITRUN2_B — CHNEL U3/U4 + LEN32 gate + C13-after-literals (25 cells)

Terse. Numbers first. Black-box Apple decoder only.
Host macOS 27.0 26A428. Dylib `/usr/lib/libcompression.dylib` via dlopen cache (TARGET_DYLIB unset).
Harness `./harness` (harness.c, linked -lcompression, dlopen-first). Scratch NULL. Alg 0xE05.
Caps per cell: exact=ds, big=max(ds+1024,65536). dst prefill 0xCC. Ret + sha12 both caps.
Forges: all-RAW single COMP block + FF. Bitstream empty iff all sb0, else 1B payload + `01 00 00 08` (ib1, 5B).
Raw log: LITRUN2_B_raw.log. Vectors: 25x .bin + 12x .exp (ACCEPT) + 50x .out.

## Assumptions (task-silent, fixed here)
- U3: rep0 d1 L16 new0. lit 0/1/2/5/40. tok 07/47/87/C7/C7. len [07] / [lit-3,07].
- U4: new1 L32 (C6: L16+5B suffix => fo==ds FAIL; L32 => fo<ds PASS). d 9/17/33/65/100. lit 0/2/40.
- LEN32: new1 d1(sb0) L32 (len_short 30 = max non-escape). lit 0/2/32.
- C13: new1 d20(sym0B sb1 suf1 pay03) L32 (C6). lit 10/40. d20 straddles bw11/bw41.
- bw = 1+lit_run (first-byte + token lits). C13 expects d>bw REJECT.

## U3 rep0 L16 — 5/5 ACCEPT-EXACT
| cell | ds | slen | tok | bo/fo | ret e/b | sha12 | verdict |
|---|---|---|---|---|---|---|---|
| lr0 | 17 | 23 | 07 | 12/12 | 17/17 | 444074d5328d | ACCEPT-EXACT |
| lr1 | 18 | 24 | 47 | 13/13 | 18/18 | c3c041338673 | ACCEPT-EXACT |
| lr2 | 19 | 25 | 87 | 14/14 | 19/19 | bacce9c9a32e | ACCEPT-EXACT |
| lr5 | 22 | 29 | C7 | 18/18 | 22/22 | 35be8fc0a4f7 | ACCEPT-EXACT |
| lr40 | 57 | 64 | C7 | 53/53 | 57/57 | c68200584377 | ACCEPT-EXACT |

## U4 sb>0 L32 — 3 ACCEPT-EXACT / 12 REJECT (all C13-predicted)
Dist: d9 08/s1/s0/02 | d17 08/s1/s1/03 | d33 10/s2/s1/05 | d65 18/s3/s1/09 | d100 1B/s3/s5/0D.
| cell | ds | slen | tok | bo/fo | bw vs d | ret e/b | sha12 | verdict |
|---|---|---|---|---|---|---|---|---|
| d9 lr0 | 33 | 28 | 3E | 12/17 | 1<9 | 0/0 | - | REJECT |
| d9 lr2 | 35 | 30 | BE | 14/19 | 3<9 | 0/0 | - | REJECT |
| d9 lr40 | 73 | 69 | FE | 53/58 | 41>=9 | 73/73 | 794697295b71 | ACCEPT-EXACT |
| d17 lr0 | 33 | 28 | 3E | 12/17 | 1<17 | 0/0 | - | REJECT |
| d17 lr2 | 35 | 30 | BE | 14/19 | 3<17 | 0/0 | - | REJECT |
| d17 lr40 | 73 | 69 | FE | 53/58 | 41>=17 | 73/73 | 23ce458d9056 | ACCEPT-EXACT |
| d33 lr0 | 33 | 28 | 3E | 12/17 | 1<33 | 0/0 | - | REJECT |
| d33 lr2 | 35 | 30 | BE | 14/19 | 3<33 | 0/0 | - | REJECT |
| d33 lr40 | 73 | 69 | FE | 53/58 | 41>=33 | 73/73 | 0696cf312695 | ACCEPT-EXACT |
| d65 lr0 | 33 | 28 | 3E | 12/17 | 1<65 | 0/0 | - | REJECT |
| d65 lr2 | 35 | 30 | BE | 14/19 | 3<65 | 0/0 | - | REJECT |
| d65 lr40 | 73 | 69 | FE | 53/58 | 41<65 | 0/0 | - | REJECT |
| d100 lr0 | 33 | 28 | 3E | 12/17 | 1<100 | 0/0 | - | REJECT |
| d100 lr2 | 35 | 30 | BE | 14/19 | 3<100 | 0/0 | - | REJECT |
| d100 lr40 | 73 | 69 | FE | 53/58 | 41<100 | 0/0 | - | REJECT |
sb1 ACCEPT (d9,d17). sb2 ACCEPT (d33). sb3 unproven here (d65/d100 C13-blocked; min sb3 d57>41).

## LEN32 L32 — 3/3 ACCEPT-EXACT
| cell | ds | slen | tok | bo/fo | ret e/b | sha12 | verdict |
|---|---|---|---|---|---|---|---|
| lr0 | 33 | 23 | 3E | 12/12 | 33/33 | 5d873590851b | ACCEPT-EXACT |
| lr2 | 35 | 25 | BE | 14/14 | 35/35 | c57853754bdc | ACCEPT-EXACT |
| lr32 | 65 | 56 | FE | 45/45 | 65/65 | 9d0c175daf95 | ACCEPT-EXACT |

## C13-after-literals d20 — straddle holds
| cell | ds | slen | tok | bo/fo | bw vs 20 | ret e/b | sha12 | verdict |
|---|---|---|---|---|---|---|---|---|
| lr10 | 43 | 39 | FE | 23/28 | 11<20 | 0/0 | - | REJECT |
| lr40 | 73 | 69 | FE | 53/58 | 41>=20 | 73/73 | ce748ea52a02 | ACCEPT-EXACT |
After-rule: lit_run counts, bw=1+lit_run. CHNEM sameness: not compared here (wall).

## Totals
25 cells. 12 ACCEPT-EXACT (all sha MATCH both caps). 13 REJECT (all 0/0 both caps, got0). 0 mismatches. 0 ACCEPT-OTHER.

## Unresolved
- U-sb3: no sb3 ACCEPT in-grid (min d57 > max bw41). Need lit60+/d57 or prior-block. 1-2 cells.
- U-CHNEM: CHNEM after-rule lives outside CONSISTENCY heads; coordinator compares. Ours: bw=1+lit_run.
- U-LEN33: escape side (new1 len31 L33+) unprobed. Need L33 (31+extra0) + L34.
- U-U4L16: task-silent L fixed to 32 for C6. L16+sb>0 single-block fails C6 by construction.
- U-rep13: U3 rep0 only. rep1/2/3 x lit grid open.
- U-build2: single build only (R3.41 unmet).
- U-dirty: REJECT dst-dirt extent unmeasured (harness keeps bytes only when ret>0).
