# GAPLOG-u6h — dec RACER H (Huffman + suffix-continued close, G7)

Owner: u6h. Sources: SPECFINAL-v2 + AMENDLOG, lzmesh.h, DECISIONS.md,
lzmesh_dec.c, GAPLOG-u6b, AUDIT.md, VERDICT-DRAFT.md. No other reads.
RACE: sibling u6g concurrent — re-read before each edit, small
unique-match edits, Huffman/suffix regions only. No commits.

## Target (VERDICT G7 PARTIAL: B2/B4/B5 landed, B1 half, B3 open)
- u6b landed: D-B4 counts, D-B5 pre-emit, D-B2 len codec, D-B1 RAW/REPEAT
  fetch (Huffman FAIL-closed), D-B3 suffix at bitpos0 (no-Huffman only).
- u6h: Huffman header chain + tables + round-robin decode (Q4/S3.7/S3.8/
  S3.5/S3.6) + fetch wiring + suffix-from-continued-bitpos. No u6b redo:
  lanes_parse/suffix_bits/dist_resolve/ss_byte/decode_len untouched.

## Design (spec-pinned; choices G-u6h-*)
- Header per Huffman substream from lane0 continued bitpos: 11x3b meta,
  32b bitmap LSB-first; gates bitmap!=0, meta vals<=7, meta max<=5
  (G-u6h-META5: S3.7 maxlen 5/10; 6-7 reject, fail-closed), Kraft==1024
  both levels 10-bit-norm (u2 gates).
- used=8*popcount; used lengths round-robin lanes j%8 (S3.5); scatter
  ascending set-bit groups; extra-zero-group tolerated naturally.
- Main table 256 syms maxlen 10; canonical ascending, rbit LSB-first,
  2^maxlen table-index (no tree-walk); count symbols round-robin j%8.
- Lane assignment resets per sequence (j%8; header always lane0; suffix
  i%8 per S6.1); per-lane bitpos persists, no re-align (S3.6/S3.8/S3.11).
  G-u6h-LANERESET. Batch-40/16 == sequential round-robin given linear
  lanes + no re-align (G-u6h-BATCH-EQUIV); 40/16 mult-of-8 so batch
  edges never shift lanes.
- Degenerate single-nonzero-len==1 -> two 1-bit codes (used + smallest
  unused dummy); dummy decode REJECTs (fail-closed, G-u6h-DUMMY).
  Single-len!=1 (incl len10-sum1) REJECTs per S3.8.
- Peek zero-pads past lane end (S3.4 overread tolerance); consume
  strictly gated (equality passes, true overrun rejects).
