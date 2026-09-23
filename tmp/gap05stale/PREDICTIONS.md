# GAP05STALE PREDICTIONS — committed BEFORE probes run
Style: terse fragments. Deck covers 64 cells. No probe output consulted.
Date: 2026-09-17. Wall: LZMESH docs/03+02(1-1001)+10§10.2-one-window+GAPTABLE only.

## 0. Operational definitions (own, from allowed spec only)
- block parse: S2.8 walk, S2.3 header, S2.5 footer, S3.3 lane partition.
- lane i: payload slice, len L_i bytes. region R=footer-bitstream. ib=top5(final byte).
- consumed_bits C_i: own Huffman replay per S3.7/S3.8/S3.5/S3.6/S3.11 (lane0-only header
  33+32b, round-robin i%8 for packed-lengths/symbols/suffix). Track per-lane bitpos.
- pad k_i = L_i*8 - C_i. Expect 0<=k_i<=7. Whole-stale if k_i>=8 or C_i>L_i*8 (negative).
- pad value: high k_i bits of lane final byte (LSB-first writer, S5.6). Zero iff ==0.
- EVENT = lane with L_i>0 AND (k_i<0 OR k_i>=8 OR padbits!=0). Record: block idx,
  blk offset of lane final byte, lane, L_i, C_i, k_i, final byte value, padbits value,
  active substream at lane end, footer counts (tok/len/lit/dist), modes.
- rollback-footprint (from S5.5): substream with mode RAW AND count>10 AND distinct>1
  (survived tests 1-3, failed test 4 after speculative Huffman write, lanes rolled back).
  REPEAT/count<=10/single-value/empty/HUFFMAN = no-footprint.
- MOK per cell: decode len==input len AND bytes identical AND re-encode byte-identical
  (determinism S5.1) AND S2.8 walk exact (sum ds==input len, FF on final byte, 0 trailing).
- corpora: own synthetic only, Python random.Random(seed), no external files.
  TEXT: skewed alpha (a-z+space, fixed weights). RAND8: uniform 8 bytes 0x41-0x48.
  PER8: 'ABCDEFGH' repeat + seed-mutations every 997B. MIX: half TEXT + half uniform 0-255.
  BIN: {0x00,0xFF} p 0.7/0.3. RUN: 'A'*N baseline.
- sizes: N=60000 main. RUN N=60000.
- levels: 0xE00,0xE01,0xE05,0xE09.

## 1. Cell matrix (64)
IDs: C-TEXT/R8/P8/MIX/BIN x S1/S2/S3 x L00/L01/L05/L09 = 60 + RUNx4 = 64.
N=60000 all.

TEXT-S1-L00 001, TEXT-S1-L01 002, TEXT-S1-L05 003, TEXT-S1-L09 004,
TEXT-S2-L00 005, TEXT-S2-L01 006, TEXT-S2-L05 007, TEXT-S2-L09 008,
TEXT-S3-L00 009, TEXT-S3-L01 010, TEXT-S3-L05 011, TEXT-S3-L09 012,
R8-S1-L00 013, R8-S1-L01 014, R8-S1-L05 015, R8-S1-L09 016,
R8-S2-L00 017, R8-S2-L01 018, R8-S2-L05 019, R8-S2-L09 020,
R8-S3-L00 021, R8-S3-L01 022, R8-S3-L05 023, R8-S3-L09 024,
P8-S1-L00 025, P8-S1-L01 026, P8-S1-L05 027, P8-S1-L09 028,
P8-S2-L00 029, P8-S2-L01 030, P8-S2-L05 031, P8-S2-L09 032,
P8-S3-L00 033, P8-S3-L01 034, P8-S3-L05 035, P8-S3-L09 036,
MIX-S1-L00 037, MIX-S1-L01 038, MIX-S1-L05 039, MIX-S1-L09 040,
MIX-S2-L00 041, MIX-S2-L01 042, MIX-S2-L05 043, MIX-S2-L09 044,
MIX-S3-L00 045, MIX-S3-L01 046, MIX-S3-L05 047, MIX-S3-L09 048,
BIN-S1-L00 049, BIN-S1-L01 050, BIN-S1-L05 051, BIN-S1-L09 052,
BIN-S2-L00 053, BIN-S2-L01 054, BIN-S2-L05 055, BIN-S2-L09 056,
BIN-S3-L00 057, BIN-S3-L01 058, BIN-S3-L05 059, BIN-S3-L09 060,
RUN-L00 061, RUN-L01 062, RUN-L05 063, RUN-L09 064.

## 2. Primary predictions (H0 ZERO-RULE, from S5.6.b)
- P-MOK-ALL: 64/64 MOK pass. No trunc, no mismatch, re-encode identical, walk exact.
- P-BLOCKS-RUN: 061-064 each 1 compressed block, empty bitstream (bs==ft), flags 0x0009-shape
  (lit REPEAT, tok REPEAT, len RAW, dist RAW count0), 0 lanes, 0 events.
- P-BLOCKS-TEXT-L05/L09 (003,004,007,008,011,012): 2-3 compressed blocks (9.5K/22K warmup
  per S2.9.c/S5.4), all HUFFMAN lit+tok+len, dist HUFFMAN or REPEAT, 0 events.
- P-BLOCKS-TEXT-L00/L01: 2-4 blocks, lit HUFFMAN, tok/len/dist small or REPEAT/RAW, 0 events.
- P-BLOCKS-R8: 1-3 blocks. Lit HUFFMAN (8 symbols, 1 group). Tok/len HUFFMAN. Dist varies.
  0 events. Possible 1 raw block if Huffman test4 fails on noisy substream — still 0 events.
