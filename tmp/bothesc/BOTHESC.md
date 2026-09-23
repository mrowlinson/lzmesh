# BOTHESC: both-escape token field order (AM3C U7)

Status: CLOSED. Lit-extra then len-extra. All cells.
Style: terse fragments.

## Method

- Black-box Apple decoder only. `compression_decode_buffer`, algo `0xE05`.
- Harness: `harness.c` → `harness`. dlopen `/usr/lib/libcompression.dylib` (cache-resolved, no on-disk file on macOS 27), dlsym `compression_decode_buffer`. Args: `<input.bin> <dst_cap> [dylib] [algo]`. Prints `ret`, hex prefix (first 256 + last 16 if large), ascii prefix.
- Host: macOS 27.0 26A428 (matches KICKOFF). `sw_vers` in `raw.log`.
- Blocks: hand-crafted RAW-mode compressed blocks. flags `0x0000` (all RAW) except control. Single token per block. Byte region = literals + tokens + length_bytes + dist_syms. Bitstream empty except (e) suffix cases. Footer counts exact. `decoded_size` = 1 + lit_run + match_len. `literal_count` = 1 + lit_run. First-byte rule: literals[0] emitted pre-token.
- Token rep0 both-esc: `0xC7` = `11 0 00 111` (lit3 esc, new0, rep0, len7 esc). len_limit 7. lit_run 3+extra. match_code 7+extra. match_len code+2 = 9+extra.
- Token new_dist both-esc: `0xFF` = `11 1 11111` (lit3 esc, new1, len31 esc). len_limit 31. lit_run 3+extra. match_code 31+extra. match_len 33+extra.
- Literals: `[0x41] + pattern 0x42+i`. Match rep0/d1 replicates last literal. Match d9/d100 verified distinct.
- Each cell: same semantics (same lit_extra, len_extra values, same literal_count, decoded_size) under two byte orders. lit-first bytes = `[lit_extra_bytes, len_extra_bytes]`. len-first bytes = swapped. One ACCEPT pins grammar. Recorded ALL tried.
- ff form: extra byte `0xFF` → `u32le` follows. 5 bytes total. Value = u32. Return escape+value. Boundary 255 → 5 bytes (`ff ff000000`). Short max 254 → 1 byte.

## Controls

- `control_s313`: S3.13 bytes `01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff`. cap16 → ret16, `41`*16. ACCEPT. Harness + decoder sane.
- `base_lit2_lenesc20`: tok `0x87`, lb `14`, dec32 → ret32, `41 42 43`+`43`*29. ACCEPT. Builder sane.
- `base_lit0_lenesc12`: tok `0x07`, lb `0c`, dec22 → ret22, `41`*22. ACCEPT.

## Grid (a): lit-esc + len-esc short, rep0

- Values: lit_extra 5, len_extra 12. lit_run 8. match 21. dec30. lit_count9. tok `c7`.
- `a_litfirst`: lb `05 0c`. Stream `01 1e000000 1500 1500 41..49 c7 05 0c ... ff`. Verdict ACCEPT ret30. Out `41 42 43 44 45 46 47 48 49`+`49`*21. Hex full in raw.log.
- `a_lenfirst`: lb `0c 05`. Same except lb swapped. Verdict REJECT ret0.
- Pins: lit-first. ACCEPT order = lit-extra then len-extra.

## Grid (b): lit-esc-ff + len-esc short, rep0

- Values: lit_extra 300 (`ff 2c010000`), len_extra 12. lit_run303. match21. dec325. lit_count304. tok `c7`.
- `b_litfirst`: lb `ff 2c010000 0c`. ACCEPT ret325. Out `41 42...` pattern 304 bytes + `70`*21 (last lit `70`). Prefix + last16 in raw.log.
- `b_lenfirst`: lb `0c ff 2c010000`. REJECT ret0.
- Pins: lit-first. ff consumption counts as one extra (5 bytes), order still lit-first.

## Grid (c): lit-esc short + len-esc-ff, rep0

- Values: lit_extra 5, len_extra 400 (`ff 90010000`). lit_run8. match409. dec418. lit_count9. tok `c7`.
- `c_litfirst`: lb `05 ff 90010000`. ACCEPT ret418. Out `41..49`+`49`*409.
- `c_lenfirst`: lb `ff 90010000 05`. REJECT ret0.
- Pins: lit-first.

