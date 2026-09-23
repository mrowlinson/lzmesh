# E00 COMP-block anatomy: HUFFMAN-LITERALS-ONLY

Probe: Apple `compression_encode_buffer` selector `0xE00`, black-box only.
Harness: own `e00huff_probe.c` (dlopen `/usr/lib/libcompression.dylib`), own
`blockparse.py` (container + 8-lane Huffman decode from 02/S2-S3), own inputs.
Scratch: `enc(E00)=323468 dec(E00)=65536`; `enc(E05)=1388428` (control OK).
Round-trip: 13/13 inputs EXACT under BOTH 0xE05 + 0xE00 decode (`dec_roundtrip.log`;
empty decodes ret=0 = correct 0-byte output). Determinism: mixed1m + zeros1m
re-encode byte-identical. Logs: this dir.

## (a) anatomy — 3 E00 COMP blocks, full parse

Universal E00 COMP shape: `tok=1 dist=0`, single token `0xC0`, `litc==D`,
`len` = 5B (`ff`+u32, extra>=255) or 1B (extra<255). No other shape seen
(60+ COMP blocks). Token substream always REPEAT (count 1). Distances always
RAW count 0. Modes observed: flags `0x0009` (lit REPEAT), `0x000A` (lit
HUFFMAN), `0x004A` (lit HUFFMAN + len REPEAT count-1 tails).

### blk A: zeros64k blk0 — REPEAT, NO Huffman tables
- hdr: `01 01 40 00 00 10 00 10 00` (D=16385, bo=16, fo=16, total 26)
- byteregion 7B: `00 c0 ff fd 3f 00 00` = lit REPEAT `0x00`, tok `0xC0`,
  len `ff`+u32le(`fd 3f 00 00`=16381) -> lit_run 3+16381=16384=D-1 (first-byte
  rule: 1+16384=D). blk1: `00 c0 ff fd 7f 00 00` -> 32768=D.
- footer: `09 00 01 00 05 00 01 40 00 00` (tok=1 len=5 lit=16385 dist=0)
- bitstream EMPTY (bo==fo). Zero Huffman headers/tables. Literals = 1 byte
  xD. Verdict: single-value content -> REPEAT, no entropy coder involved.

### blk B: period8_1m blk2 (steady-state D=62448) — HUFFMAN, Kraft exact
- hdr: `01 f0 f3 00 00 0f 00 a3 5b` (bo=15, fo=23459, total 23469)
- byteregion 6B: `c0 ff ed f3 00 00` = tok `0xC0`, len `ff`+62445 -> 62448=D
- footer: `0a 00 01 00 05 00 f0 f3 00 00` (flags 0x000A: lit HUFFMAN)
- bitstream 23444B: index_bits=12, index 12B, payload 23432B;
  lane lens `[2936,2928x7]` (lane0 +8B = header), index `78 0b b7 ... 0b 60`
- HUFF literals: meta=[1,0,0,1,0..] (degenerate 2-symbol, S3.8.d) maxlen=1
  kraft=1024 OK; groups=[8,9] used=16; sym maxlen=3 kraft=1024 OK,
  alphabet=8 (`41`-`48`), all L=3, codes 000..111 ascending
- bit-by-bit (blk0 trace, `huff_period8.log`): lit[i] from lane i%8;
  period-8 input aligns one symbol per lane (blk2 lane0 post-header bits =
  `100100...` = symbol 0x42 L=3 repeating, block starts at input off 49153,
  49153%8=1). lit[0] lane0 bit@67 L=3 raw `000` canon `000` sym 0x41 ...
  lit[7] lane7 raw `111` sym 0x48. Verdict: full canonical Huffman, transmitted
  table, Kraft-complete both levels, decoded literals byte-exact vs input.

### blk C: mixed1m blk0 (text D=16385) — HUFFMAN, skewed table
- hdr: `01 01 40 00 00 0f 00 dc 24`; byteregion: `c0 ff fd 3f 00 00`
  (lit_run 16384=D-1); footer flags 0x000A
- bitstream 9421B: index_bits=11, payload 9410B, lane lens uneven
  `[1226,1134,1216,1134,1217,1133,1217,1133]` (skewed code lengths)
- HUFF: meta maxlen=5 kraft=1024 OK; 7 groups, used=56; sym maxlen=7
  kraft=1024 OK, alphabet=31 (text bytes); e.g. 0x20 L=2, 0x65 L=4
- bit-by-bit trace decodes ASCII "The quick brown " (`huff_mixed.log`):
  lit[0] lane0 L=6 sym 0x54, lit[3] lane3 L=2 raw `00` sym 0x20 ...
- Verdict: same machinery as blk B, content-adapted table. No raw-bit
  literals anywhere: every E00 literal is HUFFMAN-coded, REPEAT, or
  whole/block RAW fallback.

