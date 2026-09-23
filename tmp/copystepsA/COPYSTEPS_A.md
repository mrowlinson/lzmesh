# COPYSTEPS_A — match-length sweep + overlap classes (black-box Apple decoder)

_generated 2026-09-18T05:03:14Z cells=384_

Legend: A=ACCEPT+EXACT . R=REJECT(ret=0) M=ACCEPT+MISMATCH(differs from memmove) P=PARTIAL U=UNENCODABLE E=ERROR

| L\d | 1 | 2 | 4 | 8 | 16 | 32 | class per cell (O=overlap B=block D=disjoint) |
|---:|---|---|---|---|---|---|---|
| 1 | U | U | U | U | U | U | - - - - - - |
| 2 | A | A | A | A | A | A | O B D D D D |
| 3 | A | A | A | A | A | A | O O D D D D |
| 4 | A | A | A | A | A | A | O O B D D D |
| 5 | A | A | A | A | A | A | O O O D D D |
| 6 | A | A | A | A | A | A | O O O D D D |
| 7 | A | A | A | A | A | A | O O O D D D |
| 8 | A | A | A | A | A | A | O O O B D D |
| 9 | A | A | A | A | A | A | O O O O D D |
| 10 | A | A | A | A | A | A | O O O O D D |
| 11 | A | A | A | A | A | A | O O O O D D |
| 12 | A | A | A | A | A | A | O O O O D D |
| 13 | A | A | A | A | A | A | O O O O D D |
| 14 | A | A | A | A | A | A | O O O O D D |
| 15 | A | A | A | A | A | A | O O O O D D |
| 16 | A | A | A | A | A | A | O O O O B D |
| 17 | A | A | A | A | A | A | O O O O O D |
| 18 | A | A | A | A | A | A | O O O O O D |
| 19 | A | A | A | A | A | A | O O O O O D |
| 20 | A | A | A | A | A | A | O O O O O D |
| 21 | A | A | A | A | A | A | O O O O O D |
| 22 | A | A | A | A | A | A | O O O O O D |
| 23 | A | A | A | A | A | A | O O O O O D |
| 24 | A | A | A | A | A | A | O O O O O D |
| 25 | A | A | A | A | A | A | O O O O O D |
| 26 | A | A | A | A | A | A | O O O O O D |
| 27 | A | A | A | A | A | A | O O O O O D |
| 28 | A | A | A | A | A | A | O O O O O D |
| 29 | A | A | A | A | A | A | O O O O O D |
| 30 | A | A | A | A | A | A | O O O O O D |
| 31 | A | A | A | A | A | A | O O O O O D |
| 32 | A | A | A | A | A | A | O O O O O B |
| 33 | A | A | A | A | A | A | O O O O O O |
| 34 | A | A | A | A | A | A | O O O O O O |
| 35 | A | A | A | A | A | A | O O O O O O |
| 36 | A | A | A | A | A | A | O O O O O O |
| 37 | A | A | A | A | A | A | O O O O O O |
| 38 | A | A | A | A | A | A | O O O O O O |
| 39 | A | A | A | A | A | A | O O O O O O |
| 40 | A | A | A | A | A | A | O O O O O O |
| 41 | A | A | A | A | A | A | O O O O O O |
| 42 | A | A | A | A | A | A | O O O O O O |
| 43 | A | A | A | A | A | A | O O O O O O |
| 44 | A | A | A | A | A | A | O O O O O O |
| 45 | A | A | A | A | A | A | O O O O O O |
| 46 | A | A | A | A | A | A | O O O O O O |
| 47 | A | A | A | A | A | A | O O O O O O |
| 48 | A | A | A | A | A | A | O O O O O O |
| 49 | A | A | A | A | A | A | O O O O O O |
| 50 | A | A | A | A | A | A | O O O O O O |
| 51 | A | A | A | A | A | A | O O O O O O |
| 52 | A | A | A | A | A | A | O O O O O O |
| 53 | A | A | A | A | A | A | O O O O O O |
| 54 | A | A | A | A | A | A | O O O O O O |
| 55 | A | A | A | A | A | A | O O O O O O |
| 56 | A | A | A | A | A | A | O O O O O O |
| 57 | A | A | A | A | A | A | O O O O O O |
| 58 | A | A | A | A | A | A | O O O O O O |
| 59 | A | A | A | A | A | A | O O O O O O |
| 60 | A | A | A | A | A | A | O O O O O O |
| 61 | A | A | A | A | A | A | O O O O O O |
| 62 | A | A | A | A | A | A | O O O O O O |
| 63 | A | A | A | A | A | A | O O O O O O |
| 64 | A | A | A | A | A | A | O O O O O O |

## Per-class verdict

- OVERLAP(d<L): n=321 ACCEPT+EXACT=321 REJECT=0 MISMATCH=0 PARTIAL=0
- BLOCK(d==L): n=5 ACCEPT+EXACT=5 REJECT=0 MISMATCH=0 PARTIAL=0
- DISJOINT(d>L): n=52 ACCEPT+EXACT=52 REJECT=0 MISMATCH=0 PARTIAL=0

## Mismatches (Apple differs from memmove)

none

## Rejects / partials / errors

none

## Unencodable

- L=1 d=1 UNENCODABLE: grammar min match_length=2 (match_code+2), L=1 has no encoding
- L=1 d=2 UNENCODABLE: grammar min match_length=2 (match_code+2), L=1 has no encoding
- L=1 d=4 UNENCODABLE: grammar min match_length=2 (match_code+2), L=1 has no encoding
- L=1 d=8 UNENCODABLE: grammar min match_length=2 (match_code+2), L=1 has no encoding
- L=1 d=16 UNENCODABLE: grammar min match_length=2 (match_code+2), L=1 has no encoding
- L=1 d=32 UNENCODABLE: grammar min match_length=2 (match_code+2), L=1 has no encoding

## Method (brief)

- raw block D=d distinct bytes [0..d-1]; compressed block N tokens lit_run=0 match L@distance d (first new_dist if d!=1 else all rep0); N minimal s.t. footer_offset<decoded_size (C6); lengths/distances RAW; bitstream empty for d<=8 else 5B lane0 suffix; dst prefilled 0xCC; Apple decode via dlopen /usr/lib/libcompression.dylib compression_decode_buffer 0xE05; expected = byte-by-byte forward memmove.