## Grid (d): both ff+u32, rep0

- Values: lit_extra 300, len_extra 400. lit_run303. match409. dec713. lit_count304. tok `c7`.
- `d_litfirst`: lb `ff 2c010000 ff 90010000`. ACCEPT ret713. Out pattern 304 + `70`*409.
- `d_lenfirst`: lb `ff 90010000 ff 2c010000`. REJECT ret0.
- Pins: lit-first. Two 5-byte extras, lit block first.

## Grid (e): both-esc + new_dist suffix lanes (d>8)

Bitstream: lane payloads + index. `index_bits` top5 final byte. `index_size` max(4,(7*ib+12)/8). Single distance → lane0. Verified.

- e1: lit5 len12. lit_run8. match45 (31+12+2). dec54. lit9. dist1. d9: sym `08`, sb1, suf0. bs `00 01 0000 08` (lane0 `[00]`, idx). tok `ff`.
  - `e1_litfirst`: lb `05 0c`. ACCEPT ret54. Out `ABCDEFGHI`*6 (9*6=54). Match d9 from offset0, 45 bytes = 5×ABCDEFGHI. Confirms distance decoded, suffix lane correct.
  - `e1_lenfirst`: lb `0c 05`. REJECT ret0.
  - Pins: lit-first holds with new_dist. Lane0 correct.
- e2: lit100 len12. lit_run103. match45. dec149. lit104. d100: sym `1b`, sb3, suf5. bs `05 01 0000 08`. tok `ff`.
  - `e2_litfirst`: lb `64 0c`. ACCEPT ret149. Out pattern 104 + 45 from offset4 (`45 46...`). Bytes_written104, d100 → src4. Confirms.
  - `e2_lenfirst`: lb `0c 64`. REJECT ret0.
  - Pins: lit-first. Larger suffix (3b) OK.
- e3: lit300ff len12. lit_run303. match45. dec349. lit304. d100 same. tok `ff`.
  - `e3_litfirst`: lb `ff 2c010000 0c`. ACCEPT ret349.
  - `e3_lenfirst`: lb `0c ff 2c010000`. REJECT ret0.
  - Pins: lit-first with ff + new_dist.
- e4: lit300ff len400ff. lit_run303. match433 (31+400+2). dec737. lit304. d100. tok `ff`.
  - `e4_litfirst`: lb `ff 2c010000 ff 90010000`. ACCEPT ret737.
  - `e4_lenfirst`: swapped. REJECT ret0.
  - Pins: lit-first both-ff + new_dist.
- e0 (control): new_dist d1 sb0, empty bitstream. lit5 len12. dec54. sym `00`. tok `ff`.
  - `e0_litfirst_emptybs`: lb `05 0c`, bs empty. ACCEPT ret54. Out `ABCDEFGH`+`49`*45 (d1 replicates last). Proves 0-bit suffix needs no lanes. Order lit-first.
  - `e0_lenfirst_emptybs`: lb `0c 05`. REJECT ret0.
- Lane controls:
  - `e1_wronglane`: same as e1_litfirst but lanes: lane0 `[01]` (wrong suf1 → d17), lane1 `[00]` (correct). bs `01 00 03 0000 08`. Verdict REJECT ret0. d17 > written9 → C13. Proves lane0 used, not lane1.
  - `e2_wronglane`: lane0 `[07]` (suf7 → d116), lane1 `[05]` (correct suf5). Verdict REJECT ret0. d116 > written104 → C13. Proves lane0.
- Lane order vs escape order: separate passes. Escapes from `length_bytes` cursor (lit then len). Suffix from lanes (`i mod 8`). No interleaving. Both must be correct for ACCEPT. e1–e4 prove escape order unchanged by new_dist/suffix. Wronglane proves lane assignment.

## Boundaries (f)

- f1 max short: lit254 len253. lit_run257. match262. dec520. tok `c7`.
  - `f1_litfirst` lb `fe fd`: ACCEPT ret520. Out pattern 258 + `42`*262? Last lit wraps (`42` after 0xFF roll). Last16 `42`*16 in log. Proves 254 short OK.
  - `f1_lenfirst` lb `fd fe`: REJECT ret0.
- f2 ff-min: lit255 (`ff ff000000`) len12. lit_run258. match21. dec280.
  - `f2_litfirst`: ACCEPT ret280. Proves value255 → 5 bytes, not 1. Order lit-first.
  - `f2_lenfirst`: REJECT ret0.
