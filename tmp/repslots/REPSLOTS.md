# REPSLOTS — rep slots 1-3 minima + behavior (AM3C U5)

Status: DONE. Selector 0xE05 unless noted. All RAW blocks, lanes at 0, suffix decoded.

## Target
- dlopen: /usr/lib/libcompression.dylib (shared cache, no on-disk file). enc=0x1963549d8 dec=0x1963095a4
- scratch: E00 323468/65536, E01 1372044/65536, E05 1388428/65536, E09 8728460/65536, E02/E0F 0/0
- host: Darwin 27.0.0 arm64. SDK compression.h COMPRESSION_LZMESH=0xE05
- harness: repslots_probe.c (dlopen CLI) + parse_block.py (S2/S3 RAW + lane suffix) + rep_sweep.py + pref_search.py + craft_rep.py
- setup: prefix 184B disjoint ranges -> 4x new D20,24,28,32 recent [32,28,24,20]. test L from Dt back + tail2 16B 0x50-5F. sep 0x99 for pref only.

## Grid — token bytes + verdict
| cell | L | token | kind | D | verdict |
|---|---|---|---|---|---|
| (a) rep1 Dt28 | 2 | 0xC0 (term, test as lit) | LIT | — | NO-MATCH. toks ee ee ee ee c0 df 20,24,28,32 |
| (a) rep1 | 3 | 0x21 | NEW | 28 | FRESH not rep. toks ee ee ee ee 21 c0 df +28 |
| (a) rep1 | 4 | 0x0A | REP1 | 28 | MIN. toks ee ee ee ee 0a c0 df 20,24,28,32 |
| (a) rep1 | 5 | 0x0B | REP1 | 28 | ok |
| (a) rep1 | 6 | 0x0C | REP1 | 28 | ok |
| (a) rep1 | 7 | 0x0D | REP1 | 28 | ok |
| (a) rep1 | 8 | 0x0E | REP1 | 28 | ok |
| (b) rep2 Dt24 | 2 | 0xC0 term lit | LIT | — | NO-MATCH |
| (b) rep2 | 3 | 0x21 | NEW | 24 | FRESH not rep. df +24 |
| (b) rep2 | 4 | 0x12 | REP2 | 24 | MIN |
| (b) rep2 | 5 | 0x13 | REP2 | 24 | ok |
| (b) rep2 | 6 | 0x14 | REP2 | 24 | ok |
| (b) rep2 | 7 | 0x15 | REP2 | 24 | ok |
| (b) rep2 | 8 | 0x16 | REP2 | 24 | ok |
| (c) rep3 Dt20 | 2 | 0xC0 term lit | LIT | — | NO-MATCH |
| (c) rep3 | 3 | 0x21 | NEW | 20 | fresh |
| (c) rep3 | 4 | 0x22 | NEW | 20 | NOT rep |
| (c) rep3 | 5 | 0x23 | NEW | 20 | NOT rep |
| (c) rep3 | 6 | 0x24 | NEW | 20 | NOT rep |
| (c) rep3 | 7 | 0x25 | NEW | 20 | NOT rep |
| (c) rep3 | 8 | 0x26 | NEW | 20 | NOT rep |
| (c) rep3 long | 9 | 0x27 | NEW | 20 | NOT rep |
| (c) rep3 | 10 | 0x28 | NEW | 20 | NOT rep |
| (c) rep3 | 12 | 0x2A | NEW | 20 | NOT rep |
| (c) rep3 | 16 | 0x2E | NEW | 20 | NOT rep |
| (c) rep3 | 20 | 0x32 | NEW | 20 | NOT rep, max non-overlap |
| (c) rep3 | 32 | 0x3E | NEW | 20 | overlap period20, NOT rep. NEVER. min INF |
| (d) pref 32vs28 | 4 | 0x42 | REP0 | 32 | rep0 wins. recent_before [32,4,28,24] rep0 len4 vs rep2 len4 -> rep0. lit1+match4. intended 0v1 became 0v2 via D4 insert, lower wins |
| (d) pref 28vs24 | 4 | 0x52 | REP2 | 28 | rep2 wins. recent_before [32,4,28,24] rep2 len4 vs rep3 len4 -> rep2. intended 1v2 became 2v3 via D4, lower wins |
| (e) dec rep1 L4 | 4 | 0x0A | REP1 | 6 | ACCEPT 29B match. stream 01 1d 00 00 00 1b 00 1b 00 a0..a8 a2 a2 a2 a2 0a 01 03 05 07 00 00 05 00 00 00 09 00 04 00 ff |
| (e) dec rep2 L4 | 4 | 0x12 | REP2 | 4 | ACCEPT 29B. same with 12 |
| (e) dec rep3 L4 | 4 | 0x1A | REP3 | 2 | ACCEPT 29B. same with 1a |
| (e) dec rep1 L2 | 2 | 0x08 | REP1 | 6 | ACCEPT 43B. setup L8 0xA6 x4 + 08 |
| (e) dec rep2 L2 | 2 | 0x10 | REP2 | 4 | ACCEPT 43B |
| (e) dec rep3 L2 | 2 | 0x18 | REP3 | 2 | ACCEPT 43B |

Minima: rep1=4, rep2=4, rep3=INF (never emitted L2..32). Fresh min=3 (L2 lit, L3 new 0x21). Decoder format min L2 all slots.

## Levels (spot)
- E00: raw, no matches. E01: R1L4/R2L4 as lit (5 toks, no rep) -> L1 rep1/2 never (rep0-only fast path). E09: R1L4 rep1 0x0A same as E05; R3L8 new 0x26 same as E05 -> L9 same as L5, rep3 never all levels.

## Evidence lines
- info: raw_info.log E05 enc1388428 dec65536 4 selectors.
- clean setup: raw_CLEAN.log 5 toks ee ee ee ee c0 df 20,24,28,32 recent [32,28,24,20]. round-trip raw_decCLEAN.log 200B match.
- sweep: raw_rep_sweep.log all L2..8 rep1/2/3.
- long: raw_rep3long.log L9..20 new; raw_R3L32.log L32 new 0x3E.
- pref: raw_pref.log PREF01 0x42 rep0 wins, PREF12 0x52 rep2 wins.
- craft: raw_craft.log L4 all ACCEPT 29B; raw_craftL2.log L2 all ACCEPT 43B.
- levels: raw_levels.log + grep logs E01 no-rep, E09 same.
- T2 support: parse_T2b.log tok2 0xCA rep1 L4 D20 (wild rep1 L4).

## Unresolved
- rep0 L2 re-probe isolated: control merged via backward ext (D2 L16->L18). Prior known, not re-isolated here.
- rep3 different Dt (e.g. small D8 as rep3): only Dt20 tested to L32. No evidence rep3 ever, but single-Dt.
- exact rep0v1 / rep1v2 without D4 shift: diff4 forces D4 early match, pairs shift to 0v2/2v3. Lower-wins holds, exact slots inferred.
- HUFFMAN blocks: all tests RAW. No lane-advanced suffix tested. Counts <=10 keep RAW.
- CONSISTENCY heads: not read (no path, avoided forbidden contact). Independent measurement only.
