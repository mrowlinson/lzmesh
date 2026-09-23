# ROUND2-FLUSH1 — merge-watch status (05:24)

State: src NEWER than DECISIONS → mergebuild mid-merge, NOT closed.
- DECISIONS.md mtime 05:18:08 (M10 close: u11 + dec-u6b-partial 910 lines).
- src/lzmesh_dec.c mtime 05:22:07, 1063 lines = GAPLOG-u6b flush4 final
  (D-B1 RAW/REPEAT + D-B2 + D-B3 suffix RAW-only + D-B4/D-B5; Huffman held).
  GAPLOG-u6b mtime 05:22:44 (flush4 final, Huffman fail-closed).
- src/lzmesh_enc.c mtime 05:22:42, 1513 lines (u10 L0 + u11 shape;
  M9 merge had u11-only @1410ish; +~100 = u10 L0 section landed in src).
  GAPLOG-u10 mtime 05:19:56 (L0 run COMP live), GAPLOG-u11 05:11:31 (0x07 fix).
- No DECISIONS entry newer than M10 → merge close pending.

Action: poll DECISIONS.md mtime; rebuild + verify only after close.
No .c bodies read (stat/wc metadata only). No commits.
Next flush: post-close rebuild + roundtrip counts.
