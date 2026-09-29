# LANE-P11-MEMO (p11-memo, research-only; base 2ebb15d6; ZERO port/src)

STYLE: caveman. wall: black-box + own-source + literature only. No Air compute.
NO port/ delta (verified: staged port list empty at commit).

## 0. verdict

- Mailbox: 0 OPEN at open-poll, mid-poll, pre-commit poll (Q/A diff 0
  throughout; newest Q p10-tabinit-1 already answered). 0 answers filed.
- Memos: 2 HINT-P11 filed (STORES, PARSE-NEON), each BUILDING ON (not
  repeating) HINT-P9/P10. First memo round WITH census numbers (p10-mfl9
  5c6615f7 consumed): kills bet4/F1/F2/F4-W9, flips cost model to stores.
- Web: 1 search + 1 fetch (zstd_fast.c sparse-insert, verified in source).

## 1. new findings (census + own-source @2ebb15d6)

- KILL bet4: t1 wins 75.7% text-e09 / 72.6% text-e05 (census).
- KILL F1 (measured SEP slower -1.7..-4.5%), F2 <=256 (DIVERGE mixed-e01),
  F4-W9 (walks 0 all 9 cells), F4-S2 (maxd 2 text; 75% empty-bucket miss).
- FLIP: stores/query 8.6-9.6 e09 / 4.0+ e05 / 5.0-6.0 e01; ~=25 hashes/query
  e09; profile cross-check flood 20-41% / direct <=16% / best 2-10% (H2).
- PRECEDENT: zstd_fast.c inserts 2/match (current0+2, ip0-2); rusty_zstd M7
  hash_fills 33.5M->256, 275->1175 MB/s. Port schedule byte-ident-fixed.
- NEON CLOSED: extends avg 7.3B, >=16 0.1% (P4); heq 3/5/6/7B = word scalar;
  N2-repeat ruled out with numbers (P3 mandate applied).
- BEDS: D5a identical re-store / D5b vis version-stamp / D5c verdict hoist /
  D5d full-battery W9 census / D5e flood guards / D5f cap-1024 fresh-proof /
  P1a cuts scan / P1b i4 redo. Bed-only first, takes-IDENT each.

## 2. memos (tmp/hints/, literature + own-source shapes)

- HINT-P11-STORES: kill list + flip table + per-store cost + zstd precedent
  + 6 D5 beds + order. Expect 5-15% steps, battery-gated.
- HINT-P11-PARSE-NEON: parse-top small (P1a/P1b likely-DEAD beds) + NEON
  closed with P3/P4 numbers. Expect 0-2%.

## 3. files

- tmp/hints/HINT-P11-{STORES,PARSE-NEON}.md
- this file: tmp/byteexact/LANE-P11-MEMO.md
- all force-added (tmp/ ignored). port/ untouched.

## 4. APPLIED-HINTS

- none consumed as code (memo lane produces).
- HINT-P9/P10-MF-L9 extended (build-on, kills cited).
- HINT-P8-T2-ASM-FIRST applied as method (asm-first gates D5e etc).
- Evidence consumed: p10-mfl9 census (5c6615f7 bed/out + f2ladder),
  HOTSPOTS-P7 H2, LANE-P3-PARENT (N2), LANE-P4-N3/MATCHFINDER,
  LANE-P7-MATCHFINDER, LANE-P10-MEMO.
- Mailbox: none (0 open all polls; Q/A diff 0).
