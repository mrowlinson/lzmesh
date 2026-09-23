# T1TRIG predictions deck — COMMITTED BEFORE PROBES
- utc: 2026-09-17T01:12Z (pre-probe; probe logs timestamped after)
- wall: LZMESH docs 03-full + 02:1-1001 + 10:133-298 only; no search on docs; own dlopen harness + Apple TEXT only; writes tmp/t1trig only; no commits
- style: terse fragments
- T1 def: first block-budget split (1blk -> 2blk). T1-last = max n staying 1blk. trigger = input/size condition firing split.
- baseline from docs: budget0=0x4000=16384 est-enc-bytes; doubles per block; cap 0xf3f0=62448; spend/token=lit+lenbytes+1 (+5 if new_dist); stop when pos=litpos+budget_rem; caps token<0x4000 len<0x4000; reject if (len+lit+tok+5*dist)/16>0xf40; per-block raw fallback if compressed not strictly smaller; global fallback single-raw if total out>input size; recents persist; first byte->lit, pos starts 1; terminator token len2 rep0; levels parse-only (0 lit-only,1 fast no-lazy,5 full+lazy,9 full+lazy+fullsearch@+1); hash_bits=floor(log2(size+1))+5 clamp 18/21.

## hypotheses (falsifiable, numbers-first)
- H1 budget+lookahead: first-split n=16394 at L5 on barely-compressible content. ration: budget 16384 +9 lookahead (MINMATCH9 parse needs 9) +1. known 16393=16384+9 is last 1blk. pred: 16385..16393 1blk, 16394..16400 2blk.
- H2 content-shifts-trigger: raw coverage = budget/ratio. ratio~1 => split near budget; ratio 0.5 => split ~32K; ratio->0 => split huge. alphabet small => split larger n; alphabet 256 uniform => no split ever (raw fallback + global collapse => always 1blk raw).
- H3 level-parity-partial: L1/L5/L9 same split +-few bytes (different tokenization, same budget); L0 different (lit-only, no match spend, split purely budget => earliest or latest by ~10-50B). levels 2,3,4,6,7,8: reject (enc=0) per 4-selectors-only (0xE00,0xE01,0xE05,0xE09); if accept, record as wall-find.
- H4 pos-invariance: shared prefix => identical leading block (prefix-causal). single embedded match at pos p (p well before boundary) does not move T1 by more than +-8B; match straddling boundary may shift by match len.
- H5 block-kind: pre-split 1blk is COMPRESSED (tag 0x01) when split observed (else global collapse hides split); post-split 2blk both COMPRESSED; raw_size sum = n; terminator at final byte; walk exact per S2.8.
- H6 enc-size: at split, enc(n) jumps by ~header+footer+table cost (~50-300B) vs linear; no step at 16384 exactly in enc bytes (budget is parse trigger, not output size).
- H7 decode: every cell dec=n, MOK=1 (memcmp 0). no foreign tags.

## cell plan: 68 cells (>=50)
- content gens (deterministic, seeded):
  - G-R64: xorshift32 seed 0x12345678, bytes = (r>>8)%64 mapped to 'A'.. : alphabet 64, ratio ~0.75, barely-compressible baseline for (a). NOTE: if ratio too good (split>16400), fallback baseline G-R200 (alphabet 200, ratio ~0.95) used for (a2) confirmation; both pre-committed here.
  - G-Axx: alphabet xx in {2,4,16,64,128,200,256u,256skew} with same PRNG; 256u=uniform 0..255; 256skew=0 appears 2x (r%257 mapped, 256->0).
  - G-RUN: 'A'*n.
  - G-PER8: 'ABCDEFGH' repeated.
  - G-POS: base G-R64 + single 64B match inserted (copy from offset 1000) at pos p.
- levels: Lx = selector 0xE00+x. L5=default 0xE05.
- block walk: tag 0x00 -> +5+u32le; 0x01 -> +u16le(off7)+10; 0xFF end; else reject. record nblocks, tags, raw_sizes, enc len, dec len, MOK.

### group A: T1-last boundary fuzz (16 cells) — baseline G-R64 L5
| id | n | content | lvl | pred nblocks | pred note |
| A01 | 16385 | G-R64 | L5 | 1 | pre-split |
| A02 | 16386 | G-R64 | L5 | 1 | pre |
| A03 | 16387 | G-R64 | L5 | 1 | pre |
| A04 | 16388 | G-R64 | L5 | 1 | pre |
| A05 | 16389 | G-R64 | L5 | 1 | pre |
| A06 | 16390 | G-R64 | L5 | 1 | pre |
| A07 | 16391 | G-R64 | L5 | 1 | pre |
| A08 | 16392 | G-R64 | L5 | 1 | pre |
| A09 | 16393 | G-R64 | L5 | 1 | known 1blk anchor |
| A10 | 16394 | G-R64 | L5 | 2 | PREDICTED FIRST-SPLIT |
| A11 | 16395 | G-R64 | L5 | 2 | post |
| A12 | 16396 | G-R64 | L5 | 2 | post |
| A13 | 16397 | G-R64 | L5 | 2 | post |
| A14 | 16398 | G-R64 | L5 | 2 | post |
| A15 | 16399 | G-R64 | L5 | 2 | post |
| A16 | 16400 | G-R64 | L5 | 2 | post |
- falsify H1 if: all 1blk (split>16400 or no split) or all 2blk (split<16385) or non-monotone (1,2,1) or split!=16394.

### group A2: baseline-bracket confirmation (6 cells) — same G-R64 L5, wider n
| id | n | pred |
| A17 | 16000 | 1 |
| A18 | 16384 | 1 |
| A19 | 16500 | 2 |
| A20 | 17000 | 2 |
| A21 | 20000 | 2 (maybe 2, not 3; second budget 32768) |
| A22 | 33000 | 2 or 3 (record; budget1 16384 + budget2 32768 in enc bytes) |
- purpose: confirm monotonicity + bracket if H1 wrong.

