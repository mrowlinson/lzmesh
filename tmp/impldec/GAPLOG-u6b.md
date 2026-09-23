# GAPLOG-u6b — dec RACER B (D-B1/B2/B3 fetch + D-B4/D-B5 + MINORs)

Owner: u6b. Sources: SPECFINAL-v2 + AMENDLOG + APPENDIX-E-AMEND2, lzmesh.h,
DECISIONS.md, lzmesh_dec.c, GAPLOG-u1/u2/u3b, AUDIT.md, FUZZDEC.md. No other reads.
RACE: sibling A on u6a; small unique-match edits; re-read before each edit.
Checkpoint: no u6/u6a/u6b flushes found at start (storm-killed); fresh start.

## Plan (AUDIT §5 + AMEND2 §3 order)
- D-B4 counts_ok (Q12): tok!=0; tok/len/lit<=ds; dist<=tok; pre-replay.
- D-B5 first-byte pre-emit (S4.1/Q18 + S3.10 total identity).
- D-B2 len codec (Q5/Q6): decode_len escapes + rep/new + ml=mc+2 + mc0 accept.
- D-B1 fetch (Q3/Q4/S3.7): index-at-END + header chain + tables; RAW/REPEAT first.
- D-B3 suffix (Q7/S6.1): post-4th-substream i%8 batch-16 + sb0-advance; R-011 gated.
- MINORs: D-B6 Q14 deviation note; D-B7 OPEN hold; D-B10 perf hold.
- Target: close DEC_ZERO_ASYM (52.6% valid Apple refused) + -Wall -Wextra clean.

## Flush 1 (checkpoint)
- Read lane + SPEC + AUDIT + FUZZDEC. No code edits yet. Next: D-B4 + D-B5.

## Flush 2 (D-B4 + D-B5 + D-B2, compile green)
- D-B4: lz_u2_counts_ok (C8 tok!=0; C9/10/11 tok/len/lit<=ds; C12 dist<=tok)
  + pre-replay call in lz_u3_comp_block. Latent, still fetch-masked.
- D-B5: replay pre-emit literals[0] when is_first_block (wblk/lit_used start
  1, cap room==1 early-return, first_lit_ok hoisted pre-loop).
- D-B2: ss_byte helper (RAW/REPEAT/HUFFMAN-decoded) + decode_len
  (short!=esc direct; esc+extra 1B; esc+u32 5B on extra==255) + lit_run
  (esc 3) + match_len (rep esc7 / new esc31, ml=mc+2, mc0 accept).
  Choices: G-u6b-LIT1 lit_run no-minus-one (257/258 step pins); 5B form
  escape+u32 pins S3.13 mc16777213 (SPEC wording ambiguous).
- D-B6: kept pre-reject (ret-0-identical per App C); deviation G-u6b-LITQ14,
  R-115 open. D-B7 OPEN hold (no T-cap). D-B10 hold (bytewise loop kept).
- Replay: token/lit reads via ss_byte (REPEAT-safe), overflow-safe C18
  (run>ds-wblk) + cap (run>room-wblk) checks, len_used wired to C19.
- Compile: cc -std=c11 -Wall -Wextra -c OK zero warnings.
- Next: D-B1 RAW/REPEAT fetch ([9,bo) fetch-order) + D-B3 suffix (RAW lanes).

## Flush 3 (D-B1 RAW/REPEAT + D-B3 suffix, probe OK)
- D-B1: fetch [9,bo) fetch-order lit,tok,len,dist (RAW n bytes, REPEAT 1B).
  G-u6b-FETCH1 exact-match; G-u6b-FETCH2 empty lanes iff dist==0. S3.13
  lit1+tok1+len5=7=[9,16) pins byte-region model. Huffman still FAILs.
- D-B3: lanes_parse (ib=last>>3 1..23, index_size=max(4,(7*ib+12)>>3),
  7 LSB-first ib-bit fields, lane7 remainder, starts<=payload) + suffix_bits
  (LSB-first, sb bits, strict bounds, sb0 0-bit) + dist_resolve new path
  (dsym sb/low3, lane idx%8, d via dist). R-011 accepted RAW-only.
- Replay/comp_block: lanes threaded (mutable bitpos), dist_used wired C20.
- Probe (synthetic, scratch): rep-only ds13 (tok 0x07 esc) 13xA OK; cap1/2
  prefixes OK; C8/C12/lit0 rejects OK; raw1 intact OK; new-dist sb0 ds33
  33xA OK; sb1 d13 C13-reject OK (suffix runs). 13/13 pass.
- Compile: -std=c11 -Wall -Wextra clean, probe -Wall -Wextra clean.
- Gap: Huffman headers/tables/batched decode (Q4/S3.7/S3.8/S3.5) pending;
  any Huffman mode FAILs closed. DEC_ZERO_ASYM partially closed (no-Huffman
  COMP now accepts; Huffman COMP still refuses).
- Next: Huffman (Q4 chain + S3.7 tables + S3.5 batch) or flush+report if
  time-boxed; sibling A may hold Huffman.

## Flush 4 (final u6b)
- Held Huffman fail-closed (no unverified accept; preserves 0 DEC_DIFF
  posture). Rationale: Q4/S3.7 canonical-rbit table-index + S3.5 batch
  without Apple vectors risks silent misdecode; strict-fail keeps
  fail-closed, leaves accept gap for Huffman COMP (sibling/merge).
- Files: lzmesh_dec.c 693->1063 lines; GAPLOG-u6b 54 lines. No commits.
- Compile: cc -std=c11 -Wall -Wextra -c -o /dev/null OK zero warnings.
- Probe: 13/13 synthetic pass (rep/new-dist/caps/gates/raw); scratch
  probe files removed per repo tmp rule (results pinned here).
- Gaps: Huffman (Q4/S3.7/S3.8/S3.5); R-011 H1 corners; D-B7 T-cap OPEN;
  G-u6b-LIT1/G-u6b-FETCH1/FETCH2 await battery/FUZZDEC rerun.
