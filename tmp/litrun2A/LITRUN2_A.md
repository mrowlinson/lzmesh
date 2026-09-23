# LITRUN2_A — lit_run R>40 gap probe (CHNEL U1)
Style: terse fragments. Depth max.
Wall: clean-room; LZMESH docs read_file offset+limit only; no search LZMESH docs; no writes LZMESH.
Scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/litrun2A/

## Design (2-token all-RAW, forged from 02 S2/S3/S4)
- flags 0x0000 (RAWx4). tokc=2. distc=1. litc=R+1. lenc=1 (R<=257) /5 (R>=258).
- T0=0x00: lit0, rep0, mc0->L2. T1=0xEE: lit esc(3), new1, len14->L16.
- dist payload 0x07: sb0 low3=7 -> d8 (formula (8<<0)+7+0-7=8). No suffix bits. Empty bitstream.
- lits: 0x41 x(R+1). lb: extra=R-3; 1B if <255 else ff+u32le(extra).
- ds=R+19 (1 first +2 T0 +R+16 T1). bo=fo=9+len(bytereg). blen=fo+10. slen=blen+1 (ff END).
- replay: 1 +0+2 +R+16 = ds. C6 fo<ds holds (bo=ds+? check: short R+14<R+19; long R+18<R+19). C7 strict +1 END.
- dstcap=ds exact. Oracle: dlopen TARGET_DYLIB compression_decode_buffer, selector 0xE05.
- dylib: /usr/lib/libcompression.dylib (host, TARGET_DYLIB unset). Harness: harness.c -> ./harness (build: xcrun clang -g -O0 -o harness harness.c -ldl).

## Grid 13/13 ACCEPT ret==ds
| R | ds | litc | lenc | extra | lb hex | bo=fo | blen | slen | ret | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 41 | 60 | 42 | 1 | 38 | 26 | 55 | 65 | 66 | 60 | ACCEPT-EXACT |
| 64 | 83 | 65 | 1 | 61 | 3d | 78 | 88 | 89 | 83 | ACCEPT-EXACT |
| 100 | 119 | 101 | 1 | 97 | 61 | 114 | 124 | 125 | 119 | ACCEPT-EXACT |
| 200 | 219 | 201 | 1 | 197 | c5 | 214 | 224 | 225 | 219 | ACCEPT-EXACT |
| 252 | 271 | 253 | 1 | 249 | f9 | 266 | 276 | 277 | 271 | ACCEPT-EXACT |
| 253 | 272 | 254 | 1 | 250 | fa | 267 | 277 | 278 | 272 | ACCEPT-EXACT |
| 254 | 273 | 255 | 1 | 251 | fb | 268 | 278 | 279 | 273 | ACCEPT-EXACT |
| 255 | 274 | 256 | 1 | 252 | fc | 269 | 279 | 280 | 274 | ACCEPT-EXACT |
| 256 | 275 | 257 | 1 | 253 | fd | 270 | 280 | 281 | 275 | ACCEPT-EXACT |
| 257 | 276 | 258 | 1 | 254 | fe | 271 | 281 | 282 | 276 | ACCEPT-EXACT |
| 258 | 277 | 259 | 5 | 255 | ff ff000000 | 276 | 286 | 287 | 277 | ACCEPT-EXACT |
| 259 | 278 | 260 | 5 | 256 | ff 00010000 | 277 | 287 | 288 | 278 | ACCEPT-EXACT |
| 260 | 279 | 261 | 5 | 257 | ff 01010000 | 278 | 288 | 289 | 279 | ACCEPT-EXACT |

## Evidence lines (raw log LITRUN2_A_raw.log)
- R41 ds60 ret60 fnv7ec9a51a90f44c2f out41x16
- R64 ds83 ret83 fnve10e8dd63608413c out41x16
- R100 ds119 ret119 fnv816073c5ec43b5b8 out41x16
- R200 ds219 ret219 fnv3d9901638907ab34 out41x16
- R252 ds271 ret271 fnv040fedbceb1f7820 out41x16
- R253 ds272 ret272 fnv0689590386798cd3 out41x16
- R254 ds273 ret273 fnv94eed2fd8089dc16 out41x16
- R255 ds274 ret274 fnv9bacdbc16a4167d5 out41x16
- R256 ds275 ret275 fnvc820fda78d23007c out41x16
- R257 ds276 ret276 fnv330f40b4d27967a7 out41x16
- R258 ds277 ret277 fnv3c52d941a44b8bd2 out41x16 (long form)
- R259 ds278 ret278 fnvcc52bd8a2c5e2ac9 out41x16 (long form)
- R260 ds279 ret279 fnv8ec299c964024518 out41x16 (long form)

## Counts
- forged 13. decoded 13. ACCEPT-EXACT 13. REJECT 0. ret!=ds 0.
- checkpoints: 4/8/12/13 flushed incremental.

## Unresolved
- U1: R>260 unprobed (record lit_run ceiling OPEN).
- U2: big-cap / undersize behavior on these forgeries unprobed (exact-cap only).
- U3: second Apple build validation absent (host only, R3.41 unmet).
- U4: content check prefix-only (outhead 16B 0x41); full-memcmp not run (fnv logged).
- U5: CHAINEDGE_C byte-parity not verified (sibling contact via CONSISTENCY heads only; design re-derived from 02 Part A).

## Files
- harness.c, harness, forge.py, r041.bin r064.bin r100.bin r200.bin r252.bin r253.bin r254.bin r255.bin r256.bin r257.bin r258.bin r259.bin r260.bin, LITRUN2_A_raw.log, LITRUN2_A.md
