# GAPLOG-u6d — racer D (decoder fetch chain D-B1/B2/B3 + D-B4/D-B5 + MINORs)

Flush-1 (checkpoint-first): resume checked, no u6d prior flush (file new).
Siblings u6a/u6b/u6c own their logs; this log is D-only.
Wall: SPEC-v2 + lane + AUDIT + FUZZDEC/COMP-VERIFY + OPEN-FIXES only.

## Resume
- impldec/lzmesh_dec.c read (693 lines): fetch fail-closed (D-B1), lit_run/match_len fail-closed (D-B2), sel4..7 fetch-fail (D-B3), no counts_ok (D-B4), no first-byte pre-emit (D-B5).
- AUDIT.md read: D-B1/B2/B3 shipped-MAJOR shared root; D-B4/D-B5 latent-MAJOR; D-B6/D-B10 MINORs.
- OPEN-FIXES.md read: rank-1 = D-B1/B2/B3 fetch chain; rank-4 = D-B4+D-B5 land WITH fetch.
- SPECFINAL-v2 S1-S4 read (S3.3 Q3 index-at-END, S3.8 Q4 header chain, S3.7 tables, S3.5 batch-40/16, S3.6 chain order, S3.4 equality+overread).
- lzmesh.h read (API shape only).

## Plan (smallest fix-first)
1. D-B1 root alone: Q3 index parse (ib=last>>3, isize=max(4,(7*ib+12)>>3), 7 LSB fields, lane7=remainder, region>index, starts<=payload) + RAW/REPEAT fetch + HUFFMAN header-chain skeleton fail-closed where R-011/R-018 open. Flush.
2. D-B2: Q5/Q6 decode_len escapes + lit_run=lit-1 + ml=mc+2. Flush.
3. D-B3: Q7 suffix pass i%8 batch-16. Flush.
4. D-B4 counts_ok + D-B5 pre-emit + D-B6 note + D-B10 defer + compile.

## Status
- Flush-1: no code edits yet. Next: read SPEC S5-S7 + AMENDLOG + DECISIONS + FUZZDEC + COMP-VERIFY for vectors, then land D-B1 root.