- f3: lit5 len255ff. lit_run8. match264. dec273.
  - `f3_litfirst`: ACCEPT ret273.
  - `f3_lenfirst`: REJECT ret0.
- f4b both ff distinct min: lit255 len256. lit_run258. match265. dec524.
  - `f4b_litfirst` lb `ff ff000000 ff 00010000`: ACCEPT ret524.
  - `f4b_lenfirst` swapped: REJECT ret0.
- (f4 both 255 identical bytes skipped: orders indistinguishable by construction. Covered by f4b.)

## Verdict matrix (all tried)

| cell | token | lit_extra | len_extra | order tried | lb hex | verdict | ret | out (prefix) |
|---|---|---|---|---|---|---|---|---|
| a_litfirst | c7 | 5 | 12 | lit-first | 05 0c | ACCEPT | 30 | 41..49 +49*21 |
| a_lenfirst | c7 | 5 | 12 | len-first | 0c 05 | REJECT | 0 | — |
| b_litfirst | c7 | 300ff | 12 | lit-first | ff2c010000 0c | ACCEPT | 325 | pattern304 +70*21 |
| b_lenfirst | c7 | 300ff | 12 | len-first | 0c ff2c010000 | REJECT | 0 | — |
| c_litfirst | c7 | 5 | 400ff | lit-first | 05 ff90010000 | ACCEPT | 418 | 41..49 +49*409 |
| c_lenfirst | c7 | 5 | 400ff | len-first | ff90010000 05 | REJECT | 0 | — |
| d_litfirst | c7 | 300ff | 400ff | lit-first | ff2c.. ff90.. | ACCEPT | 713 | pattern304 +70*409 |
| d_lenfirst | c7 | 300ff | 400ff | len-first | ff90.. ff2c.. | REJECT | 0 | — |
| e1_litfirst | ff | 5 | 12 | lit-first | 05 0c | ACCEPT | 54 | ABCDEFGHI*6 |
| e1_lenfirst | ff | 5 | 12 | len-first | 0c 05 | REJECT | 0 | — |
| e2_litfirst | ff | 100 | 12 | lit-first | 64 0c | ACCEPT | 149 | pattern104 + from off4 |
| e2_lenfirst | ff | 100 | 12 | len-first | 0c 64 | REJECT | 0 | — |
| e3_litfirst | ff | 300ff | 12 | lit-first | ff2c.. 0c | ACCEPT | 349 | pattern304 +45 |
| e3_lenfirst | ff | 300ff | 12 | len-first | 0c ff2c.. | REJECT | 0 | — |
| e4_litfirst | ff | 300ff | 400ff | lit-first | ff2c.. ff90.. | ACCEPT | 737 | pattern304 +433 |
| e4_lenfirst | ff | 300ff | 400ff | len-first | ff90.. ff2c.. | REJECT | 0 | — |
| e0_litfirst | ff | 5 | 12 | lit-first | 05 0c | ACCEPT | 54 | ABCDEFGH+49*45 |
| e0_lenfirst | ff | 5 | 12 | len-first | 0c 05 | REJECT | 0 | — |
| f1_litfirst | c7 | 254 | 253 | lit-first | fe fd | ACCEPT | 520 | pattern258 +42*262 |
| f1_lenfirst | c7 | 254 | 253 | len-first | fd fe | REJECT | 0 | — |
| f2_litfirst | c7 | 255ff | 12 | lit-first | ffff000000 0c | ACCEPT | 280 | pattern259 +43*21 |
| f2_lenfirst | c7 | 255ff | 12 | len-first | 0c ffff000000 | REJECT | 0 | — |
| f3_litfirst | c7 | 5 | 255ff | lit-first | 05 ffff000000 | ACCEPT | 273 | 41..49 +49*264 |
| f3_lenfirst | c7 | 5 | 255ff | len-first | ffff000000 05 | REJECT | 0 | — |
| f4b_litfirst | c7 | 255ff | 256ff | lit-first | ff..ff ff..00 | ACCEPT | 524 | pattern259 +43*265 |
| f4b_lenfirst | c7 | 255ff | 256ff | len-first | swapped | REJECT | 0 | — |
| e1_wronglane | ff | 5 | 12 | lit-first + lane0 wrong | 05 0c | REJECT | 0 | — (d17>C13) |
| e2_wronglane | ff | 100 | 12 | lit-first + lane0 wrong | 64 0c | REJECT | 0 | — (d116>C13) |