- Buffers: malloc per Huffman substream (count bytes); free in
  comp_block all paths + fetch-fail partials. Rationale: counts<=64K
  each, stack too small, scratch layout+ceiling OPEN (D-B7 "implement
  nothing"), statics forbidden (M9). Malloc-fail -> reject.
  stdlib decls local-extern in-region (file-top include outside
  write-allow; merge may hoist to #include <stdlib.h>). G-u6h-MALLOC.
- Suffix: u6b path reused unmodified; continuation automatic via
  bitpos. Lanes required iff any-Huffman || dist>0.

## Flush 1 (checkpoint)
- Read v2 S3.3-S3.8/S3.11/S6.1 + u6b F1-F4 + AUDIT decoder MINORs
  (D-B6 pre-reject kept, D-B7 OPEN hold, D-B10 hold) + VERDICT G7.
- Next: sibling-region check, then Huffman build/decode + fetch wire.

## Flush 2 (Huffman decode LANDED)
- Sibling u6g at reads-only checkpoint 0 (no code); E-AMEND2 adds no
  Huffman constraint (decoder S3.8 stands). No race contact so far.
- Inserted u6h section pre-fetch (~290 lines, lz_u6h_* prefix avoids
  u6g collision): rev/peek/read_bits/build/decode_sym/substream +
  alloc/free_ss. Table-index 2^maxlen, canonical ascending rbit
  LSB-first, Kraft==1024 both levels via u2 gates, meta cap 5
  (G-u6h-META5), bitmap!=0, used=8*popcount round-robin, ascending
  scatter, count symbols round-robin, lane-reset/bitpos-persist
  (G-u6h-LANERESET), batch-equiv (G-u6h-BATCH-EQUIV), S3.4 peek-pad +
  strict consume, malloc bufs + local stdlib decls (G-u6h-MALLOC).
- REVISED G-u6h-DUMMY -> G-u6h-DUP: degenerate single-len-1 fills full
  table with used symbol (both 1-bit patterns decode it). Why: used
  pattern depends on dummy index; dup robust to unknown index +
  S3.2 single-value-accept (harness-tested); dummy-pattern-reject
  unlisted in spec. Residual: over-accept on adversarial dummy-pattern
  forges only. Single-len!=1 (incl len10-sum1) still rejects.
- Hand-check vs S3.8 h_skew250 lane0 bytes `09 00 00 00 00 02 ...`:
  meta[1,1,0..] LSB-first -> byte0 0x09 MATCH; bitmap 0x100 bit8 ->
  lane bit 41 -> byte5 0x02 MATCH. Header layout Apple-confirmed.
- u6b code untouched (lanes_parse/suffix/replay/decode_len intact);
  u6b comments re Huffman-pending now stale (merge re-pin, D-B9 style).

## Flush 3 (suffix-continued wired)
- Fetch: any_huf flag, byte loop skips mode-2 (0 bytes), lanes iff
  any-Huffman || dist>0, Huffman decode in fetch order with malloc +
  fail-path free_ss. comp_block frees both replay paths. u6b
  suffix_bits/dist_resolve reused unmodified; continuation automatic
  via bitpos (S3.6/S3.11). No-Huffman paths byte-identical logic.
- Next: compile + stdin probe (u6b 8-vector regression + Huffman
  roundtrip/reject battery + h_skew250 header parse).

## Flush 4 (verify + compile, FINAL u6h)
- Compile: cc -std=c11 -Wall -Wextra -c -o /dev/null OK zero warnings.
- Probe 25/25 (stdin `cc -x c`, self-cleaning /tmp binary, rm after
  run, zero files kept): A1-A9 u6b regression intact (rep13, caps,
  C8/C12/lit0, RAW, sb0-33, sb1-C13, FETCH2); B1a direct 2-sym;
  B1b full lit-Huff ds33; B3 chained lit+tok Huff ds211 (S3.6);
  B4 Huff-dist + suffix-continued ds53 (S3.11 core claim); B5a 41-sym
  batch-40 cross; B5b 17-suffix wrap-concat; B6a-f rejects (Kraft-over,
  bitmap0, meta6, len10-sum1, trunc, count0); B7 h_skew250 bytes parse
  to meta[1,1,0..]+bitmap 0x100 (Apple-grounded layout proof); B8
  2nd-header Kraft-over; B9 meta-degenerate DUP.
- ASan subset 7/7, zero reports (OOB/UAF clean on malloc/table paths).
  macOS ASan lacks LSan: leak-freedom by construction only
  (fetch-fail free_ss + comp_block both-path free); Linux re-check
  at merge.
- Gaps/risks (battery-gated, no oracle contact): G-u6h-LANERESET +
  final-symbol round-robin need Apple-vector proof; G-u6h-DUP
  over-accepts adversarial dummy-pattern forges (unlisted in spec);
  G-u6h-META5 (meta 6-7 reject) unconfirmed; probe packer shares
  canonical-convention reading (independent check = FUZZDEC rerun);
  R-011 H1 corners still gated; u6b Huffman-pending comments stale
  (merge re-pin D-B9 style); local stdlib decls may hoist to include.
- G7: D-B1-full + D-B3-continued LANDED per probe; oracle proof
  pending battery. No sibling contact (u6g reads-only). No commits.
  Files: lzmesh_dec.c +290/-8 net; GAPLOG-u6h this file.
