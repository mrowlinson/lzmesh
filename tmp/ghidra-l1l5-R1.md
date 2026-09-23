# ghidra-l1l5-R1 — L1 (@1210) + L5 (@1608) mid levels, consolidated (27.0 addrs)

- status: FIRST-FLUSH. no fresh Ghidra runs (no project/dylib). every claim
  re-derived FIRST-HAND, READ-ONLY, from sibling transcripts
  LZMESH-cleanroom/tmp/ghidraenc/14-encdecomp-270.txt (D:nnn) and
  13-enclist-270.txt (E:nnn). L0-R1 + lazy-R2 + hash-R1 + L9-R1 read first;
  cites below are this run's own (prior-trusted items marked as such).
  no evidence dirs touched, no .c port sources read, no main-LZMESH reads.
- base: _msh_encode_buffer @0x25d2a0edc, imagebase 0x25d29f000.
- dispatch (per L0-R1 §1, trusted): L1 @1210 via @1114 cmp#1/@1120 b
  (E:162-165); L5 @1608 via @1128 b.eq (E:167). loop-backs: L1 @15e0
  b.ls→@1210 (E:472), L5 @1d40 b.ls→@1610 (E:945) — both re-verified
  this run (§1.6/§2.7).
- verdict: L1 = rep0-2B + single-hash-probe + backward-extension, ZERO
  lookahead (no lazy challengers anywhere in span). L5 = 3-rep + 3-hash
  cascade + full 2-deep lazy (stages A/B/C); stage B is a 1-read 7B
  peek (no backfill/store/filter) — the ONLY L5-vs-L9 parse delta.
  L1/L5/L9 share: BE-first rule, 40-gate (L5/L9 only — L1 has none),
  cost model (L5/L9 only), skip rule, +9 loop guard.

## 1. L1 (@1210): rep0-2B + single hash probe + BE, no lazy

### 1.1 Finder order at P (pos=w28, rep0=[sp,#0xc8])

1. rep0 2B-head: ldr w8,rep0 / sub w9=P−rep0 / ldrh w10,w11 /
   cmp / b.ne→@1278 hash path (E:225-231 @1210-1228).
