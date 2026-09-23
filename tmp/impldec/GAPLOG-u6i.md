# GAPLOG-u6i — dec DEC-MTF dedup fix (R-E-B8, live bug)

Owner: u6i. Sources: SPECFINAL-v2 + AMENDLOG + App-F-ADJUD, lzmesh.h,
DECISIONS.md, lzmesh_dec.c, GAPLOG-u6b/u6h, AUDIT.md, OPEN-FIXES.md
(refreshed TOP-1), REFRESH-NOTES.md (G13 escalated). No other reads.
No commits. C11 -Wall -Wextra clean.

## Target (OPEN-FIXES rank-1, F-ADJUD R-E-B8 DEDUP PROBABLE-strong)
- Dec `lz_u3_recents_push` = plain shift on EVERY token (incl rep) = LIVE
  misdecode on HEAD (fetch+Huffman landed M9/M13 without fix). Wrong d on
  rep-after-rep -> wrong output bytes (DEC_DIFF risk, worse than fail-closed).
- Rule (F §2 + draft D1): rep slot k>0: move recent[k] to front, shift
  recent[0..k-1] down one each, recent[k+1..3] UNCHANGED (prior occurrence
  removed, never duplicated). rep0 = no-op. New-dist: insert front, shift
  all down, drop slot3 (existing push behavior, unchanged limb per R4-15).
- CR-140: rep1 from (4,3,2,1) -> (3,4,2,1); rep2 -> (2,4,3,1). sel0 no-op.
- Confirmatory vector (F §2): forge (4,3,2,1), rep1 then rep2: dedup d=2,
  plain shift d=3. Minor open: new-dist value equal to existing slot
  (unpinned; gate byte-identity; decoder keeps insert-shift-drop there).

## Design (minimal, MTF region only)
- Keep `lz_u3_recents_push(r,d)` = new-dist insert-shift-drop; fix its
  comment (was "16B move-to-front ... per token", now new-dist-only).
- Add `lz_u3_recents_rep(r,k)`: k==0 no-op; else tmp=r[k], shift
  r[0..k-1] down one, r[0]=tmp, r[k+1..3] untouched.
- Replay call site (post match-copy): `sel<=3 ? rep(recent,sel) :
  push(recent,d)`. sel in scope; d unused on rep path.
- No fetch/Huffman/suffix/replay-order touch. u6b/u6h code untouched
  outside the one call-site branch.

## Trigger vectors (synthetic COMP, RAW lanes, no Huffman)
- Scaffold (both): lit=5 RAW "ABCDE", tok=6 RAW, len=0 RAW, dist=4 RAW
  (dsyms 00 01 02 03 = sb0 new d=1,2,3,4 -> recents (4,3,2,1)); bo=24,
  lanes 5B (payload 1B + 4B index, ib=1, all-zero fields), fo=29,
  footer modes=0 cnt 6,0,5,4, +END. Early new toks len_f=6 (ml8) so
  ds>fo (C6 strict; first draft ds=17/19 tripped C6, corrected here).
- V1 rep1->rep2: toks A6 26 26 26 88 10, ds=41. rep1 d=3 both models;
  rep2: dedup d=2, shift d=3. byte39 = C (dedup) vs E (shift).
  Expect 41B: 41 42 [43 x33] 44 45 43 44 43 44.
- V2 rep0->rep3: toks A6 26 26 26 82 18, ds=43. rep0: dedup no-op vs
  shift dup-front; rep3: dedup d=1, shift d=2. byte41 = E (dedup)
  vs D (shift). Expect 43B: 41 42 [43 x33] 44 45 43 43 44 45 45 45.

## Flush 1 (checkpoint)
- Reads: OPEN-FIXES rank-1/C4, F-ADJUD §2+D1, REFRESH G13, AUDIT E-B8,
  u6b F1-F4, u6h F1-F4, dec.c full (693->~1400 lines; MTF = push +
  1 call site line ~1159). v2 S3.12 + AMENDLOG read next.
- Next: implement ordered fix, probe V1/V2, no-regress check, compile.

## Flush 2 (fix LANDED)
- `lz_u3_recents_push` re-scoped: new-dist insert-shift-drop only; comment
  fixed (G-u3-1 "16B per token" retired; k=3-only idiom per F-ADJUD).
- New `lz_u3_recents_rep(r,k)`: k==0/guard no-op; else move-to-front
  with r[k+1..3] untouched (dedup). u3 banner re-pinned (MTF dedup).
- Replay call site: `sel<=3 ? rep(recent,sel) : push(recent,d)`.
  3 small unique-match edits, MTF region only; fetch/Huffman/suffix/
  replay-order/gates untouched.

## Flush 3 (verify + compile, FINAL u6i)
- Compile: `cc -std=c11 -Wall -Wextra -c` OK zero warnings (SYNTAX-OK).
- Probe 3/3 (stdin harness, self-cleaning binary, rm after, zero files
  kept): V0 RAW sanity 1B PASS; V1 rep1->rep2 41B PASS byte39=C
  (shift model predicts E -> old code misdecoded here); V2 rep0->rep3
  43B PASS byte41=E (shift predicts D). Misdecode gone on both
  trigger vectors; rep0 no-op confirmed via V2 chain.
- No fetch-chain regression: V1/V2 decode end-to-end through u6b/u6h
  chain (RAW fetch, lanes_parse, sb0 suffix slots, dist_resolve, E1
  replay, C8..C21 gates all green). Huffman path zero-diff.
- Gaps: battery/oracle proof pending (local forges only; F §2 Apple
  byte-compare still owed at merge); new-dist-dup-slot minor stays
  unpinned (insert-shift-drop kept, gate byte-identity per F §2).
  No commits. Wall kept. Files: lzmesh_dec.c +24/-4 net; GAPLOG-u6i.
