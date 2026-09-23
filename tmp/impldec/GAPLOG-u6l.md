# GAPLOG-u6l — dec ZERO-ASYM closer (ZA 131+1475)

Owner: u6l. Sources: SPECFINAL-v2 + AMENDLOG, lzmesh.h, DECISIONS.md,
lzmesh_dec.c, GAPLOG-u6b/u6h/u6i/u6j, AUDIT.md, FUZZDEC-R3.md.
No other reads. No commits. C11 -Wall -Wextra clean.
RACE: exprevfix sibling on u6k (EXP-CAP/REV) — re-read before each
edit, small unique-match edits, stay OUT of u6k regions (cap/reverse).

## Target (FUZZDEC-R3 ZA remainder, row-identical R2->R3)
- DEC_ZERO_ASYM valid 131 (e01 49 / e05 41 / e09 41; e00 closed).
- DEC_ZERO_ASYM mut 1475. REV 16 separate (u6k). Valid-DIFF 0 (hold).
- Repros: R3R3 valid s01-n33-period e01 (33B->24B, oracle ok, port
  refused); R3R4 mut s00-n129-period e01 (port refused). Both e01 small.

## Theory (v2 accept rules vs code)
- e00 (L0: tc1 dc0, no dist) closed; e01/e05/e09 (dc>0) refuse.
  Prime suspect: dist/suffix lane gating, not MTF/Huffman (R3 proves
  MTF closed, Huffman 8/8 oracle-exact at merge).
- SPEC S3.3 empty-payload (region==index) REJECTs; S6.1 routes sb0
  through lanes with 0 bits. For sb0-only no-Huffman blocks (0 suffix
  bits, no lane payload), only valid encoding is fo==bo (empty lanes).
  Apple must emit fo==bo there. Port lz_u3_fetch requires fo>bo when
  dist>0 -> rejects valid sb0-only. Matches small-e01 shape (d<=8).
- Second: unused-nonempty (fo>bo, dist==0, no Huffman) rejected by
  FETCH2; E-decode tolerance (over-long ACCEPT) says parse+ignore.
- Fix: accept-path leniency in fetch only. No cap/reverse touch.

## Flush 1 (reads done)
- Read R3 ZA summary + v2 S3.3/S3.11/S6.1/S4 accept sections +
  u6b F1-F4 + u6h F1-F4 + u6i F1-F3 + u6j F1-F3 + AUDIT + h/DECISIONS.
- u6k gaplog absent (sibling not flushed); u6k regions = EXP-CAP
  (S4.5/S4.4 cap clamp, replay/match_copy) + REV (gate tightening).
  This lane: fetch lanes-required logic only.
- Next: implement fetch empty/unused accept + compile + probe.

## Flush 2 (fix LANDED + compile green)
- lz_u3_fetch lanes-required: empty (fo==bo) accepted iff no Huffman
  (sb0-only no-Huffman valid encoding; sb>0 fails closed at resolve).
  Unused-nonempty (fo>bo, dist==0, no Huffman) falls through to
  parse+ignore (E-decode over-long ACCEPT; invalid index still rejects
  per S3.3.d). G-u6b-FETCH2 superseded. dist_n local removed (ns[3]
  from cnt[3] direct). 3 small unique-match edits, fetch region only;
  u6k EXP-CAP/REV regions untouched.
- Compile: cc -std=c11 -Wall -Wextra -c OK zero warnings (COMPILE-OK).
- Next: probe fo==bo sb0 accept + sb>0 reject + V1-lanes regress.

## Flush 3 (verify ZA-accept + no-DIFF, FINAL u6l)
- Probe 5/5 (stdin C, <repo>/tmp/ binary, rm after, zero files kept):
  A fo==bo sb0-only 41B ACCEPT byte-exact (was fetch-FAIL before fix;
  u6i V1 shape minus lanes, byte39=C dedup intact); B fo==bo sb>0
  REJECT 0 (fail-closed, missing suffix bits); D V1 with-lanes 41B
  byte-exact (no regress, Huffman/suffix/MTF paths untouched).
- ZA rows: synthetic Apple-shape (sb0-only fo==bo) now accepts+equal.
  True R3 ZA 131+1475 closure count needs fuzz rerun (vectors + oracle
  outside lane wall; parent/coordinator runs decfuzz with stable seeds).
  Prediction: sb0-only no-Huffman valid/mut rows flip refused->equal;
  sb>0/Huffman rows unchanged (already handled or separate cause).
- No new DIFFs: new accepts decode via unchanged replay (sb0 d=1+low3,
  0 lane bits, same as with-lanes bitpos0 path); D proves byte-identity
  on overlapping shape; B proves fail-closed (no misdecode on missing
  bits). Valid-DIFF 0 held by construction; full proof needs fuzz rerun.
- Compile: COMPILE-OK zero warnings (Flush 2, code unchanged since).
  No u6k contact (gaplog still absent at final read). No commits.
  Files: lzmesh_dec.c +12/-8 net (fetch only); GAPLOG-u6l this file.
- Gaps: R3 ZA closure count unproven until fuzz rerun; unused-nonempty
  live-Apple frequency unknown (tolerance landed, unprobed on oracle);
  if ZA persists post-rerun, next suspects are Huffman meta/edge or
  suffix-continued corners (not fetch-empty).
