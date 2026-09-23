# ROUND4-FLUSH2 — quiescence + binary freeze (07:00 EDT)

Quiescence: MERGE-M18 closed 06:56:02 (enc-u16 M12 multi-block + enc-u15 SHAPE-P-LONG; zero merge edits; dec untouched u6k).
Stable 4 min (DECISIONS/src/CLI zero moves at 07:00:00). Mid-merge observed + waited out (enc 65964→73436 @06:50:33, CLI rebuild @06:52:41, M18 IN-PROGRESS @06:47:59).
M18 key: 53B emission verified but 62881 ROUNDTRIP NOT (self + oracle both fail-closed, M17 grounds REPRODUCED, M12 open per coordinator order); u15 45 RAW->COMP flips (AABA/AAAB/AABABA long periodic).

Build: `make all` → nothing-to-do (CLI 06:52:41 + lib 06:55:03 newer than src 06:50:33). No `make clean` (sibling results/ untouched). No .c reads (stat only).
Unit re-run: exit 0, boundary 64/0, comp-roundtrip 82/0/10, framing 18/0, huff-suffix 18/0, mtf 5/0/2, roundtrip 127/0/4 (+ e00 4 → 318/0 M18 baseline holds).
L0cap XFAILs confirm u16 live: n=62881/62882 enc 53B COMP, dec fail-closed 0.

Freeze:
- port_cli sha256 95aeac3f90691791197ed7c8860342b71048d20a280ae401842fd2f690798bc7 (74920 B, 06:52:41)
- oracle_probe sha256 5bd4fef5fccde465daf79a062a56e4a010077dbd9cabe442d4c53ddf0ab43cf5 (34064 B, 04:55:14, R3-identical)
- liblzmesh.a 04c397a6… (49176 B, 06:55:03); src enc 73436 B @06:50:33, dec 53341 B @06:34:47
- R3 CLI was 2d8373c9 (58120 B) → +16800 B (u16+u15).

Next: 62881 multi-block roundtrip proof (4 legs + general/65535/32768).
