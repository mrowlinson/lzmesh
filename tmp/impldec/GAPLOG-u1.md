# GAPLOG-u1 — dec-u1-RETRY2 (framing walker + size/scratch + glue)

Owner: u1. Sources: SPECFINAL.md S1/S2/S4/S6 + CONST-TABLE + API-SAFETY,
lzmesh.h, DECISIONS.md, skeleton. No other reads.

## Implemented
- Tags 00/01/FF, else 0 (S2.1).
- RAW: 1+u32LE+data; ds in [1,0x7FFFFFFF] else 0 (C2/C3 fused); truncation 0.
- COMP skip: 1+u32LE ds+u16LE bo+u16LE fo, footer 10B, block len fo+10;
  bo>=9 (C4), bo<=fo (C5), fo<ds strict (C6); truncation 0.
- decoded_size: strict END-exact (pos+1==src_size) else 0 (S2.8); sum ds,
  size_t overflow -> 0; no total cap (S6.5 2x1G/3x1G).
- scratch: 65536 (S1.5/CONST #12).
- decode glue: entry gate src|cap>MAX -> 0 (S6.5); NULL-safe ret0
  (S1.7/API-SAFETY, no SIGSEGV); cap0 -> 0; cap-stop before tag/trunc
  (S4.5 cap5/cap20); END-return ignore-trailing (S4.8); RAW memmove-class
  with silent trunc-prefix (S4.5, big-dst returns ds never cap);
  COMP -> 0 pending u3.

## Gaps / ambiguities (implementer choice + needed vector)
- G1 END-trailing split: S2.8 zero-trailing vs S4.8 ignore-16B. Choice:
  sizer strict, decoder lenient. Need battery: valid stream + 16B trail
  for sizer vs decoder expected values.
- G2 COMP field widths: spec names bo/fo without widths. Choice: u16 LE,
  hdr 9, footer 10 (five u16 S2.5). Evidence: bo<9 (C4) pins hdr 9;
  n22 COMP 23B (S3.13) impossible with u32 hdr (min 24+END). Need
  byte-layout pin vector.
- G3 bo/fo base: assumed block-start offsets; block len fo+10. Alt base
  (post-header) breaks C4. Need (bo,fo,blocklen) triple vector.
- G4 C7 scope: "no trailing past END region" strict vs "C7-tail garbage
  ignored, no over-read" vs "16B ignored". Choice: walker enforces
  no-gap (block end -> next tag/END) + END-exact; decoder ignores
  post-END. Need C7-tail forge + over-read probe.
- G5 RAW-1000 reject (S2.4): no RAW limit besides MAX found. Choice:
  any ds in [1,MAX] ACCEPT. Need RAW-1000 vector reason (size cap?
  TIER-1? C7?).
- G6 Sizer depth: walker checks C2-C6 + tags + trunc only; footer
  modes/counts (S2.5/S2.6), Kraft, replay C13-C21 unchecked ("framing
  only" per lzmesh.h). If sizer must reject payload-invalid, over-ACCEPT.
  Need sizer-vs-decoder matrix on count0-HUFF / bad-Kraft forges.
- G7 Entry gate on sizer: applied src_size>MAX -> 0 by analogy (S6.5
  gates src|cap on decode). If decode-only, sizer over-rejects >2G.
  srclen-half unprobed (U4) anyway.
- G8 Total overflow: 64-bit size_t assumed; overflow -> 0. Need 2x1G
  (MAX+1) + 3x1G PARTIAL-exact vectors (S6.5).
- G9 NULL/SIGSEGV: Apple crash vectors recorded; port returns 0 safe.
  Intentional divergence. Need harness ruling (expect 0, not crash).
- G10 Trunc vs short-dst priority: cap-prefix wins when prefix bytes
  present, else 0. Assumes "truncation 19/23 -> 0" ran at cap>=needed.
  Need cap-ladder x trunc-matrix.
- G11 COMP in decode: returns 0 (u3 pending). RAW-only streams fully
  work; COMP streams fail until u3. Scratch param ignored (RAW needs
  none); undersize-scratch OOB gate (S1.5/API-SAFETY M3) not enforced.
- G12 Recents across RAW (S3.12) save/restore: no state yet, deferred u3.
- G13 Terminator overhang +2 clamp (S2.8): COMP-internal, deferred u3.
- G14 ret0-dst garbage (S2.2 speculative copy, API-SAFETY ret0=garbage):
  port leaves only validated prefix, no speculative bytes. Assumes
  harness checks ret, not garbage bytes.
- G15 Endianness: LE from S1.7 `00 01 00 00 00 41 ff`. No explicit LE
  clause; whole port flips if BE (vector pins LE).
- G16 bo==fo (empty bitstream) ACCEPT per S3.2 "bitstream without H
  legal". If min-size exists, over-ACCEPT.

## Compile
- xcrun clang -std=c11 -Wall -Wextra -c lzmesh_dec.c -I portrepo/include:
  OK, zero warnings (this run).