Full token bytes = stream hex in `raw.log` per case. Output bytes = `out_hex` in `raw.log`. Meta (offsets, counts) in `*.bin.meta` + `raw.log`.

## Evidence lines (values)

- (a) ACCEPT lb `05 0c`, REJECT `0c 05`. lit_run8 match21 dec30.
- (b) ACCEPT `ff 2c010000 0c`, REJECT `0c ff 2c010000`. lit303 match21 dec325.
- (c) ACCEPT `05 ff 90010000`, REJECT reverse. lit8 match409 dec418.
- (d) ACCEPT `ff 2c010000 ff 90010000`, REJECT swapped. lit303 match409 dec713.
- (e1) ACCEPT `05 0c` + d9 (sym08 sb1 suf0, bs `00 01 0000 08`), REJECT `0c 05`. Out ABCDEFGHI*6.
- (e2) ACCEPT `64 0c` + d100 (sym1b sb3 suf5, bs `05 01 0000 08`), REJECT `0c 64`.
- (e3) ACCEPT `ff 2c010000 0c` + d100, REJECT swapped.
- (e4) ACCEPT `ff 2c010000 ff 90010000` + d100, REJECT swapped.
- (e0) ACCEPT `05 0c` + d1 sym00 empty bs, REJECT `0c 05`.
- (f1) ACCEPT `fe fd` (254,253), REJECT `fd fe`.
- (f2) ACCEPT `ff ff000000 0c` (255ff,12), REJECT swapped.
- (f3) ACCEPT `05 ff ff000000`, REJECT swapped.
- (f4b) ACCEPT `ff ff000000 ff 00010000` (255,256), REJECT swapped.
- Wronglane both REJECT, proving lane0 assignment.
- ff trigger: 254 → 1 byte (f1 ACCEPT). 255 → 5 bytes (f2/f3/f4b ACCEPT). Matches S3.10.b boundary.

## Grammar pinned

```
decode_token_both_esc:
  lit_extra = read_escape()   # first: 1 byte, ff→+u32
  len_extra = read_escape()   # second: 1 byte, ff→+u32
  lit_run = 3 + lit_extra
  match_code = len_limit + len_extra  # 7 rep, 31 new_dist
  match_len = match_code + 2
```

- Holds rep0 + new_dist. Holds short/short, ff/short, short/ff, ff/ff. Holds d1 (sb0, empty bs) + d9/d100 (sb>0, lanes).
- Distance suffix: separate pass after substreams. Lane `i mod 8`. Single distance → lane0 bit0. Verified by e1/e2 ACCEPT + wronglane REJECT.
- No cell ever ACCEPTed len-first. 14/14 lit-first ACCEPT, 14/14 len-first REJECT, 2/2 wronglane REJECT.

## Files

- `harness.c`, `harness` (dlopen CLI).
- `builder.py` (block/bitstream/dist helpers).
- `gen_grid.py` (a–e + bases + control).
- `gen_extra.py` (f + e0 + wronglane).
- `*.bin` + `*.bin.meta` (vectors).
- `raw.log` (full verdicts + hex).
- `CHECKPOINT.md`.
- This file.

## Unresolved

- Multi-token both-esc order across tokens (t1-lit, t1-len, t2-lit, t2-len assumed left-to-right, not tested with 2 both-esc tokens in one block).
- HUFFMAN-mode length_bytes order (same cursor assumed, tested RAW only).
- Distance-vs-length cursor error precedence when both exhausted (both REJECT, precedence unobserved).
- Second Apple build (tested host 27.0 26A428 cache only; no simulator/iOS 27 cross-check).
- `rep_index` 1–3 with both-esc (tested rep0 only; index orthogonal, but untested).
- Suffix `sb` >8 multi-byte lanes (tested sb0/1/3 only).

## Wall

- READ: KICKOFF, 03 full, 02 lines1–1001, 10 lines133–298 (all via read_file offset+limit). No search/grep/rg on LZMESH docs. No CONSISTENCY read (not needed). No other repo reads.
- WRITE: tmp/bothesc only. No commits.
- Black-box: Apple decoder via dlopen only. No static, no decompile, no third-party.