2. rep0 hit → extend-from-2 loop @1234 (E:232-242 @122c-1250:
   mov w19,#2, add#8/b.hi→@1168 tail, 8B-compare loop), rbit+clz
   first-diff (E:243-248 @1258-1268), cbz w19→@1278 (E:248 @126c:
   len 0 falls to hash), else marker w21=0 + b→@137c TAKE
   (E:249-250 @1270-1274). TAKE immediate, no lazy, no filter.
   decomp mirror D:1561-1566 (`if (iVar5 != 0) { uVar13 = 0; goto
   TAKE }` — len≥2 incl len 2 takes).
3. hash path @1278 (rep0 miss or len 0): u64 load (E:251 @1278),
   M1L1 = 0x5d97cb4c1db10000 materialized @127c/1280/1284
   (E:252-254), mul @1288 + lsr x25 @128c (E:255-256),
   SINGLE probe read ldr w10,[x15,x12,#2] @1290 (E:257).
4. backfill loop @12a8 (E:259-269 @1294-12c0): w9=w26+1, while
   w9 < P: u64 load / mul M1L1 / lsr / str w9 (stores only,
   values never re-read as indices); then mov x9,P (E:270 @12c4).
5. store P @12d0 (E:273), 6B-head tst #0xffffffffffff @12d4
   (E:274), b.eq→@12f4 extend (E:275), else skip @12dc (E:276).
6. extend-from-6 @12f4: dist=P−cand (E:282 @12f4), mov w19,#6
   (E:284 @12fc), 8B loop @1300 (E:285-293 @1300-1320),
   rbit+clz (E:294-298 @1324-1334) → len w19.
7. len gate @1338 cbz→@12e0 skip (E:299-300), then BE gate
   (§1.2); BE-miss → @1378 → TAKE @137c (E:315 @1378;
   B-rec E:2051 @1358..1377 dst @1140/@1378).

### 1.2 Backward-extension (BEFORE take, hash-candidate-only)

- gate @1340-1374 (E:301-314): dist+8 ≤ pos (add#8/cmp,
  E:301-303), litlen=P−litpos ≥ 1 (E:304-306), u64xor(
  src[P−8], src[P−8−dist])>>0x38 == 0 (E:307-314 @1358-1374) →
  cbz x12→@1140 (E:314 @1374).
- body @1140 (E:173-182): backlen = clz(xor|1)>>3 (orr#1/clz/
  lsr#3, E:173-175), cap by litlen via csel cc (E:176-177),
  P−=backlen (E:178), mov x26,x9 (E:179), L+=backlen (E:180),
  cbz→@12e0 skip if L==0 (E:181), else b→@137c TAKE (E:182).
  B-rec E:2016 @1140..1163 dst @12e0/@1164. NO lazy after BE —
  straight to take. decomp mirror D:1632-1641.
- rep path has NO BE check: rep0 hit goes @1270-1274 directly
  to @137c, bypassing the @1338 gate entirely.

### 1.3 Take block @137c (targets of rep-hit / BE-hit / BE-miss)

- idx=−marker(reps)/4(hash): cmp/csneg @137c-1384 (E:316-318),
  marker store (E:319), history-array shift q-reg (E:320-325),
  rep0←new (E:325). litrun copy + token emit follow (shape per
  hash-R1 §4/L9-R1 §5, not re-derived here).
- tail @15dc: pos += matchlen (add w28,w19,w28, E:468 @15dc).

### 1.4 No-match skip @12e0 + loop-back @15e0

- skip: sub litlen / add w26,w28,litlen>>8 / add w28+1
  (E:276-279 @12dc-12e8); ldr block-end; b→@15e0 (E:280-281).
  decomp D:1612-1615.
- loop-back @15e0 (E:469-473): add w9,pos+9 / cmp pos,block-end
  / ccmp pos+9,srclen / b.ls→@1210 (E:472 @15ec) else fall @15f0
  → b @2c7c flush (E:473). B-rec E:2073. decomp D:1618-1623.

### 1.5 Zero-lookahead evidence (L1 has NO lazy)

- L1 span (@1210..@15e0 + out-of-line @1140/@1168/@11a0/@11dc
  tails) contains NO P+1/P+2 probe: no second mul/lsr pair, no
  ldrh at P+1, no cost computation (no add#7/clz/0x24 idiom —
  present at L5 E:844-849 / L9 per L9-R1 §2), no 40-gate
  (no cmp#0x27 in span). every candidate path (rep-hit E:250,
  BE-hit E:182, BE-miss E:315) converges on @137c TAKE with no
  challenger stage. only branches to @12e0 (skip) / @15e0
  (loop-back) / @137c (take). CONFIRMED first-hand by full-span
  instruction read E:225-473.

### 1.6 L1 constants

- M1L1 0x5d97cb4c1db10000 (E:252-254); shift >>x25 var
  (bits 18, E:256/265); table = big only, 4<<18 (hash-R1 §2).
- heads: rep0 2B ldrh-cmp (E:228-231); hash 6B 0xffffffffffff
  (E:274). min rep 2 (extend-from-2, E:233) / min hash 6
  (extend-from-6, E:284). NO maxDistance use (no adrp#0x3a4 in
  span; only BE/skip/take branches).

## 2. L5 (@1608): 3-rep + 3-hash cascade + 2-deep lazy

### 2.1 Entry + finder order at P

- entry @1608: ldp x2,x4 (3B-table + backfill bases), ldr x5
  (big table) (E:479-480), fall @1610 (E:481).
- ORDER (strict, first-hit wins; later probes skipped):
  1. rep0 2B-head: ldr/sub/ldr/ldr/eor/tst #0xffff/b.eq→@168c
     rep0-extend (E:481-488 @1610-162c). decomp D:281-284.
  2. rep1 full-4B u32 cmp / b.ne→@16d4 (E:489-493 @1630-1640).
     D:307-308. hit → extend-from-4 (E:494-509 @1644-1680),
     marker w21=−1 (E:510 @1684) → @172c gate (E:511).
  3. rep0-extend @168c: extend-from-2 (E:512-528 @168c-16cc),
     marker 0 (E:523 @16b8) → @172c (E:529).
  4. rep2 full-4B u32 cmp / b.ne→@17a8 hash path (E:530-534
     @16d4-16e4). D:334-335. hit → extend-from-4 (E:535-550
     @16e8-1724), marker −2 (E:551 @1728) → @172c.
  5. rep TAKE gate @172c cbz w22→@17a8 (E:552): ANY rep hit
     with len≠0 → mov x27=P / mov x19,len (E:553-554) → TAKE
     @1738 (E:555). no lazy, no filter, no BE on rep path.
     decomp D:535-536.
- miss-all-reps → hash probe @17a8 (§2.2).

### 2.2 3-hash probe @17a8 (only if no rep hit)

- u64 load (E:583 @17a8); muls/shifts 7B (E:584-585 @17ac/17b0),
  5B (E:586-587 @17b4/17b8), 3B w1=0x3779b100 (E:588-589
  @17bc/17c0) mul + >>0x14 fixed (E:590-591 @17c4/17c8).
  decomp D:538-541. full u64 mults per hash-R1 §1 (trusted).
- 3 SINGLE reads: ldr w12 (7B, big x5) / w11 (5B, big x5) /
  w10 (3B, small x4) (E:592-594 @17cc/17d0/17d4). D:542-544.
- backfill loop @17ec (E:595-613 @17d8-1820): while w19<P:
  3B-hash+store small table (E:600-603), u64 load, 5B store +
  7B store big table (E:604-610); write-only (no reads).
  D:549-564.
- store P ×3: small, 5B, 7B (E:618-620 @1834-183c). D:569-571.
- STRICT head cascade (else-if, rest skipped):
  7B tst #0xffffffffffffff / b.eq→@1abc (E:621-623 @1840-1848;
  D:572) → extend-from-7 (per lazy-R2 §2, body not re-read)
  UNFILTERED → @1b68.
  5B tst #0xffffffffff / b.eq→@1b04 (E:624-626 @184c-1854)
  → extend-from-5 @1b04 (E:798-813) + clamp len→6
  (cmp#6/csel, E:814-816 @1b44-1b4c) + maxDistance load
  adrp+add#0x3a4 (E:817-819 @1b50-1b58) + dist=P−cand
  (E:820) → shared compare @1b60 (E:821; D:867-870:
  `if (dist < maxDist) goto @1b68`).
  3B tst #0xffffff / b.ne→@1d2c skip (E:627-629 @1858-1860;
  D:872) → extend-from-3 @1864 (E:630-645) + clamp→6 +
  maxDist (E:646-652 @18a4-18b8; D:893-900) → @1b60
  (E:653): b.cs→@1d2c reject (E:822 @1b64), else @1b68.

### 2.3 Backward-extension @1b68 (BEFORE lazy, hash-cand-only)

- len gate @1b68 cbz→@1d2c skip (E:823).
- preconditions @1b6c-1ba4 (E:824-838): dist+8 ≤ pos
  (E:824-826), litlen ≥ 1 (E:827-830), u64xor>>0x38==0
  (E:831-838) → cbz x11→@1d04 BE body (E:838 @1ba4).
  decomp D:596-599.
- body @1d04 (E:926-932): backlen=clz(xor|1)>>3 (E:926-928),
  cap by litlen csel (E:929-930), L+=backlen (E:931),
  P−=backlen (E:932) → fall @1d20 → restore-and-TAKE
  (§2.6, lazy skipped). decomp D:600-606.

### 2.4 40-gate + cost model

- 40-gate @1ba8 (E:839-843): cmp w8,#0x27 / b.le→@1bbc;
  L>0x27 (≥40) → mov x27=P / mov x22=L / b→@1738 TAKE
  (E:841-843), no lazy. decomp D:608-610.
- cost(d) = 0 if d==0 else 0x24−clz(d+7): add#7/clz/sub/
  cmp/csel (E:844-849 @1bbc-1bd0). decomp D:611-614.
  = bitlen(d+7)+4. rep0 challengers pay no dist cost;
  hash challengers pay cost1.

### 2.5 Lazy challengers (L=len0, D=dist0, P=pos; cost0)

- lookahead depth 2 (P+1, P+2). 3 stages, FIRST WIN takes.
- stage A — rep0@P+1, 2B head (E:850-882 @1bd4-1c54):
  add#1 / rep0 load / ldrh-cmp / b.ne→@1c58 (E:850-856);
  extend-from-2 @1bf0 (E:857-876); cbz→@1c58 (E:877);
  WIN iff len1≠0 AND 4·(L−len1)+4 < cost0 (sub/lsl#2/
  add#4/cmp/b.lt→@1cfc, E:878-882) → mov w21,#0 + b→@1738
  TAKE +1 rep0 (E:924-925 @1cfc-1d00; byte P → literal via
  litrun in take block, D:736-737 trusted). decomp D:615-646.
- stage B — SINGLE 7B peek@P+1 (E:883-890 @1c58-1c74 +
  extend @1d58 E:947-979): ONE u64 load (E:883), single 7B
  mul x7 + lsr x25 (E:884-885), ONE table read [x23]
  (E:886), u64 load + eor + tst 7B (E:887-889),
  b.eq→@1d58 extend else →@1c78 stage C (E:890). NO backfill,
  NO store, NO filter — PEEK-vs-FULL rule: L5 peeks, L9 runs
  the full 3-hash probe + backfill + store + filtered 5B/3B
  cascade (L9-R1 §3, trusted; L5 side verified here).
  decomp D:648-652 (single read, no backfill/store lines).
  @1d58: extend-from-7 (E:947-965), cbz→@1c78 (E:966),
  cost1 (E:968-973), WIN iff len1≠0 AND
  cost1 + 4·(L−len1)+4 < cost0 (E:967-977) → TAKE @1738
  with +1 values (E:978-979). decomp D:653-686.
- stage C — rep0@P+2, 3B head (E:891-924 @1c78-1cf8):
  add#2 / ldr-cmp 3B tst #0xffffff / b.ne→@1d20 (E:891-897);
  extend-from-3 (E:898-917); cbz→@1d20 (E:918);
  WIN iff len2≠0 AND 4·(L−len2)+8 < cost0 (+8 = two literal
  bytes, E:919-923) → @1cfc → TAKE +2 rep0 (E:924).
  decomp D:687-689 head read first-hand; win test asm-only
  (D:714-716 per lazy-R2, not re-read — G3).
- challenger order: A(rep0@P+1) → B(hash7B@P+1) → C(rep0@P+2),
  first win takes, losers fall through (A-lose→@1c58 E:856/877,
  B-lose→@1c78 E:890/966/977, C-lose→@1d20 E:897/918/923).

### 2.6 All-lose + take + skip + loop-back

- all-lose → @1d20: restore (P, dist0, L): mov x27,x28 /
  mov x22,x8 / cbnz→@1738 TAKE (E:933-935 @1d20-1d28).
  (L==0 → fall @1d2c skip.) decomp D:718-722 trusted.
- take @1738: idx=−marker/4, history shift, rep0←new
  (E:555-564; same shape as L1/L9, bodies per hash-R1 §4).
- no-match skip @1d2c: P += (P−litpos)>>8, P+=1 (E:936-940
  @1d2c-1d3c); loop check @1d40: add+9/cmp/ccmp/b.ls→@1610
  (E:941-945), else →@2040 flush path (E:946). D:902-909.

### 2.7 L5 constants

- mults 7B/5B/3B per hash-R1 §1 (D:539-541 re-read E:584-591);
  shifts >>x25 var / 3B >>0x14 (E:585/587/591).
- heads: rep0-main/rep0+1 0xffff (E:487/854-855 — stage A uses
  ldrh cmp E:853-855), rep1/rep2 full u32 (E:492/533),
  rep0+2 0xffffff (E:896), 7B 0xffffffffffffff (E:622/889),
  5B 0xffffffffff (E:625), 3B 0xffffff (E:628).
- maxDistance @0x25d3003a4 (adrp+add E:650/818), clamp 6
  (E:646-648/814-816), b.cs reject (E:822); lazy peek has NO
  filter (no maxDist load in @1c58..@1dd8 span — verified).
- 40-gate 0x27/0x28 (E:839-840); cost 0x24/+7 (E:844-849);
  literal ×4/+4/+8 (E:878-881/967-976/919-921).

## 3. L1-vs-L5-vs-L9 comparison (complete)

| area | L1 (@1210) | L5 (@1608) | L9 (@2394, L9-R1) |
|---|---|---|---|
| rep probes | rep0 only, 2B head (E:225-231) | rep0 2B, rep1/2 full-4B (E:481-493, E:530-534) | same as L5 (L9-R1 §1) |
| rep take | immediate, len≥2, no BE (E:249-250; D:1561-1566) | immediate any len≠0, no BE (E:552-555; D:535-536) | same (D:994-995) |
| hash probe | SINGLE M1L1 probe, 1 read (E:251-257; D:1568-1570) | 3-hash (7B/5B/3B), 3 reads (E:583-594; D:538-544) | same shape, bits 21 (L9-R1 §1) |
| hash bits / table | 18, big-only (E:256; hash-R1 §2) | 18, big+small (E:585-594) | 21, big+small 8× (lazy-R2 §1) |
| head cascade | single 6B gate (E:274-275) | strict 7B→5B→3B else-if (E:621-629) | same (L9-R1 §1) |
| extend-from | rep 2 / hash 6 (E:233/284) | rep 2/4/4, hash 7/5/3 (E:513/495/536, §2.2) | same (L9-R1 §1) |
| maxDistance filter | NONE (no adrp in span) | 5B/3B only, clamp 6 (E:646-653/814-822) | same (L9-R1 §1) |
| backfill+store (main) | yes, 1-hash (E:259-273; D:1575-1587) | yes, 3-hash (E:595-620; D:549-571) | yes, 3-hash (L9-R1 §1) |
| backward-extension | yes, hash-only, →take (E:173-182/301-314; D:1632-1641) | yes, hash-only, →take (E:823-838/926-932; D:596-606) | same (L9-R1 §4) |
| 40-gate (L≥40 take) | NONE (no cmp#0x27 in span) | yes @1ba8 (E:839-843; D:610) | yes (L9-R1 §2) |
| cost model | NONE (no cost idiom in span) | 0x24−clz(d+7) (E:844-849; D:611-614) | same (L9-R1 §2) |
| lookahead depth | 0 (zero lookahead, §1.5) | 2 (P+1, P+2) | 2 (L9-R1 §3) |
| stage A rep0@P+1 2B | — | yes, +4 test (E:850-882; D:615-646) | same (L9-R1 §3) |
| stage B hash@P+1 | — | PEEK: 1 read 7B only, no backfill/store/filter (E:883-890; D:648-652) | FULL: 3-hash + backfill + store + filtered cascade (L9-R1 §3) |
| stage C rep0@P+2 3B | — | yes, +8 test (E:891-924) | same (L9-R1 §3) |
| challenger order | n/a (take at P) | A→B→C first-win (E:882/890/923 fall-throughs) | same (L9-R1 §3) |
| all-lose | n/a | restore+take @1d20 (E:933-935) | restore+take @2c48 (L9-R1 §3) |
| no-match skip | P+=(P−litpos)>>8, +1 (E:276-279; D:1612-1615) | same (E:936-940; D:902-905) | same (L9-R1 §3) |
| loop-back guard | pos<end AND pos+9≤len →@1210 (E:469-472) | same shape →@1610 (E:941-945) | same shape →@2394 (L9-R1) |
| take block | @137c (E:316-325; D:1643-1654) | @1738 (E:555-564) | @24b8 (L9-R1 §5) |

- net: L1 ⊂ L5 ⊂ L9 in machinery, with exactly two step-ups:
  L1→L5 adds (rep1/rep2, 3-hash cascade + filters, 40-gate,
  cost model, full lazy A/B/C); L5→L9 adds (bits 18→21,
  stage-B peek→full + table pollution on B).
  BE rule, skip rule, loop guard, rep-take immediacy identical
  across all three (L1 BE verified §1.2, L5 BE §2.3, L9 per
  L9-R1 §4).

## 4. Gaps

- G1 no fresh decompilation; cites are transcript lines (D:/E:).
- G2 26.5 mirrors not compared (20-decomp-diff.txt unread).
- G3 L5 stage-C win decomp D:714-716 + 7B-extend bodies D:572-594
  loops + take-block litrun/token bodies (D:726ff) not re-read;
  asm cites cover stage-C win (E:918-924), bodies per lazy-R2.
- G4 L1 entry dispatch E:161-165 + L5 dispatch E:166-167 trusted
  from L0-R1 §1 (not re-read); loop-backs re-verified (§1.4/§2.6).
- G5 L9 column trusted from L9-R1 (spot-consistency only:
  same cost/40-gate/stage idioms seen at L5 cites above).
- G6 hash-const upper movks + table bytes trusted from hash-R1
  (low halves + sites re-verified: E:252-256 L1, E:584-591 L5).
