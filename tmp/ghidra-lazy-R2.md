# ghidra-lazy-R2 — chooser dispatch + lazy/backward-extension rules (27.0 addrs)

- status: REPAIR-FLUSH. prior RE-LAZY-R1 claimed report tmp/ghidra-lazy-R1.md
  but file ABSENT (ENOENT, parent-verified) — all R1 chooser-CONFIRM claims
  UNGRADABLE second-hand. NO fresh Ghidra runs (no LZMESH-ghidra project, no
  dylib). every claim below re-derived FIRST-HAND, READ-ONLY, from sibling
  transcripts LZMESH-cleanroom/tmp/ghidraenc/14-encdecomp-270.txt (D:nnn) and
  13-enclist-270.txt (E:nnn), plus window-R1 (W-cites). no evidence dirs
  touched, no .c port sources read, no main-LZMESH reads.
- base: _msh_encode_buffer @0x25d2a0edc, imagebase 0x25d29f000.

## 1. Chooser dispatch (param_6 = level, in w5)

| level | entry | dispatch insns | loop-back |
|---|---|---|---|
| L0 | @15f4 (E:474) | @1110 cbz w5→@15f4 (E:161) | none (falls to shared @2c7c) |
| L1 | @1210 (E:225) | @1114 cmp#1; @111c b.ne→@2d8c; @1120 b→@1210 (E:163-165) | @15e0 b.ls→@1210 (E:472) |
| L5 | @1608 (E:479) → @1610 rep0 (E:481) | @1108 cmp#4,b.gt→@1124; @1128 b.eq→@1608 (E:160-167) | @1d40 b.ls→@1610 (E:945) |
| L9 | @2394 (E:1346) | @112c cmp#9; @1138 b.ne→@2d8c; @113c b→@2394 (E:168-172) | @2c6c b.ls→@2394 (E:1915) |
| other (2,3,4,6,7,8,>9) | — (return 0) | @111c/@1138 b.ne→@2d8c; @2d8c mov w0,#0 (E:164,171,1984) | — |

- prior E3 entries (L0=15f4 L1=1210 L5=1608 L9=2394) CONFIRMED first-hand:
  dispatch targets + label presence, E:161/165/167/172, B-records E:2010-2015.
- shared guards: short-tail `pos+9>srclen → @2cdc flush` (E:158 @1104 b.hi);
  L0 body = 5 insns, no finder, b→@2c7c (E:474-478); L5 entry @1608 preloads
  table bases x2,x4,x5 then falls @1610 (E:479-481); L9 bases preloaded in
  shared @112c block (E:169-170); L1 base x15 preloaded @1118 (E:163).
- level→table gating (chooser side-effects, D:18-30/E:2-14, D:226-255):
  L0 needs no tables (pvVar1=pvVar2=NULL, bzeros skipped); L1 big-table only
  (pvVar1=NULL); L5/L9 both tables. hash bits = 18 (L1/L5) vs 21 (L9)
  (D:226-233, E:98-107) → L9 tables 8x bigger. scratch: L0 0x4ef8c,
  L1–L8 0x14ef8c+0x4000, L9 0x84ef8c+0x4000 (D:18-30).

## 2. Per-level finder order (first-hand)

- L0: no probes at all. literals-only via flush tail (D:482-496, E:474-478).
- L1 (@1210): rep0 2B-head probe (D:456-457) → hit (len≥2 incl len 2, D:1561-1566)
  TAKE immediately, no lazy. else single M1-hash probe 0x5d97cb4c1db10000
  (D:1569), 6B head mask 0xffffffffffff (D:1588), extend-from-6 (D:1591),
  backfill-before only (D:1577-1584), store (D:1587). NO lazy second-guess
  anywhere in L1 span; NO maxDistance use (W1). min rep 2 / min hash 6.
- L5 (@1610): rep0 2B-head (D:284) → rep1 4B-head (D:308) → rep2 4B-head
  (D:335); ANY rep hit with len≠0 TAKEN immediately (D:535-536 → @1738 TAKE),
  no lazy, no filter on rep path. else 3-hash probe: 3 single reads D:542-544
  (7B mult -0x66a26834b3e24f00 / 5B mult -0x6834b3e24f000000 / 3B mult
  0x3779b100), backfill D:551-564, store D:569-571; 7B path unfiltered
  (D:572-594), 5B/3B via maxDistance filter (D:862-870 / D:893-900) → candidate
  @1b68. lazy (sect 3) applies to hash candidate ONLY.
- L9 (@2394): same shape as L5 (rep probes D:371/394/421-422 → TAKE @24b8 on
  any len≠0 hit, D:994-995; 3-hash probe D:1001-1003, backfill D:1010-1023,
  store D:1028-1030; 7B unfiltered D:1031-1052, 5B/3B filtered D:1401-1430 /
  D:1432-1460). lazy (sect 4) applies to hash candidate ONLY.

## 3. L5 lazy rules (hash candidate len0=L, dist0=D, pos=P)

- L5.0 gate: backward-extension first (sect 5); then if L>0x27 (≥40) TAKE
  current immediately, no lazy (D:608-610 → @1738; uVar15 still =P).
- L5.1 cost: cost(d) = 0 if d==0 else 0x24−clz(d+7) [= bitlen(d+7)+4]
  (D:611-614; rep0 next-match pays no dist cost, hash next-match pays cost1).
