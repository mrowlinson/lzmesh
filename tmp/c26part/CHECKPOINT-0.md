# C26PART checkpoint 0 — start
- role: c26part, encoder/decoder boundary cliffs, black-box Apple codec only
- wall: KICKOFF full; 03 full (1200 lines, 3 windows); 02 L1-1001 (2 windows); 10 L133-298 (1 window); 8 CONSISTENCY heads x20 lines; no LZMESH-doc search; no sibling mechanics read
- sibling contact: CLOSED after this point. no further reads outside tmp/c26part + Apple system
- target: host Apple codec via dlopen (no on-disk /usr/lib/libcompression.dylib on this box — verify dlopen leaf-name resolution)
- plan: c26.c dlopen CLI -> 12-input grid (a) E05 sweep -> (b) E01 sweep -> (c) trunc-decode -> (d) empty -> (e) 1B -> C26PART.md + raw logs
- date: 2026-09-16