Totals: 37 HUFFMAN literal tables decoded by own parser, ALL meta+sym
Kraft=1024, ALL literals byte-exact vs input slices (`verify_lits.log`,
fails=0). Lane overread consumed = 0 on all (look-ahead only in peek).
Alphabets seen: 2 (L=1, AB), 8 (L=3), 31 (text, L<=7), 64/65 (period-64),
256 (random-edge, L<=9). Max L observed 9 (limit 10 never hit at E00).

## (b) overhead formula — 8-input sweep + fallbacks

| input | in | out | shape |
|---|---|---|---|
| empty | 0 | 1 | `ff` only |
| 1B `A` | 1 | 7 | R(D=1)+FF |
| 100B text | 100 | 106 | R(D=100)+FF (+6) |
| 4KB random | 4096 | 4102 | R+FF (+6) |
| 64KB zeros | 65536 | 79 | 3C (16385,32768,16383) |
| 64KB text | 65536 | 37716 | 3C same D-shape |
| 1MB random | 1048576 | 1048582 | single R (+6) |
| 1MB zeros | 1048576 | 491 | 19C (16385,32768,62448x16,255) |

Extra: period8 1M->394177 (19C); mixed1M->630944 (19: 16C+3R);
ab100->51 (1C D=100); dup32k (rand32Kx2)->65542 (single R, +6).

EXACT RULE (measured):
- n=0 -> 1 byte. Else if no COMP block pays -> n+6, SINGLE raw block.
- Else budget-cut blocks: D1=16385 (=16384+1, first byte), D2=32768,
  D3+=62448 (cap 0xF3F0), tail=remainder. Budget doubles 16384->32768->62448.
- Per-block raw fallback when COMP not strictly smaller (mixed1m blks 6-8:
  3x R(D=62448) inside random region).
- Whole-input raw fallback PROVEN: dup32k/rand1M yield ONE raw (n+6), not
  per-block raws (would be n+16+1 / n+96+1). Encoder discards multi-block
  output when total exceeds input (02/S5.3 step 4, observed at E00).
- Worst-case expansion +6 constant (never scales). Prefix-causal: mixed1m
  blk0/1 byte-identical to text64k blk0/1 (same 256K text prefix).
- 255 length-boundary (02/S3.10.b) confirmed at E00: tail D=258 (extra=255)
  -> len 5B `ff ff 00 00 00` (redundant form); D=257 (extra=254) -> 1B `fe`.

## (c) 0xC0 carrier — why a len-2 match that matches nothing

`0xC0` = lit_short 3 (ESC) + new_dist 0 + rep0 + len_short 0 -> literal_run
from length_bytes (=D-1 first block, =D others), match len 2 at recent[0].
Token exists because token_count!=0 mandatory (tok0 variant -> REJECT);
the length escape carries the block's whole literal payload; the len-2
match is the minimal structural terminator (02/S5.3.a), contributes 0 bytes
(block already full from literals -> match skipped/clamped to 0-fit).

Decode-side variant matrix (hand-patched bytes, Apple decoder; `variants_*.log`):

| patch | meaning | @cap=D | @cap=slack | rule |
|---|---|---|---|---|
| tok C1-C6 | rep0 len 3-8 | ACCEPT-EXACT | ACCEPT-EXACT | match len ignored when full |
| tok C8/D0/D8 | rep1/2/3 len 2 | ACCEPT-EXACT | ACCEPT-EXACT | rep slot ignored when full |
| tok C7 | rep0 len-ESC, no 2nd lenbyte | REJECT | REJECT | C16 length overrun |
| tok 80/00/40 | short lit run | REJECT | REJECT | C17/C18/C20 accounting |
| tok E0/E3 | new_dist, distc=0 | REJECT | REJECT | C14 dist exhausted |
| tok count 0 | footer tok=0 | REJECT | REJECT | C8 |
| len -1 (5F/fc) | run short by 1 | REJECT | REJECT | C18 unconsumed literal |
| len +1 mid-blk | run D+1, aligned litc | REJECT | REJECT | C15 (no slack) |
| len +1 1st-blk | run vs padded bound | ACCEPT-EXACT | ACCEPT-EXACT | see r32 rule |
| len+96 pad probe | cursor+run == r32 bound | ACCEPT-EXACT | ACCEPT-EXACT | boundary inclusive |
| len+97 pad probe | cursor+run == r32+1 | REJECT | REJECT | boundary exclusive |
| len 5F + litc 99 | short lits, match fills 1 | ACCEPT-DIFF (last byte A not B) | ACCEPT-DIFF | match clamps to block end; silent corrupt (S4.6.b live) |
| E00 selector | C1/C7/80 @0xE00 | same as @0xE05 | — | one decoder |