- L5.2 stage A — rep0@P+1, 2B head (D:615-646): probe extend-from-2 → len1.
  MISS (head≠) or len1==0 → stage B. WIN iff len1≠0 AND
  4·(L−len1)+4 < cost0 (D:642-643; asm @1c40 cbz→@1c58 E:877, @1c54 b.lt→@1cfc
  E:882) → @1cfc: dist:=0(rep0), TAKE match at P+1 (B-rec E:2159 @1cfc→@1738;
  byte P becomes literal via litrun in take block D:736-737).
- L5.3 stage B — SINGLE hash peek@P+1, 7B path only (D:648-686): one table
  read, mult -0x66a26834b3e24f00 (D:649-651), NO backfill, NO store, NO
  filter; head 0xffffffffffffff (D:652), extend-from-7 (D:656). MISS → stage C.
  WIN iff len1≠0 AND cost1 + 4·(L−len1)+4 < cost0 (D:679-684) → TAKE @1738
  directly with (P+1, dist1, len1) (D:684).
- L5.4 stage C — rep0@P+2, 3B head 0xffffff (D:687-717): extend-from-3 (D:693).
  WIN iff len2≠0 AND 4·(L−len2)+8 < cost0 (+8 = two literal bytes, D:714-716)
  → @1cfc → TAKE match at P+2 as rep0 (D:716, E:923-924).
- L5.5 all-lose → @1d20: restore (P, dist0, L) (D:718-722) → TAKE current
  (B-rec E:2161 @1d20→@1738 cond / →@1d2c).
- L5.6 no-match skip (no candidate at all): P += (P−litpos)>>8, then P+=1
  (D:902-905 → @1d40 loop-back E:941-945).

## 4. L9 lazy rules + L5/L9 diff

- L9.0–L9.1 same: extension first; L≥40 immediate take (D:1061 → @24b8);
  same cost(d) (D:1062-1065).
- L9.2 stage A — rep0@P+1, 2B head (D:1066-1099): WIN iff len1≠0 AND
  4·(L−len1)+4 < cost0 (D:1094-1095; asm E:1742-1750 @29c4 cbz, sub/lsl#2/
  add#4/cmp/b.ge→@29e8, win: mov#0 + b→@24b8 TAKE E:1748-1750) → TAKE +1 rep0.
- L9.3 stage B — FULL 3-hash probe@P+1 with backfill+store (D:1100-1168):
  3 hashes (D:1101-1103), 3 reads (D:1104-1106), backfill (D:1111-1128),
  store (D:1133-1135); 7B unfiltered (D:1136-1159) / 5B filtered (D:1170-1200,
  filter D:1193-1199) / 3B filtered (D:1202-1232, filter D:1225-1231).
  WIN iff len1≠0 AND cost1 + 4·(L−len1)+4 < cost0 (D:1161-1167) → TAKE @24b8
  with +1 values (D:1167).
- L9.4 stage C — rep0@P+2, 3B head (D:1234-1267): WIN iff len2≠0 AND
  4·(L−len2)+8 < cost0 (D:1261-1263) → dist:=0, TAKE @24b8 (D:1263-1265).
- L9.5 all-lose → @2c48 restore (D:1278-1282) → TAKE current (E:1903).
- L9.6 no-match skip: same shift rule (D:1462-1465 → @2c6c loop-back E:1915).
- L5/L9 lazy DIFF (only diff): stage B is 1 read-only 7B peek at L5
  (D:649-651, no backfill/store/filter) vs full 3-hash probe + backfill +
  store + filtered 5B/3B cascade at L9 (D:1100-1135 + D:1170-1232). stages
  A/C, cost model, 40-gate, extension, skip rule identical.

## 5. Backward-extension rules (all match levels, BEFORE lazy)

- precondition (L5 D:597-599; L9 D:1056-1058; L1 D:1632-1634): dist+8 ≤ pos
  AND litpos < pos AND u64xor(src[P−8], src[P−8−dist])>>0x38 == 0 (top 2 of
  the 8 bytes equal ⇒ byte P−1 matches).
- backlen = clz(xor|1)>>3, capped by litlen=P−litpos (L5 D:600-603; L9
  D:1272-1275; L1 D:1635-1638); L+=backlen, P−=backlen; match then TAKEN
  immediately, lazy skipped (L5 D:604-606 → @1d20; L9 D:1276-1277 → @2c48;
  L1 D:1639-1641 → @137c).
- L1 note: L1 has extension but never lazy (sect 2).

## 6. Gaps

- G1 no fresh decompilation (no project/binary); all first-hand cites are
  transcript lines (D:/E:), not independent Ghidra output.
- G2 26.5 mirrors not re-grepped (prior E-claims trusted, incl maxDistance
  table bytes @0x25d3003a4 from window-R1).
- G3 L9-main 7B/5B/3B paths (D:1031-1052, D:1401-1460): filter use-sites read,
  extend-loop bodies spot-checked only.
- G4 block-budget interplay (flush @2c7c/@2cdc, budget ≤0xf3f0): assumed, not
  traced (same as window-R1 G4).
- G5 R1 chooser-CONFIRM claims remain UNGRADABLE (report absent); this R2
  supersedes them with first-hand cites above.
