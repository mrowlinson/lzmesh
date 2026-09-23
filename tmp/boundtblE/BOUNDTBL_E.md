# BOUNDTBL-E: selector-spot probe (E00/E09 vs E05 table)

Status: PREDICTED disk-first done. Measured 9/12. Verdict LEVEL-SPLIT.
Date: 2026-09-17 UTC. Track: cleanroom-re. No sibling reads.

## Given table (E05-confirmed, from brief)

maxD=[0,0,0,4096,65536,1048576,0x80000000]
TAKE <=> d < maxD[min(len,6)]

## Recipe (from brief)

input = P + fill + P + 200x0xDD
P = distinct bytes P[j]=0xA0+j, j=0..L-1. Distinct from 0xCC/0xDD. (Brief notation bytes(0xA0+i,L) read as sequence; uniform repeat flawed, see Measured.)
fill = (d-L) copies 0xCC. Second P starts offset d. Distance d.
control = same, second P last byte XOR 0xFF (breaks len L -> L-1).
TAKE iff planted total new_dist==1 (sum distance_count over compressed blocks) AND control total==0.
Parse per container: tag 0x00 raw (5+u32), 0x01 compressed (footer_off u16 at +7, dist_cnt u16 at footer+8), 0xFF end.
Encoder: Apple compression_encode_buffer only. Selector 0xE00 / 0xE09. dlopen TARGET_DYLIB CLI harness built here.

## Predicted 12 cells (disk-first, before any run)

| cell | sel | L | d | pred |
|---|---|---|---|---|
| 00 | 0xE00 | 3 | 4095 | T |
| 01 | 0xE00 | 3 | 4096 | S |
| 02 | 0xE00 | 4 | 65535 | T |
| 03 | 0xE00 | 4 | 65536 | S |
| 04 | 0xE00 | 5 | 1048575 | T |
| 05 | 0xE00 | 5 | 1048576 | S |
| 06 | 0xE09 | 3 | 4095 | T |
| 07 | 0xE09 | 3 | 4096 | S |
| 08 | 0xE09 | 4 | 65535 | T |
| 09 | 0xE09 | 4 | 65536 | S |
| 10 | 0xE09 | 5 | 1048575 | T |
| 11 | 0xE09 | 5 | 1048576 | S |

Hypothesis: SAME-TABLE both selectors. E00 literal-only risk noted, still predicting T/S per table (falsifiable).

## Measured (run 2026-09-17T00:23:25Z, dylib=/usr/lib/libcompression.dylib)

P fix: distinct bytes P[j]=0xA0+j. Uniform-P trial flawed (2nd P via rep dist-1, dist always 0, 6/12). Archived run_uniformP_flawed.log. Correct run below.

| cell | sel | L | d | pred | meas | match | p_dist | c_dist | p_enc | c_enc | p_blk | in_len |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 00 | 0xE00 | 3 | 4095 | T | S | N | 0 | 0 | 636 | 639 | 1 | 4298 |
| 01 | 0xE00 | 3 | 4096 | S | S | Y | 0 | 0 | 636 | 638 | 1 | 4299 |
| 02 | 0xE00 | 4 | 65535 | T | S | N | 0 | 0 | 4299 | 4300 | 3 | 65739 |
| 03 | 0xE00 | 4 | 65536 | S | S | Y | 0 | 0 | 4299 | 4300 | 3 | 65740 |
| 04 | 0xE00 | 5 | 1048575 | T | S | N | 0 | 0 | 2674 | 2674 | 19 | 1048780 |
| 05 | 0xE00 | 5 | 1048576 | S | S | Y | 0 | 0 | 2674 | 2673 | 19 | 1048781 |
| 06 | 0xE09 | 3 | 4095 | T | T | Y | 1 | 0 | 42 | 37 | 1 | 4298 |
| 07 | 0xE09 | 3 | 4096 | S | S | Y | 0 | 0 | 37 | 37 | 1 | 4299 |
| 08 | 0xE09 | 4 | 65535 | T | T | Y | 1 | 0 | 43 | 39 | 1 | 65739 |
| 09 | 0xE09 | 4 | 65536 | S | S | Y | 0 | 0 | 39 | 39 | 1 | 65740 |
| 10 | 0xE09 | 5 | 1048575 | T | T | Y | 1 | 0 | 45 | 41 | 1 | 1048780 |
| 11 | 0xE09 | 5 | 1048576 | S | S | Y | 0 | 0 | 41 | 41 | 1 | 1048781 |

TAKE def: p_dist==1 AND c_dist==0. All parses clean (END final, no bad tags).

Block detail E09 TAKE (planted vs control):
- 06: planted tok3/len7/lit5/dist1/flags512/enc42 vs control tok2/len8/lit8/dist0/flags8/enc37
- 08: planted tok3/len7/lit6/dist1 vs control tok2/len8/lit10/dist0
- 10: planted tok3/len7/lit7/dist1 vs control tok2/len8/lit12/dist0
SKIP cells planted==control exactly (tok/lit/enc identical).
E00 all: tok1/lit==decoded_size/dist0 (literal-only, REPEAT literals for runs).

Checkpoints: 3/12, 6/12, 9/12, 12/12 logged run.log.

## Score

9/12. E00 3/6. E09 6/6.

## Verdict

LEVEL-SPLIT.
- E09 SAME-TABLE as E05: maxD=[0,0,0,4096,65536,1048576,0x80000000], TAKE<=>d<maxD[min(len,6)]. 6/6 boundaries sharp.
- E00 literal-only: no matches, dist always 0. Effective maxD=[0,0,0,0,0,0,0] (no take at any tested d/L). Not same table.

## Unresolved

- E05 re-confirm with distinct-P recipe not run here (brief says E05-confirmed; E09 match corroborates).
- E01 untested.
- TAKE costs +4/+5 bytes vs control (match pricier than literals) yet taken — parser cost model unclear, table boundary still sharp.
- Len>=6 (2G ceiling) untested. Len 0-2 (never-take) untested.
- Only /usr/lib/libcompression.dylib (host). No second Apple build cross-check.

## Artifacts

- enc_probe.c / enc_probe (dlopen CLI, scratch NULL)
- run_e.py (distinct-P)
- run.log (9/12 correct), run_uniformP_flawed.log (6/12 flawed)
- cell*_planted.bin / *_control.bin / *.lz (24+24 files)