- P-BLOCKS-P8: 1-2 blocks. Few distances (period 8) → dist REPEAT (single value) or HUFFMAN
  small. Lit small (mutations only) → REPEAT or RAW count<=10 or HUFFMAN. Tok HUFFMAN. 0 events.
- P-BLOCKS-MIX: 2-4 blocks, ≥1 block covering random half may be raw (S5.3 step3) or HUFFMAN
  with large counts. Compressed blocks 0 events. Raw blocks skipped (no lanes).
- P-BLOCKS-BIN: 1-3 blocks. Lit HUFFMAN (2 symbols, 1 group). 0 events.
- P-PAD-ALL: 0 nonzero events across all 64 cells, all lanes k in 0..7, padbits 0.
- P-K-DIST: k uniform-ish 0..7 across lanes (bit_count mod 8 random), mean ~3.5. No k>=8.
- P-FOOTPRINT: rollback-footprint substreams rare (<10% blocks); where present, still 0 events
  (stale bytes overwritten per S5.5.b last sentence).
- P-REPRO: re-encode identical bytes all cells (S5.1 deterministic), incl lane tails.

## 3. Alternative hypotheses (falsifiers, quantitative)
- H1 ROLLBACK-RESIDUE: nonzero events occur ONLY in blocks with ≥1 footprint substream
  (RAW count>10 distinct>1). Predict: if any event, P(event|footprint)>0.5 and
  P(event|no-footprint)=0. Event lanes cluster in lanes last written by rolled-back substream
  (likely all 8 lanes or lane0 header residue). Values vary with input (not constant).
  k may be >=8 (whole stale bytes) in ≤30% events.
- H2 DETERMINISTIC-FUNCTION: nonzero events follow f(input,level,lane,k) independent of
  footprint. Predict: same (corpus,seed,level) re-encode → identical event bytes (determinism);
  event value constant per (k,lane) across seeds (e.g., pad=0xFF>>k or 0x80 pattern) with
  exact match ≥90%; occurs also in no-footprint blocks.
- H3 ENCODER-BUG-SHAPE: nonzero only at specific (level,corpus) e.g., L00-only or MIX-only.
  Predict isolation to ≤2 levels or 1 corpus.
- H4 PARSER-ARTIFACT: own consumed-bits replay wrong (batching/order/suffix), producing fake
  k<0 or k>=8 on HUFFMAN-dist blocks. Discriminator: fake events vanish when suffix pass
  excluded (recompute C_i pre-suffix); real stale persists. Predict 0 fake after fix.

## 4. Fit rule + verdict criteria (pre-committed)
- Fit inputs per event: blkoff, lane, L_i, C_i, k_i, final byte, padbits, substream, counts,
  modes, footprint flag, level, corpus, seed.
- VERDICT ZERO-RULE if 0 events AND ≥40 compressed blocks with nonempty bitstream observed
  AND ≥200 lanes with L_i>0 AND all MOK pass. Port MUST: zero pad bits (S5.6.b), no stale.
  Closes CR-099 as no-op with power stated.
- VERDICT ROLLBACK-RESIDUE if ≥1 event AND all events in footprint blocks AND
  Fisher exact footprint-vs-event p<0.01. Port MUST: reproduce rollback-restore-bitcounts-only
  + S3.6/S5.6 write order + overwrite semantics; exact stale bytes from speculative write
  (need encoder-side replay to match). State exact pattern table.
- VERDICT DETERMINISTIC-FUNCTION if ≥1 event AND (any event in no-footprint block OR
  value const per (k,lane) ≥90%). Port MUST: implement f exactly (table). State f.
- Else NARROWED-ALTERNATIVES: list surviving hypotheses + discriminating next probe.
- Every claim in GAP05STALE.md: pred id + meas + bytes + transcript path.

## 5. Port MUST predictions (pre-committed, to confirm/refute)
- PM-1: zero pad bits (S5.6.b) sufficient for byte-identity on 64/64 cells.
- PM-2: no whole-stale bytes (k>=8) in any lane.
- PM-3: rollback (S5.5.b) unobservable in final bytes (fully overwritten).
- PM-4: lane assignment i%8 + lane0-only header sufficient to reproduce lane tails.

## 6. Probe plan (tools only: dlopen /usr/lib/libcompression.dylib + own parser)
- probe.py: ctypes dlopen, encode/decode, gen corpora, parse S2/S3, Huffman replay, pad census,
  MOK checks, per-cell JSON + human log. No other inputs.
- run_all.sh: runs 64 cells, saves logs/ per cell + SUMMARY.csv.
- decode_all: Apple decode every cell + re-encode + walk.
- No probes run before this file committed. Transcript: write order proves it (PREDICTIONS.md
  mtime < any log mtime).

## 7. Power analysis (pre)
- 60 N=60K cells x ~2 blocks x ~8 lanes ≈ 800+ lane observations. Zero events → 95% upper bound
  event rate <0.4% per lane (rule of three). Sufficient to close CR-099 as no-op if zero.
- If events rare (<1%), 64 cells may miss; then verdict NARROWED + recommend extended sweep.

## 8. Risks / confounds (pre)
- Own Huffman replay bugs → fake events (H4). Mitigate: Kraft checks, cross-check C_i<=L_i*8,
  suffix-excluded recompute, log decode failures separately (not events).
- E00 literal-only grammar uncertainty (S5.7.c) → block/mode mispredicts OK, pad prediction stands.
- MIX raw blocks → fewer lanes, still ≥200 lanes expected overall.
- libcompression version differences → record host build + dylib hash (own measurement, allowed
  via dlopen harness + system tools on own files only; no binary redistribution).

END PREDICTIONS.