NEW FINDING — C15 bound is the 32B-padded buffer end, not litc:
`cursor + run <= round32(litc)` else REJECT; copy clamps to block end,
cursor advances by clamped amount. 4-point exact fit: (litc=100: accept to
run 127 = 128-1, reject 128+), (70: 95 ok / 96 reject), (16383 mid-block:
16384 ok / 16385 reject), (32768 aligned: +1 reject). Matches 02/S4.2.e
scratch layout (buffers rounded to 32B). No match-size rejection observed
at any tested length (2-8 short + len-32774 code via 0x87 rejected on C18,
not size). "First lenient / middle strict" appearance = aligned-vs-padded
litc artifact, fully explained.

## (d) verdict — E00 = HUFFMAN-LITERALS-ONLY + port-harness MUSTs

VERDICT: E00 runs the generic container/Huffman machinery with the match
finder DISABLED. Exact algorithm (observed): parse = accumulate literals to
budget cut (no match search at any size/content: ignores period-2/8/64,
exact 32KB dup); per block emit ONE token 0xC0 (lit-run escape + rep0 len-2
terminator, match contributes 0); literals via REPEAT (single value) /
HUFFMAN (pays) else per-block raw; whole-input raw fallback to single n+6
block; empty -> `ff`. D-shape 16385,32768,62448-cap + tail. Decoder = the
one generic decoder (E00 streams decode under 0xE05 and vice versa for
accept/reject on all 30+ variants).

Port-harness MUSTs:
- MUST decode E00 with the GENERIC decoder (no E00-specific path): E00
  streams are fully conformant (container + Huffman + terminator grammar).
- MUST replicate match skip/clamp: match skipped at 0-fit when block full
  after literals (any rep slot, any short len 2-8 ACCEPT); match clamped to
  block end otherwise (1-byte fill ACCEPTs, even silently-corrupt).
- MUST replicate C15 as `cursor+run <= round32(litc)` (NOT `<= litc`):
  over-by-up-to-31 ACCEPTs on unaligned litc. Tests: ab100-run127 ok /
  run128 reject; ab70-run95 ok / run96 reject; aligned-32768 +1 reject.
- MUST reject: tok_count 0, new_dist with distc 0, length-cursor overrun,
  short literal runs (C18), non-0xC0-family short tokens.
- MUST implement E00 ENCODE only if byte-parity wanted: budget-cut blocks,
  literals-only, one 0xC0/block, per-block + whole-input raw fallback, no
  match finder. Cost if skipped: no E00 byte-identity gate; decode unaffected
  (generic decoder covers it). Recommend: implement (cheap: ~50 lines, no
  match finder, Huffman writer reused) + assert all E00 COMP have
  tok=1/dist=0/token=0xC0 + overhead rule (random 1M -> exactly +6 single raw,
  dup32k adversarial: E00 raw while E05 shrinks).
- MUST test silent-corrupt acceptance: short-lits + match-fill ACCEPTs with
  wrong bytes (clamp probe) — port must match Apple's ACCEPT, not "fix" it.

## Unresolved (out of E00 reach / untested)
- Multi-token C15 cursor semantics (E05): running-cursor + r32 bound inferred,
  untested (E00 has 1 token/block).
- First-token-of-stream vs first-token-of-block leniency scope (same reason).
- C13 distance bounds (rep slots always valid here; new_dist untestable, distc=0).
- True upper match-length rejection bound, if any (no size rejection seen).
- Inputs >1MB / hash-step sizes (no E00 match finder expected at any size).
- E00 encode byte-identity (not attempted; decode-verified only).
- Second Apple build validation (single host build used; see 03/R3.41).

## Files
`e00huff_probe.c`/`e00huff_probe` (own dlopen harness), `blockparse.py` (own
container + Huffman parser), `verify_lits.py` (literal byte-exact + Kraft),
`gen_inputs.py`, `hexdumps.py`, `variant.py`, `CHECKPOINT-0*.md`,
`enc_e00.log`, `blockdump_all.log`, `dec_roundtrip.log`, `huff_period8.log`,
`huff_mixed.log`, `huff_zeros.log`, `verify_lits.log`, `hexdumps.log`,
`variants_ab.log`, `variants_z.log`, `variants_cap200.log`,
`variants_p123.log`, `variants_bound.log`, `variants_bisect.log`,
`variants_pad.log`, `variants_final.log`, `inputs/`, `outputs/`, `variants/`.
Wall: LZMESH docs touched ONLY via allowed windows (KICKOFF full; 03 full;
02 lines 1-1001; 10 offset133/limit166 once; E00STORE.md). No search/grep on
LZMESH docs. No e00store files beyond E00STORE.md. No commits.
