# E00 selector characterization: literals-only, zero matches

Probe: Apple `compression_encode_buffer` selector `0xE00` via own dlopen harness.
Target: `/usr/lib/libcompression.dylib` (host). Parser: own `blockdump.py`.
Scratch: `enc_scratch(E00)=323468`, `dec_scratch(E00)=65536`. Logs: this dir.

## (a) standard inputs — bytes + blocks + match verdict

| input | in | out | blocks (D=decoded_size) | match token? |
|---|---|---|---|---|
| empty | 0 | 1 | `FF` only | NO (no blocks) |
| 1B `A` | 1 | 7 | R1 `D=1` + FF | NO (raw) |
| 100B text | 100 | 106 | R1 `D=100` + FF | NO (raw) |
| 4KB random | 4096 | 4102 | R1 `D=4096` + FF | NO (raw) |
| 64KB zeros | 65536 | 79 | C3 `D=16385,32768,16383` + FF, all `tok=1,dist=0`, single `0xC0` | NO |
| 1MB mixed | 1048576 | 694227 | 19 blocks: C12+R7, every C `tok=1,dist=0`, single `0xC0` | NO |

Hex: empty=`ff`; 1B=`00 01 00 00 00 41 ff`; text100=`00 64 00 00 00` + verbatim + `ff`.
Full dumps: `blockdump_e00.log`.

## (b) extreme-compressible — matches or pure literals?

| input | in | out | blocks | match token? |
|---|---|---|---|---|
| 1MB zeros | 1048576 | 491 | C19: `D=16385,32768,62448x15,255`, all `tok=1,dist=0`, `0xC0` | NO |
| 1MB period-8 | 1048576 | 394177 | C19 same D-shape, lit=HUFFMAN, `tok=1,dist=0`, `0xC0` | NO |
| 64KB rep-64B | 65536 | 32925 | C3 `D=16385,32768,16383`, lit=HUFFMAN, `tok=1,dist=0` | NO |

Pure literals everywhere. Compression via REPEAT/HUFFMAN literals only.
D-shape `16385,32768,62448...` = doubling budget `16384,32768,62448(cap)` +1.
Full dumps: `blockdump_e00.log`.

## Terminator proof (own length_bytes decode, `verify_lengths.log`)

All 55 COMP blocks: `token_count=1`, `distance_count=0`, token=`0xC0`
(`lit_short=3 esc`, `new_dist=0`, `rep=0`, `len_short=0` → match len 2).
Decoded `literal_run`: stream-first block `= D-1`, others `= D`; `literal_count == D`
always; length cursor consumed exactly. So literals fill block; trailing len-2
match contributes 0 bytes. Result: 55/55 OK, 0 fails.
REPEAT litval: 25/25 `0x00` (all single-value blocks are zeros inputs).

## Trigger probes (would a match EVER fire?)

| probe | E00 out | E00 blocks | E05 contrast | verdict |
|---|---|---|---|---|
| 100 zeros | 23 | C1 `D=100`, `0xC0` | 23 (identical bytes) | no trigger |
| 1000 zeros | 27 | C1 `D=1000`, `0xC0` | 27 (identical bytes) | no trigger |
| 100 `A` | 23 | C1, `0xC0` | 23 (identical) | no trigger |
| 100 `AB` | 51 | C1 lit=HUFFMAN, `0xC0` | 25 (E05 matches period-2, E00 won't) | no trigger |
| 64KB dup32k (rand32K x2) | 65542 | R1 whole-input raw | 32814 R+C (E05 exploits dup) | no trigger, ignores perfect 32K match |

E00 ignores period-2 @100B, period-8 @1MB, 64B-pattern @64KB, exact 32KB dup.
No trigger found. Dumps: `blockdump_ov.log`.

## (c) E00 vs memcpy — exact overhead rule

Incompressible sweep (seeded random, 0B→1MB, `overhead_sweep.log`):
out = in+6 for EVERY non-empty size (single raw + FF). Empty: out=1.
No splitting: 1MB random = 1 raw block. (Multi-block + raw-fallback seen only
inside mixed-content encodes, e.g. mixed1m R-blocks of 62448; whole-input
single-raw fallback fires when total would exceed input.)

Rule: `out(E00, incomp, n>0) = n + 6`. `out(E00, empty) = 1`. Worst case +6.
E00 != memcpy: compressible inputs shrink (64KB zeros→79B); framing identical.
E00 block cap: decoded sizes seen ≤ 62448 (budget cap), never split below need.

## (d) decode round-trip

All (a)+(b) + 5 trigger probes decode ACCEPT + byte-exact under BOTH `0xE05`
and `0xE00` decode selectors: 14/14 EXACT (`dec_final.log`), plus 18/18 in
first pass (`dec_roundtrip.log`). One decoder handles E00 streams.
Determinism: mixed1m + ezeros1m re-encodes byte-identical, cross-run too.

## (e) verdict + port-harness MUSTs

Verdict: E00 = NO-MATCH (literals-only). Not STORE-only (it Huffman/REPEAT
codes literals; 1MB zeros→491B). Zero match bytes across 60 COMP blocks,
9 assigned + 5 trigger inputs, incl. adversarial duplicates.
Trigger: NONE observed. Conditional? No — unconditional literals-only on
all evidence. Coverage gap: inputs >1MB, sizes near 2^18/2^21 hash steps
(E00 hash use unlikely — no matches at any size 100B→1MB).

Port-harness MUSTs:
- MUST implement E00 decode = generic decoder (no E00-specific path; streams
  already conform to container + terminator grammar).
- MUST implement E00 encode (if byte-parity wanted) as: budget-cut blocks,
  literals-only, one `0xC0` terminator per COMP block, raw fallback per block
  + whole-input raw fallback. No match finder at all.
- MUST test E00 with dup32k-style adversarial input (E05 shrinks, E00 raw).
- MUST assert E00 COMP blocks always `distance_count=0`, `token_count=1`.
- MUST assert overhead rule: random 1MB → exactly +6, single raw.

## Files

`e00_probe.c`/`e00_probe` (harness), `gen_inputs.py`, `blockdump.py`,
`verify_lengths.py`, `overhead_sweep.py`, `MANIFEST.txt`, `enc_e00.log`,
`blockdump_e00.log`, `blockdump_ov.log`, `verify_lengths.log`,
`overhead_sweep.log`, `dec_roundtrip.log`, `dec_final.log`, `hexdumps.log`,
`inputs/`, `outputs/`.
Note: `hexdumps.log` contains one stale MISMATCH row for ov_z1000 from a
mid-task self-inflicted `xxd` glob overwrite; file regenerated, clean
re-verify in `dec_final.log` (EXACT). No other artifact affected.