### group B: alphabet sweep at boundary (16 cells) — n fixed 16393/16400, L5
| id | n | content | pred nblocks | rationale |
| B01 | 16393 | G-A2 | 1 | ratio low, split far above |
| B02 | 16400 | G-A2 | 1 | still 1 |
| B03 | 16393 | G-A4 | 1 | still 1 |
| B04 | 16400 | G-A4 | 1 | still 1 |
| B05 | 16393 | G-A16 | 1 | ratio ~0.5, split ~32K => 1 |
| B06 | 16400 | G-A16 | 1 | 1 |
| B07 | 16393 | G-A64 | 1 | =A09 anchor |
| B08 | 16400 | G-A64 | 2 | =A16 |
| B09 | 16393 | G-A128 | 1 | ratio ~0.875, split ~18.7K => 1/1 |
| B10 | 16400 | G-A128 | 1 | 1 (split above range) |
| B11 | 16393 | G-A200 | 1 | ratio ~0.95, split ~17.2K => 1 |
| B12 | 16400 | G-A200 | 1 or 2 | boundary-sensitive; record |
| B13 | 16393 | G-256u | 1 raw | incompressible => global collapse 1blk raw |
| B14 | 16400 | G-256u | 1 raw | 1 raw, never splits |
| B15 | 16393 | G-RUN | 1 | run => 1blk tiny enc |
| B16 | 16400 | G-RUN | 1 | 1 |
- falsify H2 if: alphabet does not order splits (e.g., A2 splits before A64) or 256u splits into 2.

### group C: pos sweep (8 cells) — base G-R64 L5, 64B repeat from off1000 inserted at p
| id | n | p | pred nblocks |
| C01 | 16393 | 100 | 1 |
| C02 | 16393 | 8000 | 1 |
| C03 | 16393 | 16000 | 1 |
| C04 | 16393 | 16300 | 1 |
| C05 | 16400 | 100 | 2 |
| C06 | 16400 | 8000 | 2 |
| C07 | 16400 | 16000 | 2 |
| C08 | 16400 | 16350 | 2 or 1 (straddle may shift; record) |
- falsify H4 if: p moves split by >8B (compare enc bytes + nblocks vs A09/A16).

### group D: level sweep (18 cells) — G-R64, n 16393/16400, levels 1..9
| id | lvl | n | pred |
| D01 | L1 | 16393 | 1 |
| D02 | L1 | 16400 | 2 (+-few B vs L5) |
| D03 | L2 | 16393 | reject enc=0 |
| D04 | L2 | 16400 | reject enc=0 |
| D05 | L3 | 16393 | reject |
| D06 | L3 | 16400 | reject |
| D07 | L4 | 16393 | reject |
| D08 | L4 | 16400 | reject |
| D09 | L5 | 16393 | 1 (=A09) |
| D10 | L5 | 16400 | 2 (=A16) |
| D11 | L6 | 16393 | reject |
| D12 | L6 | 16400 | reject |
| D13 | L7 | 16393 | reject |
| D14 | L7 | 16400 | reject |
| D15 | L8 | 16393 | reject |
| D16 | L8 | 16400 | reject |
| D17 | L9 | 16393 | 1 |
| D18 | L9 | 16400 | 2 (best ratio, enc smallest) |
- plus L0 anchor (2 cells, pre-committed extra):
| D19 | L0 | 16393 | 1 (lit-only) |
| D20 | L0 | 16400 | 1 or 2 (record; lit-only cut purely budget) |
- total D = 20 cells. falsify H3 if: L2-4/6-8 accept, or L1/L9 split differs by >64B raw from L5, or L0 splits far outside.
- grand total: 16+6+16+8+20 = 66 cells. (+2 spare: E01 PER8 16393->1, E02 PER8 16400->1or2) = 68 cells.

### group E: periodic anchor (2 cells)
| E01 | 16393 | G-PER8 L5 | 1 |
| E02 | 16400 | G-PER8 L5 | 1 or 2 |

## per-cell record (every claim pred=meas + enc/dec + transcript)
- fields: id,n,gen,lvl,selector,pred_blocks,meas_blocks,tags,raw_sizes(enc-walk),enc_bytes,dec_bytes,MOK,enc_sha(first16hex),notes,logfile:line
- MOK: dec==n AND memcmp==0. every cell decode required. reject-cells (pred enc=0): MOK=N/A, record enc=0 + dec skipped.
- transcript: harness stdout lines appended to cells.log; full run logs in run-*.log; block-walk bytes in walk-*.txt.

## decision rules
- T1-last = max n with meas 1blk on baseline G-R64 L5 within fuzz; first-split = min n with meas 2blk. require monotone 1*2* across A01..A16 else report non-monotone + widen.
- content-shifts? compare B splits vs A: order by alphabet; report delta-n.
- level-parity? compare D02/D10/D18 enc bytes + nblocks; report max delta.
- unresolved: any pred!=meas without mechanism; any reject-vs-accept surprise; any MOK=0; any walk inexact (sum!=n or trailing).

## harness pre-commit (no probe before this file)
- C dlopen /usr/lib/libcompression.dylib; dlsym compression_encode_buffer/decode_buffer/scratch sizes; block walk per S2.8; gens xorshift32(seed 0x12345678, byte=(r>>8)%A); build xcrun clang -O2; run per-cell; logs under tmp/t1trig only.
- checkpoint: after build (CKPT1), after A (CKPT2), after B/C (CKPT3), after D/E (CKPT4), then T1TRIG.md final.
